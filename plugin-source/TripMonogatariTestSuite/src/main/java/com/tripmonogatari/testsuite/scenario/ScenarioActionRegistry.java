package com.tripmonogatari.testsuite.scenario;

import com.tripmonogatari.testsuite.model.ScenarioDefinition;
import com.tripmonogatari.testsuite.model.ScenarioDefinition.ScenarioStep;
import com.tripmonogatari.testsuite.model.TestEnums.AssertionStatus;
import com.tripmonogatari.testsuite.model.TestEnums.CleanupStatus;
import com.tripmonogatari.testsuite.model.TestEnums.Severity;
import com.tripmonogatari.testsuite.model.TestRecords.CleanupReport;
import com.tripmonogatari.testsuite.model.TestRecords.EventRecord;
import com.tripmonogatari.testsuite.model.TestRecords.MetricSample;
import com.tripmonogatari.testsuite.registry.DynamicRegistryScanner;
import com.tripmonogatari.testsuite.session.SessionManager;
import com.tripmonogatari.testsuite.session.TestSession;
import com.tripmonogatari.testsuite.session.TestSession.EntityAnchor;
import org.bukkit.Bukkit;
import org.bukkit.Location;
import org.bukkit.attribute.Attribute;
import org.bukkit.entity.Entity;
import org.bukkit.entity.LivingEntity;
import org.bukkit.entity.Player;
import org.bukkit.entity.Tameable;
import org.bukkit.entity.Villager;
import org.bukkit.plugin.Plugin;
import org.bukkit.scoreboard.Scoreboard;
import org.bukkit.util.Vector;

import java.util.ArrayList;
import java.util.Collections;
import java.util.HashSet;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Set;
import java.util.UUID;

/**
 * Explicit registry of Scenario Actions (Guide V1 §8.1).
 * Enforces identifier allowlists before any Console command dispatch, excludes Players/pets/villagers
 * from ownership capture, uses Locale.ROOT for coordinates, and guards i-frames on combat gate tests.
 */
public final class ScenarioActionRegistry {

    @FunctionalInterface
    public interface ActionHandler {
        void execute(ActionContext ctx, ScenarioStep step);
    }

    public record ActionContext(
        Plugin plugin,
        TestSession session,
        SessionManager sessionManager,
        DynamicRegistryScanner registryScanner,
        ScenarioDefinition scenario,
        Player actor, // nullable or offline-checked
        Map<String, Location> savedLocations
    ) {
        public Player onlineActor() {
            return (actor != null && actor.isOnline()) ? actor : null;
        }
        public String actorUuidStr() {
            return actor != null ? actor.getUniqueId().toString() : "CONSOLE";
        }
        public String worldName() {
            Player p = onlineActor();
            return p != null && p.getWorld() != null ? p.getWorld().getName() : null;
        }
    }

    private final Map<String, ActionHandler> actions = new LinkedHashMap<>();

    public ScenarioActionRegistry() {
        registerBuiltIns();
    }

    public void register(String actionName, ActionHandler handler) {
        if (actionName == null || actionName.isBlank() || handler == null) {
            throw new IllegalArgumentException("Action name and handler must be non-null");
        }
        actions.put(actionName.trim(), handler);
    }

    public Set<String> registeredActionNames() {
        return Collections.unmodifiableSet(actions.keySet());
    }

    public ActionHandler get(String actionName) {
        return actions.get(actionName);
    }

    private void registerBuiltIns() {
        register("system.check_dependencies", this::handleCheckDependencies);
        register("system.diagnostics_snapshot", this::handleDiagnosticsSnapshot);
        register("location.teleport", this::handleLocationTeleport);
        register("boss.summon", this::handleBossSummon);
        register("boss.inspect", this::handleBossInspect);
        register("boss.direct_hp_test", this::handleBossDirectHpTest);
        register("boss.combat_gate_test", this::handleBossCombatGateTest);
        register("boss.skill_smoke_test", this::handleBossSkillSmokeTest);
        register("datapack.check_loaded", this::handleDatapackCheck);
        register("player.inspect", this::handlePlayerInspect);
        register("session.cleanup", this::handleSessionCleanup);
    }

