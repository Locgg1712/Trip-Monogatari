package com.tripmonogatari.core;

import com.tripmonogatari.core.boss.BossCombatListener;
import com.tripmonogatari.core.boss.BossHitboxBridgeListener;
import com.tripmonogatari.core.boss.BossMechanicsListener;
import com.tripmonogatari.core.character.AwakeningManager;
import com.tripmonogatari.core.character.CharacterGui;
import com.tripmonogatari.core.character.CooldownManager;
import com.tripmonogatari.core.character.ElementManager;
import com.tripmonogatari.core.character.ElementSkillManager;
import com.tripmonogatari.core.character.ProfileStorage;
import com.tripmonogatari.core.character.RaceManager;
import com.tripmonogatari.core.command.TripCommand;
import com.tripmonogatari.core.curios.CuriosGuiManager;
import com.tripmonogatari.core.curios.IroncladCounterListener;
import com.tripmonogatari.core.db.DatabaseManager;
import com.tripmonogatari.core.equipment.EquipmentSetBonusListener;
import com.tripmonogatari.core.equipment.SmithingEquipmentListener;
import com.tripmonogatari.core.guard.CustomItemCraftGuard;
import com.tripmonogatari.core.guard.EndPortalGuardListener;
import com.tripmonogatari.core.spirit.SpiritProfileManager;
import com.tripmonogatari.core.spirit.SpiritSoulListener;
import com.tripmonogatari.core.survival.BackpackManager;
import com.tripmonogatari.core.survival.CorpseGraveManager;
import com.tripmonogatari.core.survival.ThirstTempTask;
import com.tripmonogatari.core.survival.WaystoneManager;
import com.tripmonogatari.core.wildlife.QuirkyWildlifeManager;
import org.bukkit.Bukkit;
import org.bukkit.plugin.java.JavaPlugin;

import java.io.File;

/**
 * Main entrypoint for TripMonogatariCore (Paper 26.3 — Phase 5 Minimal Kernel).
 *
 * Under Trip Monogatari's Datapack-First architecture, all migrated gameplay modules
 * (EndPortalGuard, Thirst/Temp HUD, Waystones, WHQ Altar/Combat,
 * 8 Races x 9 Elements, Boss Drops/Scaling/Altar Rank/Plague/Dummy) are disabled by default
 * and lazily instantiated ONLY if an admin flips their rollback toggle in config.yml.
 *
 * Active minimal-kernel exceptions (registered in .ai/PLUGIN_EXCEPTION_REGISTER.md):
 *  - CustomItemCraftGuard (vanilla recipes ignore custom_data / repairitem)
 *  - BackpackManager (handheld 9->180 slot 4-page Shulker-compatible GUI + SQLite)
 *  - CuriosGuiManager + IroncladCounterListener (6-slot drag-and-drop Curios GUI via `curios_pouch` + SQLite)
 *  - Boss Combat/Mechanics Kernel (synchronous Phase Gate clamp, Phylactery lethal guard,
 *    pre-damage directional/parry/recovery math, 24h UTC Fatigue, multi-role meter)
 *  - EquipmentSetBonusListener -10% Soul Decay heal reduction hook (EntityRegainHealthEvent)
 */
public final class TripMonogatariPlugin extends JavaPlugin {

    private DatabaseManager database;
    private BossCombatListener bossCombat;
    private BossMechanicsListener bossMechanics;
    private BossHitboxBridgeListener bossHitboxBridge;
    private CuriosGuiManager curiosGui;
    private IroncladCounterListener ironcladCounter;
    private ProfileStorage profileStorage;
    private CooldownManager cooldownManager;
    private RaceManager raceManager;
    private ElementManager elementManager;
    private AwakeningManager awakeningManager;
    private ElementSkillManager elementSkillManager;
    private CharacterGui characterGui;
    private SpiritProfileManager spiritProfileManager;
    private SpiritSoulListener spiritSoulListener;
    private WaystoneManager waystones;
    private BackpackManager backpacks;
    private CorpseGraveManager graves;
    private ThirstTempTask thirstTemp;
    private QuirkyWildlifeManager wildlifeManager;

