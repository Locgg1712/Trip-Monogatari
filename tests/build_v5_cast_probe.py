"""Build console-only smoke tests for a disposable, empty Paper world.
Run cast_qa:props and cast_qa:hits at a loaded position. Never ship this zip.
"""

from pathlib import Path
from zipfile import ZipFile
import json, re, sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from v5_cast_art import RETIRE
from v5_ai import ALL_V5_MOVES, WAVE3_BOSS_IDS, WAVE4_BOSS_IDS

dp = ROOT / "out/boss_v5_dev"


def mosco_probes(core, qa, root):
    """Replay packaged damage branches in isolation, substituting tagged cows for players."""
    base = "data/trip_monogatari/function/dp_boss/v5/warped_mosco/"
    cases = [
        # Targets are placed at the height used by each distance guard.
        (
            "moscopounceslam",
            (24, 30),
            [(0, 0.5, 5, 0), (2, 0.5, 5, 9), (4, 0.5, 5, 9), (5.4, 0.5, 5, 9), (5.6, 0.5, 5, 0)],
            0,
        ),
        (
            "moscohemolymphspray",
            (18, 24, 30, 36),
            [
                (-3.86, 1, 4.6, 7),
                (-1.45, 1, 5.82, 7),
                (0, 1, 5.82, 7),
                (1.45, 1, 5.82, 7),
                (3.86, 1, 4.6, 7),
                (0, 1, 1, 0),
            ],
            0,
        ),
        ("moscolarva", (22, 32, 42), [(-3, 1, 6, 7), (0, 1, 8, 7), (3, 1, 10, 7), (0, 1, 6, 0)], 0),
        (
            "moscorotor",
            (24, 28, 32, 36, 40, 44),
            [(0, 0, 1, 0), (0, 0, 3, 8), (0, 0, 5.1, 8), (0, 0, 5.3, 0)],
            0,
        ),
        ("moscobloodfrenzy", (32, 46), [(0, 1, 6, 0)], 0),
        ("moscobloodfrenzy", (32, 46), [(3, 1, 6, 11)], 2),
        ("moscobloodfrenzy", (32, 46), [(-3, 1, 6, 11), (3, 1, 6, 11)], 2),
    ]
    attacker = "@n[type=ravager,tag=qa.mosco]"
    lines = [
        "scoreboard players set #mosco v5.hits 0",
        'summon ravager ~ ~ ~ {NoAI:1b,Silent:1b,Tags:["qa.mosco","tm.v5.casting.warped_mosco"]}',
    ]
    for i, (move, ticks, targets, heal) in enumerate(cases):
        cast = core.read(base + move + "/cast.mcfunction").decode().splitlines()
        commands = [
            s.replace("@a[gamemode=survival,", "@e[type=cow,tag=qa.mosco_target,")
            for s in cast
            if any(
                term in s
                for term in (
                    "#before v5.hits",
                    "dmg set value",
                    "/hit_apply ",
                    "/recover",
                    "minecraft:slowness",
                )
            )
        ]
        assert all("@a[" not in s for s in commands) and len(commands) >= len(ticks) * 2
        qa.writestr(root + f"mosco/case{i}.mcfunction", "\n".join(commands) + "\n")
        lines += [
            f"scoreboard players set {attacker} v5.hits 0",
            f"data modify entity {attacker} Health set value 60.5f",
            f"data merge storage trip_monogatari:v5_hit_warped_mosco {{uid:81234,turn:{i+1}}}",
        ]
        for j, (x, y, z, _) in enumerate(targets):
            lines += [
                f'execute positioned ^{x} ^{y} ^{z} run summon cow ~ ~ ~ {{NoAI:1b,Silent:1b,Tags:["qa.mosco_target","qa.mc{i}_{j}"]}}',
                f"attribute @n[type=cow,tag=qa.mc{i}_{j}] minecraft:max_health base set 40",
                f"data modify entity @n[type=cow,tag=qa.mc{i}_{j}] Health set value 40f",
            ]
        for t in ticks:
            lines += [
                f"scoreboard players set {attacker} v5.time {t}",
                f"execute as {attacker} run function cast_qa:mosco/case{i}",
            ]
        for j, (_, _, _, dmg) in enumerate(targets):
            lines += [
                f"execute store result score #hp v5.hits run data get entity @n[type=cow,tag=qa.mc{i}_{j}] Health 10",
                f"execute unless score #hp v5.hits matches {400-dmg*10} run say FAIL_{i}_{j}",
            ]
        guards = " ".join(
            f"if entity @n[type=cow,tag=qa.mc{i}_{j},nbt={{Health:{40-dmg}.0f}}]"
            for j, (*_, dmg) in enumerate(targets)
        )
        if move == "moscolarva":
            for j, (*_, dmg) in enumerate(targets):
                guards += f' {"if" if dmg else "unless"} data entity @n[type=cow,tag=qa.mc{i}_{j}] active_effects[{{id:"minecraft:slowness",amplifier:1b}}]'
        lines += [
            f"execute store result score #health v5.hits run data get entity {attacker} Health 10",
            f"execute {guards} if score #health v5.hits matches {605+10*heal} if score {attacker} v5.hits matches {sum(dmg>0 for *_,dmg in targets)} run scoreboard players add #mosco v5.hits 1",
            "kill @e[type=cow,tag=qa.mosco_target,distance=..16]",
        ]
    lines += [f"kill {attacker}", "scoreboard players get #mosco v5.hits"]
    qa.writestr(root + "mosco.mcfunction", "\n".join(lines) + "\n")


