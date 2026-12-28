package com.tripmonogatari.core.wildlife;

import com.tripmonogatari.core.TripMonogatariPlugin;
import com.tripmonogatari.core.guard.CustomItemCraftGuard;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import net.kyori.adventure.text.format.TextColor;
import net.kyori.adventure.text.format.TextDecoration;
import org.bukkit.Bukkit;
import org.bukkit.GameMode;
import org.bukkit.Location;
import org.bukkit.Material;
import org.bukkit.NamespacedKey;
import org.bukkit.Particle;
import org.bukkit.Sound;
import org.bukkit.SoundCategory;
import org.bukkit.World;
import org.bukkit.attribute.Attribute;
import org.bukkit.attribute.AttributeInstance;
import org.bukkit.block.Block;
import org.bukkit.block.Container;
import org.bukkit.block.data.Ageable;
import org.bukkit.enchantments.Enchantment;
import org.bukkit.entity.Entity;
import org.bukkit.entity.EntityType;
import org.bukkit.entity.Fox;
import org.bukkit.entity.Frog;
import org.bukkit.entity.Item;
import org.bukkit.entity.LivingEntity;
import org.bukkit.entity.Mob;
import org.bukkit.entity.Parrot;
import org.bukkit.entity.Player;
import org.bukkit.event.EventHandler;
import org.bukkit.event.EventPriority;
import org.bukkit.event.Listener;
import org.bukkit.event.block.Action;
import org.bukkit.event.entity.CreatureSpawnEvent;
import org.bukkit.event.entity.EntityDeathEvent;
import org.bukkit.event.player.PlayerInteractEntityEvent;
import org.bukkit.event.player.PlayerInteractEvent;
import org.bukkit.event.world.EntitiesLoadEvent;
import org.bukkit.event.world.EntitiesUnloadEvent;
import org.bukkit.inventory.EquipmentSlot;
import org.bukkit.inventory.Inventory;
import org.bukkit.inventory.ItemStack;
import org.bukkit.inventory.Merchant;
import org.bukkit.inventory.MerchantRecipe;
import org.bukkit.persistence.PersistentDataContainer;
import org.bukkit.persistence.PersistentDataType;
import org.bukkit.potion.PotionEffect;
import org.bukkit.potion.PotionEffectType;
import org.bukkit.scheduler.BukkitTask;
import org.bukkit.util.Vector;

import java.util.ArrayList;
import java.util.Iterator;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.ThreadLocalRandom;

/**
 * Unified Event-Driven Quirky Wildlife + Ribbits Manager (Paper 26.3 · Zero-Shader · Zero BetterModel/MythicMobs).
 *
 * Tuned for 6 GB RAM / 400% CPU (2-5 players):
 * - Hard world caps: max 10 Wildlife (Raccoon/Seagull/Crow) & max 12 Ribbits per world
 * - Update nearby models every 3 ticks and distant models every 9 ticks out to 64 blocks.
 * - Authentic Ribbits: 5 professions, synchronized 4-instrument Frog Band melodies, Leaf Umbrella rain/parachute,
 *   native Merchant Amethyst Shard trading, Maraca rally, Gardener crop watering, Sorcerer buffs, night home return
 * - Strict anti-grief: never steals Trip custom items, renamed, enchanted, or valuable items
 */
public final class QuirkyWildlifeManager implements Listener {

    public static final String WILDLIFE_TAG = "tm.wildlife";
    public static final String RIBBIT_TAG = "tm.ribbit";
    public static final String VILLAGE_HUB_TAG = "tm.ribbit_village_hub";
    public static final String VILLAGE_POPULATED_TAG = "tm.ribbit_village_populated";
    public static final String DISPLAY_TAG = ArticulatedRig.DISPLAY_TAG;
    public static final String BOSS_ROOT_TAG = "tm.dp_boss_root";

    private static final double MIN_RIBBIT_CLUSTER_SPACING = 64.0;
    private static final List<Material> COASTAL_GIFTS = List.of(
        Material.PRISMARINE_SHARD,
        Material.PRISMARINE_CRYSTALS,
        Material.NAUTILUS_SHELL,
        Material.GOLD_NUGGET
    );
    private static final List<PotionEffectType> SORCERER_BUFFS = List.of(
        PotionEffectType.REGENERATION,
        PotionEffectType.SPEED,
        PotionEffectType.LUCK,
        PotionEffectType.JUMP_BOOST
    );

    private final TripMonogatariPlugin plugin;
    private final NamespacedKey keyType;
    private final NamespacedKey keyProf;
    private final NamespacedKey keyOwner;
    private final NamespacedKey keyWashUntil;
    private final NamespacedKey keyLastAct;
    private final NamespacedKey keyHomeX;
    private final NamespacedKey keyHomeY;
    private final NamespacedKey keyHomeZ;

    private final Map<UUID, TrackedMob> tracked = new ConcurrentHashMap<>();
    private final Map<UUID, Long> seagullPlayerImmunityUntil = new ConcurrentHashMap<>();
    private final Map<UUID, Long> maracaCooldownUntil = new ConcurrentHashMap<>();

    private BukkitTask animTask;
    private BukkitTask behaviorTask;
    private BukkitTask spawnerTask;
    private long animTick = 0L;
    private int bandBeat = 0;

    private static final class TrackedMob {
        final UUID mobId;
        final WildlifeType wildlifeType; // null when Ribbit
        final RibbitProfession ribbitProf; // null when Wildlife
        final ArticulatedRig rig = new ArticulatedRig();
        long bandUntilMs = 0L;
        RibbitInstrument instrument = null;

        TrackedMob(UUID mobId, WildlifeType wildlifeType, RibbitProfession ribbitProf) {
            this.mobId = mobId;
            this.wildlifeType = wildlifeType;
            this.ribbitProf = ribbitProf;
        }

        boolean isRibbit() {
            return ribbitProf != null;
        }
    }

    public QuirkyWildlifeManager(TripMonogatariPlugin plugin) {
        this.plugin = plugin;
        this.keyType = new NamespacedKey(plugin, "tm_wildlife_type");
        this.keyProf = new NamespacedKey(plugin, "tm_ribbit_prof");
        this.keyOwner = new NamespacedKey(plugin, "tm_wildlife_owner");
        this.keyWashUntil = new NamespacedKey(plugin, "tm_wildlife_wash_until");
        this.keyLastAct = new NamespacedKey(plugin, "tm_wildlife_last_act");
        this.keyHomeX = new NamespacedKey(plugin, "tm_ribbit_hx");
        this.keyHomeY = new NamespacedKey(plugin, "tm_ribbit_hy");
        this.keyHomeZ = new NamespacedKey(plugin, "tm_ribbit_hz");
    }

    public void startTasks() {
        stopTasks();
        this.animTask = Bukkit.getScheduler().runTaskTimer(plugin, this::tickArticulatedAnimations, 3L, 3L);
        this.behaviorTask = Bukkit.getScheduler().runTaskTimer(plugin, this::tickBehaviors, 40L, 40L);
        this.spawnerTask = Bukkit.getScheduler().runTaskTimer(plugin, this::tickAmbientSpawner, 200L, 400L);
    }

    public void shutdown() {
        stopTasks();
        for (TrackedMob tm : new ArrayList<>(tracked.values())) {
            tm.rig.destroyAll();
        }
        tracked.clear();
        seagullPlayerImmunityUntil.clear();
        maracaCooldownUntil.clear();
    }

    private void stopTasks() {
        if (animTask != null) { animTask.cancel(); animTask = null; }
        if (behaviorTask != null) { behaviorTask.cancel(); behaviorTask = null; }
        if (spawnerTask != null) { spawnerTask.cancel(); spawnerTask = null; }
    }

    private int maxWildlifePerWorld() {
        return Math.max(1, plugin.getConfig().getInt("wildlife.max-active-per-world", 10));
    }

    private int maxRibbitsPerWorld() {
        return Math.max(3, plugin.getConfig().getInt("wildlife.max-ribbits-per-world", 12));
    }

    private double animRadiusSq() {
        double r = Math.max(12.0, plugin.getConfig().getDouble("wildlife.animation-active-radius", 28.0));
        return r * r;
    }

    private double naturalSpawnChance() {
        return Math.max(0.0, Math.min(1.0, plugin.getConfig().getDouble("wildlife.natural-spawn-chance", 0.28)));
    }

    private long raccoonStealCooldownMs() {
        return Math.max(10L, plugin.getConfig().getLong("wildlife.raccoon-steal-cooldown-seconds", 60L)) * 1000L;
    }

