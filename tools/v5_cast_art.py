"""Compile the Wave 3/4 editor clips into the existing V5 visual hooks."""

import json
from pathlib import Path

from v5_dev_bosses import TURN, UID
from v5_cast_rigs import AUTHORS
from v5_props import CompiledProp, PropSpec, ROOT


# Retire individual bones when their active motion ends. Shrinking a large
# warning horizontally would draw a second, misleading sweep across the floor.
RETIRE = {
    "ChallengerRoyalCleave": {"border": 20, "edge": 24, "flare": 26, "circlet": 22},
    "ChallengerJudgmentThrust": {"lane": 22, "blade": 26, "hilt": 26, "chip_l": 32, "chip_r": 32},
    "ChallengerScale": {"red": 24, "safe": 28, "cracks": 32},
    "ChallengerDuel": {"outer": 46, "inner": 46, "ropes": 50, "aisle": 52},
    "WitchSummonSisters": {"gate0": 24, "sigil0": 20, "sigil1": 34},
    "WitchHexPotion": {"vial": 28, "stopper": 34, "rune": 28, "spray": 40, "glass": 38},
    "WitchCovenRitual": {"refuge": 26, "pyre": 28, "trine": 32, "wick0": 36, "wick1": 40},
    "WitchMirrorDebt": {"glass0": 32, "mark0": 28, "glass1": 38, "mark1": 34, "thread": 36},
    "GuardSpearThrust": {"lane": 18, "collar": 26, "plume_l": 24, "plume_r": 24, "flash": 22},
    "GuardPhalanxWall": {"orders": 34, "locks": 38, "rampart_l": 42, "rampart_r": 42, "crown": 44},
    "GuardBannerPin": {"cross": 22, "border": 26, "salvo": 34, "swallow": 42, "silk": 44},
    "MimicTongueLash": {"pool0":18,"pool1":18,"muscle":28,"hook_l":28,"hook_r":28},
    "MimicLeapingChomp": {"rack_l":28,"rack_r":28,"latch":26,"chips":36},
    "MimicCoinTrap": {"snares":26,"mint1":32,"mint3":32},
    "MoscoSiphon": {"sights": 32, "lance": 36, "barb_l": 36, "barb_r": 36, "return": 52, "valve": 58},
    "MoscoRotor": {"calm": 46, "shear": 46, "port": 52, "starboard": 52, "draft": 50, "wake": 52},
    "MoscoLarva": {"egg0": 30, "silk0": 34, "egg1": 40, "silk1": 44, "egg2": 50, "silk2": 54},
    "MoscoBloodFrenzy": {"fang0": 38, "fang1": 52, "pulse0": 44, "pulse1": 58, "razor0": 40, "razor1": 54},
    "MoscoHemolymphSpray": {"fan0": 22, "fan1": 28, "fan2": 34, "fan3": 40, "bolus": 38, "jet": 40},
    "MoscoPounceSlam": {"haven": 34, "perimeter": 34, "mantle": 36, "crest": 36, "ballast": 38},
    "ForsakenBurial": {"fault": 34, "ribs": 40, "knuckles": 46, "seams": 46, "hand": 58},
    "ForsakenBell": {"rim": 30, "chime": 36, "pendulum": 40},
    "ForsakenEcho": {"blue": 24, "gold": 34, "outward": 24, "ricochet": 34},
    "ForsakenAbyssalDarkness": {"veil": 38, "spires": 50, "rift": 62, "refuge": 64, "crown": 68},
    "ForsakenSonicScreech": {"edge": 22, "crest": 26, "wake": 26, "breath": 22},
    "ForsakenShadowPounce": {"eye": 24, "teeth": 28, "rake": 30, "slate_left": 40, "slate_right": 42},
}


def compile_cast(boss, move):
    source = ROOT / "models/vfx" / boss
    model = json.loads((source / f"{move.key}.bbmodel").read_bytes())
    (clip,) = model["animations"]
    ticks = round(clip["length"] * 20)
    assert clip["name"] == move.key and move.contact_t <= ticks <= move.total_t and ticks % 2 == 0
    return CompiledProp(
        PropSpec(move.key, 1, ticks),
        source,
        boss_subdir=boss,
        atlas_name="v5_" + (move.key if move.id in AUTHORS else boss),
    )


def emit_cast_art(boss, moves, assets: Path, fn, call):
    owner = f"tm.v5.art.{boss}"
    selection = f"as @e[type=item_display,tag={owner},distance=..64]"
    # A manual force/recast can bypass rest. Remove only this caster's older displays.
    fn("art/reset", f"execute {selection} {UID} run kill @s")
    atlases = {}
    for move in moves:
        prop = compile_cast(boss, move)
        atlas = atlases.setdefault(prop.atlas_name, prop.texture.tobytes())
        assert prop.texture.tobytes() == atlas, (boss, move.id, "atlas mismatch")
        prop.export(assets)
        prefix = f"hook/{move.key}/"
        tag = "tm.v5.cast." + move.key
        begin = [call + "art/reset"]
        current = {}
        for bone, matrix, _ in prop.pose(0):
            current[bone] = matrix
            part = tag + "." + bone
            key = f"trip_monogatari:vfx/{boss}/{move.key}/{bone}"
            # execute summon binds exactly the new entity, including concurrent
            # casts at the same coordinates. Freeze yaw to the attack's local axes.
            begin.append(f"execute summon minecraft:item_display run {call}{prefix}bind_{bone}")
            fn(
                prefix + "bind_" + bone,
                'data merge entity @s {Tags:["tm.dp_part","'
                + owner
                + '","'
                + tag
                + '","'
                + part
                + '"],item:{id:"minecraft:flint",count:1,components:{"minecraft:item_model":"'
                + key
                + '"}},item_display:"fixed",brightness:{sky:15,block:13},interpolation_duration:2,'
                + "transformation:"
                + matrix
                + "}",
                "scoreboard players operation @s tm.boss_uid = #v5 tm.boss_uid",
                "scoreboard players operation @s v5.turn = #v5 v5.turn",
                "tp @s ~ ~ ~ ~ 0",
            )
        fn(prefix + "begin", *begin)
        fn(prefix + "clear", f"execute as @e[type=item_display,tag={tag},distance=..64] {TURN} run kill @s")
        frames = []
        for t in range(0, prop.spec.ticks, 2):
            lines = []
            for bone, matrix, _ in prop.pose(t + 2):
                end = RETIRE.get(move.id, {}).get(bone)
                if end is not None and t >= end:
                    if t == end:
                        lines.append(
                            f"execute as @e[type=item_display,tag={tag}.{bone},distance=..64] {TURN} run kill @s"
                        )
                    continue
                if current[bone] == matrix:
                    continue
                current[bone] = matrix
                lines.append(
                    f"execute as @e[type=item_display,tag={tag}.{bone},distance=..64] {TURN} "
                    "run data merge entity @s {start_interpolation:0,transformation:" + matrix + "}"
                )
            if lines:
                fn(prefix + str(t), *lines)
                frames.append(f"execute if score #pt v5.time matches {t} run {call}{prefix}{t}")
        frames.append(f"execute if score #pt v5.time matches {prop.spec.ticks} run {call}{prefix}clear")
        fn(prefix + "tick", *frames)