def siphon_probes(core, qa, root):
    """Use a block of empty air in the disposable arena for the pillar cases."""
    base = "data/trip_monogatari/function/dp_boss/v5/warped_mosco/moscosiphon/"
    call = "trip_monogatari:dp_boss/v5/warped_mosco/moscosiphon/"
    # Keep the production ray, damage, break and recovery functions. Only
    # the selection of living targets and the clock are supplied by the test.
    for key in ("latch", "check", "cast"):
        src = core.read(base + key + ".mcfunction").decode().splitlines()
        if key == "cast":
            src = [
                s
                for s in src
                if any(
                    x in s
                    for x in (
                        "/attempt",
                        "/check ",
                        "/latch ",
                        "/sip",
                        "dmg set value",
                        "remove tm.v5.draining",
                    )
                )
            ]
        body = "\n".join(src)
        for name in ("latch", "check"):
            body = body.replace(call + name, "cast_qa:siphon/" + name)
        body = body.replace("@a[gamemode=survival,", "@e[type=cow,tag=qa.tether,").replace(
            "@a[tag=tm.v5.hit.", "@e[type=cow,tag=qa.tether,tag=tm.v5.hit."
        )
        assert "@a[" not in body
        qa.writestr(root + "siphon/" + key + ".mcfunction", body + "\n")
    attacker = "@n[type=ravager,tag=qa.siphon]"
    lines = [
        "execute unless block ^ ^1 ^2 air run return 0",
        "scoreboard players set #siphon v5.hits 0",
        'summon ravager ~ ~ ~ {Tags:["qa.siphon","tm.v5.casting.warped_mosco"],NoAI:1b,Silent:1b}',
    ]
    for i, (case, heal, hits) in enumerate(
        [("hold", 3, 1), ("miss", 0, 0), ("out", 0, 1), ("barrier", 1, 1), ("occluded", 0, 0), ("pair", 0, 2)]
    ):
        lines.extend(
            [
                f"scoreboard players set {attacker} v5.hits 0",
                f"data modify entity {attacker} Health set value 60.5f",
                f"data merge storage trip_monogatari:v5_hit_warped_mosco {{uid:81234,turn:{100+i}}}",
            ]
        )
        for j, z in enumerate((1 if case == "miss" else 4, 7 if case == "pair" else 1)):
            lines += [
                f'execute positioned ^ ^ ^{z} run summon cow ~ ~ ~ {{NoAI:1b,Silent:1b,Tags:["qa.tether","qa.t{i}_{j}"]}}',
                f"attribute @n[type=cow,tag=qa.t{i}_{j}] minecraft:max_health base set 40",
                f"data modify entity @n[type=cow,tag=qa.t{i}_{j}] Health set value 40f",
            ]
        for t in range(28, 54, 2):
            if (case == "barrier" and t == 38) or (case == "occluded" and t == 28):
                lines.append("setblock ^ ^1 ^2 minecraft:stone keep")
            if (case == "barrier" and t == 40) or (case == "occluded" and t == 30):
                lines.append("setblock ^ ^1 ^2 minecraft:air")
            if case in ("out", "pair") and t in (32, 38):
                lines.append(f"tp @n[type=cow,tag=qa.t{i}_0] ^ ^ ^{9 if t==32 else 4}")
            lines += [
                f"scoreboard players set {attacker} v5.time {t}",
                f"execute as {attacker} run function cast_qa:siphon/cast",
            ]
        lines.extend(
            [
                f"execute store result score #health v5.hits run data get entity {attacker} Health 10",
                f"execute if score #health v5.hits matches {605+10*heal} if score {attacker} v5.hits matches {hits} run scoreboard players add #siphon v5.hits 1",
                f"execute unless score #health v5.hits matches {605+10*heal} run say FAIL_HEAL_{case}",
                f"execute unless score {attacker} v5.hits matches {hits} run say FAIL_HITS_{case}",
                "kill @e[type=cow,tag=qa.tether,distance=..16]",
            ]
        )
    lines += [f"kill {attacker}", "scoreboard players get #siphon v5.hits"]
    qa.writestr(root + "siphon.mcfunction", "\n".join(lines) + "\n")