    private long seagullStealCooldownMs() {
        return Math.max(10L, plugin.getConfig().getLong("wildlife.seagull-steal-cooldown-seconds", 30L)) * 1000L;
    }

    public int countActiveInWorld(World world) {
        int c = 0;
        for (TrackedMob tm : tracked.values()) {
            if (!tm.isRibbit()) {
                Entity e = Bukkit.getEntity(tm.mobId);
                if (e != null && e.isValid() && e.getWorld().equals(world)) c++;
            }
        }
        return c;
    }

    public int countActiveRibbits(World world) {
        int c = 0;
        for (TrackedMob tm : tracked.values()) {
            if (tm.isRibbit()) {
                Entity e = Bukkit.getEntity(tm.mobId);
                if (e != null && e.isValid() && e.getWorld().equals(world)) c++;
            }
        }
        return c;
    }

    public int countAllActive() {
        return tracked.size();
    }

    public Mob spawnWildlife(Location loc, WildlifeType type) {
        World world = loc.getWorld();
        if (world == null || type == null) return null;
        Entity spawned = world.spawnEntity(loc, type.baseType(), CreatureSpawnEvent.SpawnReason.CUSTOM);
        if (!(spawned instanceof Mob mob)) {
            spawned.remove();
            return null;
        }
        configureBaseMob(mob, type);
        TrackedMob tm = new TrackedMob(mob.getUniqueId(), type, null);
        tracked.put(mob.getUniqueId(), tm);
        applyWildlifePose(mob, tm, System.currentTimeMillis());
        return mob;
    }

    public Mob spawnRibbit(Location loc, RibbitProfession prof) {
        World world = loc.getWorld();
        if (world == null || prof == null) return null;
        Entity spawned = world.spawnEntity(loc, EntityType.FROG, CreatureSpawnEvent.SpawnReason.CUSTOM);
        if (!(spawned instanceof Mob mob)) {
            spawned.remove();
            return null;
        }
        mob.setInvisible(true);
        mob.setSilent(true);
        mob.setPersistent(true);
        mob.setRemoveWhenFarAway(false);
        mob.addScoreboardTag(WILDLIFE_TAG);
        mob.addScoreboardTag(RIBBIT_TAG);
        mob.addScoreboardTag(RIBBIT_TAG + "." + prof.key());
        mob.customName(Component.text(prof.displayName(), TextColor.fromHexString(prof.colorHex())));
        mob.setCustomNameVisible(false);
        if (mob instanceof Frog frog) {
            frog.setVariant(Frog.Variant.TEMPERATE);
        }
        AttributeInstance hp = mob.getAttribute(Attribute.MAX_HEALTH);
        if (hp != null) {
            hp.setBaseValue(14.0);
            mob.setHealth(14.0);
        }
        PersistentDataContainer pdc = mob.getPersistentDataContainer();
        pdc.set(keyProf, PersistentDataType.STRING, prof.key());
        pdc.set(keyLastAct, PersistentDataType.LONG, 0L);
        setRibbitHome(pdc, loc);

        TrackedMob tm = new TrackedMob(mob.getUniqueId(), null, prof);
        tracked.put(mob.getUniqueId(), tm);
        applyRibbitPose(mob, tm, System.currentTimeMillis());
        return mob;
    }

    public void spawnRibbitCluster(Location center) {
        World w = center.getWorld();
        if (w == null) return;
        ThreadLocalRandom rng = ThreadLocalRandom.current();
        List<RibbitProfession> roster = new ArrayList<>();
        roster.add(RibbitProfession.NITWIT);
        roster.add(rng.nextBoolean() ? RibbitProfession.MERCHANT : RibbitProfession.FISHERMAN);
        roster.add(rng.nextBoolean() ? RibbitProfession.GARDENER : RibbitProfession.SORCERER);
        if (rng.nextBoolean()) roster.add(RibbitProfession.NITWIT);

        double angleStep = (Math.PI * 2.0) / roster.size();
        for (int i = 0; i < roster.size(); i++) {
            double ang = i * angleStep;
            Location loc = center.clone().add(Math.cos(ang) * 2.2, 0.2, Math.sin(ang) * 2.2);
            Mob rib = spawnRibbit(loc, roster.get(i));
            if (rib != null) {
                setRibbitHome(rib.getPersistentDataContainer(), center);
            }
        }
    }

    public void spawnRibbitBandShowcase(Location center) {
        List<RibbitInstrument> insts = WildlifeBehaviorLogic.assignBandInstruments(4);
        long until = System.currentTimeMillis() + 30_000L;
        for (int i = 0; i < 4; i++) {
            double ang = i * (Math.PI * 0.5);
            Location loc = center.clone().add(Math.cos(ang) * 1.8, 0.1, Math.sin(ang) * 1.8);
            Vector look = center.toVector().subtract(loc.toVector());
            loc.setDirection(look);
            Mob rib = spawnRibbit(loc, RibbitProfession.NITWIT);
            if (rib != null) {
                TrackedMob tm = tracked.get(rib.getUniqueId());
                if (tm != null) {
                    tm.instrument = insts.get(i);
                    tm.bandUntilMs = until;
                }
            }
        }
    }

    public int clearAllInWorld(World world) {
        int removed = 0;
        Iterator<Map.Entry<UUID, TrackedMob>> it = tracked.entrySet().iterator();
        while (it.hasNext()) {
            TrackedMob tm = it.next().getValue();
            Entity mob = Bukkit.getEntity(tm.mobId);
            if (mob == null || mob.getWorld().equals(world)) {
                tm.rig.destroyAll();
                if (mob != null && mob.isValid()) {
                    mob.remove();
                    removed++;
                }
                it.remove();
            }
        }
        for (Entity e : world.getEntities()) {
            if (e.getScoreboardTags().contains(DISPLAY_TAG) || e.getScoreboardTags().contains(WILDLIFE_TAG)) {
                if (e.getScoreboardTags().contains(WILDLIFE_TAG)) removed++;
                e.remove();
            }
        }
        return removed;
    }

    private void configureBaseMob(Mob mob, WildlifeType type) {
        mob.setInvisible(true);
        mob.setSilent(true);
        mob.setPersistent(false);
        mob.setRemoveWhenFarAway(true);
        mob.addScoreboardTag(WILDLIFE_TAG);
        mob.addScoreboardTag(WILDLIFE_TAG + "." + type.key());
        mob.customName(Component.text(type.displayName(), TextColor.fromHexString(type.colorHex())));
        mob.setCustomNameVisible(false);
        AttributeInstance hpAttr = mob.getAttribute(Attribute.MAX_HEALTH);
        if (hpAttr != null) {
            hpAttr.setBaseValue(type.maxHealth());
            mob.setHealth(type.maxHealth());
        }
        if (mob instanceof Fox fox) {
            fox.setFoxType(Fox.Type.RED);
        } else if (mob instanceof Parrot parrot) {
            parrot.setVariant(type == WildlifeType.SEAGULL ? Parrot.Variant.GRAY : Parrot.Variant.BLUE);
        }
        PersistentDataContainer pdc = mob.getPersistentDataContainer();
        pdc.set(keyType, PersistentDataType.STRING, type.key());
        pdc.set(keyLastAct, PersistentDataType.LONG, 0L);
        pdc.set(keyWashUntil, PersistentDataType.LONG, 0L);
    }

    // -----------------------------------------------------------------------
    // 3-Tick Proximity-Gated Articulated Animation Loop (60 FPS client SLERP)
    // -----------------------------------------------------------------------
    private void tickArticulatedAnimations() {
        animTick++;
        long now = System.currentTimeMillis();
        double maxDistSq = animRadiusSq();
        boolean playBeat = (animTick % 2 == 0); // every 6 ticks (~0.3s)
        if (playBeat) bandBeat = (bandBeat + 1) % 16;

        Iterator<Map.Entry<UUID, TrackedMob>> it = tracked.entrySet().iterator();
        while (it.hasNext()) {
            TrackedMob tm = it.next().getValue();
            Entity ent = Bukkit.getEntity(tm.mobId);
            if (!(ent instanceof Mob mob) || !mob.isValid() || mob.isDead()) {
                tm.rig.destroyAll();
                it.remove();
                continue;
            }
            Location location = mob.getLocation();
            boolean nearby = hasPlayerWithin(location, maxDistSq);
            // The invisible carrier keeps walking outside the detailed animation radius.
            // Stagger distant updates so a village does not refresh all rigs on one tick.
            if (!nearby && (Math.floorMod(animTick + mob.getEntityId(), 3) != 0
                    || !hasPlayerWithin(location, 64.0 * 64.0))) {
                continue;
            }
            if (tm.isRibbit()) {
                applyRibbitPose(mob, tm, now);
                if (nearby && playBeat && now < tm.bandUntilMs && tm.instrument != null) {
                    playBandBeat(mob, tm.instrument, bandBeat);
                }
            } else {
                applyWildlifePose(mob, tm, now);
            }
        }
    }

