"""Local motion and temporary props for the two-tick encounter clock."""

import math

from v4_patterns import polar

# Hang time (ticks), apex (blocks). The carrier and its interaction boxes move
# together. Burrowing instead lowers the visible rig while the carrier walks.
FLIGHT = {
    "MimicLeapingChomp": (8, 1.25),
    "MegaLeapSlam": (8, 2.15),
    "DevilInfernoDive": (10, 3.1),
    "ForsakenShadowPounce": (6, 1.1),
    "MoscoPounceSlam": (8, 2.4),
}
SWEEP = {
    "MimicTongueLash",
    "ChallengerRoyalCleave",
    "GrimgarFrenzyCleave",
    "MorbexSoulHarvest",
    "MarrowBlightCleave",
    "TremorTailQuake",
    "TremorAtomicBreath",
    "MoscoHemolymphSpray",
    "VoidWormCoilCrush",
    "HullbreakerMaelstrom",
    "MegaQuakeCombo",
}
THRUST = {
    "GuardSpearThrust",
    "ChallengerJudgmentThrust",
    "MegaIronCharge",
    "GuardPhalanxWall",
    "ImmortalSoulBite",
    "HullbreakerAbyssalLunge",
    "GrimgarWarlordRampage",
    "DevilHellfireTrident",
}


def posture(move, tick):
    """Add weight shift to the existing skeletal clip. Pitch, yaw, roll, height."""
    t = tick - move.warning
    load = math.sin(math.pi * min(1, tick / move.warning))
    strike = max(0, 1 - abs(t) / 6)
    if move.id in FLIGHT:
        duration, _ = FLIGHT[move.id]
        phase = min(1, max(0, t / duration))
        return (-9 * load + 14 * math.sin(2 * math.pi * phase), 0, 0, -0.14 * load)
    if move.id == "ImmortalBurrowAmbush":
        return (5 * load, 0, 0, -3.5 * max(0, min(1, (t + 6) / 6, (10 - t) / 4)))
    if move.id in SWEEP:
        yaw = -26 * load + 31 * strike
        if move.id in ("GrimgarFrenzyCleave", "MegaQuakeCombo"):
            yaw -= 35 * max(0, 1 - abs(t - 8) / 5)
        if move.id == "TremorAtomicBreath":
            yaw = 14 * max(-1, min(1, (t - 4) / 4)) if t >= 0 else -14 * tick / move.warning
        return (-4 * strike, yaw, 5 * load, 0)
    if move.id in THRUST:
        return (6 * load - 13 * strike, -12 * load, 0, -0.06 * load)
    if move.ultimate:
        return (11 * load - 9 * strike, 0, 0, 0.16 * load)
    if "Beam" in move.id or "Barrage" in move.id or "Potion" in move.id:
        return (8 * load - 5 * strike, 14 * load, 0, 0.06 * load)
    return (-6 * load + 8 * strike, 0, -6 * load, 0.09 * load)


def trajectory(move, aim):
    duration, height = FLIGHT[move.id]
    for tick in range(0, duration + 1, 2):
        u = tick / duration
        yield tick, round(4 * height * u * (1 - u), 3), round(aim * u, 3)


def leap_commands(move, aim, at, call, clear):
    path = list(trajectory(move, aim))
    # Sample the swept volume at half-block intervals. Check the entire path
    # before lift-off and each segment again in case a block changed.
    for (t0, y0, z0), (t, y, z) in zip(path, path[1:]):
        count = math.ceil(2 * math.hypot(y - y0, z - z0))
        guards = []
        for i in range(1, count + 1):
            py, pz = y0 + (y - y0) * i / count, z0 + (z - z0) * i / count
            for x in (-0.36, 0.36):
                for h in (0.1, 1, 1.92):
                    guards.append(f"unless block ^{x} ^{py+h:.3f} ^{pz:.3f} {clear}")
        if t == path[-1][0]:
            guards.append(f"if block ^ ^-0.1 ^{aim} minecraft:air")
        for guard in guards:
            for frame in (0, t):
                yield f"execute if score @s v4.time matches {move.warning+frame} {guard} run return run {call}rest"
        yield at(move.warning + t, f"tp @s ^ ^{y} ^{z} ~ 0")


# One temporary item at a time per casting UID. Positions are local to
# the locked origin, so a thrown item never homes in on a dodging player.
PROPS = {
    "WitchHexPotion": ("splash_potion", 10, 1.15),
    "DevilHellfireTrident": ("trident", 10, 1.5),
    "LuxMeteorStomp": ("magma_block", 12, 2.7),
    "MimicTongueLash": ("red_concrete", 8, 0.3),
}