def mimic_probes(core, qa, root):
    """Run the packaged contact logic over a removable floor in the empty QA world."""
    folder = "data/trip_monogatari/function/dp_boss/v5/mimic/"
    call = "trip_monogatari:dp_boss/v5/mimic/"

    def read(path):
        return core.read(folder + path + ".mcfunction").decode().splitlines()

    for path in ("mimictonguelash/cast", "mimicleapingchomp/cast", "mimiccointrap/bite"):
        shots = [
            s.replace("@a[gamemode=survival,", "@e[type=cow,tag=qa.mimic_target,")
            for s in read(path)
            if any(
                token in s for token in ("dmg set value", "/attempt", "/hit_apply ", "v5.rec_t", "tm.v4.open")
            )
        ]
        assert len(shots) >= 2 and all("@a[" not in s for s in shots)
        qa.writestr(root + "mimic/" + path + ".mcfunction", "\n".join(shots) + "\n")
    qa.writestr(
        root + "mimic.mcfunction",
        "execute align xyz positioned ~0.5 ~6 ~0.5 rotated 90 0 run function cast_qa:mimic/suite\n",
    )
    attacker = "@n[type=zombie,tag=qa.mimic]"
    lines = [
        "scoreboard players set #mimic v5.hits 0",
        "scoreboard players set #v5 tm.boss_uid 81235",
        "scoreboard players set #v5 v5.turn 8",
        *[f"execute unless block ^ ^{y} ^{z} air run return 0" for y, z in ((-1, 1), (-1, 4), (1, 2), (0, 2))],
        'summon zombie ~ ~ ~ {NoAI:1b,Silent:1b,Tags:["qa.mimic","tm.v5.casting.mimic"]}',
        "setblock ^ ^-1 ^1 stone keep",
        "setblock ^ ^-1 ^4 stone keep",
    ]
    for i, (case, targets) in enumerate(
        [
            ("front", [(0, 3, 7, 1.5), (0, 6, 7, 4.5)]),
            ("sides", [(3, 0, 0, 0), (-3, 0, 0, 0), (0, -4, 0, -4), (0, 4.5, 0, 4.5)]),
            ("wall", [(0, 3, 0, 3), (0, 6, 0, 6)]),
            ("step", [(0, 3, 7, 3)]),
            ("pit", [(0, 6, 7, 6)]),
            ("chomp", [(0, 4, 9, 4), (2.1, 4, 0, 4)]),
            ("miss", [(0, 1, 0, 1)]),
            (
                "coins",
                [(-2.5, 5, 6, 5), (2.5, 5, 6, 5), (0, 3.8, 0, 3.8), (-4, 3.25, 0, 3.25), (4, 3.8, 0, 3.8)],
            ),
        ]
    ):
        lines += [
            f"scoreboard players set {attacker} v5.hits 0",
            f"scoreboard players set {attacker} v5.rec_t 0",
            f"data merge storage trip_monogatari:v5_hit_mimic {{uid:81235,turn:{i+1}}}",
        ]
        for j, (x, z, _, _) in enumerate(targets):
            lines.append(
                f'execute positioned ^{x} ^ ^{z} run summon cow ~ ~ ~ {{NoAI:1b,Silent:1b,Tags:["qa.mimic_target","qa.mi{i}_{j}"]}}'
            )
        if case in ("chomp", "miss"):
            for t in (24, 26):
                lines.extend(
                    [
                        f"scoreboard players set {attacker} v5.time {t}",
                        f"execute as {attacker} run function cast_qa:mimic/mimicleapingchomp/cast",
                    ]
                )
            lines.append(
                f"execute unless score {attacker} v5.rec_t matches {24 if case=='miss' else 0} run say FAIL_REC_{case}"
            )
        elif case == "coins":
            lines.extend(s for s in read("mimiccointrap/begin") if "summon minecraft:marker" in s)
            for t in (22, 26):
                lines.append(f"scoreboard players set {attacker} v5.time {t}")
                for command in read("mimiccointrap/cast"):
                    if "coin_live" in command and "particle" not in command:
                        cast = command.replace(call + "mimiccointrap/bite", "cast_qa:mimic/mimiccointrap/bite")
                        lines.append(f"execute as {attacker} run {cast}")
            lines.append(
                "execute if entity @e[type=marker,tag=tm.v5.coin_live,distance=..8] run say FAIL_COINS"
            )
        else:
            obstacle = {"wall": "^ ^1 ^2", "step": "^ ^ ^2"}.get(case)
            if obstacle:
                lines.append(f"setblock {obstacle} stone keep")
            if case == "pit":
                lines.append("setblock ^ ^-1 ^4 air")
            lines += [
                f"scoreboard players set {attacker} v5.time 16",
                f"execute as {attacker} run function cast_qa:mimic/mimictonguelash/cast",
            ]
            if obstacle:
                lines.append(f"setblock {obstacle} air")
        lines.append("scoreboard players set #ok v5.hits 1")
        for j, (x, _, dmg, end) in enumerate(targets):
            guard = f"positioned ^{x} ^ ^{end} unless entity @e[type=cow,tag=qa.mi{i}_{j},distance=..0.06,nbt={{Health:{10-dmg}.0f}}]"
            lines.extend(
                [
                    f"execute {guard} run say FAIL_MIMIC_{case}_{j}",
                    f"execute {guard} run scoreboard players set #ok v5.hits 0",
                ]
            )
        lines += [
            f"execute if score #ok v5.hits matches 1 if score {attacker} v5.hits matches {sum(dmg>0 for _,_,dmg,_ in targets)} run scoreboard players add #mimic v5.hits 1",
            "kill @e[type=cow,tag=qa.mimic_target,distance=..12]",
        ]
    lines += ["setblock ^ ^-1 ^1 air", f"kill {attacker}", "scoreboard players get #mimic v5.hits"]
    qa.writestr(root + "mimic/suite.mcfunction", "\n".join(lines) + "\n")