    private void handleCheckDependencies(ActionContext ctx, ScenarioStep step) {
        long t0 = System.currentTimeMillis();
        List<String> required = ctx.scenario().requiredPlugins();
        Map<String, Object> actual = new LinkedHashMap<>();
        List<String> missing = new ArrayList<>();
        for (String name : required) {
            Plugin p = Bukkit.getPluginManager().getPlugin(name);
            boolean ok = p != null && p.isEnabled();
            actual.put(name, ok ? ("ENABLED:" + p.getPluginMeta().getVersion()) : "MISSING");
            if (!ok) missing.add(name);
        }
        EventRecord ev = ctx.session().recordEvent(
            missing.isEmpty() ? "INFO" : "WARN",
            "SYSTEM",
            "DEPENDENCIES_CHECKED",
            ctx.actorUuidStr(),
            ctx.worldName(),
            missing.isEmpty() ? "All required plugins enabled" : ("Missing plugins: " + missing),
            actual
        );
        ctx.session().recordAssertion(
            ctx.scenario().id(),
            step.id(),
            "dependencies-enabled",
            Map.of("required_plugins", required),
            actual,
            missing.isEmpty() ? AssertionStatus.PASS : AssertionStatus.BLOCKED,
            List.of(ev.eventId()),
            System.currentTimeMillis() - t0,
            missing.isEmpty() ? Severity.INFO : Severity.HIGH
        );
    }

    private void handleDiagnosticsSnapshot(ActionContext ctx, ScenarioStep step) {
        long t0 = System.currentTimeMillis();
        MetricSample sample = ctx.sessionManager().captureMetricSample(ctx.session());
        ctx.session().recordMetric(sample);
        Map<String, Object> actual = new LinkedHashMap<>();
        actual.put("tps_1m", sample.tps1m());
        actual.put("mspt_avg", sample.msptAvg());
        actual.put("heap_used_mb", sample.heapUsedMb());
        actual.put("entities", sample.entities());
        actual.put("loaded_chunks", sample.loadedChunks());
        EventRecord ev = ctx.session().recordEvent(
            "INFO", "DIAGNOSTICS", "DIAGNOSTICS_SNAPSHOT",
            ctx.actorUuidStr(), ctx.worldName(),
            "Captured runtime diagnostics snapshot", actual
        );
        ctx.session().recordAssertion(
            ctx.scenario().id(), step.id(), "diagnostics-captured",
            Map.of("snapshot_collected", true),
            actual,
            AssertionStatus.PASS,
            List.of(ev.eventId()),
            System.currentTimeMillis() - t0,
            Severity.INFO
        );
    }

    private void handleLocationTeleport(ActionContext ctx, ScenarioStep step) {
        long t0 = System.currentTimeMillis();
        String target = step.stringParam("target", "");
        Player actor = ctx.onlineActor();
        if (actor == null) {
            EventRecord ev = ctx.session().recordEvent("WARN", "LOCATION", "TELEPORT_SKIPPED", ctx.actorUuidStr(), null, "No online player actor to teleport", Map.of("target", target));
            ctx.session().recordAssertion(ctx.scenario().id(), step.id(), "location-teleport", Map.of("target", target), Map.of("reason", "no_online_player"), AssertionStatus.BLOCKED, List.of(ev.eventId()), System.currentTimeMillis() - t0, Severity.LOW);
            return;
        }
        Location loc = ctx.savedLocations().get(target);
        if (loc == null) {
            EventRecord ev = ctx.session().recordEvent("WARN", "LOCATION", "WAYPOINT_MISSING", ctx.actorUuidStr(), ctx.worldName(), "Waypoint not defined: " + target + " (using current player position)", Map.of("target", target));
            ctx.session().recordAssertion(ctx.scenario().id(), step.id(), "location-teleport", Map.of("target", target), Map.of("waypoint_defined", false), AssertionStatus.INCONCLUSIVE, List.of(ev.eventId()), System.currentTimeMillis() - t0, Severity.LOW);
            return;
        }
        actor.teleport(loc);
        EventRecord ev = ctx.session().recordEvent("INFO", "LOCATION", "TELEPORTED", ctx.actorUuidStr(), loc.getWorld().getName(), "Teleported to " + target, Map.of("target", target, "x", loc.getBlockX(), "y", loc.getBlockY(), "z", loc.getBlockZ()));
        ctx.session().recordAssertion(ctx.scenario().id(), step.id(), "location-teleport", Map.of("target", target), Map.of("teleported", true, "world", loc.getWorld().getName()), AssertionStatus.PASS, List.of(ev.eventId()), System.currentTimeMillis() - t0, Severity.INFO);
    }