    private void applyWildlifePose(Mob mob, TrackedMob tm, long now) {
        Vector vel = mob.getVelocity();
        double horizSpeedSq = vel.getX() * vel.getX() + vel.getZ() * vel.getZ();
        boolean moving = horizSpeedSq > 0.0012;
        float yaw = mob.getLocation().getYaw();
        Map<String, ArticulatedRig.PartPose> poses = new LinkedHashMap<>();

        if (tm.wildlifeType == WildlifeType.RACCOON) {
            long washUntil = mob.getPersistentDataContainer().getOrDefault(keyWashUntil, PersistentDataType.LONG, 0L);
            boolean washing = now < washUntil;
            float s16 = 1.15f / 16.0f;
            if (washing) {
                float rub = (float) Math.sin(animTick * 0.9) * 0.35f;
                poses.put("body", ArticulatedRig.PartPose.of("entity/wildlife/raccoon_body", 0f, 7.5f * s16, -0.05f, -0.52f, 0f, 0f));
                poses.put("head", ArticulatedRig.PartPose.of("entity/wildlife/raccoon_head", 0f, 11.2f * s16, 0.06f, 0.22f, (float) Math.sin(animTick * 0.35) * 0.15f, 0f));
                poses.put("leg_fl", ArticulatedRig.PartPose.of("entity/wildlife/raccoon_leg_fl", 2f * s16, 8.8f * s16, 0.2f, -1.25f, rub, 0f));
                poses.put("leg_fr", ArticulatedRig.PartPose.of("entity/wildlife/raccoon_leg_fr", -2f * s16, 8.8f * s16, 0.2f, -1.25f, -rub, 0f));
                poses.put("leg_bl", ArticulatedRig.PartPose.of("entity/wildlife/raccoon_leg_bl", 2f * s16, 3.2f * s16, -0.18f, -1.4f, 0f, 0f));
                poses.put("leg_br", ArticulatedRig.PartPose.of("entity/wildlife/raccoon_leg_br", -2f * s16, 3.2f * s16, -0.18f, -1.4f, 0f, 0f));
                poses.put("tail", ArticulatedRig.PartPose.of("entity/wildlife/raccoon_tail", 0f, 3.2f * s16, -0.28f, -0.1f, (float) Math.sin(animTick * 0.4) * 0.18f, 0f));
            } else {
                float swing = WildlifeBehaviorLogic.computeWalkSwingRad(animTick, moving, 0.55f);
                float tailWag = (float) Math.sin(animTick * 0.25) * 0.16f;
                float headBob = (float) Math.sin(animTick * 0.18) * 0.06f;
                poses.put("body", ArticulatedRig.PartPose.of("entity/wildlife/raccoon_body", 0f, 6.5f * s16, 0f, 0f, 0f, 0f));
                poses.put("head", ArticulatedRig.PartPose.of("entity/wildlife/raccoon_head", 0f, 8.0f * s16, 4.0f * s16, headBob, 0f, 0f));
                poses.put("leg_fl", ArticulatedRig.PartPose.of("entity/wildlife/raccoon_leg_fl", 2f * s16, 4f * s16, 2.5f * s16, swing, 0f, 0f));
                poses.put("leg_fr", ArticulatedRig.PartPose.of("entity/wildlife/raccoon_leg_fr", -2f * s16, 4f * s16, 2.5f * s16, -swing, 0f, 0f));
                poses.put("leg_bl", ArticulatedRig.PartPose.of("entity/wildlife/raccoon_leg_bl", 2f * s16, 4f * s16, -3.5f * s16, -swing, 0f, 0f));
                poses.put("leg_br", ArticulatedRig.PartPose.of("entity/wildlife/raccoon_leg_br", -2f * s16, 4f * s16, -3.5f * s16, swing, 0f, 0f));
                poses.put("tail", ArticulatedRig.PartPose.of("entity/wildlife/raccoon_tail", 0f, 7.5f * s16, -5f * s16, -0.35f, tailWag, 0f));
            }
        } else if (tm.wildlifeType == WildlifeType.SEAGULL || tm.wildlifeType == WildlifeType.CROW) {
            boolean flying = !mob.isOnGround();
            boolean isGull = tm.wildlifeType == WildlifeType.SEAGULL;
            String prefix = isGull ? "entity/wildlife/seagull_" : "entity/wildlife/crow_";
            float s16 = (isGull ? 1.1f : 1.05f) / 16.0f;
            float flap = WildlifeBehaviorLogic.computeWingFlapRad(animTick, flying);
            float headNod = (float) Math.sin(animTick * 0.25) * 0.10f;
            float bobY = flying ? (float) Math.sin(animTick * 0.45) * 0.04f : 0f;
            float bodyY = (isGull ? 5.0f : 5.0f) * s16 + bobY;
            float headY = (isGull ? 7.0f : 6.8f) * s16 + bobY;
            float headZ = (isGull ? 3.0f : 2.5f) * s16;
            float wingX = (isGull ? 2.5f : 2.0f) * s16;
            float wingY = 6.5f * s16 + bobY;
            float wingZ = isGull ? 0f : -0.5f * s16;

            poses.put("body", ArticulatedRig.PartPose.of(prefix + "body", 0f, bodyY, -0.5f * s16, flying ? 0.12f : 0f, 0f, 0f));
            poses.put("head", ArticulatedRig.PartPose.of(prefix + "head", 0f, headY, headZ, headNod, 0f, 0f));
            poses.put("wing_l", ArticulatedRig.PartPose.of(prefix + "wing_l", wingX, wingY, wingZ, 0f, 0f, -flap));
            poses.put("wing_r", ArticulatedRig.PartPose.of(prefix + "wing_r", -wingX, wingY, wingZ, 0f, 0f, flap));
        }

        tm.rig.update(mob.getLocation(), yaw, poses);
    }

    public void spawnRibbitVillagePopulation(Location center) {
        double angleStep = (Math.PI * 2.0) / 5.0;
        RibbitProfession[] profs = RibbitProfession.values();
        for (int i = 0; i < profs.length; i++) {
            double ang = i * angleStep;
            Location loc = center.clone().add(Math.cos(ang) * 4.5, 0.25, Math.sin(ang) * 4.5);
            Mob rib = spawnRibbit(loc, profs[i]);
            if (rib != null) {
                setRibbitHome(rib.getPersistentDataContainer(), center);
            }
        }
    }

    public void placeRibbitVillageAt(Location origin) {
        World w = origin.getWorld();
        if (w == null) return;
        int ox = origin.getBlockX() - 14;
        int oy = origin.getBlockY() - 1;
        int oz = origin.getBlockZ() - 14;
        Bukkit.dispatchCommand(
            Bukkit.getConsoleSender(),
            String.format(Locale.ROOT, "execute in %s run place template trip_monogatari:ribbit_swamp_village %d %d %d", w.getKey(), ox, oy, oz)
        );
        Bukkit.getScheduler().runTaskLater(plugin, () -> {
            for (Entity e : origin.getNearbyEntities(24.0, 12.0, 24.0)) {
                tryPopulateVillageMarker(e);
            }
        }, 10L);
    }

    private void tryPopulateVillageMarker(Entity e) {
        if (!e.getScoreboardTags().contains(VILLAGE_HUB_TAG) || e.getScoreboardTags().contains(VILLAGE_POPULATED_TAG)) {
            return;
        }
        e.addScoreboardTag(VILLAGE_POPULATED_TAG);
        spawnRibbitVillagePopulation(e.getLocation());
    }

