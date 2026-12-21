"""Local motion and temporary props for the two-tick encounter clock."""

import math

from v4_patterns import polar

# Hang time (ticks), apex (blocks). The carrier and its interaction boxes move
# together. Burrowing instead only moves the carrier at emergence.
FLIGHT = {
    "MimicLeapingChomp": (8, 1.25),
    "MegaLeapSlam": (8, 2.15),
    "DevilInfernoDive": (10, 3.1),
    "ForsakenShadowPounce": (6, 1.1),
    "MoscoPounceSlam": (8, 2.4),
}


def trajectory(move, aim):
    duration, height = FLIGHT[move.id]
    for tick in range(0, duration + 1, 2):
        u = tick / duration
        yield tick, round(4 * height * u * (1 - u), 3), round(aim * u, 3)


def flight_segments(move, aim, clear):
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
        yield t, y, z, guards


def leap_commands(move, aim, at, call, clear):
    for t, y, z, guards in flight_segments(move, aim, clear):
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


def fragments(move, key, at, call, fn, uid):
    """Temporary 3D debris converges on the locked point. Never touch the world blocks."""
    if move.id not in ("VoidWormRiftCollapse", "MagnetronMagneticPull"):
        return
    rift = move.id == "VoidWormRiftCollapse"
    count, duration = (8, 50) if rift else (5, 16)
    for i in range(count):
        tag = f"tm.v4.shard{i}"
        item = ("crying_obsidian" if i % 2 else "amethyst_block") if rift else "iron_block"
        scale = "0.44f,0.26f,1.65f" if rift else "0.35f,0.3f,0.44f"
        fn(
            key + f"/shard_{i}",
            "scoreboard players operation @s tm.boss_uid = #v4 tm.boss_uid",
            "tag @s add tm.dp_part",
            "tag @s add tm.v4.prop",
            f"tag @s add {tag}",
            'data merge entity @s {teleport_duration:2,item_display:"fixed",item:{id:"minecraft:'
            + item
            + '",count:1},transformation:{translation:[0f,0f,0f],scale:['
            + scale
            + "],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]}}",
        )
    for t in range(0, duration, 2):
        u = t / duration
        radius = 2.1 * (1 - max(0, (t - 28) / 22) ** 2) if rift else 5.6 - 5.2 * u * u
        lines = []
        for i in range(count):
            angle = 360 * i / count + (100 * u + 130 * u * u if rift else 45 * u)
            x, z = polar(radius, angle)
            y = (0.32 + 0.22 * math.sin(i * 2 + t * 0.35)) if rift else 0.27 + 1.8 * u * u
            if t == 0:
                lines.append(
                    f"execute positioned ^{x} ^{y:.3f} ^{z} summon minecraft:item_display run {call}{key}/shard_{i}"
                )
            lines.append(
                f"execute as @e[type=item_display,tag=tm.v4.shard{i},distance=..32] {uid} run tp @s ^{x} ^{y:.3f} ^{z} ~{90-angle:.2f} {u*(55 if rift else 270):.2f}"
            )
        fn(key + f"/orbit_{t}", *lines)
        yield at(t, call + key + f"/orbit_{t}")
    yield at(duration, call + "clear_prop")