    private void handleBossSummon(ActionContext ctx, ScenarioStep step) {
        long t0 = System.currentTimeMillis();
        String mobId = step.stringParam("mob_id", "").trim();
        if (!ScenarioDefinition.SAFE_IDENTIFIER.matcher(mobId).matches()) {
            EventRecord ev = ctx.session().recordEvent("WARN", "BOSS", "SUMMON_REJECTED_INVALID_ID", ctx.actorUuidStr(), ctx.worldName(), "Rejected unsafe mob_id", Map.of("mob_id", mobId));
            ctx.session().recordAssertion(ctx.scenario().id(), step.id(), "boss-summon", Map.of("valid_identifier", true), Map.of("valid_identifier", false), AssertionStatus.FAIL, List.of(ev.eventId()), System.currentTimeMillis() - t0, Severity.HIGH);
            return;
        }
        if (!ctx.session().getSafetyMode().allowsTemporaryResources()) {
            EventRecord ev = ctx.session().recordEvent("WARN", "BOSS", "SUMMON_BLOCKED_SAFETY", ctx.actorUuidStr(), ctx.worldName(), "Safety mode SAFE forbids spawning entities", Map.of("mob_id", mobId));
            ctx.session().recordAssertion(ctx.scenario().id(), step.id(), "boss-summon", Map.of("mob_id", mobId), Map.of("safety_mode", ctx.session().getSafetyMode().name()), AssertionStatus.BLOCKED, List.of(ev.eventId()), System.currentTimeMillis() - t0, Severity.HIGH);
            return;
        }
        Plugin mm = Bukkit.getPluginManager().getPlugin("MythicMobs");
        if (mm == null || !mm.isEnabled()) {
            EventRecord ev = ctx.session().recordEvent("WARN", "BOSS", "SUMMON_BLOCKED_DEPENDENCY", ctx.actorUuidStr(), ctx.worldName(), "MythicMobs not enabled", Map.of("mob_id", mobId));
            ctx.session().recordAssertion(ctx.scenario().id(), step.id(), "boss-summon", Map.of("mob_id", mobId), Map.of("mythicmobs_enabled", false), AssertionStatus.BLOCKED, List.of(ev.eventId()), System.currentTimeMillis() - t0, Severity.HIGH);
            return;
        }
        if (ctx.registryScanner() != null) {
            var snap = ctx.registryScanner().scanLiveServer();
            if (!snap.mobIds().isEmpty() && !snap.mobIds().contains(mobId)) {
                EventRecord ev = ctx.session().recordEvent("WARN", "BOSS", "SUMMON_BLOCKED_UNKNOWN_MOB", ctx.actorUuidStr(), ctx.worldName(), "mob_id not found in MythicMobs/Mobs registry: " + mobId, Map.of("mob_id", mobId));
                ctx.session().recordAssertion(ctx.scenario().id(), step.id(), "boss-summon", Map.of("mob_registered", true, "mob_id", mobId), Map.of("mob_registered", false), AssertionStatus.BLOCKED, List.of(ev.eventId()), System.currentTimeMillis() - t0, Severity.MEDIUM);
                return;
            }
        }

        Location anchor = computeSafeSpawnAnchor(ctx.onlineActor());

        Set<UUID> before = new HashSet<>();
        for (Entity e : anchor.getWorld().getNearbyEntities(anchor, 8, 8, 8)) {
            before.add(e.getUniqueId());
        }
        String cmd = String.format(Locale.ROOT, "mm mobs spawn %s 1 %s,%.1f,%.1f,%.1f",
            mobId, anchor.getWorld().getName(), anchor.getX(), anchor.getY(), anchor.getZ());
        Bukkit.dispatchCommand(Bukkit.getConsoleSender(), cmd);

        // Capture ALL newly spawned non-player, non-tamed, non-villager LivingEntities (supports multi-mob spawns like Witch Coven)
        List<LivingEntity> newlySpawned = new ArrayList<>();
        for (Entity e : anchor.getWorld().getNearbyEntities(anchor, 8, 8, 8)) {
            if (before.contains(e.getUniqueId())) continue;
            if (!isSafeSessionOwnedCandidate(e)) continue;
            newlySpawned.add((LivingEntity) e);
        }
        if (newlySpawned.isEmpty()) {
            EventRecord ev = ctx.session().recordEvent("WARN", "BOSS", "ENTITY_SPAWN_UNVERIFIED", ctx.actorUuidStr(), anchor.getWorld().getName(), "Dispatched spawn command but no eligible new LivingEntity found near anchor", Map.of("mob_id", mobId));
            ctx.session().recordAssertion(ctx.scenario().id(), step.id(), "boss-summon", Map.of("mob_id", mobId, "spawned", true), Map.of("spawned", false), AssertionStatus.FAIL, List.of(ev.eventId()), System.currentTimeMillis() - t0, Severity.HIGH);
            return;
        }

        // Prefer an entity tagged `trip_boss` as primary active boss; register ALL spawned entities for ownership cleanup
        LivingEntity primary = newlySpawned.get(0);
        for (LivingEntity cand : newlySpawned) {
            if (cand.getScoreboardTags().contains("trip_boss")) {
                primary = cand;
                break;
            }
        }
        for (LivingEntity cand : newlySpawned) {
            Location l = cand.getLocation();
            EntityAnchor ea = new EntityAnchor(l.getWorld().getName(), l.getBlockX() >> 4, l.getBlockZ() >> 4);
            ctx.session().registerOwnedEntity(cand.getUniqueId(), ea);
        }
        Location pl = primary.getLocation();
        ctx.session().setActiveBoss(primary.getUniqueId(), mobId, new EntityAnchor(pl.getWorld().getName(), pl.getBlockX() >> 4, pl.getBlockZ() >> 4));

        EventRecord ev = ctx.session().recordEvent("INFO", "BOSS", "ENTITY_SPAWNED", ctx.actorUuidStr(), anchor.getWorld().getName(),
            "Spawned and registered session-owned entity count=" + newlySpawned.size(),
            Map.of("entity_uuid", primary.getUniqueId().toString(), "mob_id", mobId, "tracked_count", newlySpawned.size(), "ownership", "SESSION"));
        ctx.session().recordAssertion(ctx.scenario().id(), step.id(), "boss-summon",
            Map.of("mob_id", mobId, "spawned", true),
            Map.of("spawned", true, "entity_uuid", primary.getUniqueId().toString(), "tracked_count", newlySpawned.size()),
            AssertionStatus.PASS, List.of(ev.eventId()), System.currentTimeMillis() - t0, Severity.INFO);
    }

