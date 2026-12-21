"""Combat cues in local coordinates. Each cue runs on the same wave as its hit test."""

from math import sin, cos, radians

# Wind-up and impact sounds are deliberately distinct. Particle strikes use the
# existing occlusion ray, including for the beam and projectile samples.
IMPACTS = {
    "MimicTongueLash": ("entity.frog.tongue", "crit"),
    "MimicLeapingChomp": ("block.chest.close", "poof"),
    "GuardSpearThrust": ("item.trident.throw", "end_rod"),
    "GuardPhalanxWall": ("item.shield.block", "crit"),
    "CovenStar": ("block.amethyst_block.chime", "witch"),
    "WitchHexPotion": ("entity.splash_potion.break", "witch"),
    "WitchCovenRitual": ("entity.ender_dragon.shoot", "dragon_breath"),
    "ChallengerRoyalCleave": ("entity.player.attack.sweep", "sweep_attack"),
    "ChallengerJudgmentThrust": ("item.trident.riptide_1", "enchanted_hit"),
    "FarseerPsychicBeam": ("block.beacon.activate", "end_rod"),
    "FarseerMindShatter": ("block.amethyst_cluster.break", "enchant"),
    "MagnetronMagneticPull": ("block.iron_trapdoor.close", "electric_spark"),
    "MagnetronPolarityBeam": ("item.trident.thunder", "electric_spark"),
    "MegaLeapSlam": ("block.anvil.land", "poof"),
    "MegaIronCharge": ("entity.ravager.step", "crit"),
    "MegaQuakeCombo": ("block.anvil.land", "campfire_cosy_smoke"),
    "RedstoneSlam": ("entity.iron_golem.attack", "electric_spark"),
    "RedstoneMineField": ("block.stone_button.click_on", "flame"),
    "RedstoneOverload": ("block.beacon.deactivate", "electric_spark"),
    "ImmortalBurrowAmbush": ("block.gravel.break", "soul"),
    "ImmortalSoulBite": ("entity.evoker_fangs.attack", "soul_fire_flame"),
    "ImmortalUndyingSurge": ("entity.wither.ambient", "soul"),
    "GrimgarEarthquakeSmash": ("block.basalt.break", "poof"),
    "GrimgarFrenzyCleave": ("entity.player.attack.sweep", "sweep_attack"),
    "GrimgarWarlordRampage": ("entity.ravager.roar", "crit"),
    "MorbexDreadBarrage": ("entity.wither.shoot", "soul"),
    "MorbexVoidRitual": ("entity.evoker.cast_spell", "reverse_portal"),
    "MorbexSoulHarvest": ("entity.phantom.swoop", "soul_fire_flame"),
    "MarrowPlagueNova": ("entity.zombie_villager.converted", "spore_blossom_air"),
    "MarrowBlightCleave": ("block.bone_block.break", "witch"),
    "MarrowPestilenceStorm": ("block.sculk_shrieker.shriek", "spore_blossom_air"),
    "DevilHellfireTrident": ("item.trident.throw", "flame"),
    "DevilInfernoDive": ("entity.blaze.shoot", "lava"),
    "DevilBrimstoneNova": ("item.firecharge.use", "flame"),
    "ForsakenSonicScreech": ("entity.warden.sonic_boom", "sculk_soul"),
    "ForsakenShadowPounce": ("entity.warden.attack_impact", "sculk_charge_pop"),
    "ForsakenAbyssalDarkness": ("entity.warden.heartbeat", "reverse_portal"),
    "MoscoPounceSlam": ("entity.slime.jump", "poof"),
    "MoscoHemolymphSpray": ("entity.llama.spit", "crimson_spore"),
    "MoscoBloodFrenzy": ("entity.ravager.roar", "crimson_spore"),
    "HullbreakerAbyssalLunge": ("entity.dolphin.splash", "bubble"),
    "HullbreakerMaelstrom": ("block.bubble_column.whirlpool_inside", "bubble_column_up"),
    "HullbreakerDepthCrush": ("entity.generic.splash", "splash"),
    "TremorAtomicBreath": ("entity.guardian.attack", "soul_fire_flame"),
    "TremorTailQuake": ("entity.ravager.attack", "poof"),
    "TremorNuclearMeltdown": ("entity.generic.explode", "flame"),
    "VoidWormBeam": ("entity.enderman.teleport", "reverse_portal"),
    "VoidWormCoilCrush": ("entity.enderman.scream", "portal"),
    "VoidWormRiftCollapse": ("block.portal.travel", "reverse_portal"),
    "LuxVolcanicEruption": ("block.lava.pop", "lava"),
    "LuxMeteorStomp": ("entity.generic.explode", "flame"),
    "LuxExtinctionCataclysm": ("entity.ender_dragon.growl", "flame"),
}


