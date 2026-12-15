package com.tripmonogatari.testsuite;

import com.tripmonogatari.testsuite.registry.BossLocationCatalog;
import com.tripmonogatari.testsuite.registry.BossLocationCatalog.BossEntry;
import com.tripmonogatari.testsuite.registry.BossLocationCatalog.SpawnMode;
import org.junit.jupiter.api.Test;

import java.nio.file.Files;
import java.nio.file.Path;
import java.util.HashSet;
import java.util.List;
import java.util.Set;

import static org.junit.jupiter.api.Assertions.*;

class BossLocationCatalogTest {

    private static final Set<String> VALID_WORLDS = Set.of(
        BossLocationCatalog.WORLD_OVERWORLD,
        BossLocationCatalog.WORLD_NETHER,
        BossLocationCatalog.WORLD_END
    );

    private static final Set<String> VALID_DIMENSIONS = Set.of(
        BossLocationCatalog.DIM_OVERWORLD,
        BossLocationCatalog.DIM_NETHER,
        BossLocationCatalog.DIM_END
    );

    @Test
    void containsAll20UniqueBossesWithValidMetadata() {
        List<BossEntry> all = BossLocationCatalog.all();
        assertEquals(20, all.size(), "Must catalog all 20 Trip Monogatari Boss encounters");
        assertEquals(6, BossLocationCatalog.sanctuaryAltars().size(), "Must have exactly 6 Sanctuary Altar bosses");
        assertEquals(14, BossLocationCatalog.structureGuardians().size(), "Must have exactly 14 Structure Guardian bosses");

        Set<String> seenIds = new HashSet<>();
        Set<String> seenMythic = new HashSet<>();

        for (BossEntry e : all) {
            assertTrue(seenIds.add(e.bossId()), "Duplicate bossId: " + e.bossId());
            assertTrue(seenMythic.add(e.mythicId()), "Duplicate mythicId: " + e.mythicId());
            assertTrue(e.mythicId().startsWith("TRIP_BOSS_"), "Invalid mythicId prefix: " + e.mythicId());
            assertNotNull(e.tier(), "Missing tier for " + e.bossId());
            assertFalse(e.displayName().isBlank(), "Blank displayName for " + e.bossId());
            assertTrue(VALID_WORLDS.contains(e.worldName()), "Invalid world for " + e.bossId() + ": " + e.worldName());
            assertTrue(VALID_DIMENSIONS.contains(e.dimensionKey()), "Invalid dimension for " + e.bossId() + ": " + e.dimensionKey());
            assertEquals("#trip_monogatari:boss_loc/" + e.bossId(), e.structureTag());
            assertFalse(e.candidateStructures().isEmpty(), "Empty candidateStructures for " + e.bossId());
            assertFalse(e.vfxBossId().isBlank(), "Blank vfxBossId for " + e.bossId());
            assertNotNull(e.iconMaterial(), "Null iconMaterial for " + e.bossId());
        }
    }

    @Test
    void all6SanctuaryAltarsHaveSummonRelicsMapsAndAltarFunctions() {
        Set<String> expectedAltarIds = Set.of(
            "witch_sister", "warped_mosco", "hullbreaker",
            "tremorzilla", "void_worm", "luxtructosaurus"
        );
        Set<String> actualIds = new HashSet<>();

        for (BossEntry e : BossLocationCatalog.sanctuaryAltars()) {
            actualIds.add(e.bossId());
            assertEquals(SpawnMode.SANCTUARY_ALTAR, e.spawnMode());
            assertNotNull(e.summonRelicLoot(), "Missing summonRelicLoot for " + e.bossId());
            assertTrue(e.summonRelicLoot().startsWith("trip_monogatari:item/summon/"), "Bad relic loot: " + e.summonRelicLoot());
            assertNotNull(e.sanctuaryMapLoot(), "Missing sanctuaryMapLoot for " + e.bossId());
            assertEquals("trip_monogatari:item/map_sanctuary/" + e.bossId(), e.sanctuaryMapLoot());
            assertEquals("trip_monogatari:summon_altar/place_" + e.bossId(), e.altarPlaceFunction());
            assertNull(e.structureExecFunction());
        }
        assertEquals(expectedAltarIds, actualIds);
    }