    /**
     * Guards against pitch = +/-90 NaN vector normalization bug.
     */
    public static Location computeSafeSpawnAnchor(Player actor) {
        if (actor == null) {
            return Bukkit.getWorlds().get(0).getSpawnLocation();
        }
        Location base = actor.getLocation().clone();
        Vector dir = base.getDirection().setY(0);
        if (dir.lengthSquared() < 1e-6) {
            double yawRad = Math.toRadians(base.getYaw());
            dir = new Vector(-Math.sin(yawRad), 0.0, Math.cos(yawRad));
            if (dir.lengthSquared() < 1e-6) {
                dir = new Vector(1.0, 0.0, 0.0);
            }
        }
        return base.add(dir.normalize().multiply(6.0));
    }

    /**
     * Never capture players, tamed pets, or villagers as session-owned disposable test entities.
     */
    private static boolean isSafeSessionOwnedCandidate(Entity e) {
        if (!(e instanceof LivingEntity)) return false;
        if (e instanceof Player) return false;
        if (e instanceof Villager) return false;
        if (e instanceof Tameable t && t.isTamed()) return false;
        return true;
    }

    private void handleBossInspect(ActionContext ctx, ScenarioStep step) {
        long t0 = System.currentTimeMillis();
        LivingEntity le = resolveActiveBoss(ctx);
        if (le == null) {
            EventRecord ev = ctx.session().recordEvent("WARN", "BOSS", "BOSS_INSPECT_MISSING", ctx.actorUuidStr(), ctx.worldName(), "No valid active session boss found", Map.of("active_boss_uuid", String.valueOf(ctx.session().getActiveBossUuid())));
            ctx.session().recordAssertion(ctx.scenario().id(), step.id(), "boss-inspect", Map.of("entity_exists", true, "health_valid", true), Map.of("entity_exists", false), AssertionStatus.FAIL, List.of(ev.eventId()), System.currentTimeMillis() - t0, Severity.HIGH);
            return;
        }
        double hp = le.getHealth();
        var maxAttr = le.getAttribute(Attribute.MAX_HEALTH);
        double maxHp = maxAttr != null ? maxAttr.getValue() : hp;
        boolean valid = hp > 0.0 && maxHp > 0.0 && hp <= maxHp + 0.01;
        Map<String, Object> actual = new LinkedHashMap<>();
        actual.put("entity_exists", true);
        actual.put("mob_id", ctx.session().getActiveBossMobId());
        actual.put("health", Math.round(hp * 100.0) / 100.0);
        actual.put("max_health", Math.round(maxHp * 100.0) / 100.0);
        actual.put("health_valid", valid);
        actual.put("tags", new ArrayList<>(le.getScoreboardTags()));
        EventRecord ev = ctx.session().recordEvent("INFO", "BOSS", "BOSS_INSPECTED", ctx.actorUuidStr(), le.getWorld().getName(), "Inspected active boss state", actual);
        ctx.session().recordAssertion(ctx.scenario().id(), step.id(), "boss-inspect", Map.of("entity_exists", true, "health_valid", true), actual, valid ? AssertionStatus.PASS : AssertionStatus.FAIL, List.of(ev.eventId()), System.currentTimeMillis() - t0, valid ? Severity.INFO : Severity.HIGH);
    }

