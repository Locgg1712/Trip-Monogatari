package com.tripmonogatari.core.boss;

import org.bukkit.event.entity.EntityDamageEvent.DamageCause;
import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

class BossTerrainTest {
    @Test void protectsTerrainButPreservesCombat() {
        for (var cause : new DamageCause[]{DamageCause.FIRE_TICK, DamageCause.SUFFOCATION,
                DamageCause.DROWNING, DamageCause.FALL, DamageCause.LAVA, DamageCause.CRAMMING}) {
            assertTrue(BossCombatListener.terrainHazard(cause), cause.name());
        }
        for (var cause : new DamageCause[]{DamageCause.ENTITY_ATTACK, DamageCause.PROJECTILE,
                DamageCause.MAGIC, DamageCause.VOID, DamageCause.KILL}) {
            assertFalse(BossCombatListener.terrainHazard(cause), cause.name());
        }
    }
}