    private void applyRibbitPose(Mob mob, TrackedMob tm, long now) {
        RibbitProfession prof = tm.ribbitProf;
        Vector vel = mob.getVelocity();
        boolean moving = (vel.getX() * vel.getX() + vel.getZ() * vel.getZ()) > 0.0008;
        boolean jamming = now < tm.bandUntilMs && tm.instrument != null;
        boolean rainingExposed = isExposedToRain(mob.getLocation());
        boolean umbrella = WildlifeBehaviorLogic.shouldDeployUmbrella(
            rainingExposed, mob.getFallDistance(), vel.getY(), mob.isOnGround()
        );
        if (umbrella && !mob.isOnGround()) {
            mob.addPotionEffect(new PotionEffect(PotionEffectType.SLOW_FALLING, 30, 0, true, false, false));
        }

        float s16 = 0.88f / 16.0f;
        float beatBob = jamming ? (float) Math.abs(Math.sin(animTick * 0.65)) * 0.055f : 0f;
        float hopBob = moving ? (float) Math.abs(Math.sin(animTick * 0.5)) * 0.045f : 0f;
        float bodyY = 6.0f * s16 + beatBob + hopBob;
        float bodyPitch = jamming ? (float) Math.sin(animTick * 0.65) * 0.08f : 0f;
        float swing = WildlifeBehaviorLogic.computeWalkSwingRad(animTick, moving && !jamming, 0.50f);

        // Authentic outward-angled stubby frog arms from Screenshots 1, 3, 4!
        float armLX = swing, armRX = -swing;
        float armLZ = 0.35f, armRZ = -0.35f;
        if (jamming) {
            float beat = (float) Math.sin(animTick * 0.95);
            armLZ = 0.0f;
            armRZ = 0.0f;
            switch (tm.instrument) {
                case GUITAR -> { armLX = -0.78f; armRX = -0.95f + beat * 0.35f; }
                case BONGO -> { armLX = -1.05f + beat * 0.42f; armRX = -1.05f - beat * 0.42f; }
                case FLUTE -> { armLX = -1.35f; armRX = -1.35f; armLZ = -0.2f; armRZ = 0.2f; }
                case CELLO -> { armLX = -0.85f; armRX = -0.85f; armRZ = beat * 0.35f; }
            }
        } else if (umbrella) {
            armRX = -1.45f;
            armRZ = -0.15f;
        } else if (prof == RibbitProfession.FISHERMAN) {
            armLX = -0.85f;
            armRX = -0.85f;
            armLZ = -0.18f;
            armRZ = 0.18f;
        }

        Map<String, ArticulatedRig.PartPose> poses = new LinkedHashMap<>();
        poses.put("body", ArticulatedRig.PartPose.of(prof.bodyModel(), 0f, bodyY, 0f, bodyPitch, 0f, 0f));
        poses.put("arm_l", ArticulatedRig.PartPose.of("entity/wildlife/ribbit_arm_l", 5.0f * s16, 7.0f * s16 + beatBob + hopBob, 0.5f * s16, armLX, 0f, armLZ));
        poses.put("arm_r", ArticulatedRig.PartPose.of("entity/wildlife/ribbit_arm_r", -5.0f * s16, 7.0f * s16 + beatBob + hopBob, 0.5f * s16, armRX, 0f, armRZ));
        poses.put("leg_l", ArticulatedRig.PartPose.of("entity/wildlife/ribbit_leg_l", 2.5f * s16, 2.0f * s16, 0.2f * s16, jamming ? -0.35f : -swing, 0f, 0f));
        poses.put("leg_r", ArticulatedRig.PartPose.of("entity/wildlife/ribbit_leg_r", -2.5f * s16, 2.0f * s16, 0.2f * s16, jamming ? -0.35f : swing, 0f, 0f));

        // Dynamic prop slot priority: Umbrella (Lilypad OR Daisy!) > Band Instrument > Profession Tool
        if (umbrella) {
            boolean useDaisy = (mob.getUniqueId().getLeastSignificantBits() & 1L) == 0L;
            String umbModel = useDaisy ? "entity/wildlife/ribbit_umbrella_daisy" : "entity/wildlife/ribbit_umbrella";
            poses.put("prop", ArticulatedRig.PartPose.of(umbModel, 0f, 1.02f + hopBob, 0.14f, 0f, 0f, 0f));
        } else if (jamming) {
            poses.put("prop", ArticulatedRig.PartPose.of(tm.instrument.propModel(), 0f, 0.30f + beatBob, 0.36f, 0f, 0f, 0f));
        } else if (prof.toolPropModel() != null) {
            float tx = prof == RibbitProfession.FISHERMAN ? 0.0f : -0.34f;
            float tz = prof == RibbitProfession.FISHERMAN ? 0.38f : 0.22f;
            poses.put("prop", ArticulatedRig.PartPose.of(prof.toolPropModel(), tx, 0.36f + hopBob, tz, 0f, 0f, 0f));
        } else {
            poses.put("prop", ArticulatedRig.PartPose.hidden());
        }

        tm.rig.update(mob.getLocation(), mob.getLocation().getYaw(), poses);
    }

    private void playBandBeat(Mob mob, RibbitInstrument inst, int beatStep) {
        float pitch = WildlifeBehaviorLogic.computeBandBeatPitch(inst, beatStep);
        if (pitch <= 0f) return;
        mob.getWorld().playSound(mob.getLocation(), inst.soundKey(), SoundCategory.NEUTRAL, 0.55f, pitch);
        if (beatStep % 2 == 0) {
            mob.getWorld().spawnParticle(Particle.NOTE, mob.getLocation().add(0, 1.15, 0), 1, 0.25, 0.15, 0.25, pitch / 2.0);
        }
    }

    // -----------------------------------------------------------------------
    // 2-Second AI Behavior Tick
    // -----------------------------------------------------------------------
    private void tickBehaviors() {
        long now = System.currentTimeMillis();
        List<TrackedMob> nitwits = new ArrayList<>();
        for (TrackedMob tm : new ArrayList<>(tracked.values())) {
            Entity ent = Bukkit.getEntity(tm.mobId);
            if (!(ent instanceof Mob mob) || !mob.isValid() || mob.isDead()) continue;
            if (tm.isRibbit()) {
                tickRibbitBehavior(mob, tm, now);
                if (tm.ribbitProf == RibbitProfession.NITWIT) nitwits.add(tm);
            } else {
                switch (tm.wildlifeType) {
                    case RACCOON -> tickRaccoon(mob, now);
                    case SEAGULL -> tickSeagull(mob, now);
                    case CROW -> tickCrow(mob, now);
                }
            }
        }
        tryFormNaturalFrogBand(nitwits, now);
    }

    private void tickRibbitBehavior(Mob mob, TrackedMob tm, long now) {
        World world = mob.getWorld();
        PersistentDataContainer pdc = mob.getPersistentDataContainer();

        // Night return home
        long time = world.getTime();
        if (time >= 12500L && time <= 23000L && now >= tm.bandUntilMs) {
            Location home = getRibbitHome(world, pdc);
            if (home != null && home.distanceSquared(mob.getLocation()) > 16.0) {
                mob.getPathfinder().moveTo(home, 0.9);
            }
        }

        long lastAct = pdc.getOrDefault(keyLastAct, PersistentDataType.LONG, 0L);
        if (tm.ribbitProf == RibbitProfession.GARDENER && WildlifeBehaviorLogic.canTriggerCooldown(now, lastAct, 45_000L)) {
            Location base = mob.getLocation();
            for (int dx = -5; dx <= 5; dx++) {
                for (int dz = -5; dz <= 5; dz++) {
                    for (int dy = -1; dy <= 1; dy++) {
                        Block b = world.getBlockAt(base.getBlockX() + dx, base.getBlockY() + dy, base.getBlockZ() + dz);
                        if (b.getBlockData() instanceof Ageable age && age.getAge() < age.getMaximumAge()) {
                            age.setAge(age.getAge() + 1);
                            b.setBlockData(age, true);
                            pdc.set(keyLastAct, PersistentDataType.LONG, now);
                            world.spawnParticle(Particle.HAPPY_VILLAGER, b.getLocation().add(0.5, 0.4, 0.5), 6, 0.25, 0.2, 0.25, 0.02);
                            world.spawnParticle(Particle.SPLASH, b.getLocation().add(0.5, 0.6, 0.5), 6, 0.2, 0.2, 0.2, 0.05);
                            world.playSound(b.getLocation(), Sound.ENTITY_GENERIC_SPLASH, 0.35f, 1.35f);
                            return;
                        }
                    }
                }
            }
        } else if (tm.ribbitProf == RibbitProfession.SORCERER && WildlifeBehaviorLogic.canTriggerCooldown(now, lastAct, 35_000L)) {
            List<Player> nearby = new ArrayList<>();
            for (Player p : mob.getLocation().getNearbyPlayers(8.0)) {
                if (!p.isDead() && p.getGameMode() == GameMode.SURVIVAL) nearby.add(p);
            }
            if (!nearby.isEmpty()) {
                PotionEffectType buff = SORCERER_BUFFS.get(ThreadLocalRandom.current().nextInt(SORCERER_BUFFS.size()));
                for (Player p : nearby) {
                    p.addPotionEffect(new PotionEffect(buff, 500, 0, true, false, true));
                    p.sendActionBar(Component.text("✦ Ếch Pháp Sư ban phước lành: " + buff.key().value().replace('_', ' ') + " (25s)!", NamedTextColor.LIGHT_PURPLE));
                }
                pdc.set(keyLastAct, PersistentDataType.LONG, now);
                world.spawnParticle(Particle.WITCH, mob.getLocation().add(0, 0.8, 0), 12, 0.35, 0.35, 0.35, 0.04);
                world.playSound(mob.getLocation(), Sound.BLOCK_AMETHYST_BLOCK_CHIME, 0.7f, 1.3f);
            }
        }
    }