    @Test
    void all14StructureGuardiansHaveExecFunctionsAndNoAltarLoot() {
        for (BossEntry e : BossLocationCatalog.structureGuardians()) {
            assertEquals(SpawnMode.STRUCTURE_DISCOVERY, e.spawnMode());
            assertNull(e.summonRelicLoot(), "Guardian should not have summonRelicLoot: " + e.bossId());
            assertNull(e.sanctuaryMapLoot(), "Guardian should not have sanctuaryMapLoot: " + e.bossId());
            assertNull(e.altarPlaceFunction());
            assertEquals("trip_monogatari:structure_boss/exec_" + e.bossId(), e.structureExecFunction());
        }
    }

    @Test
    void resolvesByBossIdMythicIdAliasesAndWitchSisterVfxIds() {
        assertEquals("tremorzilla", BossLocationCatalog.find("tremorzilla").orElseThrow().bossId());
        assertEquals("tremorzilla", BossLocationCatalog.find("TRIP_BOSS_TREMORZILLA").orElseThrow().bossId());
        assertEquals("master_samurai", BossLocationCatalog.find("shogun").orElseThrow().bossId());
        assertEquals("master_samurai", BossLocationCatalog.find("TRIP_BOSS_SHOGUN").orElseThrow().bossId());
        assertEquals("grimgar_bugbear", BossLocationCatalog.find("grimgar").orElseThrow().bossId());
        assertEquals("morbex_feared", BossLocationCatalog.find("morbex").orElseThrow().bossId());
        assertEquals("forsaken", BossLocationCatalog.find("TRIP_BOSS_THE_FORSAKEN").orElseThrow().bossId());

        // Witch Sister multi-VFX resolution
        assertEquals("witch_kaidaia", BossLocationCatalog.resolveVfxBossId("witch_sister").orElseThrow());
        assertEquals("witch_malificaia", BossLocationCatalog.resolveVfxBossId("witch_malificaia").orElseThrow());
        assertEquals("witch_sylvanaia", BossLocationCatalog.resolveVfxBossId("TRIP_BOSS_WITCH_SYLVANAIA").orElseThrow());
        assertTrue(BossLocationCatalog.find("nonexistent_boss").isEmpty());
    }

    @Test
    void matchesActualDatapackFilesWhenPresentInRepo() {
        Path dpRoot = Path.of("..", "..", "datapack", "trip_monogatari", "data", "trip_monogatari").normalize();
        if (!Files.isDirectory(dpRoot)) {
            return; // Allow running tests standalone outside monorepo
        }
        for (BossEntry e : BossLocationCatalog.all()) {
            Path tagFile = dpRoot.resolve("tags/worldgen/structure/boss_loc/" + e.bossId() + ".json");
            assertTrue(Files.isRegularFile(tagFile), "Missing datapack structure tag: " + tagFile);

            Path vfxDir = dpRoot.resolve("function/vfx/" + e.vfxBossId());
            assertTrue(Files.isDirectory(vfxDir), "Missing datapack VFX dir: " + vfxDir);
            assertTrue(Files.isRegularFile(vfxDir.resolve("phase_2.mcfunction")), "Missing phase_2 VFX: " + vfxDir);
            assertTrue(Files.isRegularFile(vfxDir.resolve("cast_signature.mcfunction")), "Missing cast_signature VFX: " + vfxDir);
            assertTrue(Files.isRegularFile(vfxDir.resolve("phase_3.mcfunction")), "Missing phase_3 VFX: " + vfxDir);

            if (e.spawnMode() == SpawnMode.SANCTUARY_ALTAR) {
                String relicRel = e.summonRelicLoot().substring("trip_monogatari:".length());
                Path relicFile = dpRoot.resolve("loot_table/" + relicRel + ".json");
                assertTrue(Files.isRegularFile(relicFile), "Missing summon relic loot table: " + relicFile);

                String mapRel = e.sanctuaryMapLoot().substring("trip_monogatari:".length());
                Path mapFile = dpRoot.resolve("loot_table/" + mapRel + ".json");
                assertTrue(Files.isRegularFile(mapFile), "Missing sanctuary map loot table: " + mapFile);

                Path placeFn = dpRoot.resolve("function/summon_altar/place_" + e.bossId() + ".mcfunction");
                assertTrue(Files.isRegularFile(placeFn), "Missing altar place function: " + placeFn);
            } else {
                Path execFn = dpRoot.resolve("function/structure_boss/exec_" + e.bossId() + ".mcfunction");
                assertTrue(Files.isRegularFile(execFn), "Missing structure guardian exec function: " + execFn);
            }
        }
    }
}