    /**
     * Direct HP Test (Guide V1 §3.2): sets HP directly to finite threshold % and verifies resulting HP %.
     */
    private void handleBossDirectHpTest(ActionContext ctx, ScenarioStep step) {
        long t0 = System.currentTimeMillis();
        LivingEntity le = resolveActiveBoss(ctx);
        if (le == null) {
            recordMissingBoss(ctx, step, "boss-direct-hp", t0);
            return;
        }
        var maxAttr = le.getAttribute(Attribute.MAX_HEALTH);
        double maxHp = maxAttr != null ? maxAttr.getValue() : le.getHealth();
        List<Double> thresholds = step.doubleListParam("thresholds");
        double targetPct = thresholds.isEmpty() ? 65.0 : thresholds.get(0);
        if (!Double.isFinite(targetPct) || targetPct <= 0.0 || targetPct > 100.0) {
            EventRecord ev = ctx.session().recordEvent("WARN", "BOSS", "DIRECT_HP_INVALID_PCT", ctx.actorUuidStr(), le.getWorld().getName(), "Invalid HP percentage: " + targetPct, Map.of("target_percent", String.valueOf(targetPct)));
            ctx.session().recordAssertion(ctx.scenario().id(), step.id(), "direct-hp-set", Map.of("valid_percent_range", "0<pct<=100"), Map.of("target_percent", String.valueOf(targetPct)), AssertionStatus.FAIL, List.of(ev.eventId()), System.currentTimeMillis() - t0, Severity.MEDIUM);
            return;
        }
        double targetHp = Math.max(1.0, Math.min(maxHp, maxHp * (targetPct / 100.0)));
        le.setHealth(targetHp);
        double pctAfter = Math.round((le.getHealth() / maxHp) * 10000.0) / 100.0;
        boolean matched = Math.abs(pctAfter - targetPct) <= 2.5;
        Map<String, Object> actual = Map.of("health_percent", pctAfter, "matched_target", matched, "tags", new ArrayList<>(le.getScoreboardTags()));
        EventRecord ev = ctx.session().recordEvent("INFO", "BOSS", "DIRECT_HP_SET", ctx.actorUuidStr(), le.getWorld().getName(), "Direct HP set to " + targetPct + "% (observed " + pctAfter + "%)", actual);
        ctx.session().recordAssertion(ctx.scenario().id(), step.id(), "direct-hp-set", Map.of("target_percent", targetPct), actual, matched ? AssertionStatus.PASS : AssertionStatus.FAIL, List.of(ev.eventId()), System.currentTimeMillis() - t0, matched ? Severity.INFO : Severity.MEDIUM);
    }

