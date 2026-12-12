package com.tripmonogatari.core;

import com.tripmonogatari.core.boss.BossCombatListener;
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
import com.tripmonogatari.core.guard.CustomItemCraftGuard;
import com.tripmonogatari.core.guard.EndPortalGuardListener;
import com.tripmonogatari.core.survival.CorpseGraveManager;
import com.tripmonogatari.core.survival.ThirstTempTask;
import com.tripmonogatari.core.survival.WaystoneManager;
import org.bukkit.Bukkit;
import org.bukkit.plugin.java.JavaPlugin;

import java.io.File;

/**
 * Main entrypoint for TripMonogatariCore (Paper 26.3).
 * Handles systems beyond Vanilla Datapack / MythicMobs Free:
 *  - Vanilla End Portal Eye Guard (enforces 16 3D Ender Eyes)
 *  - Custom Item Vanilla Craft Guard
 *  - Diminishing-Return Boss Scaling & Multi-Role Anti-Abuse Contribution Leaderboard
 *  - Anti-Dupe 6-Slot Curios Accessory GUI (SQLite)
 *  - 8 Races x 9 Elements System V0.2 (1 active skill per Element, SQLite persistence, Character GUI)
 *  - Toggleable Waystones, Corpse Graves (fallback when GravesX absent) & Thirst/Temperature HUD
 */
public final class TripMonogatariPlugin extends JavaPlugin {

    private DatabaseManager database;
    private BossCombatListener bossCombat;
    private BossMechanicsListener bossMechanics;
    private CuriosGuiManager curiosGui;
    private IroncladCounterListener ironcladCounter;
    private ProfileStorage profileStorage;
    private CooldownManager cooldownManager;
    private RaceManager raceManager;
    private ElementManager elementManager;
    private AwakeningManager awakeningManager;
    private ElementSkillManager elementSkillManager;
    private CharacterGui characterGui;
    private WaystoneManager waystones;
    private CorpseGraveManager graves;
    private ThirstTempTask thirstTemp;

    @Override
    public void onEnable() {
        saveDefaultConfig();
        if (!new File(getDataFolder(), "boss-mechanics.yml").exists()) {
            saveResource("boss-mechanics.yml", false);
        }

        this.database = new DatabaseManager(this);
        this.database.initialize();

        var pm = Bukkit.getPluginManager();

        // 1. Guards
        pm.registerEvents(new EndPortalGuardListener(this), this);
        pm.registerEvents(new CustomItemCraftGuard(this), this);

        // 2. Boss Companion (Diminishing-Return Scaling + Solo Factor + Phase Gate + Recovery + Fatigue + Altar Rank)
        this.bossCombat = new BossCombatListener(this);
        this.bossMechanics = new BossMechanicsListener(this, database, bossCombat);
        if (getConfig().getBoolean("boss-system.enabled", true)) {
            pm.registerEvents(bossCombat, this);
            pm.registerEvents(bossMechanics, this);
        }

        // 3. Curios 6-Slot Accessory GUI + Bao Tay Thiết Kỵ counter-shockwave mechanics
        this.curiosGui = new CuriosGuiManager(this, database);
        this.ironcladCounter = new IroncladCounterListener(this, curiosGui);
        if (getConfig().getBoolean("curios.enabled", true)) {
            pm.registerEvents(curiosGui, this);
            pm.registerEvents(ironcladCounter, this);
            curiosGui.setOnCuriosChanged(ironcladCounter::handleCuriosChanged);
        }

        // 4. Race & Element System V0.2 (8 Races x 9 Elements)
        this.profileStorage = new ProfileStorage(this, database);
        this.cooldownManager = new CooldownManager(this, profileStorage);
        this.raceManager = new RaceManager(this, profileStorage, cooldownManager);
        this.elementManager = new ElementManager(profileStorage);
        this.awakeningManager = new AwakeningManager(this, profileStorage, elementManager);
        this.elementSkillManager = new ElementSkillManager(this, profileStorage, cooldownManager, bossCombat);
        this.characterGui = new CharacterGui(profileStorage, raceManager, awakeningManager, cooldownManager, elementSkillManager);
        if (getConfig().getBoolean("race-element.enabled", true)) {
            pm.registerEvents(raceManager, this);
            pm.registerEvents(elementSkillManager, this);
            pm.registerEvents(characterGui, this);
        }

        // 5. Toggleable Survival Modules
        this.waystones = new WaystoneManager(this, database);
        if (getConfig().getBoolean("survival.waystones.enabled", true)) {
            pm.registerEvents(waystones, this);
        }

        boolean hasGravesX = pm.getPlugin("GravesX") != null || pm.getPlugin("Graves") != null;
        this.graves = new CorpseGraveManager(this, database);
        if (getConfig().getBoolean("survival.corpse-graves.enabled", false) && !hasGravesX) {
            pm.registerEvents(graves, this);
        } else if (hasGravesX) {
            getLogger().info("Detected GravesX — delegating death graves to GravesX (built-in corpse-graves disabled).");
        }

        this.thirstTemp = new ThirstTempTask(this);
        if (getConfig().getBoolean("race-element.enabled", true)) {
            this.thirstTemp.attachCharacterSystems(raceManager, profileStorage, cooldownManager);
        }
        if (getConfig().getBoolean("survival.thirst-temp.enabled", true)) {
            long interval = Math.max(20L, getConfig().getLong("survival.thirst-temp.tick-interval", 40L));
            thirstTemp.runTaskTimer(this, interval, interval);
            pm.registerEvents(thirstTemp, this);
        }

        // 6. Register unified /trip command via Paper Lifecycle / Brigadier
        TripCommand.register(
            this, curiosGui, waystones, graves, bossCombat, bossMechanics,
            characterGui, raceManager, elementManager, awakeningManager, elementSkillManager, profileStorage
        );

        getLogger().info("TripMonogatariCore v" + getPluginMeta().getVersion() + " enabled for Paper 26.3!");
    }

    @Override
    public void onDisable() {
        if (thirstTemp != null) {
            try {
                thirstTemp.cancel();
            } catch (IllegalStateException ignored) {
            }
        }
        if (curiosGui != null) {
            curiosGui.saveAllOnlineSync();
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
}