def strike(move, point, origin):
    effect = IMPACTS[move.id][1]
    y = 0.4
    if move.id in ("FarseerPsychicBeam", "VoidWormBeam", "MagnetronPolarityBeam", "TremorAtomicBreath"):
        y = 1.2
    if move.id == "MarrowBlightCleave":
        y = max(0.3, 1.2 + point.x * 0.18)
    count = 1 if effect in ("sweep_attack", "campfire_cosy_smoke", "lava", "poof") else 2
    return f"{origin} run particle minecraft:{effect} ~ ~{y:.2f} ~ 0.12 0.14 0.12 0.03 {count} normal @a[distance=..36]"


def rhythm(move, aim, points, at):
    start = move.warning
    beat = min(p.delay for p in points)
    sound = IMPACTS[move.id][0]
    yield at(start + beat, f"playsound minecraft:{sound} hostile @a[distance=..36] ~ ~ ~ 0.8 0.9")
    if move.id in ("WitchCovenRitual", "MorbexVoidRitual", "WitchHexPotion"):
        # Stay on the ground mark, even when the targeted player escapes.
        witch = move.id.startswith("Witch")
        bottle = move.id == "WitchHexPotion"
        effect = "witch" if witch else "reverse_portal"
        for tick in (range(26, 45, 2) if bottle else range(0, start + beat + 1, 2)):
            r = min(2.5, 1.6 + (tick - 26) / 18) if bottle else 2.3
            for i in range(5):
                angle = radians(72 * i + tick * (8 if witch else -8))
                x, z = r * sin(angle), aim + r * cos(angle)
                yield at(
                    tick,
                    f"particle minecraft:{effect} ^{x:.3f} ^0.35 ^{z:.3f} 0 0.12 0 0 2 normal @a[distance=..36]",
                )
    if move.id in ("MegaQuakeCombo", "GrimgarWarlordRampage", "MarrowPestilenceStorm"):
        offsets = {
            "MegaQuakeCombo": (10, 20),
            "GrimgarWarlordRampage": (6, 16),
            "MarrowPestilenceStorm": (8, 16),
        }
        for i, delay in enumerate(offsets[move.id]):
            yield at(
                start + delay,
                f"playsound minecraft:{sound} hostile @a[distance=..30] ~ ~ ~ 0.6 {1.15-0.45*i}",
            )
    if move.id in ("TremorAtomicBreath", "TremorNuclearMeltdown", "LuxExtinctionCataclysm"):
        fire = move.id.startswith("Lux")
        for t in range(0, start, 2):
            z = -6 + 10 * t / start
            y = 2.5 + 2.2 * sin(t / start * 2.3)
            effect = "flame" if fire or (move.ultimate and t < 20) else "end_rod"
            yield at(
                t,
                f"particle minecraft:{effect} ^ ^{y:.2f} ^{z:.2f} 0.22 0.15 0.22 0.02 5 normal @a[distance=..40]",
            )
    if move.id == "HullbreakerMaelstrom":
        for tick in range(0, 10, 2):
            yield at(
                start + 8 + tick,
                f"particle minecraft:bubble_column_up ^ ^{tick/2} ^ 0.45 0.4 0.45 0.05 12 normal @a[distance=..36]",
            )
    if move.id == "ImmortalSoulBite":
        for t in range(0, start, 2):
            yield at(
                t, f"particle minecraft:soul ^ ^1.4 ^{4.5-t/4} 0.3 0.1 0.2 0 3 normal @a[distance=..32]"
            )