    /**
     * Combat Gate Test (Guide V1 §3.2): resets hurt immunity between threshold checks and requires
     * actual damage progress (afterHp < beforeHp) — never records false PASS when damage is swallowed!
     */
    private void handleBossCombatGateTest(ActionContext ctx, ScenarioStep step) {
        LivingEntity le = resolveActiveBoss(ctx);
        if (le == null) {
            recordMissingBoss(ctx, step, "boss-combat-gate", System.currentTimeMillis());
            return;
        }
        var maxAttr = le.getAttribute(Attribute.MAX_HEALTH);
        double maxHp = maxAttr != null ? maxAttr.getValue() : le.getHealth();
        List<Double> thresholds = step.doubleListParam("thresholds");
        if (thresholds.isEmpty()) thresholds = List.of(65.0, 45.0, 35.0);

        Player actor = ctx.onlineActor();
        for (double thresholdPct : thresholds) {
            long t0 = System.currentTimeMillis();
            if (!Double.isFinite(thresholdPct) || thresholdPct <= 0.0 || thresholdPct > 100.0) {
                EventRecord ev = ctx.session().recordEvent("WARN", "BOSS", "COMBAT_GATE_INVALID_THRESHOLD", ctx.actorUuidStr(), le.getWorld().getName(), "Invalid threshold %: " + thresholdPct, Map.of("threshold", String.valueOf(thresholdPct)));
                ctx.session().recordAssertion(ctx.scenario().id(), step.id(), "combat-gate-invalid", Map.of("valid_percent_range", "0<pct<=100"), Map.of("threshold", String.valueOf(thresholdPct)), AssertionStatus.FAIL, List.of(ev.eventId()), System.currentTimeMillis() - t0, Severity.MEDIUM);
                continue;
            }
            if (!le.isValid() || le.isDead()) {
                EventRecord ev = ctx.session().recordEvent("WARN", "BOSS", "COMBAT_GATE_BOSS_DIED", ctx.actorUuidStr(), null, "Boss died before threshold " + thresholdPct + "%", Map.of("threshold", thresholdPct));
                ctx.session().recordAssertion(ctx.scenario().id(), step.id(), "combat-gate-" + (int) thresholdPct, Map.of("health_floor_percent", thresholdPct), Map.of("boss_alive", false), AssertionStatus.FAIL, List.of(ev.eventId()), System.currentTimeMillis() - t0, Severity.HIGH);
                return;
            }
            double beforeHp = le.getHealth();
            // Clear vanilla noDamageTicks so multi-threshold burst checks aren't silently swallowed by i-frames
            le.setNoDamageTicks(0);
            double burst = maxHp * 0.50;
            if (actor != null) {
                le.damage(burst, actor);
            } else {
                le.damage(burst);
            }
            double afterHp = le.isDead() ? 0.0 : le.getHealth();
            double afterPct = Math.round((afterHp / maxHp) * 10000.0) / 100.0;
            boolean damageApplied = afterHp < (beforeHp - 0.01);
            boolean clamped = damageApplied && afterPct >= (thresholdPct - 1.5);
            AssertionStatus status = !damageApplied
                ? AssertionStatus.INCONCLUSIVE
                : (clamped ? AssertionStatus.PASS : AssertionStatus.FAIL);

            Map<String, Object> actual = Map.of(
                "before_hp", Math.round(beforeHp * 100.0) / 100.0,
                "burst_applied", Math.round(burst * 100.0) / 100.0,
                "after_hp", Math.round(afterHp * 100.0) / 100.0,
                "damage_applied", damageApplied,
                "health_percent", afterPct,
                "tags", new ArrayList<>(le.getScoreboardTags())
            );
            EventRecord ev = ctx.session().recordEvent(
                status == AssertionStatus.PASS ? "INFO" : "WARN", "BOSS", "COMBAT_GATE_CHECK",
                ctx.actorUuidStr(), le.getWorld().getName(),
                "Burst combat gate check for threshold " + thresholdPct + "% -> " + status.name(), actual
            );
            ctx.session().recordAssertion(
                ctx.scenario().id(), step.id(), "boss-health-gate-" + (int) thresholdPct,
                Map.of("health_floor_percent", thresholdPct, "damage_applied", true),
                actual,
                status,
                List.of(ev.eventId()),
                System.currentTimeMillis() - t0,
                status == AssertionStatus.FAIL ? Severity.HIGH : Severity.INFO
            );
        }
    }