    private void tryFormNaturalFrogBand(List<TrackedMob> nitwits, long now) {
        if (nitwits.size() < 2) return;
        for (TrackedMob leader : nitwits) {
            if (now < leader.bandUntilMs) continue;
            Entity lEnt = Bukkit.getEntity(leader.mobId);
            if (!(lEnt instanceof Mob lMob) || !lMob.isValid()) continue;
            World w = lMob.getWorld();
            if (w.hasStorm() || w.getTime() >= 12000L) continue;
            if (ThreadLocalRandom.current().nextDouble() > 0.08) continue; // gentle natural frequency
            rallyFrogBandAt(lMob.getLocation(), 14.0, 25_000L);
            return;
        }
    }

    private int rallyFrogBandAt(Location center, double radius, long durationMs) {
        long now = System.currentTimeMillis();
        List<TrackedMob> players = new ArrayList<>();
        double rSq = radius * radius;
        for (TrackedMob tm : tracked.values()) {
            if (!tm.isRibbit() || tm.ribbitProf != RibbitProfession.NITWIT) continue;
            Entity e = Bukkit.getEntity(tm.mobId);
            if (e instanceof Mob m && m.isValid() && m.getWorld().equals(center.getWorld())
                && m.getLocation().distanceSquared(center) <= rSq) {
                players.add(tm);
                if (players.size() >= 4) break;
            }
        }
        if (players.isEmpty()) return 0;
        List<RibbitInstrument> insts = WildlifeBehaviorLogic.assignBandInstruments(players.size());
        for (int i = 0; i < players.size(); i++) {
            TrackedMob tm = players.get(i);
            tm.instrument = insts.get(i);
            tm.bandUntilMs = now + durationMs;
            Entity e = Bukkit.getEntity(tm.mobId);
            if (e instanceof Mob m) {
                m.getPathfinder().moveTo(center, 0.95);
            }
        }
        return players.size();
    }

    private void tickRaccoon(Mob mob, long now) {
        UUID owner = getOwner(mob);
        PersistentDataContainer pdc = mob.getPersistentDataContainer();
        long washUntil = pdc.getOrDefault(keyWashUntil, PersistentDataType.LONG, 0L);
        if (now < washUntil) {
            mob.getWorld().spawnParticle(Particle.SPLASH, mob.getLocation().add(0, 0.55, 0), 5, 0.25, 0.15, 0.25, 0.05);
            return;
        }
        if (owner != null) {
            followOwnerLightly(mob, owner);
            return;
        }
        long lastAct = pdc.getOrDefault(keyLastAct, PersistentDataType.LONG, 0L);
        if (!WildlifeBehaviorLogic.canTriggerCooldown(now, lastAct, raccoonStealCooldownMs())) return;
        Location base = mob.getLocation();
        World world = mob.getWorld();
        for (int dx = -3; dx <= 3; dx++) {
            for (int dy = -1; dy <= 1; dy++) {
                for (int dz = -3; dz <= 3; dz++) {
                    Block block = world.getBlockAt(base.getBlockX() + dx, base.getBlockY() + dy, base.getBlockZ() + dz);
                    if (block.getType() != Material.CHEST && block.getType() != Material.BARREL) continue;
                    if (!(block.getState() instanceof Container container)) continue;
                    Inventory inv = container.getInventory();
                    for (int i = 0; i < inv.getSize(); i++) {
                        ItemStack stack = inv.getItem(i);
                        if (isSafeStealableStack(stack)) {
                            Material stolen = stack.getType();
                            decrementSlot(inv, i, stack);
                            pdc.set(keyLastAct, PersistentDataType.LONG, now);
                            pdc.set(keyWashUntil, PersistentDataType.LONG, now + 3500L);
                            world.playSound(block.getLocation(), Sound.BLOCK_CHEST_OPEN, 0.45f, 1.3f);
                            world.playSound(mob.getLocation(), Sound.ENTITY_GENERIC_SPLASH, 0.55f, 1.25f);
                            world.playSound(mob.getLocation(), Sound.ENTITY_FOX_EAT, 0.6f, 1.15f);
                            for (Player p : mob.getLocation().getNearbyPlayers(10.0)) {
                                p.sendActionBar(Component.text("🦝 Gấu Mèo chôm 1 " + formatMaterial(stolen) + " và đang rửa sạch!", NamedTextColor.GRAY));
                            }
                            return;
                        }
                    }
                }
            }
        }
    }

    private void tickSeagull(Mob mob, long now) {
        if (isNearActiveBoss(mob.getLocation())) return;
        long lastAct = mob.getPersistentDataContainer().getOrDefault(keyLastAct, PersistentDataType.LONG, 0L);
        if (!WildlifeBehaviorLogic.canTriggerCooldown(now, lastAct, 6000L)) return;
        for (Player player : mob.getLocation().getNearbyPlayers(10.0)) {
            if (player.isDead() || player.getGameMode() != GameMode.SURVIVAL) continue;
            if (now < seagullPlayerImmunityUntil.getOrDefault(player.getUniqueId(), 0L)) continue;
            EquipmentSlot hand = findHeldStealableFood(player);
            if (hand == null) continue;
            ItemStack food = player.getInventory().getItem(hand);
            Material stolen = food.getType();
            if (food.getAmount() <= 1) player.getInventory().setItem(hand, null);
            else food.setAmount(food.getAmount() - 1);
            mob.getPersistentDataContainer().set(keyLastAct, PersistentDataType.LONG, now);
            seagullPlayerImmunityUntil.put(player.getUniqueId(), now + seagullStealCooldownMs());
            Vector flee = mob.getLocation().toVector().subtract(player.getLocation().toVector());
            if (flee.lengthSquared() < 0.01) flee = new Vector(1, 0, 0);
            mob.setVelocity(flee.normalize().multiply(0.45).setY(0.48));
            mob.getWorld().playSound(mob.getLocation(), Sound.ENTITY_PARROT_AMBIENT, 0.8f, 0.72f);
            mob.getWorld().spawnParticle(Particle.CLOUD, mob.getLocation().add(0, 0.4, 0), 8, 0.3, 0.2, 0.3, 0.04);
            player.sendActionBar(Component.text("🕊 Mòng Biển cướp mất 1 " + formatMaterial(stolen) + "! (Cho cá để kết bạn)", NamedTextColor.AQUA));
            return;
        }
    }

    private void tickCrow(Mob mob, long now) {
        UUID ownerId = getOwner(mob);
        if (ownerId != null) {
            Player owner = Bukkit.getPlayer(ownerId);
            if (owner != null && owner.isOnline() && owner.getWorld().equals(mob.getWorld())) {
                double dist = owner.getLocation().distance(mob.getLocation());
                if (dist >= 8.0 && dist <= 22.0) mob.getPathfinder().moveTo(owner.getLocation(), 1.15);
                for (Entity nearby : mob.getNearbyEntities(8.0, 4.0, 8.0)) {
                    if (nearby instanceof Item item && item.isValid() && item.getPickupDelay() <= 0
                        && !CustomItemCraftGuard.isTripCustomItem(item.getItemStack())) {
                        item.teleport(owner.getLocation().add(0, 0.35, 0));
                        mob.getWorld().playSound(mob.getLocation(), Sound.ENTITY_PARROT_AMBIENT, 0.5f, 0.55f);
                        break;
                    }
                }
            }
            return;
        }
        long lastAct = mob.getPersistentDataContainer().getOrDefault(keyLastAct, PersistentDataType.LONG, 0L);
        if (!WildlifeBehaviorLogic.canTriggerCooldown(now, lastAct, 8000L)) return;
        for (Entity nearby : mob.getNearbyEntities(6.0, 4.0, 6.0)) {
            if (!(nearby instanceof Item item) || !item.isValid() || item.getPickupDelay() > 0) continue;
            ItemStack stack = item.getItemStack();
            if (!WildlifeBehaviorLogic.isCrowShinyItem(stack.getType(), CustomItemCraftGuard.isTripCustomItem(stack))) continue;
            if (stack.getAmount() <= 1) item.remove();
            else { stack.setAmount(stack.getAmount() - 1); item.setItemStack(stack); }
            mob.getPersistentDataContainer().set(keyLastAct, PersistentDataType.LONG, now);
            mob.getWorld().playSound(mob.getLocation(), Sound.ENTITY_PARROT_AMBIENT, 0.65f, 0.52f);
            mob.getWorld().spawnParticle(Particle.ENCHANT, mob.getLocation().add(0, 0.5, 0), 8, 0.25, 0.25, 0.25, 0.05);
            return;
        }
    }