def prop_path(move, aim):
    item, duration, scale = PROPS[move.id]
    for t in range(0, duration + 1, 2):
        u = t / duration
        x, y, z = 0, 1.5, aim * u
        yaw, pitch = 0, 0
        scales = (scale,) * 3
        if item == "splash_potion":
            y = 1.6 * (1 - u) + 9 * u * (1 - u) + 0.2
            pitch = 360 * u
        elif item == "magma_block":
            y, z = 8 * (1 - u * u) + 0.45, aim
            yaw, pitch = 140 * u, 75 * u
        elif item == "trident":
            y = 1.55 - 0.8 * u
            pitch = 90
        else:
            length = max(0.4, min(5.4, 1 + t * 1.3, 1 + (8 - t) * 2.2))
            yaw = max(-40, min(40, 20 * (t - 4)))
            x, z = polar(length / 2, -yaw)
            y = 0.9
            scales = (scale, 0.22, length)
        yield t, f"^{x:.3f} ^{y:.3f} ^{z:.3f} ~{yaw:.2f} {pitch:.2f}", scales


def prop_init(move, scales):
    item, _, _ = PROPS[move.id]
    display = "thirdperson_righthand" if item == "trident" else "fixed"
    xyz = ",".join(f"{s:.3f}f" for s in scales)
    return (
        'data merge entity @s {teleport_duration:2,item_display:"'
        + display
        + '",item:{id:"minecraft:'
        + item
        + '",count:1},transformation:{translation:[0f,0f,0f],scale:['
        + xyz
        + "],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]}}"
    )


def accents(move, aim, points, at):
    """Visible launch, travel and impact accents. No persistent terrain changes."""
    start = move.warning
    sounds = {
        "WitchHexPotion": "entity.splash_potion.throw",
        "DevilHellfireTrident": "item.trident.throw",
        "LuxMeteorStomp": "entity.blaze.shoot",
        "ForsakenSonicScreech": "entity.warden.sonic_boom",
        "GuardPhalanxWall": "item.shield.block",
        "TremorNuclearMeltdown": "entity.wither.spawn",
        "RedstoneMineField": "block.stone_pressure_plate.click_on",
        "ImmortalBurrowAmbush": "block.gravel.break",
        "HullbreakerMaelstrom": "entity.dolphin.splash",
        "MoscoBloodFrenzy": "entity.ravager.roar",
        "VoidWormRiftCollapse": "block.portal.travel",
        "MegaQuakeCombo": "block.anvil.land",
    }
    sound = sounds.get(move.id, "entity.player.attack.sweep")
    yield at(start, f"playsound minecraft:{sound} hostile @a[distance=..36] ~ ~ ~ 1 0.8")
    if move.id == "MoscoBloodFrenzy":
        yield at(start, "effect give @s minecraft:speed 6 1 true")
    if move.id in (
        "LuxVolcanicEruption",
        "MarrowPestilenceStorm",
        "RedstoneMineField",
        "LuxExtinctionCataclysm",
    ):
        effect = {"MarrowPestilenceStorm": "spore_blossom_air", "RedstoneMineField": "explosion"}.get(
            move.id, "lava"
        )
        for p in points:
            if p.radius < 1.5:
                continue
            for h in ([0.5] if effect == "explosion" else [0.4, 1.35, 2.3]):
                yield at(
                    start + p.delay,
                    f"particle minecraft:{effect} ^{p.x} ^{h} ^{p.z} 0.25 0.28 0.25 0.08 4 normal @a[distance=..36]",
                )
    if move.id in ("MorbexDreadBarrage", "MoscoHemolymphSpray", "DevilHellfireTrident", "VoidWormBeam"):
        particle = {
            "MorbexDreadBarrage": "soul",
            "MoscoHemolymphSpray": "crimson_spore",
            "DevilHellfireTrident": "flame",
        }.get(move.id, "reverse_portal")
        for p in points:
            yield at(
                start + p.delay,
                f"particle minecraft:{particle} ^{p.x} ^1 ^{p.z} 0.12 0.12 0.12 0.03 5 normal @a[distance=..36]",
            )
    if move.id in ("ImmortalBurrowAmbush", "ForsakenShadowPounce", "DevilInfernoDive"):
        for t in range(0, min(p.delay for p in points) + 1, 2):
            yield at(
                start + t,
                "execute at @s run particle minecraft:smoke ~ ~0.6 ~ 0.48 0.36 0.48 0.06 12 normal @a[distance=..36]",
            )