    private void handleBossSkillSmokeTest(ActionContext ctx, ScenarioStep step) {
        long t0 = System.currentTimeMillis();
        LivingEntity le = resolveActiveBoss(ctx);
        if (le == null) {
            recordMissingBoss(ctx, step, "boss-skill-smoke", t0);
            return;
        }
        String skillName = step.stringParam("skill", "").trim();
        if (!skillName.isBlank()) {
            if (!ScenarioDefinition.SAFE_IDENTIFIER.matcher(skillName).matches()) {
                EventRecord ev = ctx.session().recordEvent("WARN", "SKILL", "SKILL_REJECTED_INVALID_ID", ctx.actorUuidStr(), le.getWorld().getName(), "Rejected unsafe skill id", Map.of("skill", skillName));
                ctx.session().recordAssertion(ctx.scenario().id(), step.id(), "skill-smoke-invalid", Map.of("valid_identifier", true), Map.of("valid_identifier", false), AssertionStatus.FAIL, List.of(ev.eventId()), System.currentTimeMillis() - t0, Severity.HIGH);
                return;
            }
            if (ctx.registryScanner() != null) {
                var snap = ctx.registryScanner().scanLiveServer();
                if (!snap.skillIds().isEmpty() && !snap.skillIds().contains(skillName)) {
                    EventRecord ev = ctx.session().recordEvent("WARN", "SKILL", "SKILL_UNKNOWN", ctx.actorUuidStr(), le.getWorld().getName(), "Skill not found in MythicMobs/Skills registry: " + skillName, Map.of("skill", skillName));
                    ctx.session().recordAssertion(ctx.scenario().id(), step.id(), "skill-smoke-" + skillName, Map.of("skill_registered", true), Map.of("skill_registered", false), AssertionStatus.BLOCKED, List.of(ev.eventId()), System.currentTimeMillis() - t0, Severity.MEDIUM);
                    return;
                }
            }
            Bukkit.dispatchCommand(Bukkit.getConsoleSender(), "mm test cast " + skillName);
            EventRecord ev = ctx.session().recordEvent("INFO", "SKILL", "SKILL_DISPATCHED", ctx.actorUuidStr(), le.getWorld().getName(), "Dispatched skill smoke command: " + skillName, Map.of("skill", skillName));
            ctx.session().recordAssertion(ctx.scenario().id(), step.id(), "skill-smoke-" + skillName, Map.of("skill", skillName, "observed_execution", true), Map.of("command_dispatched", true, "client_visual_verified", false), AssertionStatus.INCONCLUSIVE, List.of(ev.eventId()), System.currentTimeMillis() - t0, Severity.INFO);
            return;
        }
        Map<String, Object> actual = Map.of("boss_alive", le.isValid() && !le.isDead(), "tags", new ArrayList<>(le.getScoreboardTags()));
        EventRecord ev = ctx.session().recordEvent("INFO", "SKILL", "BOSS_SKILL_STATE_OBSERVED", ctx.actorUuidStr(), le.getWorld().getName(), "Observed active boss state during skill smoke step", actual);
        ctx.session().recordAssertion(ctx.scenario().id(), step.id(), "boss-skill-smoke", Map.of("boss_alive", true), actual, AssertionStatus.INCONCLUSIVE, List.of(ev.eventId()), System.currentTimeMillis() - t0, Severity.INFO);
    }

    private void handleDatapackCheck(ActionContext ctx, ScenarioStep step) {
        long t0 = System.currentTimeMillis();
        Scoreboard sb = Bukkit.getScoreboardManager().getMainScoreboard();
        List<String> expectedObjs = List.of("tm.clock", "tm.boss_phase", "tm.boss_base_hp", "tm_dialog", "tm_curios", "tm_char");
        Map<String, Object> actual = new LinkedHashMap<>();
        List<String> missing = new ArrayList<>();
        for (String obj : expectedObjs) {
            boolean exists = sb.getObjective(obj) != null;
            actual.put(obj, exists);
            if (!exists) missing.add(obj);
        }
        EventRecord ev = ctx.session().recordEvent(
            missing.isEmpty() ? "INFO" : "WARN", "DATAPACK", "DATAPACK_SCOREBOARDS_CHECKED",
            ctx.actorUuidStr(), ctx.worldName(),
            missing.isEmpty() ? "Core Trip Monogatari datapack scoreboards present" : ("Missing scoreboards: " + missing),
            actual
        );
        ctx.session().recordAssertion(
            ctx.scenario().id(), step.id(), "datapack-scoreboards-loaded",
            Map.of("required_objectives", expectedObjs),
            actual,
            missing.isEmpty() ? AssertionStatus.PASS : AssertionStatus.FAIL,
            List.of(ev.eventId()),
            System.currentTimeMillis() - t0,
            missing.isEmpty() ? Severity.INFO : Severity.HIGH
        );
    }