def guard_probes(core, qa, root):
    """Replay exported Guard contacts. Only the survival-player selector changes."""
    folder = "data/trip_monogatari/function/dp_boss/v5/royal_guard/"
    spear = "guardspearthrust/strike"
    wall = [f"guardphalanxwall/front_{i}" for i in (20, 26, 32)]
    banner = "guardbannerpin/return_wave"
    for path in [spear, *wall, banner]:
        body = (
            core.read(folder + path + ".mcfunction")
            .decode()
            .replace("@a[gamemode=survival,", "@e[type=cow,tag=qa.guard_target,")
        )
        assert "@a[" not in body and "/hit_apply" in body
        qa.writestr(root + "guard/" + path + ".mcfunction", body)
    qa.writestr(
        root + "guard.mcfunction",
        "execute align xyz positioned ~0.5 ~7 ~0.5 rotated 90 0 run function cast_qa:guard/suite\n",
    )
    attacker = "@n[type=vindicator,tag=qa.guard]"
    # Small temporary landing pads above the arena at z=3,4,5,6.
    clear = ["^ ^-1 ^3", "^ ^-1 ^4", "^ ^-1 ^5", "^ ^-1 ^6", "^ ^1 ^3"]
    lines = [
        "scoreboard players set #guard v5.hits 0",
        *[f"execute unless block {pos} air run return 0" for pos in clear],
        'summon vindicator ~ ~ ~ {NoAI:1b,Silent:1b,Tags:["qa.guard","tm.v5.casting.royal_guard"]}',
        *[f"setblock {pos} stone keep" for pos in clear[:4]],
    ]
    # Left, forward, expected damage, final forward, target yaw.
    for i, (name, shots, targets) in enumerate(
        [
            ("shaft", [spear], [(0, 1.5, 8, 1.5, 0), (0, 3.75, 8, 3.75, 0), (0, 5, 8, 5, 0)]),
            ("dodge", [spear], [(0.8, 3, 0, 3, 0), (0, -1, 0, -1, 0), (0, 6, 0, 6, 0)]),
            ("face", wall[:1], [(0, 2, 6, 3, -90)]),
            ("flee", wall[:1], [(0, 2, 6, 3, 90)]),
            ("side", wall[:1], [(0, 2, 6, 3, 0), (2.6, 2, 0, 2, 0), (0, -0.2, 0, -0.2, 0)]),
            ("jam", wall[:1], [(0, 2, 6, 2, 90)]),
            ("advance", wall, [(0, 2.5, 6, 5.5, 0)]),
            ("late", wall, [(0, 5, 6, 6, 0)]),
            (
                "wedge",
                [banner],
                [(1.8, 1.5, 8, 1.5, 0), (-1.8, 1.5, 8, 1.5, 0), (0, 3.1, 8, 3.1, 0), (0, 5, 8, 5, 0)],
            ),
            ("shelter", [banner], [(0, 6.05, 0, 6.05, 0), (1.8, 5, 0, 5, 0), (-2.8, 1.5, 0, 1.5, 0)]),
            ("ledge", wall[:1], [(0, 2, 6, 2, 0)]),
        ]
    ):
        lines.extend(
            [
                f"scoreboard players set {attacker} v5.hits 0",
                f"data merge storage trip_monogatari:v5_hit_royal_guard {{uid:81236,turn:{i+1}}}",
            ]
        )
        if name == "jam":
            lines.append("setblock ^ ^1 ^3 stone keep")
        if name == "ledge":
            lines.append("setblock ^ ^-1 ^3 air")
        for j, (x, z, _, _, yaw) in enumerate(targets):
            lines.append(
                f'execute positioned ^{x} ^ ^{z} run summon cow ~ ~ ~ {{Rotation:[{yaw}f,0f],NoAI:1b,Silent:1b,Tags:["qa.guard_target","qa.guard{i}_{j}"]}}'
            )
        for path in shots:
            lines.append(f"execute as {attacker} run function cast_qa:guard/{path}")
        lines.append("scoreboard players set #ok v5.hits 1")
        for j, (x, _, dmg, end, _) in enumerate(targets):
            cond = f"positioned ^{x} ^ ^{end} unless entity @e[type=cow,tag=qa.guard{i}_{j},tag=!tm.v5.guard_contact,distance=..0.06,nbt={{Health:{10-dmg}.0f}}]"
            lines.extend(
                [
                    f"execute {cond} run say FAIL_GUARD_{name}_{j}",
                    f"execute {cond} run scoreboard players set #ok v5.hits 0",
                ]
            )
        lines.extend(
            [
                f"execute if score #ok v5.hits matches 1 if score {attacker} v5.hits matches {sum(dmg>0 for _,_,dmg,_,_ in targets)} run scoreboard players add #guard v5.hits 1",
                "kill @e[type=cow,tag=qa.guard_target,distance=..12]",
            ]
        )
        if name == "jam":
            lines.append("setblock ^ ^1 ^3 air")
    lines.extend(
        [
            *[f"setblock {pos} air" for pos in clear[1:4]],
            f"kill {attacker}",
            "scoreboard players get #guard v5.hits",
        ]
    )
    qa.writestr(root + "guard/suite.mcfunction", "\n".join(lines) + "\n")