    private void followOwnerLightly(Mob mob, UUID ownerId) {
        Player owner = Bukkit.getPlayer(ownerId);
        if (owner == null || !owner.isOnline() || !owner.getWorld().equals(mob.getWorld())) return;
        double dist = owner.getLocation().distance(mob.getLocation());
        if (dist >= 6.0 && dist <= 20.0) mob.getPathfinder().moveTo(owner.getLocation(), 1.1);
    }

    // -----------------------------------------------------------------------
    // Ambient Spawning (Wildlife + Swamp Ribbit Clusters)
    // -----------------------------------------------------------------------
    private void tickAmbientSpawner() {
        for (Player player : Bukkit.getOnlinePlayers()) {
            if (player.isDead() || player.getGameMode() != GameMode.SURVIVAL) continue;
            World world = player.getWorld();
            if (world.getEnvironment() != World.Environment.NORMAL) continue;
            if (isNearActiveBoss(player.getLocation())) continue;
            String biomeKey = player.getLocation().getBlock().getBiome().getKey().getKey().toLowerCase(Locale.ROOT);

            // 1. Auto-populate any loaded worldgen Ribbit Swamp Village hub markers
            for (Entity nearby : player.getNearbyEntities(64.0, 24.0, 64.0)) {
                tryPopulateVillageMarker(nearby);
            }

            // 2. Ribbits Swamp cluster spawning (3-4 frogs, >= 64b apart, cap 12/world)
            if (WildlifeBehaviorLogic.isSwampBiome(biomeKey)) {
                double nearestSq = nearestRibbitDistSq(player.getLocation());
                if (WildlifeBehaviorLogic.canSpawnRibbitCluster(countActiveRibbits(world), maxRibbitsPerWorld(), nearestSq, MIN_RIBBIT_CLUSTER_SPACING)) {
                    Location clusterLoc = findSafeSurfaceNear(player.getLocation(), 14, 24);
                    if (clusterLoc != null) spawnRibbitCluster(clusterLoc);
                }
            }

            // 2. Seagull / Crow ambient spawning (cap 10/world)
            if (countActiveInWorld(world) >= maxWildlifePerWorld()) continue;
            WildlifeType chosen = null;
            if (WildlifeBehaviorLogic.isBiomeMatch(WildlifeType.SEAGULL, biomeKey)) chosen = WildlifeType.SEAGULL;
            else if (WildlifeBehaviorLogic.isBiomeMatch(WildlifeType.CROW, biomeKey)) chosen = WildlifeType.CROW;
            if (chosen == null) continue;
            if (!WildlifeBehaviorLogic.shouldSpawnInWorld(countActiveInWorld(world), maxWildlifePerWorld(), ThreadLocalRandom.current().nextDouble(), naturalSpawnChance())) continue;
            Location spawnLoc = findSafeSurfaceNear(player.getLocation(), 14, 22);
            if (spawnLoc != null) spawnWildlife(spawnLoc, chosen);
        }
    }

    private double nearestRibbitDistSq(Location loc) {
        double best = Double.MAX_VALUE;
        for (TrackedMob tm : tracked.values()) {
            if (!tm.isRibbit()) continue;
            Entity e = Bukkit.getEntity(tm.mobId);
            if (e != null && e.isValid() && e.getWorld().equals(loc.getWorld())) {
                double d = e.getLocation().distanceSquared(loc);
                if (d < best) best = d;
            }
        }
        return best;
    }

    private Location findSafeSurfaceNear(Location origin, int minDist, int maxDist) {
        World world = origin.getWorld();
        if (world == null) return null;
        ThreadLocalRandom rng = ThreadLocalRandom.current();
        double angle = rng.nextDouble() * Math.PI * 2.0;
        double dist = minDist + rng.nextDouble() * (maxDist - minDist);
        int x = origin.getBlockX() + (int) Math.round(Math.cos(angle) * dist);
        int z = origin.getBlockZ() + (int) Math.round(Math.sin(angle) * dist);
        if (!world.isChunkLoaded(x >> 4, z >> 4)) return null;
        int y = world.getHighestBlockYAt(x, z);
        if (y < 55 || y > 200) return null;
        Block ground = world.getBlockAt(x, y, z);
        if (ground.getType() == Material.LAVA || ground.getType() == Material.CACTUS || ground.getType() == Material.FIRE) return null;
        return new Location(world, x + 0.5, y + 1.0, z + 0.5);
    }

    @EventHandler(priority = EventPriority.HIGH, ignoreCancelled = true)
    public void onCreatureSpawn(CreatureSpawnEvent event) {
        if (event.getSpawnReason() != CreatureSpawnEvent.SpawnReason.NATURAL) return;
        if (!(event.getEntity() instanceof Fox fox)) return;
        World world = fox.getWorld();
        if (world.getEnvironment() != World.Environment.NORMAL) return;
        String biomeKey = fox.getLocation().getBlock().getBiome().getKey().getKey().toLowerCase(Locale.ROOT);
        if (!WildlifeBehaviorLogic.isBiomeMatch(WildlifeType.RACCOON, biomeKey)) return;
        if (!WildlifeBehaviorLogic.shouldSpawnInWorld(countActiveInWorld(world), maxWildlifePerWorld(), ThreadLocalRandom.current().nextDouble(), naturalSpawnChance())) return;
        Location loc = fox.getLocation().clone();
        fox.remove();
        spawnWildlife(loc, WildlifeType.RACCOON);
    }

    // -----------------------------------------------------------------------
    // Player Interactions (Trading, Maraca Rally, Home Set, Taming)
    // -----------------------------------------------------------------------
    @EventHandler(priority = EventPriority.HIGH)
    public void onPlayerUseMaraca(PlayerInteractEvent event) {
        if (event.getHand() != EquipmentSlot.HAND) return;
        if (event.getAction() != Action.RIGHT_CLICK_AIR && event.getAction() != Action.RIGHT_CLICK_BLOCK) return;
        ItemStack held = event.getItem();
        if (!isTripItem(held, "ribbit_maraca")) return;
        Player player = event.getPlayer();
        long now = System.currentTimeMillis();
        if (now < maracaCooldownUntil.getOrDefault(player.getUniqueId(), 0L)) return;
        maracaCooldownUntil.put(player.getUniqueId(), now + 400L);
        event.setCancelled(true);

        player.getWorld().playSound(player.getLocation(), Sound.BLOCK_NOTE_BLOCK_HAT, SoundCategory.PLAYERS, 0.8f, 1.55f);
        player.getWorld().playSound(player.getLocation(), Sound.BLOCK_AMETHYST_BLOCK_CHIME, SoundCategory.PLAYERS, 0.35f, 1.75f);
        player.getWorld().spawnParticle(Particle.NOTE, player.getLocation().add(0, 1.5, 0), 3, 0.35, 0.25, 0.35, 0.4);
        int rallied = rallyFrogBandAt(player.getLocation(), 16.0, 25_000L);
        if (rallied > 0) {
            player.sendActionBar(Component.text("🎵 Đã gọi " + rallied + " Ếch Nhạc Công cùng hòa tấu!", NamedTextColor.GREEN));
        }
    }