    private void handlePlayerInspect(ActionContext ctx, ScenarioStep step) {
        long t0 = System.currentTimeMillis();
        Player p = ctx.onlineActor();
        if (p == null) {
            EventRecord ev = ctx.session().recordEvent("WARN", "PLAYER", "PLAYER_INSPECT_SKIPPED", ctx.actorUuidStr(), null, "No online player actor available", Map.of());
            ctx.session().recordAssertion(ctx.scenario().id(), step.id(), "player-inspect", Map.of("player_present", true), Map.of("player_present", false), AssertionStatus.BLOCKED, List.of(ev.eventId()), System.currentTimeMillis() - t0, Severity.LOW);
            return;
        }
        Scoreboard sb = Bukkit.getScoreboardManager().getMainScoreboard();
        Map<String, Object> actual = new LinkedHashMap<>();
        actual.put("player_uuid", p.getUniqueId().toString());
        actual.put("world", p.getWorld().getName());
        actual.put("gamemode", p.getGameMode().name());
        for (String objName : List.of("tm.race_id", "tm.elem_id", "tm.thirst", "tm.temp", "tm.ws_count")) {
            var obj = sb.getObjective(objName);
            actual.put(objName, obj != null ? obj.getScore(p.getName()).getScore() : "UNINITIALIZED");
        }
        EventRecord ev = ctx.session().recordEvent("INFO", "PLAYER", "PLAYER_INSPECTED", p.getUniqueId().toString(), p.getWorld().getName(), "Inspected player RPG scoreboards (no full inventory dump)", actual);
        ctx.session().recordAssertion(ctx.scenario().id(), step.id(), "player-inspect", Map.of("player_present", true), actual, AssertionStatus.PASS, List.of(ev.eventId()), System.currentTimeMillis() - t0, Severity.INFO);
    }

    private void handleSessionCleanup(ActionContext ctx, ScenarioStep step) {
        long t0 = System.currentTimeMillis();
        CleanupReport report = ctx.sessionManager().cleanupSession(ctx.session(), ctx.actorUuidStr());
        AssertionStatus st = report.status() == CleanupStatus.CLEAN ? AssertionStatus.PASS : AssertionStatus.FAIL;
        EventRecord ev = ctx.session().recordEvent(
            st == AssertionStatus.PASS ? "INFO" : "WARN", "CLEANUP", "CLEANUP_VERIFIED",
            ctx.actorUuidStr(), ctx.worldName(),
            "Session cleanup status: " + report.status().name(),
            Map.of("remaining", report.entitiesRemaining(), "errors", report.errors().size())
        );
        ctx.session().recordAssertion(
            ctx.scenario().id(), step.id(), "session-cleanup-clean",
            Map.of("cleanup_status", "CLEAN", "entities_remaining", 0),
            Map.of("cleanup_status", report.status().name(), "entities_remaining", report.entitiesRemaining(), "entities_removed", report.entitiesRemoved()),
            st,
            List.of(ev.eventId()),
            System.currentTimeMillis() - t0,
            st == AssertionStatus.PASS ? Severity.INFO : Severity.CRITICAL
        );
    }

    private LivingEntity resolveActiveBoss(ActionContext ctx) {
        UUID bid = ctx.session().getActiveBossUuid();
        if (bid == null) return null;
        Entity e = Bukkit.getEntity(bid);
        return (e instanceof LivingEntity le && le.isValid() && !le.isDead()) ? le : null;
    }

    private void recordMissingBoss(ActionContext ctx, ScenarioStep step, String assertionId, long t0) {
        EventRecord ev = ctx.session().recordEvent("WARN", "BOSS", "ACTIVE_BOSS_MISSING", ctx.actorUuidStr(), ctx.worldName(), "No valid active session boss", Map.of());
        ctx.session().recordAssertion(ctx.scenario().id(), step.id(), assertionId, Map.of("boss_exists", true), Map.of("boss_exists", false), AssertionStatus.BLOCKED, List.of(ev.eventId()), System.currentTimeMillis() - t0, Severity.HIGH);
    }
}