def coven_probes(core, qa, root):
    """Test the real contact commands on fresh targets, including both mirror ticks."""
    folder = "data/trip_monogatari/function/dp_boss/v5/witch_kaidaia/"
    target = "@e[type=cow,tag=qa.coven_target,"
    caster = "@n[type=witch,tag=qa.coven]"
    for key in ("witchhexpotion", "witchcovenritual", "witchmirrordebt"):
        cast = core.read(folder + key + "/cast.mcfunction").decode().splitlines()
        contacts = [
            line.replace("@a[gamemode=survival,", target)
            for line in cast
            if any(s in line for s in ("dmg set value", "/hit_apply ", "minecraft:poison "))
        ]
        assert contacts and not any("@a[" in line for line in contacts)
        qa.writestr(root + "coven/" + key + ".mcfunction", "\n".join(contacts) + "\n")
    qa.writestr(
        root + "coven.mcfunction", "execute positioned ~ ~10 ~ rotated 90 0 run function cast_qa:coven/suite\n"
    )
    lines = [
        "scoreboard players set #coven v5.hits 0",
        'summon witch ~ ~ ~ {NoAI:1b,Silent:1b,Tags:["qa.coven","tm.v5.casting.witch_kaidaia"]}',
    ]
    # Feet at the caster's elevation. Points either side of the ground
    # cross-sections distinguish the 3-D spheres from XZ-only disks.
    for turn, (key, ticks, samples) in enumerate(
        [
            ("witchhexpotion", [26], [(0, 6), (2.17, 6), (2.20, 0)]),
            ("witchcovenritual", [24], [(0, 0), (1.72, 0), (1.74, 8), (-4.69, 8), (4.71, 0)]),
            ("witchmirrordebt", [26, 32], [(-1.48, 7), (1, 7), (3.48, 7), (3.51, 0)]),
        ],
        1,
    ):
        lines.extend(
            [
                f"data merge storage trip_monogatari:v5_hit_witch_kaidaia {{uid:81237,turn:{turn}}}",
                f"scoreboard players set {caster} v5.hits 0",
            ]
        )
        for i, (x, _) in enumerate(samples):
            lines.append(
                f'summon cow ^{x} ^ ^6 {{NoAI:1b,Silent:1b,Tags:["qa.coven_target","qa.coven{turn}_{i}"]}}'
            )
        for t in ticks:
            lines.extend(
                [
                    f"scoreboard players set {caster} v5.time {t}",
                    f"execute as {caster} run function cast_qa:coven/{key}",
                ]
            )
        for i, (_, dmg) in enumerate(samples):
            poison = 'nbt={active_effects:[{id:"minecraft:poison",duration:40}]}'
            check = poison if turn == 1 and dmg else poison.replace("nbt=", "nbt=!")
            cond = f"if entity {target}tag=qa.coven{turn}_{i},nbt={{Health:{10-dmg}.0f}},{check}]"
            lines.extend(
                [
                    f"execute {cond} run scoreboard players add #coven v5.hits 1",
                    f"execute {cond.replace('if entity','unless entity')} run say FAIL_COVEN_{key}_{i}",
                ]
            )
        expected = sum(dmg > 0 for _, dmg in samples)
        lines.append(
            f"execute unless score {caster} v5.hits matches {expected} run say FAIL_COVEN_COUNT_{turn}"
        )
        lines.append("kill @e[type=cow,tag=qa.coven_target,distance=..12]")
    lines.append(f"kill {caster}")
    qa.writestr(root + "coven/suite.mcfunction", "\n".join(lines) + "\n")