    @EventHandler(priority = EventPriority.HIGH, ignoreCancelled = true)
    public void onInteractEntity(PlayerInteractEntityEvent event) {
        if (event.getHand() != EquipmentSlot.HAND) return;
        if (!(event.getRightClicked() instanceof Mob mob)) return;
        Player player = event.getPlayer();
        ItemStack held = player.getInventory().getItemInMainHand();

        // A. Ribbit interactions
        RibbitProfession prof = getRibbitProfession(mob);
        if (prof != null) {
            event.setCancelled(true);
            if (player.isSneaking() && held.getType() == Material.AMETHYST_SHARD) {
                setRibbitHome(mob.getPersistentDataContainer(), mob.getLocation());
                mob.getWorld().playSound(mob.getLocation(), Sound.BLOCK_AMETHYST_BLOCK_CHIME, 0.8f, 1.2f);
                mob.getWorld().spawnParticle(Particle.HEART, mob.getLocation().add(0, 0.85, 0), 5, 0.25, 0.2, 0.25, 0.02);
                player.sendMessage(Component.text("✦ Đã đặt lại nhà mới cho " + prof.displayName() + " tại vị trí này!", NamedTextColor.LIGHT_PURPLE));
                return;
            }
            if (prof == RibbitProfession.MERCHANT) {
                openRibbitMerchantGui(player, prof);
            } else if (prof == RibbitProfession.FISHERMAN) {
                openRibbitFishermanGui(player, prof);
            } else if (prof == RibbitProfession.NITWIT) {
                int count = rallyFrogBandAt(mob.getLocation(), 14.0, 25_000L);
                player.sendActionBar(Component.text("♪ Ban Nhạc Ếch bắt đầu hòa tấu (" + count + " thành viên)!", NamedTextColor.GREEN));
            } else {
                player.sendActionBar(Component.text("🐸 " + prof.displayName() + " (Shift + Amethyst Shard để đổi nhà)", TextColor.fromHexString(prof.colorHex())));
            }
            return;
        }

        // B. Wildlife interactions
        WildlifeType type = getWildlifeType(mob);
        if (type == null) return;
        UUID owner = getOwner(mob);

        if (type == WildlifeType.RACCOON && owner != null && owner.equals(player.getUniqueId())) {
            if (held.getType() == Material.LEATHER_HELMET && !CustomItemCraftGuard.isTripCustomItem(held)) {
                int tailSlot = findTripItemSlot(player.getInventory(), "raccoon_tail");
                if (tailSlot >= 0) {
                    event.setCancelled(true);
                    decrementSlot(player.getInventory(), player.getInventory().getHeldItemSlot(), held);
                    ItemStack tail = player.getInventory().getItem(tailSlot);
                    if (tail != null) decrementSlot(player.getInventory(), tailSlot, tail);
                    giveWildlifeLoot(player, "frontier_cap");
                    mob.getWorld().playSound(mob.getLocation(), Sound.BLOCK_WOOL_PLACE, 0.9f, 1.2f);
                    mob.getWorld().spawnParticle(Particle.HAPPY_VILLAGER, mob.getLocation().add(0, 0.7, 0), 12, 0.3, 0.3, 0.3, 0.05);
                    player.sendMessage(Component.text("✦ Gấu Mèo đã dệt tặng bạn Mũ Lông Gấu Mèo (Frontier Cap)!", NamedTextColor.GOLD));
                    return;
                }
            }
        }
        if (type == WildlifeType.CROW && owner != null && owner.equals(player.getUniqueId()) && isTripItem(held, "crow_feather")) {
            event.setCancelled(true);
            decrementSlot(player.getInventory(), player.getInventory().getHeldItemSlot(), held);
            player.addPotionEffect(new PotionEffect(PotionEffectType.NIGHT_VISION, 1200, 0, true, false, true));
            player.addPotionEffect(new PotionEffect(PotionEffectType.SPEED, 1200, 0, true, false, true));
            mob.getWorld().playSound(mob.getLocation(), Sound.ENTITY_PARROT_AMBIENT, 0.7f, 0.6f);
            mob.getWorld().spawnParticle(Particle.ENCHANT, player.getLocation().add(0, 1.0, 0), 15, 0.35, 0.4, 0.35, 0.06);
            player.sendActionBar(Component.text("🐦 Ánh Mắt Quạ Đen: Nhìn Đêm + Tốc Chạy I (60s)!", NamedTextColor.LIGHT_PURPLE));
            return;
        }
        if (!WildlifeBehaviorLogic.isTamingOrBribeItem(type, held.getType())) return;
        event.setCancelled(true);
        if (player.getGameMode() != GameMode.CREATIVE) {
            decrementSlot(player.getInventory(), player.getInventory().getHeldItemSlot(), held);
        }
        if (type == WildlifeType.SEAGULL) {
            seagullPlayerImmunityUntil.put(player.getUniqueId(), System.currentTimeMillis() + 120_000L);
            mob.getWorld().spawnParticle(Particle.HEART, mob.getLocation().add(0, 0.6, 0), 6, 0.25, 0.25, 0.25, 0.02);
            mob.getWorld().playSound(mob.getLocation(), Sound.ENTITY_PARROT_AMBIENT, 0.8f, 1.1f);
            Material gift = COASTAL_GIFTS.get(ThreadLocalRandom.current().nextInt(COASTAL_GIFTS.size()));
            mob.getWorld().dropItemNaturally(mob.getLocation(), new ItemStack(gift, 1));
            player.sendMessage(Component.text("✦ Mòng Biển rất thích cá! (Miễn cướp đồ ăn 2 phút + quà biển)", NamedTextColor.AQUA));
            return;
        }
        if (owner != null) {
            mob.getWorld().spawnParticle(Particle.HEART, mob.getLocation().add(0, 0.6, 0), 4, 0.2, 0.2, 0.2, 0.02);
            return;
        }
        if (ThreadLocalRandom.current().nextDouble() < 0.35) {
            mob.setPersistent(true);
            mob.setRemoveWhenFarAway(false);
            mob.getPersistentDataContainer().set(keyOwner, PersistentDataType.STRING, player.getUniqueId().toString());
            mob.getWorld().spawnParticle(Particle.HEART, mob.getLocation().add(0, 0.7, 0), 10, 0.3, 0.3, 0.3, 0.03);
            mob.getWorld().playSound(mob.getLocation(), Sound.ENTITY_PLAYER_LEVELUP, 0.5f, 1.7f);
            player.sendMessage(Component.text("✦ Bạn đã thuần hóa thành công " + type.displayName() + "!", NamedTextColor.GREEN, TextDecoration.BOLD));
        } else {
            mob.getWorld().spawnParticle(Particle.SMOKE, mob.getLocation().add(0, 0.5, 0), 5, 0.2, 0.2, 0.2, 0.02);
        }
    }

    // -----------------------------------------------------------------------
    // Native Bukkit Merchant Trading (Amethyst Shard currency!)
    // -----------------------------------------------------------------------
    private void openRibbitMerchantGui(Player player, RibbitProfession prof) {
        Merchant merchant = Bukkit.createMerchant(Component.text("✦ " + prof.displayName() + " (Amethyst)", NamedTextColor.GOLD));
        List<MerchantRecipe> recipes = new ArrayList<>();
        recipes.add(makeAmethystRecipe(3, buildMaracaItem()));
        recipes.add(makeAmethystRecipe(2, new ItemStack(Material.LILY_PAD, 4)));
        recipes.add(makeAmethystRecipe(2, new ItemStack(Material.SLIME_BALL, 2)));
        recipes.add(makeAmethystRecipe(2, new ItemStack(Material.MOSS_BLOCK, 4)));
        recipes.add(makeAmethystRecipe(3, new ItemStack(Material.SPORE_BLOSSOM, 1)));
        recipes.add(makeAmethystRecipe(4, new ItemStack(Material.OCHRE_FROGLIGHT, 1)));
        merchant.setRecipes(recipes);
        player.openMerchant(merchant, true);
    }

    private void openRibbitFishermanGui(Player player, RibbitProfession prof) {
        Merchant merchant = Bukkit.createMerchant(Component.text("✦ " + prof.displayName() + " (Amethyst)", NamedTextColor.AQUA));
        List<MerchantRecipe> recipes = new ArrayList<>();
        recipes.add(makeAmethystRecipe(2, new ItemStack(Material.COOKED_SALMON, 4)));
        recipes.add(makeAmethystRecipe(3, new ItemStack(Material.PUFFERFISH_BUCKET, 1)));
        recipes.add(makeAmethystRecipe(3, new ItemStack(Material.TROPICAL_FISH_BUCKET, 1)));
        recipes.add(makeAmethystRecipe(4, new ItemStack(Material.NAUTILUS_SHELL, 1)));
        ItemStack rod = new ItemStack(Material.FISHING_ROD);
        rod.addEnchantment(Enchantment.LURE, 2);
        rod.addEnchantment(Enchantment.LUCK_OF_THE_SEA, 2);
        recipes.add(makeAmethystRecipe(6, rod));
        merchant.setRecipes(recipes);
        player.openMerchant(merchant, true);
    }

    private MerchantRecipe makeAmethystRecipe(int shardCost, ItemStack result) {
        MerchantRecipe recipe = new MerchantRecipe(result, 0, 12, true);
        recipe.addIngredient(new ItemStack(Material.AMETHYST_SHARD, shardCost));
        return recipe;
    }