    @Override
    public void onEnable() {
        saveDefaultConfig();
        if (!new File(getDataFolder(), "boss-mechanics.yml").exists()) {
            saveResource("boss-mechanics.yml", false);
        }

        this.database = new DatabaseManager(this);
        this.database.initialize();

        var pm = Bukkit.getPluginManager();
        var cfg = getConfig();
        java.util.List<String> activeKernel = new java.util.ArrayList<>();
        java.util.List<String> datapackOwned = new java.util.ArrayList<>();

        // 1. Guards
        if (cfg.getBoolean("guards.block-vanilla-ender-eye-portal", false)) {
            pm.registerEvents(new EndPortalGuardListener(this), this);
            activeKernel.add("EndPortalGuard(rollback)");
        } else {
            datapackOwned.add("EndPortalGuard");
        }
        if (cfg.getBoolean("guards.block-custom-item-vanilla-craft", true)) {
            pm.registerEvents(new CustomItemCraftGuard(this), this);
            activeKernel.add("CustomItemCraftGuard");
        }

        // 2. Boss Minimal Kernel (Phase Gate clamp, Phylactery, pre-damage mults, 24h UTC Fatigue, multi-role meter, Hitbox Bridge)
        if (cfg.getBoolean("boss-system.enabled", true)) {
            this.bossCombat = new BossCombatListener(this);
            this.bossMechanics = new BossMechanicsListener(this, database, bossCombat);
            this.bossHitboxBridge = new BossHitboxBridgeListener(this);
            pm.registerEvents(bossCombat, this);
            pm.registerEvents(bossMechanics, this);
            pm.registerEvents(bossHitboxBridge, this);
            activeKernel.add("BossKernel(PhaseGate/PreDmg/Meter/Fatigue/HitboxBridge)");
            if (cfg.getBoolean("boss-system.datapack-owned.scaling", true)) {
                datapackOwned.add("BossScaling");
            }
            if (cfg.getBoolean("boss-system.datapack-owned.companion", true)) {
                datapackOwned.add("BossCompanion(Plague/Dummy/Drops)");
            }
            if (!cfg.getBoolean("boss-system.altar-rank.enabled", false)) {
                datapackOwned.add("AltarRank");
            }
        }

        // 3. Curios + Ironclad ([PLUGIN_REQUIRED — Wave A] 6-slot drag-and-drop GUI via physical `curios_pouch` + SQLite)
        if (cfg.getBoolean("curios.enabled", true)) {
            this.curiosGui = new CuriosGuiManager(this, database);
            this.ironcladCounter = new IroncladCounterListener(this, curiosGui);
            pm.registerEvents(curiosGui, this);
            pm.registerEvents(ironcladCounter, this);
            curiosGui.setOnCuriosChanged(ironcladCounter::handleCuriosChanged);
            activeKernel.add("CuriosGui(6-slot+Ironclad)");
        } else {
            datapackOwned.add("Curios+Ironclad");
        }

        // 4. Race & Element (Migrated to Datapack; lazy rollback only)
        if (cfg.getBoolean("race-element.enabled", false)) {
            this.profileStorage = new ProfileStorage(this, database);
            this.cooldownManager = new CooldownManager(this, profileStorage);
            this.raceManager = new RaceManager(this, profileStorage, cooldownManager);
            this.elementManager = new ElementManager(profileStorage);
            this.awakeningManager = new AwakeningManager(this, profileStorage, elementManager);
            this.elementSkillManager = new ElementSkillManager(this, profileStorage, cooldownManager, bossCombat);
            this.characterGui = new CharacterGui(profileStorage, raceManager, awakeningManager, cooldownManager, elementSkillManager);
            pm.registerEvents(raceManager, this);
            pm.registerEvents(elementSkillManager, this);
            pm.registerEvents(characterGui, this);
            activeKernel.add("RaceElement(rollback)");
        } else {
            datapackOwned.add("RaceElement");
        }

        // 4b. Four Elements & Spirit Awakening SQLite Authority (Always active in minimal kernel — Spec Section 9.1)
        this.spiritProfileManager = new SpiritProfileManager(this, database);
        this.spiritProfileManager.migrateLegacyProfilesIfNeeded();
        this.spiritSoulListener = new SpiritSoulListener(this, spiritProfileManager);
        pm.registerEvents(spiritSoulListener, this);
        this.spiritSoulListener.startTrialTagWatcher();
        activeKernel.add("SpiritAwakening(SQLite+AtomicBind+Migration9to4)");

        // 5. Survival Modules (Waystones & Thirst/Temp migrated to Datapack; Backpack active exception; GravesX external)
        if (cfg.getBoolean("survival.waystones.enabled", false)) {
            this.waystones = new WaystoneManager(this, database);
            pm.registerEvents(waystones, this);
            activeKernel.add("Waystones(rollback)");
        } else {
            datapackOwned.add("Waystones");
        }

        if (cfg.getBoolean("survival.backpacks.enabled", true)) {
            this.backpacks = new BackpackManager(this, database);
            pm.registerEvents(backpacks, this);
            activeKernel.add("BackpackManager(9-180)");
        }

        // 5b. WHQ Equipment (Altar + Combat migrated to Datapack; Java keeps ONLY -10% Soul Decay heal hook)
        if (cfg.getBoolean("equipment.smithing-enabled", false)) {
            pm.registerEvents(new SmithingEquipmentListener(this), this);
            activeKernel.add("WhqSmithing(rollback)");
        } else {
            datapackOwned.add("WhqAltar");
        }
        EquipmentSetBonusListener equipmentSetBonuses = new EquipmentSetBonusListener(this);
        pm.registerEvents(equipmentSetBonuses, this);
        if (!cfg.getBoolean("equipment.datapack-owned", true)) {
            equipmentSetBonuses.startPeriodicTask();
            activeKernel.add("WhqCombat(rollback)");
        } else {
            activeKernel.add("WhqSoulDecayHealHook");
            datapackOwned.add("WhqCombat");
        }

        boolean hasGravesX = pm.getPlugin("GravesX") != null || pm.getPlugin("Graves") != null;
        if (cfg.getBoolean("survival.corpse-graves.enabled", false) && !hasGravesX) {
            this.graves = new CorpseGraveManager(this, database);
            pm.registerEvents(graves, this);
            activeKernel.add("CorpseGraves(fallback)");
        } else if (hasGravesX) {
            getLogger().info("Detected GravesX — delegating death graves to GravesX (NOT_IN_MIGRATION_SCOPE).");
        }

        if (cfg.getBoolean("survival.thirst-temp.enabled", false)) {
            this.thirstTemp = new ThirstTempTask(this);
            if (raceManager != null && profileStorage != null && cooldownManager != null) {
                this.thirstTemp.attachCharacterSystems(raceManager, profileStorage, cooldownManager);
            }
            long interval = Math.max(20L, cfg.getLong("survival.thirst-temp.tick-interval", 40L));
            thirstTemp.runTaskTimer(this, interval, interval);
            pm.registerEvents(thirstTemp, this);
            activeKernel.add("ThirstTemp(rollback)");
        } else {
            datapackOwned.add("ThirstTempHUD");
        }

        // 5c. Quirky Wildlife ([PLUGIN_REQUIRED — Option B] Raccoon, Seagull, Crow — 1 ItemDisplay/mob, capped)
        if (cfg.getBoolean("wildlife.enabled", true)) {
            this.wildlifeManager = new QuirkyWildlifeManager(this);
            pm.registerEvents(wildlifeManager, this);
            this.wildlifeManager.startTasks();
            activeKernel.add("QuirkyWildlife(Raccoon/Seagull/Crow)");
        }

        // 6. Register unified /trip command via Paper Lifecycle / Brigadier
        TripCommand.register(
            this, curiosGui, backpacks, waystones, graves, bossCombat, bossMechanics,
            characterGui, raceManager, elementManager, awakeningManager, elementSkillManager, profileStorage,
            spiritProfileManager, wildlifeManager
        );

        getLogger().info("TripMonogatariCore v" + getPluginMeta().getVersion() + " enabled (Phase 5 Minimal Kernel).");
        getLogger().info("  [Java Kernel Active] " + String.join(", ", activeKernel));
        getLogger().info("  [Datapack-Owned]     " + String.join(", ", datapackOwned));
    }

    @Override
    public void onDisable() {
        if (wildlifeManager != null) {
            wildlifeManager.shutdown();
        }
        if (spiritSoulListener != null) {
            spiritSoulListener.stopTrialTagWatcher();
        }
        if (thirstTemp != null) {
            try {
                thirstTemp.cancel();
            } catch (IllegalStateException ignored) {
            }
        }
        if (curiosGui != null) {
            curiosGui.saveAllOnlineSync();
        }
        if (backpacks != null) {
            backpacks.saveAllOpenSync();
        }
        if (profileStorage != null) {
            profileStorage.saveAllOnlineSync();
        }
        if (database != null) {
            database.shutdown();
        }
        getLogger().info("TripMonogatariCore shut down cleanly.");
    }

    public DatabaseManager getDatabase() {
        return database;
    }

    public SpiritProfileManager getSpiritProfileManager() {
        return spiritProfileManager;
    }
}