def challenger_probes(core, qa, root):
    """Exercise the exported front arc, blocked fencing strip, pans and shrinking court."""
    folder = "data/trip_monogatari/function/dp_boss/v5/fair_challenger/"
    target = "@e[type=cow,tag=qa.duelist,"
    for name in ("challengerroyalcleave", "challengerjudgmentthrust", "challengerscale", "challengerduel"):
        path = name + ("/cast" if name == "challengerduel" else "/strike")
        body = core.read(folder + path + ".mcfunction").decode()
        if name == "challengerduel":
            body = (
                "\n".join(
                    line
                    for line in body.splitlines()
                    if any(
                        k in line
                        for k in ("/mark_gap", "dmg set value", "/contact with storage", "remove tm.v5.in_gap.")
                    )
                )
                + "\n"
            )
        body = body.replace("@a[gamemode=survival,", target).replace(
            "@a[tag=tm.v5.in_gap.", target + "tag=tm.v5.in_gap."
        )
        assert target in body and "@a[gamemode" not in body
        qa.writestr(root + "challenger/" + name + ".mcfunction", body)
    qa.writestr(
        root + "challenger.mcfunction",
        "execute align xyz positioned ~0.5 ~14 ~0.5 rotated 90 0 run function cast_qa:challenger/suite\n",
    )
    caster = "@n[type=vindicator,tag=qa.referee]"
    # Only temporary blocks in empty space. Keep the gap off the landing pads.
    pads = ["^ ^-1 ^1", "^ ^-1 ^2", "^4 ^-1 ^", "^3 ^-1 ^", "^2 ^-1 ^"]
    wall = "^ ^1 ^3"
    lines = [
        "scoreboard players set #court v5.hits 0",
        *[f"execute unless block {pos} air run return 0" for pos in pads + [wall]],
        *[f"setblock {pos} stone keep" for pos in pads],
        'summon vindicator ~ ~ ~ {Silent:1b,NoAI:1b,Tags:["qa.referee","tm.v5.casting.fair_challenger"]}',
    ]
    # local left, forward, HP lost, optional final left after a pull
    for turn, (name, key, yaw, cases) in enumerate(
        [
            (
                "arc",
                "royalcleave",
                90,
                [(0, 4.48, 8), (0, 4.53, 0), (0, -0.3, 0), (-2, 1, 8), (2, 1, 8), (2, 0.86, 0), (-2, 0.86, 0)],
            ),
            ("diagonal", "royalcleave", 37, [(2.14, 1, 8), (2.16, 1, 0), (-1, -1, 0)]),
            (
                "strip",
                "judgmentthrust",
                90,
                [
                    (0, 0.1, 9),
                    (0.74, 3, 9),
                    (-0.74, 4.5, 9),
                    (0.76, 1, 0),
                    (-0.76, 4, 0),
                    (0, 5.98, 9),
                    (0, 6.02, 0),
                ],
            ),
            ("wall", "judgmentthrust", 90, [(0, 2, 9), (0, 3.8, 0), (0, 5, 0)]),
            ("ledge", "judgmentthrust", 90, [(0, 4.5, 9)]),
            (
                "pan",
                "scale",
                37,
                [(-3, 5, 7), (-4.49, 6.49, 7), (-1.51, 3.51, 7), (-1.49, 5, 0), (-3, 6.51, 0), (3, 5, 0)],
            ),
            (
                "ring",
                "duel",
                90,
                [
                    (1.48, 4, 0),
                    (-1.48, 4, 0),
                    (1.52, 4, 8),
                    (-1.52, 4, 8),
                    (0, -4, 8),
                    (0, 1.6, 0),
                    (5, 0, 8, 4),
                    (3.5, 0, 8, 2.5),
                    (2.4, 0, 8),
                    (0, 6, 0),
                ],
            ),
        ],
        1,
    ):
        lines.extend(
            [
                f"tp {caster} ~ ~ ~ {yaw} 0",
                f"scoreboard players set {caster} v5.hits 0",
                f"data merge storage trip_monogatari:v5_hit_fair_challenger {{uid:81238,turn:{turn}}}",
            ]
        )
        if name == "wall":
            lines.append(f"setblock {wall} stone keep")
        if name == "ledge":
            lines.append(f"setblock {pads[1]} air")
        for i, (x, z, *_) in enumerate(cases):
            lines.append(
                f'execute rotated {yaw} 0 run summon cow ^{x} ^ ^{z} {{Silent:1b,NoAI:1b,Tags:["qa.duelist","qa.fc{turn}_{i}"]}}'
            )
        for tick in [28, 36, 44] if key == "duel" else [0]:
            lines.extend(
                [
                    f"scoreboard players set {caster} v5.time {tick}",
                    f"execute rotated {yaw} 0 as {caster} run function cast_qa:challenger/challenger{key}",
                ]
            )
        for i, (x, z, dmg, *end) in enumerate(cases):
            cond = f"rotated {yaw} 0"
            if end:
                cond += f" positioned ^{end[0]} ^ ^{z}"
            sel = (
                f"{target}tag=qa.fc{turn}_{i},tag=!tm.v5.in_gap.fair_challenger,nbt={{Health:{10-dmg}.0f}}"
                + (",distance=..0.05" if end else "")
                + "]"
            )
            lines.extend(
                [
                    f"execute {cond} if entity {sel} run scoreboard players add #court v5.hits 1",
                    f"execute {cond} unless entity {sel} run say FAIL_COURT_{name}_{i}",
                ]
            )
        count = sum(case[2] > 0 for case in cases)
        lines.append(f"execute unless score {caster} v5.hits matches {count} run say FAIL_COURT_COUNT_{name}")
        if key == "judgmentthrust":
            step = 0 if name == "ledge" else 2
            lines.append(
                f"execute positioned ^ ^ ^{step} unless entity @e[type=vindicator,tag=qa.referee,distance=..0.04] run say FAIL_COURT_STEP_{name}"
            )
        lines.append("kill @e[type=cow,tag=qa.duelist,distance=..12]")
        if name == "wall":
            lines.append(f"setblock {wall} air")
    lines.extend([f"kill {caster}", *[f"setblock {pos} air" for pos in pads]])
    qa.writestr(root + "challenger/suite.mcfunction", "\n".join(lines) + "\n")