    private ItemStack buildMaracaItem() {
        ItemStack item = new ItemStack(Material.FLINT);
        item.setData(io.papermc.paper.datacomponent.DataComponentTypes.ITEM_MODEL, net.kyori.adventure.key.Key.key("trip_monogatari", "wildlife/ribbit_maraca"));
        item.setData(io.papermc.paper.datacomponent.DataComponentTypes.MAX_STACK_SIZE, 1);
        item.editMeta(m -> {
            m.displayName(Component.text("Xúc Xắc Nhạc Ếch (Maraca)", NamedTextColor.GREEN).decoration(TextDecoration.ITALIC, false).decoration(TextDecoration.BOLD, true));
            m.lore(List.of(
                Component.text("Ribbits • Nhạc Cụ Đầm Lầy", NamedTextColor.GOLD).decoration(TextDecoration.ITALIC, false),
                Component.text("✦ Chuột Phải lắc Maraca để gọi Ếch Nhạc Công quanh 16b mở Ban Nhạc!", NamedTextColor.GREEN).decoration(TextDecoration.ITALIC, false)
            ));
            m.getPersistentDataContainer().set(new NamespacedKey("trip_monogatari", "item"), PersistentDataType.STRING, "ribbit_maraca");
        });
        return item;
    }

    // -----------------------------------------------------------------------
    // Lifecycle Cleanup & Chunk Reload Re-Attachment
    // -----------------------------------------------------------------------
    @EventHandler(priority = EventPriority.MONITOR)
    public void onEntityDeath(EntityDeathEvent event) {
        LivingEntity entity = event.getEntity();
        TrackedMob tm = tracked.remove(entity.getUniqueId());
        if (tm != null) tm.rig.destroyAll();
        WildlifeType type = tm != null ? tm.wildlifeType : getWildlifeType(entity);
        if (type == null) return;
        if (type.dropLootId() != null && ThreadLocalRandom.current().nextDouble() < 0.65) {
            spawnWildlifeLoot(entity.getLocation(), type.dropLootId());
        } else if (type == WildlifeType.SEAGULL) {
            event.getDrops().add(new ItemStack(Material.COD, 1));
        }
    }

    @EventHandler
    public void onEntitiesLoad(EntitiesLoadEvent event) {
        for (Entity e : event.getEntities()) {
            if (e.getScoreboardTags().contains(DISPLAY_TAG)) {
                if (!isManagedDisplay(e.getUniqueId())) e.remove();
                continue;
            }
            if (e.getScoreboardTags().contains(VILLAGE_HUB_TAG)) {
                tryPopulateVillageMarker(e);
                continue;
            }
            if (!(e instanceof Mob mob) || !mob.isValid() || tracked.containsKey(mob.getUniqueId())) continue;
            RibbitProfession prof = getRibbitProfession(mob);
            if (prof != null) {
                tracked.put(mob.getUniqueId(), new TrackedMob(mob.getUniqueId(), null, prof));
                continue;
            }
            WildlifeType type = getWildlifeType(mob);
            if (type != null) {
                tracked.put(mob.getUniqueId(), new TrackedMob(mob.getUniqueId(), type, null));
            }
        }
    }

    @EventHandler
    public void onEntitiesUnload(EntitiesUnloadEvent event) {
        for (Entity e : event.getEntities()) {
            TrackedMob tm = tracked.remove(e.getUniqueId());
            if (tm != null) tm.rig.destroyAll();
        }
    }

    private boolean isManagedDisplay(UUID displayId) {
        for (TrackedMob tm : tracked.values()) {
            if (tm.rig.ownsDisplay(displayId)) return true;
        }
        return false;
    }

    private boolean isExposedToRain(Location loc) {
        World w = loc.getWorld();
        if (w == null || !w.hasStorm()) return false;
        return w.getHighestBlockYAt(loc) <= loc.getBlockY();
    }

    private boolean hasPlayerWithin(Location loc, double distSq) {
        World w = loc.getWorld();
        if (w == null) return false;
        for (Player p : w.getPlayers()) {
            if (p.getLocation().distanceSquared(loc) <= distSq) return true;
        }
        return false;
    }

    private void setRibbitHome(PersistentDataContainer pdc, Location loc) {
        pdc.set(keyHomeX, PersistentDataType.INTEGER, loc.getBlockX());
        pdc.set(keyHomeY, PersistentDataType.INTEGER, loc.getBlockY());
        pdc.set(keyHomeZ, PersistentDataType.INTEGER, loc.getBlockZ());
    }

    private Location getRibbitHome(World world, PersistentDataContainer pdc) {
        Integer hx = pdc.get(keyHomeX, PersistentDataType.INTEGER);
        Integer hy = pdc.get(keyHomeY, PersistentDataType.INTEGER);
        Integer hz = pdc.get(keyHomeZ, PersistentDataType.INTEGER);
        if (hx == null || hy == null || hz == null) return null;
        return new Location(world, hx + 0.5, hy, hz + 0.5);
    }

    private WildlifeType getWildlifeType(Entity entity) {
        if (entity == null || !entity.getScoreboardTags().contains(WILDLIFE_TAG)) return null;
        return WildlifeType.fromKey(entity.getPersistentDataContainer().get(keyType, PersistentDataType.STRING));
    }

    private RibbitProfession getRibbitProfession(Entity entity) {
        if (entity == null || !entity.getScoreboardTags().contains(RIBBIT_TAG)) return null;
        return RibbitProfession.fromKey(entity.getPersistentDataContainer().get(keyProf, PersistentDataType.STRING));
    }

    private UUID getOwner(Entity entity) {
        String raw = entity.getPersistentDataContainer().get(keyOwner, PersistentDataType.STRING);
        if (raw == null || raw.isBlank()) return null;
        try { return UUID.fromString(raw); } catch (IllegalArgumentException ignored) { return null; }
    }

    private boolean isSafeStealableStack(ItemStack stack) {
        if (stack == null || stack.getType().isAir()) return false;
        boolean hasName = stack.hasItemMeta() && stack.getItemMeta().hasDisplayName();
        boolean hasEnch = stack.hasItemMeta() && stack.getItemMeta().hasEnchants();
        return WildlifeBehaviorLogic.isStealableFood(stack.getType(), CustomItemCraftGuard.isTripCustomItem(stack), hasName, hasEnch);
    }

    private EquipmentSlot findHeldStealableFood(Player player) {
        if (isSafeStealableStack(player.getInventory().getItemInMainHand())) return EquipmentSlot.HAND;
        if (isSafeStealableStack(player.getInventory().getItemInOffHand())) return EquipmentSlot.OFF_HAND;
        return null;
    }

    private boolean isNearActiveBoss(Location loc) {
        for (Entity e : loc.getNearbyEntities(48.0, 24.0, 48.0)) {
            if (e.getScoreboardTags().contains(BOSS_ROOT_TAG)) return true;
        }
        return false;
    }

    private void decrementSlot(Inventory inv, int slot, ItemStack stack) {
        if (stack.getAmount() <= 1) inv.setItem(slot, null);
        else { stack.setAmount(stack.getAmount() - 1); inv.setItem(slot, stack); }
    }

    private boolean isTripItem(ItemStack stack, String itemId) {
        if (stack == null || stack.getType().isAir() || !stack.hasItemMeta()) return false;
        var pdc = stack.getItemMeta().getPersistentDataContainer();
        String pdcVal = pdc.get(new NamespacedKey("trip_monogatari", "item"), PersistentDataType.STRING);
        if (itemId.equals(pdcVal)) return true;
        String comp = stack.getItemMeta().getAsComponentString();
        if (!comp.contains("minecraft:custom_data")) return false;
        return comp.contains("\"trip_monogatari:item\":\"" + itemId + "\"")
            || comp.contains("trip_monogatari:item:\"" + itemId + "\"")
            || comp.contains("\"trip_monogatari:item\"=\"" + itemId + "\"");
    }

    private int findTripItemSlot(Inventory inv, String itemId) {
        for (int i = 0; i < inv.getSize(); i++) {
            if (isTripItem(inv.getItem(i), itemId)) return i;
        }
        return -1;
    }

    private void giveWildlifeLoot(Player player, String lootId) {
        Bukkit.dispatchCommand(
            Bukkit.getConsoleSender(),
            "execute at " + player.getName() + " run loot give " + player.getName() + " loot trip_monogatari:item/wildlife/" + lootId
        );
    }

    private void spawnWildlifeLoot(Location loc, String lootId) {
        World world = loc.getWorld();
        if (world == null) return;
        Bukkit.dispatchCommand(
            Bukkit.getConsoleSender(),
            String.format(Locale.ROOT, "execute in %s positioned %.2f %.2f %.2f run loot spawn ~ ~0.2 ~ loot trip_monogatari:item/wildlife/%s",
                world.getKey(), loc.getX(), loc.getY(), loc.getZ(), lootId)
        );
    }

    private static String formatMaterial(Material mat) {
        return mat.name().toLowerCase(Locale.ROOT).replace('_', ' ');
    }
}