def build():
    with ZipFile(dp / "zzzz_trip_monogatari_26_3.zip") as core, ZipFile(dp / "art_qa.zip", "w") as qa:
        qa.writestr("pack.mcmeta", core.read("pack.mcmeta"))
        root = "data/cast_qa/function/"
        setup = [
            "scoreboard players set #v5 tm.boss_uid 912345",
            "scoreboard players set #v5 v5.turn 37",
            "scoreboard players set #passed v5.hits 0",
            "scoreboard players set #clean v5.hits 0",
            "scoreboard players set #contact v5.hits 0",
        ]
        count = 0
        for b in (*WAVE3_BOSS_IDS, *WAVE4_BOSS_IDS):
            for m in ALL_V5_MOVES[b]:
                spec = json.loads((ROOT / f"models/vfx/{b}/{m.key}.bbmodel").read_bytes())
                t = max(2, m.contact_t)
                path = f"function trip_monogatari:dp_boss/v5/{b}/hook/{m.key}/"
                tag = f"tag=tm.v5.cast.{m.key}"
                sel = f"@e[type=item_display,{tag},distance=..2]"
                count += len(spec["groups"])
                setup.extend(
                    [
                        path + "begin",
                        "scoreboard players set #v5 v5.turn 38",
                        path + "clear",
                        "scoreboard players set #v5 v5.turn 37",
                        f'execute as {sel} if score @s tm.boss_uid matches 912345 if score @s v5.turn matches 37 if data entity @s item.components."minecraft:item_model" run scoreboard players add #passed v5.hits 1',
                        # Some cues finish before impact. Count every item above at
                        # spawn, then step the actual timeline and check its survivors.
                        *[line for tick in range(0, t, 2) for line in (
                            f"scoreboard players set #pt v5.time {tick}", path + "tick"
                        )],
                        *[
                            f"execute {'unless' if RETIRE.get(m.id, {}).get(g['name'], t) < t else 'if'} entity "
                            f"@e[type=item_display,{tag}.{g['name']},distance=..2] run scoreboard players add #contact v5.hits 1"
                            for g in spec["groups"]
                        ],
                        path + "clear",
                        f"execute unless entity {sel} run scoreboard players add #clean v5.hits 1",
                    ]
                )
        setup += ["scoreboard players get #passed v5.hits", "scoreboard players get #clean v5.hits", "scoreboard players get #contact v5.hits"]
        qa.writestr(root + "props.mcfunction", "\n".join(setup) + "\n")
        print("expected displays", count)
        lines = ["scoreboard players set #damage v5.hits 0", "scoreboard players set #once v5.hits 0"]
        hits = sorted(n for n in core.namelist() if n.endswith("/hit_apply.mcfunction") and "/dp_boss/v5/" in n)
        for j, n in enumerate(hits):
            text = core.read(n).decode()
            mob, cast = re.search(r"type=minecraft:(\w+),tag=([\w.]+)", text).groups()
            victim = f"@n[type=cow,tag=qa.victim{j}]"
            attacker = f"@n[type={mob},tag=qa.attacker{j}]"
            call = (
                f"execute as {victim} at @s run function trip_monogatari:"
                + n.split("/function/")[1].split(".")[0]
                + " {uid:81234,turn:37,dmg:3}"
            )
            lines.extend(
                [
                    f'summon {mob} ~1 ~ ~ {{Tags:["qa.attacker{j}","{cast}"],NoAI:1b,Silent:1b}}',
                    f'summon cow ~ ~ ~ {{Tags:["qa.victim{j}"],NoAI:1b,Silent:1b}}',
                    call,
                    call,
                    f"execute store result score #health v5.hits run data get entity {victim} Health 10",
                    "execute if score #health v5.hits matches 1..99 run scoreboard players add #damage v5.hits 1",
                    f"execute if score {attacker} v5.hits matches 1 run scoreboard players add #once v5.hits 1",
                    f"execute unless score {attacker} v5.hits matches 1 run say MISSED {n}",
                    f"execute unless score #health v5.hits matches 1..99 run say NO_DAMAGE {n}",
                    f"kill {attacker}",
                    f"kill {victim}",
                ]
            )
        qa.writestr(root + "hits.mcfunction", "\n".join(lines) + "\n")
        print(len(hits))
        mosco_probes(core, qa, root)
        siphon_probes(core, qa, root)
        mimic_probes(core, qa, root)
        guard_probes(core, qa, root)
        coven_probes(core, qa, root)
        challenger_probes(core, qa, root)


if __name__ == "__main__":
    build()
