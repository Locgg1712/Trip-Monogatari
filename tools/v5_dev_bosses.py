"""Wave 3/4 combat scripts. Visual hooks are emitted by v5_cast_art."""

from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Callable

from v5_ai import V5Move

NS = "trip_monogatari"
OPEN = "#trip_monogatari:v4_clear"
UID = "if score @s tm.boss_uid = #v5 tm.boss_uid"
TURN = f"{UID} if score @s v5.turn = #v5 v5.turn"


@dataclass(frozen=True)
class DevBossMeta:
    boss_id: str
    carrier: str
    dmg_type: str
    label: str
    rig_tag: str
    pose_base: str
    idle_wrap: int
    walk_wrap: int
    pose_map: dict[str, str]
    is_shogun: bool = False


DEV_BOSS_META: dict[str, DevBossMeta] = {
    "forsaken": DevBossMeta(
        boss_id="forsaken",
        carrier="wither_skeleton",
        dmg_type="minecraft:sonic_boom",
        label="The Forsaken",
        rig_tag="tm.v4.rig",
        pose_base=f"function {NS}:dp_boss/v4/arena/forsaken/pose/",
        idle_wrap=48,
        walk_wrap=24,
        pose_map={
            "ForsakenSonicScreech": "forsakensonicscreech",
            "ForsakenShadowPounce": "forsakenshadowpounce",
            "ForsakenAbyssalDarkness": "forsakenabyssaldarkness",
            "ForsakenEcho": "forsakensonicscreech",
            "ForsakenBell": "forsakenabyssaldarkness",
            "ForsakenBurial": "forsakenshadowpounce",
        },
    ),
    "warped_mosco": DevBossMeta(
        boss_id="warped_mosco",
        carrier="ravager",
        dmg_type="minecraft:magic",
        label="Warped Mosco",
        rig_tag="tm.v4.rig",
        pose_base=f"function {NS}:dp_boss/v4/arena/warped_mosco/pose/",
        idle_wrap=48,
        walk_wrap=24,
        pose_map={
            "MoscoPounceSlam": "moscopounceslam",
            "MoscoHemolymphSpray": "moscohemolymphspray",
            "MoscoBloodFrenzy": "moscobloodfrenzy",
            "MoscoLarva": "moscopounceslam",
            "MoscoRotor": "moscobloodfrenzy",
            "MoscoSiphon": "moscohemolymphspray",
        },
    ),
    "mega_knight": DevBossMeta(
        boss_id="mega_knight",
        carrier="iron_golem",
        dmg_type="minecraft:mob_attack",
        label="Mega Knight",
        rig_tag="tm.v4.rig",
        pose_base=f"function {NS}:dp_boss/v4/arena/mega_knight/pose/",
        idle_wrap=48,
        walk_wrap=24,
        pose_map={
            "MegaLeapSlam": "megaleapslam",
            "MegaIronCharge": "megaironcharge",
            "MegaQuakeCombo": "megaquakecombo",
            "MegaChain": "megaironcharge",
            "MegaBuckler": "megaquakecombo",
        },
    ),
    "redstone_golem": DevBossMeta(
        boss_id="redstone_golem",
        carrier="iron_golem",
        dmg_type="minecraft:magic",
        label="Redstone Golem",
        rig_tag="tm.v4.rig",
        pose_base=f"function {NS}:dp_boss/v4/arena/redstone_golem/pose/",
        idle_wrap=48,
        walk_wrap=24,
        pose_map={
            "RedstoneSlam": "redstoneslam",
            "RedstoneMineField": "redstoneminefield",
            "RedstoneOverload": "redstoneoverload",
            "RedstonePiston": "redstoneslam",
            "RedstoneFuse": "redstoneoverload",
        },
    ),
    "master_samurai": DevBossMeta(
        boss_id="master_samurai",
        carrier="vindicator",
        dmg_type="minecraft:mob_attack",
        label="Shogun",
        rig_tag="tm.v4.part",
        pose_base=f"function {NS}:dp_boss/v4/pose/",
        idle_wrap=64,
        walk_wrap=32,
        pose_map={
            "ShogunIaidoDash": "dash",
            "ShogunParryCounter": "guard",
            "ShogunCrimsonStorm": "storm",
            "ShogunSheath": "slash",
            "ShogunMoon": "storm",
        },
        is_shogun=True,
    ),
    "the_immortal": DevBossMeta(
        boss_id="the_immortal",
        carrier="wither_skeleton",
        dmg_type="minecraft:magic",
        label="The Immortal",
        rig_tag="tm.v4.rig",
        pose_base=f"function {NS}:dp_boss/v4/arena/the_immortal/pose/",
        idle_wrap=48,
        walk_wrap=24,
        pose_map={
            "ImmortalBurrowAmbush": "immortalburrowambush",
            "ImmortalSoulBite": "immortalsoulbite",
            "ImmortalUndyingSurge": "immortalundyingsurge",
            "ImmortalGrasp": "immortalsoulbite",
            "ImmortalHusk": "immortalundyingsurge",
        },
    ),
    "grimgar_bugbear": DevBossMeta(
        boss_id="grimgar_bugbear",
        carrier="iron_golem",
        dmg_type="minecraft:mob_attack",
        label="Grimgar",
        rig_tag="tm.v4.rig",
        pose_base=f"function {NS}:dp_boss/v4/arena/grimgar_bugbear/pose/",
        idle_wrap=48,
        walk_wrap=24,
        pose_map={
            "GrimgarEarthquakeSmash": "grimgarearthquakesmash",
            "GrimgarFrenzyCleave": "grimgarfrenzycleave",
            "GrimgarWarlordRampage": "grimgarwarlordrampage",
            "GrimgarBoulder": "grimgarearthquakesmash",
            "GrimgarDrum": "grimgarwarlordrampage",
        },
    ),
    "morbex_feared": DevBossMeta(
        boss_id="morbex_feared",
        carrier="evoker",
        dmg_type="minecraft:magic",
        label="Morbex",
        rig_tag="tm.v4.rig",
        pose_base=f"function {NS}:dp_boss/v4/arena/morbex_feared/pose/",
        idle_wrap=48,
        walk_wrap=24,
        pose_map={
            "MorbexDreadBarrage": "morbexdreadbarrage",
            "MorbexVoidRitual": "morbexvoidritual",
            "MorbexSoulHarvest": "morbexsoulharvest",
            "MorbexLantern": "morbexdreadbarrage",
            "MorbexTithe": "morbexvoidritual",
        },
    ),
    "blighted_marrow": DevBossMeta(
        boss_id="blighted_marrow",
        carrier="wither_skeleton",
        dmg_type="minecraft:magic",
        label="Blighted Marrow",
        rig_tag="tm.v4.rig",
        pose_base=f"function {NS}:dp_boss/v4/arena/blighted_marrow/pose/",
        idle_wrap=48,
        walk_wrap=24,
        pose_map={
            "MarrowPlagueNova": "marrowplaguenova",
            "MarrowBlightCleave": "marrowblightcleave",
            "MarrowPestilenceStorm": "marrowpestilencestorm",
            "MarrowPods": "marrowplaguenova",
            "MarrowGraft": "marrowpestilencestorm",
        },
    ),
    "blazing_devil": DevBossMeta(
        boss_id="blazing_devil",
        carrier="wither_skeleton",
        dmg_type="minecraft:magic",
        label="Blazing Devil",
        rig_tag="tm.v4.rig",
        pose_base=f"function {NS}:dp_boss/v4/arena/blazing_devil/pose/",
        idle_wrap=48,
        walk_wrap=24,
        pose_map={
            "DevilHellfireTrident": "devilhellfiretrident",
            "DevilInfernoDive": "devilinfernodive",
            "DevilBrimstoneNova": "devilbrimstonenova",
            "DevilBrand": "devilhellfiretrident",
            "DevilKiln": "devilbrimstonenova",
        },
    ),
    # Wave 4: Mini-bosses & Coven (6 bosses, 22 moves)
    "mimic": DevBossMeta(
        boss_id="mimic",
        carrier="zombie",
        dmg_type="minecraft:mob_attack",
        label="Mimic",
        rig_tag="tm.v4.rig",
        pose_base=f"function {NS}:dp_boss/v4/arena/mimic/pose/",
        idle_wrap=48,
        walk_wrap=24,
        pose_map={
            "MimicTongueLash": "mimictonguelash",
            "MimicLeapingChomp": "mimicleapingchomp",
            "MimicCoinTrap": "mimictonguelash",
        },
    ),
    "royal_guard": DevBossMeta(
        boss_id="royal_guard",
        carrier="vindicator",
        dmg_type="minecraft:mob_attack",
        label="Royal Guard",
        rig_tag="tm.v4.rig",
        pose_base=f"function {NS}:dp_boss/v4/arena/royal_guard/pose/",
        idle_wrap=48,
        walk_wrap=24,
        pose_map={
            "GuardSpearThrust": "guardspearthrust",
            "GuardPhalanxWall": "guardphalanxwall",
            "GuardBannerPin": "guardspearthrust",
        },
    ),
    "witch_kaidaia": DevBossMeta(
        boss_id="witch_kaidaia",
        carrier="witch",
        dmg_type="minecraft:magic",
        label="Kaidaia Coven",
        rig_tag="tm.v4.rig",
        pose_base=f"function {NS}:dp_boss/v4/arena/witch_kaidaia/pose/",
        idle_wrap=48,
        walk_wrap=24,
        pose_map={
            "WitchSummonSisters": "witchsummonsisters",
            "WitchHexPotion": "covenstar",
            "WitchCovenRitual": "covenstar",
            "WitchMirrorDebt": "witchsummonsisters",
        },
    ),
    "fair_challenger": DevBossMeta(
        boss_id="fair_challenger",
        carrier="vindicator",
        dmg_type="minecraft:mob_attack",
        label="Fair Challenger",
        rig_tag="tm.v4.rig",
        pose_base=f"function {NS}:dp_boss/v4/arena/fair_challenger/pose/",
        idle_wrap=48,
        walk_wrap=24,
        pose_map={
            "ChallengerRoyalCleave": "challengerroyalcleave",
            "ChallengerJudgmentThrust": "challengerjudgmentthrust",
            "ChallengerScale": "challengerroyalcleave",
            "ChallengerDuel": "challengerjudgmentthrust",
        },
    ),
    "farseer": DevBossMeta(
        boss_id="farseer",
        carrier="blaze",
        dmg_type="minecraft:magic",
        label="Farseer",
        rig_tag="tm.v4.rig",
        pose_base=f"function {NS}:dp_boss/v4/arena/farseer/pose/",
        idle_wrap=48,
        walk_wrap=24,
        pose_map={
            "FarseerPsychicBeam": "farseerpsychicbeam",
            "FarseerMindShatter": "farseermindshatter",
            "FarseerAfterimage": "farseermindshatter",
            "FarseerEclipse": "farseerpsychicbeam",
        },
    ),
    "magnetron": DevBossMeta(
        boss_id="magnetron",
        carrier="iron_golem",
        dmg_type="minecraft:magic",
        label="Magnetron",
        rig_tag="tm.v4.rig",
        pose_base=f"function {NS}:dp_boss/v4/arena/magnetron/pose/",
        idle_wrap=48,
        walk_wrap=24,
        pose_map={
            "MagnetronMagneticPull": "magnetronmagneticpull",
            "MagnetronPolarityBeam": "magnetronpolaritybeam",
            "MagnetronScrap": "magnetronmagneticpull",
            "MagnetronRail": "magnetronpolaritybeam",
        },
    ),
}


def at(tick: int | str, cmd: str) -> str:
    """Wrap every line of cmd (stripping duplicate leading 'execute ') with a v5.time gate."""
    wrapped: list[str] = []
    for line in cmd.splitlines():
        if line.startswith("execute "):
            wrapped.append(f"execute if score @s v5.time matches {tick} {line[len('execute '):]}")
        else:
            wrapped.append(f"execute if score @s v5.time matches {tick} run {line}")
    return "\n".join(wrapped)


def emit_dev_boss_moves(
    meta: DevBossMeta,
    moves: tuple[V5Move, ...],
    fn: Callable[..., None],
    call: str,
    store_hit: str,
    write_move: Callable[[str, list[str], list[str]], None],
) -> None:
    """Emit all CHIEU.md move scripts (mechanics, safe gaps, telegraphs, hooks) for one Wave 3 boss."""
    boss_id = meta.boss_id
    carrier = meta.carrier
    gap_tag = f"tm.v5.in_gap.{boss_id}"
    cast_tag = f"tm.v5.casting.{boss_id}"
    by_id = {m.id: m for m in moves}

    def hit_cmd(dmg: int, guard: str = "") -> str:
        exec_head = f"execute {guard} " if guard else "execute "
        return "\n".join(
            [
                f"data modify storage {store_hit} dmg set value {dmg}",
                f"{exec_head}run {call}hit_apply with storage {store_hit}",
            ]
        )

    def heal_cmd(amount: int) -> str:
        return "\n".join(
            [
                "execute store result score #heal_hp v5.lock_hp run data get entity @s Health 1",
                f"scoreboard players add #heal_hp v5.lock_hp {amount}",
                "execute store result entity @s Health float 1 run scoreboard players get #heal_hp v5.lock_hp",
            ]
        )

    def bind_mark(sub: str, extra_tag: str) -> None:
        fn(sub, f"{call}mark/bind", f"tag @s add {extra_tag}")

    def safe_slide(path, steps):
        distance = steps[-1]
        # Sweep a standing player's footprint along the displacement. Reject
        # obstructed paths and unsafe landings without canceling a valid hit.
        fn(
            path,
            *[
                f"execute positioned ^ ^ ^{step} unless block ~{dx} ~{dy} ~{dz} {OPEN} run return 0"
                for step in steps
                for dx in (-0.3, 0.3)
                for dz in (-0.3, 0.3)
                for dy in (0, 0.9, 1.79)
            ],
            *[
                f"execute if block ^ ^-0.1 ^{distance} {block} run return 0"
                for block in (OPEN, "lava", "magma_block", "cactus", "campfire", "soul_campfire", "powder_snow", "fire", "soul_fire")
            ],
            f"tp @s ^ ^ ^{distance}",
        )

    if boss_id == "forsaken":
        from v5_screech import VOLUMES

        # 1: ForsakenSonicScreech (t20, four overlapping spheres, 8 HP)
        write_move(
            "ForsakenSonicScreech",
            ["playsound minecraft:entity.warden.sonic_charge hostile @a[distance=..40] ~ ~ ~ 1.1 0.8"],
            [
                at(8, "playsound minecraft:block.amethyst_block.resonate hostile @a[distance=..40] ~ ~3 ~ 0.9 0.7"),
                at(14, "playsound minecraft:block.amethyst_cluster.break hostile @a[distance=..40] ~ ~4 ~ 0.7 1.3"),
                *[
                    at(20, hit_cmd(8, guard=f"positioned ^ ^1 ^{d} as @a[gamemode=survival,distance=..{r:.1f}]"))
                    for d, r in VOLUMES
                ],
                at(16, "particle minecraft:flash{color:[0.83,0.51,1.0,0.65]} ^ ^4.25 ^1.75 0 0 0 0 1 normal @a[distance=..40]"),
                *[
                    at(t, f"particle minecraft:block{{block_state:'minecraft:deepslate'}} ^{s*w} ^0.22 ^{d} 0.4 0.13 0.65 0.23 7 normal @a[distance=..40]")
                    for s in (-1,1) for t,d,w in ((18,5,2.2),(20,10,3.3),(22,13,4.0))
                ],
                at(26, "particle minecraft:end_rod ^ ^2 ^14 2.3 1.2 0.5 0.05 14 normal @a[distance=..40]"),
                at(26, "playsound minecraft:block.calcite.break hostile @a[distance=..40] ^ ^ ^12 0.8 0.6"),
                at(20, "playsound minecraft:entity.warden.sonic_boom hostile @a[distance=..44] ~ ~ ~ 1.2 0.9"),
            ],
        )
        # 2: ForsakenShadowPounce (t26, claw mark r=2, 9 HP)
        from v5_pounce import DISTANCE, RADIUS

        write_move(
            "ForsakenShadowPounce",
            ["playsound minecraft:entity.warden.listening_angry hostile @a[distance=..40] ~ ~ ~ 0.8 0.72"],
            [
                call + "pounce_hitbox",
                at(12, "playsound minecraft:entity.phantom.flap hostile @a[distance=..40] ~ ~2 ~ 1.1 0.7"),
                at(16, "particle minecraft:block{block_state:'minecraft:deepslate'} ~ ~0.1 ~ 0.6 0.12 0.5 0.14 10 normal @a[distance=..40]"),
                at(22, "playsound minecraft:entity.player.attack.sweep hostile @a[distance=..40] ^ ^3 ^4 1.2 0.6"),
                at(26, hit_cmd(9, guard=f"positioned ^ ^0.8 ^{DISTANCE} as @a[gamemode=survival,distance=..{RADIUS}]")),
                at(26, "playsound minecraft:entity.warden.attack_impact hostile @a[distance=..40] ^ ^0.6 ^6 1.2 0.7"),
                at(26, "particle minecraft:block{block_state:'minecraft:deepslate'} ^ ^0.25 ^6 1.1 0.22 0.6 0.25 26 normal @a[distance=..40]"),
                at(28, "playsound minecraft:block.deepslate.break hostile @a[distance=..40] ^ ^0.5 ^6 1.1 0.72"),
                at(36, "playsound minecraft:entity.ender_dragon.flap hostile @a[distance=..40] ^ ^3 ^4 0.65 1.35"),
                at(50, "particle minecraft:ash ~ ~0.2 ~ 0.7 0.18 0.5 0.01 8 normal @a[distance=..40]"),
                at(50, "playsound minecraft:block.stone.step hostile @a[distance=..40] ~ ~ ~ 1 0.6"),
            ],
        )
        # 3: The three expanding pulses share two fixed sanctuary volumes.
        from v5_darkness import SAFE_RADIUS, SHELTERS, WAVES
        fn(
            "forsakenabyssaldarkness/mark_gap",
            f"tag @a[tag={gap_tag},distance=..48] remove {gap_tag}",
            *[
                f"execute positioned ^ ^ ^{d} run tag @a[gamemode=survival,distance=..{SAFE_RADIUS}] add {gap_tag}"
                for d in SHELTERS
            ],
        )
        write_move(
            "ForsakenAbyssalDarkness",
            ["playsound minecraft:entity.warden.heartbeat hostile @a[distance=..48] ~ ~ ~ 1.4 0.6"],
            [
                at(10, "playsound minecraft:block.beacon.activate hostile @a[distance=..48] ~ ~4 ~ 1.1 0.52"),
                at(24, "particle minecraft:reverse_portal ~ ~7 ~ 1.4 1.2 0.2 0.02 20 normal @a[distance=..48]"),
                at(34, "playsound minecraft:block.respawn_anchor.charge hostile @a[distance=..48] ~ ~6 ~ 1.1 0.55"),
                at(46, "playsound minecraft:entity.evoker_fangs.attack hostile @a[distance=..48] ~ ~1 ~ 1.4 0.6"),
                at(58, "playsound minecraft:entity.warden.sonic_boom hostile @a[distance=..48] ~ ~5 ~ 1.2 0.55"),
                at(60, "particle minecraft:lava ~ ~7 ~ 1.4 1 0.2 0 12 normal @a[distance=..48]"),
                *[
                    line
                    for t, r in WAVES
                    for line in (
                        at(t, f"{call}forsakenabyssaldarkness/mark_gap"),
                        at(t, hit_cmd(11, guard=f"as @a[gamemode=survival,tag=!{gap_tag},distance=..{r:.1f}]")),
                        at(t, f"tag @a[tag={gap_tag},distance=..48] remove {gap_tag}"),
                    )
                ],
            ],
        )
        from v5_forsaken import ECHO, ECHO_RADIUS, BELL, BELL_RADIUS, BURIAL, BURIAL_RADIUS

        write_move(
            "ForsakenEcho",
            ["playsound minecraft:entity.warden.clicking hostile @a[distance=..40] ~ ~ ~ 1.1 1.2"],
            [
                at(
                    12,
                    "playsound minecraft:block.amethyst_cluster.hit hostile @a[distance=..40] ~ ~3 ~ 1.3 0.55",
                ),
                at(16, "playsound minecraft:entity.breeze.shoot hostile @a[distance=..40] ~ ~3 ~ 1.1 1.25"),
                *[
                    at(
                        t,
                        hit_cmd(
                            6,
                            guard=f"positioned ^{x} ^1 ^{z} as @a[gamemode=survival,distance=..{ECHO_RADIUS}]",
                        ),
                    )
                    for t, points in ECHO
                    for x, z in points
                ],
                at(
                    20,
                    "particle minecraft:electric_spark ^ ^1 ^9 0.32 0.55 0.32 0.16 15 normal @a[distance=..40]",
                ),
                at(
                    20,
                    "playsound minecraft:block.amethyst_block.resonate hostile @a[distance=..40] ^ ^1 ^9 1.25 1.45",
                ),
                at(30, "particle minecraft:crit ^6 ^1 ^5 0.5 0.6 0.5 0.19 12 normal @a[distance=..40]"),
                at(30, "playsound minecraft:block.glass.break hostile @a[distance=..40] ^6 ^1 ^5 1.05 0.6"),
            ],
        )
        # Only the swinging bell hurts. Keep both markers in the locked facing.

        bx, bz = BELL
        bind_mark("forsakenbell/bind_live", "tm.v5.bell_live")
        bind_mark("forsakenbell/bind_decoy", "tm.v5.bell_decoy")
        write_move(
            "ForsakenBell",
            [
                f"execute positioned ^{bx} ^ ^{bz} summon minecraft:marker run {call}forsakenbell/bind_live",
                f"execute positioned ^{-bx} ^ ^{bz} summon minecraft:marker run {call}forsakenbell/bind_decoy",
                "playsound minecraft:block.chain.place hostile @a[distance=..40] ~ ~4 ~ 1.1 0.6",
            ],
            [
                at(12, f"playsound minecraft:block.bell.use hostile @a[distance=..40] ^{bx} ^2 ^{bz} 1.1 1.25"),
                at(
                    22,
                    f"playsound minecraft:block.chain.break hostile @a[distance=..40] ^{bx} ^2 ^{bz} 0.8 0.82",
                ),
                at(
                    26,
                    f"execute as @e[type=marker,tag=tm.v5.bell_live,distance=..48] {TURN} at @s run {call}forsakenbell/ring_boom",
                ),
                at(
                    42,
                    f"particle minecraft:block{{block_state:'minecraft:tuff'}} ^{-bx} ^3 ^{bz} 0.4 0.55 0.35 0.12 10 normal @a[distance=..40]",
                ),
            ],
        )
        fn(
            "forsakenbell/ring_boom",
            hit_cmd(8, guard=f"as @a[gamemode=survival,distance=..{BELL_RADIUS}]"),
            "particle minecraft:wax_on ~ ~1.0 ~ 1.25 0.4 1.25 0.15 18 normal @a[distance=..44]",
            "playsound minecraft:block.bell.resonate hostile @a[distance=..44] ~ ~ ~ 1.3 0.5",
        )
        # Fractures follow a locked dogleg. Vary material, pitch and density per impact.
        sounds = (
            "block.deepslate.break",
            "block.bone_block.break",
            "block.basalt.break",
            "entity.warden.emerge",
        )
        debris = ("deepslate", "bone_block", "basalt", "polished_blackstone")
        write_move(
            "ForsakenBurial",
            ["playsound minecraft:entity.warden.dig hostile @a[distance=..40] ~ ~ ~ 1.1 0.8"],
            [
                at(16, "playsound minecraft:block.gravel.hit hostile @a[distance=..40] ~ ~ ~ 1.2 0.5"),
                *[
                    line
                    for idx, (t, dx, dz) in enumerate(BURIAL)
                    for line in (
                        at(
                            t,
                            hit_cmd(
                                9,
                                guard=f"positioned ^{dx:.1f} ^1 ^{dz:.1f} as @a[gamemode=survival,distance=..{BURIAL_RADIUS}]",
                            ),
                        ),
                        at(
                            t,
                            f"particle minecraft:block{{block_state:'minecraft:{debris[idx]}'}} ^{dx} ^0.4 ^{dz} 0.65 0.35 0.55 0.17 {8+idx*3} normal @a[distance=..40]",
                        ),
                        at(
                            t,
                            f"playsound minecraft:{sounds[idx]} hostile @a[distance=..40] ^{dx} ^0.3 ^{dz} 1.2 {1.1-idx*.15:.2f}",
                        ),
                    )
                ],
                at(52, "playsound minecraft:block.basalt.place hostile @a[distance=..40] ^4.5 ^ ^9.5 1.2 0.5"),
            ],
        )

    elif boss_id == "warped_mosco":
        from v5_mosco import LANDING, PRESSURE, SPRAY, SPRAY_RADIUS, DASH, DASH_RADIUS

        write_move(
            "MoscoPounceSlam",
            ["playsound minecraft:entity.bee.loop_aggressive hostile @a[distance=..40] ~ ~2 ~ 0.8 0.65"],
            [
                at(8, "playsound minecraft:entity.ender_dragon.flap hostile @a[distance=..40] ~ ~3 ~ 1.2 1.6"),
                at(
                    18,
                    f"playsound minecraft:entity.phantom.swoop hostile @a[distance=..40] ^ ^6 ^{LANDING} 1.35 1.45",
                ),
                *[
                    at(
                        t,
                        hit_cmd(
                            9,
                            guard=f"positioned ^ ^0.5 ^{LANDING} as @a[gamemode=survival,distance={lo}..{hi}]",
                        ),
                    )
                    for t, lo, hi in PRESSURE
                ],
                at(
                    24,
                    f"playsound minecraft:entity.iron_golem.damage hostile @a[distance=..40] ^ ^ ^{LANDING} 1.3 0.6",
                ),
                at(
                    24,
                    f"particle minecraft:block{{block_state:'minecraft:deepslate'}} ^ ^0.4 ^{LANDING} 1.5 0.1 1.5 0.16 22 normal @a[distance=..40]",
                ),
                at(
                    30,
                    f"playsound minecraft:entity.wind_charge.wind_burst hostile @a[distance=..40] ^ ^ ^{LANDING} 1.6 0.52",
                ),
                at(
                    38,
                    f"playsound minecraft:entity.phantom.flap hostile @a[distance=..40] ^ ^2 ^{LANDING} 1.1 0.85",
                ),
            ],
        )
        write_move(
            "MoscoHemolymphSpray",
            [
                "playsound minecraft:block.bubble_column.whirlpool_inside hostile @a[distance=..40] ~ ~1 ~ 1.1 1.4"
            ],
            [
                at(14, "playsound minecraft:entity.llama.spit hostile @a[distance=..40] ~ ~2 ~ 1.2 0.72"),
                *[
                    line
                    for i, (t, x, z) in enumerate(SPRAY)
                    for line in (
                        at(
                            t,
                            hit_cmd(
                                7,
                                guard=f"positioned ^{x:.2f} ^1 ^{z:.2f} as @a[gamemode=survival,distance=..{SPRAY_RADIUS}]",
                            ),
                        ),
                        at(
                            t,
                            f"particle minecraft:dust{{color:[0.85,0.12,0.25],scale:0.85}} ^{x} ^0.84 ^{z} 0.48 0.36 0.48 0.04 12 normal @a[distance=..40]",
                        ),
                        at(
                            t,
                            f"playsound minecraft:block.honey_block.slide hostile @a[distance=..40] ^{x} ^1 ^{z} 1.25 {1.38-i*.18:.2f}",
                        ),
                    )
                ],
                at(
                    40,
                    "playsound minecraft:block.bubble_column.bubble_pop hostile @a[distance=..40] ~ ~2 ~ 1.1 0.75",
                ),
            ],
        )
        # Both legs can trigger the heal. Snapshot the count immediately before
        # each strike so a miss on the first leg does not consume it.
        fn(
            "moscobloodfrenzy/recover",
            "execute store result score #heal_hp v5.lock_hp run data get entity @s Health 1000",
            "scoreboard players add #heal_hp v5.lock_hp 2000",
            "execute store result entity @s Health float 0.001 run scoreboard players get #heal_hp v5.lock_hp",
            "playsound minecraft:block.sculk_catalyst.bloom hostile @a[distance=..32] ~ ~2 ~ 0.9 0.75",
        )
        write_move(
            "MoscoBloodFrenzy",
            ["playsound minecraft:entity.ravager.celebrate hostile @a[distance=..48] ~ ~ ~ 1.2 1.1"],
            [
                *[
                    at(
                        t,
                        f"playsound minecraft:entity.warden.heartbeat hostile @a[distance=..40] ^{side} ^2 ^ 1.4 {pitch}",
                    )
                    for t, side, pitch in [(8, -1, 1.05), (12, 1, 0.86), (18, -1, 1.18), (22, 1, 0.94)]
                ],
                *[
                    line
                    for t, x, z in DASH
                    for line in (
                        at(
                            t - 6,
                            f"playsound minecraft:entity.phantom.swoop hostile @a[distance=..40] ^{x} ^2 ^{z} 1.15 {1.25 if x<0 else 0.85}",
                        ),
                        at(t, "scoreboard players operation #before v5.hits = @s v5.hits"),
                        at(
                            t,
                            hit_cmd(
                                11,
                                guard=f"positioned ^{x} ^1 ^{z} as @a[gamemode=survival,distance=..{DASH_RADIUS}]",
                            ),
                        ),
                        at(
                            t,
                            f"execute if score #before v5.hits matches 0 if score @s v5.hits matches 1.. run {call}moscobloodfrenzy/recover",
                        ),
                        at(
                            t,
                            f"playsound minecraft:entity.player.attack.sweep hostile @a[distance=..40] ^{x} ^1 ^{z} 1.5 {0.66 if x<0 else 0.96}",
                        ),
                        at(
                            t,
                            f"particle minecraft:crimson_spore ^{x} ^1 ^{z} 1.2 0.7 1.2 0.1 17 normal @a[distance=..40]",
                        ),
                    )
                ],
                at(
                    56, "playsound minecraft:entity.ender_dragon.flap hostile @a[distance=..40] ~ ~3 ~ 1.1 1.65"
                ),
            ],
        )
        from v5_mosco import PODS, POD_RADIUS, ROTOR_TIMES, ROTOR_INNER, ROTOR_OUTER

        write_move(
            "MoscoLarva",
            ["playsound minecraft:entity.bee.loop hostile @a[distance=..40] ~ ~2 ~ 1.2 0.7"],
            [
                *[
                    line
                    for j, (t, x, z) in enumerate(PODS)
                    for line in (
                        at(
                            t - 10,
                            f"playsound minecraft:block.slime_block.hit hostile @a[distance=..40] ~ ~2 ~ 1 {1.42-j*.19:.2f}",
                        ),
                        at(
                            t - 4,
                            f"playsound minecraft:entity.fishing_bobber.throw hostile @a[distance=..40] ^{x} ^3 ^{z} 0.85 {1.3-j*.16:.2f}",
                        ),
                        at(
                            t,
                            hit_cmd(
                                7,
                                guard=f"positioned ^{x} ^1 ^{z} as @a[gamemode=survival,distance=..{POD_RADIUS}]",
                            ),
                        ),
                        at(
                            t,
                            f"execute positioned ^{x} ^1 ^{z} run effect give @a[gamemode=survival,distance=..{POD_RADIUS}] minecraft:slowness 1 1 true",
                        ),
                        at(
                            t,
                            f"playsound minecraft:block.honey_block.fall hostile @a[distance=..40] ^{x} ^ ^{z} 1.4 {1.22-.18*j:.2f}",
                        ),
                        at(
                            t,
                            f"particle minecraft:item_slime ^{x} ^0.45 ^{z} 0.63 0.25 0.63 0.08 {10+3*j} normal @a[distance=..40]",
                        ),
                    )
                ],
                at(50, "playsound minecraft:block.wet_grass.break hostile @a[distance=..40] ^3 ^ ^10 0.8 0.55"),
            ],
        )
        write_move(
            "MoscoRotor",
            ["playsound minecraft:entity.phantom.flap hostile @a[distance=..40] ~ ~2 ~ 1.3 0.7"],
            [
                at(14, "playsound minecraft:item.trident.riptide_1 hostile @a[distance=..40] ~ ~2 ~ 1.25 0.68"),
                at(22, "playsound minecraft:entity.breeze.whirl hostile @a[distance=..40] ~ ~2 ~ 1.4 1.1"),
                *[
                    at(t, hit_cmd(8, guard=f"as @a[gamemode=survival,distance={ROTOR_INNER}..{ROTOR_OUTER}]"))
                    for t in ROTOR_TIMES
                ],
                at(
                    26,
                    "playsound minecraft:entity.player.attack.sweep hostile @a[distance=..40] ^4 ^1 ^ 1.2 1.34",
                ),
                at(
                    36,
                    "playsound minecraft:entity.player.attack.sweep hostile @a[distance=..40] ^-4 ^1 ^ 1.2 0.92",
                ),
                at(46, "playsound minecraft:entity.breeze.land hostile @a[distance=..40] ~ ~2 ~ 1.2 0.72"),
                at(50, "particle minecraft:cloud ~ ~2.6 ~ 1.95 0.4 1.95 0.04 12 normal @a[distance=..40]"),
            ],
        )
        from v5_mosco import STING, STING_RADIUS, TETHER_LIMIT, SIPS

        # Follow just one victim from this UID and turn. Keep the source at
        # chest height while looking at the target's eyes, even during recoil.
        drain = call + "moscosiphon/"
        target = "tm.v5.hit.$(uid).$(turn)"
        victim = f"@a[gamemode=survival,tag={target},nbt=!{{Health:0.0f}},distance=..{TETHER_LIMIT},sort=nearest,limit=1]"
        fn(
            "moscosiphon/latch",
            f"$tag {victim} add tm.v5.selected",
            f"$tag @a[tag={target},tag=!tm.v5.selected] remove {target}",
            f"$tag @a[tag={target}] remove tm.v5.selected",
            "tag @s add tm.v5.draining",
        )
        fn(
            "moscosiphon/trace",
            f"execute unless block ~ ~ ~ {OPEN} run return 0",
            "execute positioned ~ ~-1.45 ~ if entity @s[distance=..0.82] run return run scoreboard players set #clear v5.hits 1",
            "scoreboard players remove #steps v5.hits 1",
            "execute if score #draw v5.hits matches 1 run particle minecraft:dust{color:[0.95,0.08,0.38],scale:0.64} ~ ~ ~ 0.014 0.014 0.014 0 1 normal @a[distance=..40]",
            f"execute if score #steps v5.hits matches 1.. positioned ^ ^ ^0.4 run {drain}trace",
        )
        fn(
            "moscosiphon/attempt",
            "scoreboard players set #draw v5.hits 0",
            "scoreboard players set #clear v5.hits 0",
            "scoreboard players set #steps v5.hits 24",
            drain + "trace",
            f"execute if score #clear v5.hits matches 1 run {call}hit_apply with storage {store_hit}",
        )
        fn(
            "moscosiphon/check",
            "scoreboard players set #draw v5.hits 1",
            "scoreboard players set #clear v5.hits 0",
            "scoreboard players set #steps v5.hits 24",
            f"$execute as {victim} positioned ~ ~1.35 ~ facing entity @s eyes run {drain}trace",
            f"execute unless score #clear v5.hits matches 1 run {drain}break",
        )
        fn(
            "moscosiphon/break",
            "tag @s remove tm.v5.draining",
            *[
                f"execute as @e[type=item_display,tag=tm.v5.cast.moscosiphon.{b},distance=..32] {TURN} run kill @s"
                for b in ("valve", "return")
            ],
            "playsound minecraft:block.tripwire.detach hostile @a[distance=..40] ~ ~1 ~ 1.2 0.76",
        )
        fn(
            "moscosiphon/sip",
            "execute store result score #heal_hp v5.lock_hp run data get entity @s Health 1000",
            "scoreboard players add #heal_hp v5.lock_hp 1000",
            "execute store result entity @s Health float 0.001 run scoreboard players get #heal_hp v5.lock_hp",
            "playsound minecraft:block.bubble_column.bubble_pop hostile @a[distance=..40] ~ ~1 ~ 1.2 0.56",
        )
        write_move(
            "MoscoSiphon",
            ["playsound minecraft:entity.spider.ambient hostile @a[distance=..40] ~ ~ ~ 1.1 0.5"],
            [
                at(12, "playsound minecraft:block.tripwire.attach hostile @a[distance=..40] ~ ~2 ~ 1.2 0.68"),
                at(
                    24,
                    "playsound minecraft:item.crossbow.loading_end hostile @a[distance=..40] ~ ~2 ~ 1.2 1.42",
                ),
                at(28, f"data modify storage {store_hit} dmg set value 10"),
                *[
                    at(
                        28,
                        f"execute positioned ^ ^1 ^{z} as @a[gamemode=survival,distance=..{STING_RADIUS}] positioned ^ ^0.35 ^-{z} facing entity @s eyes run {drain}attempt",
                    )
                    for z in STING
                ],
                at(28, "playsound minecraft:item.trident.hit hostile @a[distance=..40] ^ ^1 ^7 1.3 1.05"),
                at(28, f"{drain}latch with storage {store_hit}"),
                at(
                    "28..52",
                    f"execute if entity @s[tag=tm.v5.draining] run {drain}check with storage {store_hit}",
                ),
                *[at(t, f"execute if entity @s[tag=tm.v5.draining] run {drain}sip") for t in SIPS],
                at(52, "tag @s remove tm.v5.draining"),
                at(
                    56,
                    "playsound minecraft:item.crossbow.loading_start hostile @a[distance=..40] ~ ~2 ~ 1.05 0.6",
                ),
            ],
        )

    elif boss_id == "mega_knight":
        # 1: MegaLeapSlam (t24 twin mace marks r=2, 10 HP)
        write_move(
            "MegaLeapSlam",
            ["playsound minecraft:entity.iron_golem.attack hostile @a[distance=..40] ~ ~ ~ 1.2 0.7"],
            [
                at("0..22", "particle minecraft:crit ^-1.5 ^0.3 ^5 0.5 0.1 0.5 0.01 4 normal @a[distance=..40]"),
                at("0..22", "particle minecraft:crit ^1.5 ^0.3 ^5 0.5 0.1 0.5 0.01 4 normal @a[distance=..40]"),
                at(24, hit_cmd(10, guard="positioned ^-1.5 ^0.8 ^5 as @a[gamemode=survival,distance=..2.2]")),
                at(24, hit_cmd(10, guard="positioned ^1.5 ^0.8 ^5 as @a[gamemode=survival,distance=..2.2]")),
                at(24, "playsound minecraft:entity.generic.explode hostile @a[distance=..44] ^ ^ ^5 1.1 0.8"),
            ],
        )
        # 2: MegaIronCharge (t18..28 rush 5b, wall collision -> v5.rec_t 30 punish, 9 HP)
        write_move(
            "MegaIronCharge",
            ["playsound minecraft:block.anvil.use hostile @a[distance=..40] ~ ~ ~ 1.1 0.6"],
            [
                *[
                    line
                    for idx, t in enumerate((18, 22, 26))
                    for line in (
                        at(t, f"execute unless block ^ ^1 ^1.0 {OPEN} run scoreboard players set @s v5.rec_t 30"),
                        at(t, f"execute unless block ^ ^1 ^1.0 {OPEN} run tag @s add tm.v4.open"),
                        at(t, f"execute if block ^ ^1 ^1.0 {OPEN} run tp @s ^ ^ ^1.0"),
                        at(t, hit_cmd(9, guard="positioned ^ ^1 ^1.2 as @a[gamemode=survival,distance=..1.8]")),
                    )
                ],
                at(18, "particle minecraft:poof ~ ~0.6 ~ 0.6 0.3 0.6 0.08 12 normal @a[distance=..40]"),
            ],
        )
        # 3: MegaQuakeCombo (U, left/right/center lanes at t28/38/48, 12 HP)
        write_move(
            "MegaQuakeCombo",
            ["playsound minecraft:entity.iron_golem.hurt hostile @a[distance=..48] ~ ~ ~ 1.3 0.5"],
            [
                *[
                    line
                    for t, dx in ((28, -3.5), (38, 3.5), (48, 0.0))
                    for line in (
                        at(t - 8, f"particle minecraft:flame ^{dx:.1f} ^0.5 ^6 0.8 0.1 3.0 0.01 10 normal @a[distance=..44]"),
                        at(t, hit_cmd(12, guard=f"positioned ^{dx:.1f} ^1 ^6 as @a[gamemode=survival,distance=..2.6]")),
                        at(t, f"playsound minecraft:block.anvil.land hostile @a[distance=..44] ^{dx:.1f} ^ ^6 1.1 0.6"),
                    )
                ],
            ],
        )
        # 4: MegaChain (mace thrown t22, chain pull diagonal sweep t34, 7 HP)
        write_move(
            "MegaChain",
            ["playsound minecraft:block.chain.place hostile @a[distance=..40] ~ ~ ~ 1.2 0.7"],
            [
                at(22, hit_cmd(7, guard="positioned ^ ^1 ^8 as @a[gamemode=survival,distance=..1.8]")),
                at(34, hit_cmd(7, guard="positioned ^-2 ^1 ^5 as @a[gamemode=survival,distance=..1.8]")),
                at(34, hit_cmd(7, guard="positioned ^2 ^1 ^5 as @a[gamemode=survival,distance=..1.8]")),
                at(34, "particle minecraft:crit ^ ^1 ^5 2.5 0.2 1.2 0.08 16 normal @a[distance=..40]"),
            ],
        )
        # 5: MegaBuckler (270 deg spin r=4, rear 90 deg safe sector marked by white smoke, 10 HP)
        fn(
            "megabuckler/mark_safe",
            f"tag @a[tag={gap_tag},distance=..48] remove {gap_tag}",
            f"execute positioned ^ ^ ^-3 run tag @a[gamemode=survival,distance=..2.6] add {gap_tag}",
        )
        write_move(
            "MegaBuckler",
            ["playsound minecraft:item.shield.block hostile @a[distance=..40] ~ ~ ~ 1.3 0.7"],
            [
                at("0..24", "particle minecraft:poof ^ ^1 ^-3 0.8 0.3 0.8 0.01 4 force @a[distance=..40]"),
                at(26, f"{call}megabuckler/mark_safe"),
                at(26, hit_cmd(10, guard=f"as @a[gamemode=survival,tag=!{gap_tag},distance=..4.2]")),
                at(26, f"tag @a[tag={gap_tag},distance=..48] remove {gap_tag}"),
            ],
        )

    elif boss_id == "redstone_golem":
        # 1: RedstoneSlam (t16 T-shape wire crack 6b, 9 HP)
        write_move(
            "RedstoneSlam",
            ["playsound minecraft:block.redstone_torch.burnout hostile @a[distance=..40] ~ ~ ~ 1.2 0.7"],
            [
                at("0..14", "particle minecraft:dust{color:[1.0,0.1,0.1],scale:1.2} ^ ^0.4 ^3.5 0.3 0.1 2.0 0.01 8 normal @a[distance=..40]"),
                at(16, hit_cmd(9, guard="positioned ^ ^0.8 ^3 as @a[gamemode=survival,distance=..1.6]")),
                at(16, hit_cmd(9, guard="positioned ^-2.5 ^0.8 ^6 as @a[gamemode=survival,distance=..1.6]")),
                at(16, hit_cmd(9, guard="positioned ^0 ^0.8 ^6 as @a[gamemode=survival,distance=..1.6]")),
                at(16, hit_cmd(9, guard="positioned ^2.5 ^0.8 ^6 as @a[gamemode=survival,distance=..1.6]")),
            ],
        )
        # 2: RedstoneMineField (3 proximity mines armed for 60t from t26, r=1.5, 7 HP)
        for idx, (dx, dz) in enumerate(((-3, 5), (0, 8), (3, 5)), 1):
            bind_mark(f"redstoneminefield/bind_{idx}", "tm.v5.mine")
        write_move(
            "RedstoneMineField",
            [
                *[f"execute at @s positioned ^{dx} ^ ^{dz} summon minecraft:marker run {call}redstoneminefield/bind_{i}" for i, (dx, dz) in enumerate(((-3, 5), (0, 8), (3, 5)), 1)],
                "playsound minecraft:block.comparator.click hostile @a[distance=..40] ~ ~ ~ 1.2 0.8",
            ],
            [
                at("26..84", f"execute as @e[type=marker,tag=tm.v5.mine,distance=..48] {TURN} at @s if entity @a[gamemode=survival,distance=..1.5] run {call}redstoneminefield/detonate"),
                at("26..84", f"execute as @e[type=marker,tag=tm.v5.mine,distance=..48] {TURN} at @s run particle minecraft:dust{{color:[1.0,0.0,0.0],scale:1.0}} ~ ~0.4 ~ 0.3 0.1 0.3 0.01 2 normal @a[distance=..40]"),
            ],
        )
        fn(
            "redstoneminefield/detonate",
            hit_cmd(7, guard="as @a[gamemode=survival,distance=..1.8]"),
            "particle minecraft:explosion ~ ~0.5 ~ 0.3 0.3 0.3 0.01 2 normal @a[distance=..40]",
            "playsound minecraft:entity.generic.explode hostile @a[distance=..40] ~ ~ ~ 0.9 1.2",
            "kill @s",
        )
        # 3: RedstoneOverload (U, 3 circuit lanes 10b spaced 6t, middle lane safe gap, 12 HP)
        write_move(
            "RedstoneOverload",
            ["playsound minecraft:block.beacon.power_select hostile @a[distance=..48] ~ ~ ~ 1.3 0.6"],
            [
                *[
                    line
                    for t, dx in ((32, -3.5), (38, 3.5), (44, -3.5))
                    for line in (
                        at(t, hit_cmd(12, guard=f"positioned ^{dx:.1f} ^1 ^5 as @a[gamemode=survival,distance=..1.8]")),
                        at(t, hit_cmd(12, guard=f"positioned ^{dx:.1f} ^1 ^9 as @a[gamemode=survival,distance=..1.8]")),
                        at(t, f"particle minecraft:electric_spark ^{dx:.1f} ^1.2 ^7 0.4 0.3 3.5 0.05 18 normal @a[distance=..48]"),
                    )
                ],
                at("0..30", "particle minecraft:white_ash ^0 ^0.4 ^6 0.5 0.1 3.5 0.01 4 force @a[distance=..44]"),
            ],
        )
        # 4: RedstonePiston (2 piston walls closing with open gap centered at ^0 ^ ^5, 8 HP)
        fn(
            "redstonepiston/mark_gap",
            f"tag @a[tag={gap_tag},distance=..48] remove {gap_tag}",
            f"execute positioned ^0 ^ ^5 run tag @a[gamemode=survival,distance=..1.8] add {gap_tag}",
        )
        write_move(
            "RedstonePiston",
            ["playsound minecraft:block.piston.extend hostile @a[distance=..40] ~ ~ ~ 1.3 0.6"],
            [
                at(20, f"{call}redstonepiston/mark_gap"),
                at(20, hit_cmd(8, guard=f"positioned ^ ^1 ^5 as @a[gamemode=survival,tag=!{gap_tag},distance=..5.0]")),
                at(20, f"tag @a[tag={gap_tag},distance=..48] remove {gap_tag}"),
            ],
        )
        # 5: RedstoneFuse (Z-path burn t24/32/40, 8 HP)
        write_move(
            "RedstoneFuse",
            ["playsound minecraft:entity.creeper.primed hostile @a[distance=..40] ~ ~ ~ 1.1 1.2"],
            [
                *[
                    line
                    for t, dx, dz in ((24, -3, 4), (32, 3, 7), (40, -3, 10))
                    for line in (
                        at(t, hit_cmd(8, guard=f"positioned ^{dx} ^1 ^{dz} as @a[gamemode=survival,distance=..2.0]")),
                        at(t, f"particle minecraft:flame ^{dx} ^0.6 ^{dz} 0.8 0.2 0.8 0.04 16 normal @a[distance=..40]"),
                    )
                ],
            ],
        )

    elif boss_id == "master_samurai":
        # 1: ShogunIaidoDash (t16, ink dash 6b, 9 HP)
        write_move(
            "ShogunIaidoDash",
            ["playsound minecraft:entity.player.attack.sweep hostile @a[distance=..40] ~ ~ ~ 1.2 1.2"],
            [
                at("0..14", "particle minecraft:squid_ink ^ ^0.5 ^3.5 0.2 0.1 2.5 0.01 6 normal @a[distance=..40]"),
                at(16, hit_cmd(9, guard="positioned ^ ^1 ^3 as @a[gamemode=survival,distance=..1.8]")),
                at(16, hit_cmd(9, guard="positioned ^ ^1 ^6 as @a[gamemode=survival,distance=..1.8]")),
                at(16, f"execute if block ^ ^1 ^4.0 {OPEN} run tp @s ^ ^ ^4.0"),
                at(16, "particle minecraft:sweep_attack ^ ^1.2 ^3 0.6 0.2 2.2 0.01 6 normal @a[distance=..40]"),
            ],
        )
        # 2: ShogunParryCounter (t16..39 front guard, counters once when hit from front, vulnerable from behind, 8 HP)
        write_move(
            "ShogunParryCounter",
            [
                "tag @s remove tm.v5.parried",
                "playsound minecraft:item.shield.block hostile @a[distance=..40] ~ ~ ~ 1.1 1.4",
            ],
            [
                at("16..38", "particle minecraft:crit ^ ^1.2 ^1.0 0.4 0.4 0.2 0.02 3 normal @a[distance=..36]"),
                at("16..38", "execute store result score #ht v5.lock_hp run data get entity @s HurtTime"),
                at("16..38", "execute unless entity @s[tag=tm.v5.parried] if score #ht v5.lock_hp matches 1.. run tag @s add tm.v5.parry_check"),
                at(
                    "16..38",
                    "execute if entity @s[tag=tm.v5.parry_check] positioned ^ ^1 ^2.5 if entity @a[gamemode=survival,distance=..3.2] run " + hit_cmd(8, guard="positioned ^ ^1 ^2.5 as @a[gamemode=survival,distance=..3.2]").splitlines()[0],
                ),
                at(
                    "16..38",
                    "execute if entity @s[tag=tm.v5.parry_check] positioned ^ ^1 ^2.5 if entity @a[gamemode=survival,distance=..3.2] run " + hit_cmd(8, guard="positioned ^ ^1 ^2.5 as @a[gamemode=survival,distance=..3.2]").splitlines()[1],
                ),
                at("16..38", "execute if entity @s[tag=tm.v5.parry_check] run tag @s add tm.v5.parried"),
                at("16..38", "tag @s remove tm.v5.parry_check"),
            ],
        )
        # 3: ShogunCrimsonStorm (U, 6 blades in outer lanes t32, center dash t52, 12 HP)
        write_move(
            "ShogunCrimsonStorm",
            ["playsound minecraft:entity.ender_dragon.growl hostile @a[distance=..48] ~ ~ ~ 1.1 1.2"],
            [
                at(32, hit_cmd(12, guard="positioned ^-4 ^1 ^5 as @a[gamemode=survival,distance=..2.2]")),
                at(32, hit_cmd(12, guard="positioned ^4 ^1 ^5 as @a[gamemode=survival,distance=..2.2]")),
                at(42, hit_cmd(12, guard="positioned ^-4 ^1 ^9 as @a[gamemode=survival,distance=..2.2]")),
                at(42, hit_cmd(12, guard="positioned ^4 ^1 ^9 as @a[gamemode=survival,distance=..2.2]")),
                at(52, hit_cmd(12, guard="positioned ^0 ^1 ^6 as @a[gamemode=survival,distance=..2.2]")),
                at(52, "particle minecraft:sweep_attack ^ ^1.2 ^6 1.0 0.2 3.0 0.01 10 normal @a[distance=..44]"),
            ],
        )
        # 4: ShogunSheath (delayed X-slash at sheath sound t30, 8 HP)
        write_move(
            "ShogunSheath",
            ["playsound minecraft:item.trident.return hostile @a[distance=..40] ~ ~ ~ 1.2 0.9"],
            [
                at("0..20", "particle minecraft:cherry_leaves ^ ^0.4 ^6 1.8 0.1 1.8 0.01 5 normal @a[distance=..40]"),
                at(22, "playsound minecraft:block.anvil.use hostile @a[distance=..40] ~ ~ ~ 1.0 1.8"),
                at(22, hit_cmd(8, guard="positioned ^-2 ^1 ^4 as @a[gamemode=survival,distance=..1.6]")),
                at(22, hit_cmd(8, guard="positioned ^2 ^1 ^8 as @a[gamemode=survival,distance=..1.6]")),
                at(22, hit_cmd(8, guard="positioned ^2 ^1 ^4 as @a[gamemode=survival,distance=..1.6]")),
                at(22, hit_cmd(8, guard="positioned ^-2 ^1 ^8 as @a[gamemode=survival,distance=..1.6]")),
            ],
        )
        # 5: ShogunMoon (twin shadows +/-4b, real shadow at ^4 ^ ^6 slashes 7b at t26, 10 HP)
        bind_mark("shogunmoon/bind_real", "tm.v5.moon_real")
        write_move(
            "ShogunMoon",
            [
                f"execute at @s positioned ^4 ^ ^6 summon minecraft:marker run {call}shogunmoon/bind_real",
                "playsound minecraft:entity.phantom.swoop hostile @a[distance=..40] ~ ~ ~ 1.2 0.7",
            ],
            [
                at("0..24", f"execute as @e[type=marker,tag=tm.v5.moon_real,distance=..48] {TURN} at @s run particle minecraft:soul_fire_flame ~ ~0.6 ~ 0.3 0.2 0.3 0.01 3 force @a[distance=..40]"),
                at(26, hit_cmd(10, guard="positioned ^4 ^1 ^6 as @a[gamemode=survival,distance=..2.6]")),
                at(26, "particle minecraft:sweep_attack ^4 ^1.2 ^6 1.5 0.2 1.5 0.01 8 normal @a[distance=..40]"),
            ],
        )

    elif boss_id == "the_immortal":
        # 1: ImmortalBurrowAmbush (t24 erupt r=2, slow 1s, 8 HP)
        write_move(
            "ImmortalBurrowAmbush",
            ["playsound minecraft:block.gravel.break hostile @a[distance=..40] ~ ~ ~ 1.2 0.5"],
            [
                at("0..22", "particle minecraft:block{block_state:\"minecraft:coarse_dirt\"} ^ ^0.3 ^6 0.8 0.1 0.8 0.05 8 normal @a[distance=..40]"),
                at(24, hit_cmd(8, guard="positioned ^ ^1 ^6 as @a[gamemode=survival,distance=..2.2]")),
                at(24, "execute positioned ^ ^1 ^6 run effect give @a[gamemode=survival,distance=..2.2] minecraft:slowness 1 1 true"),
            ],
        )
        # 2: ImmortalSoulBite (t16 wedge 70 deg, heals +2 HP on hit, 8 HP)
        write_move(
            "ImmortalSoulBite",
            ["playsound minecraft:entity.wither_skeleton.ambient hostile @a[distance=..40] ~ ~ ~ 1.2 0.6"],
            [
                at(16, hit_cmd(8, guard="positioned ^ ^1 ^2.5 as @a[gamemode=survival,distance=..2.6]")),
                at(16, "execute if score @s v5.hits matches 1.. run " + heal_cmd(2).splitlines()[0]),
                at(16, "execute if score @s v5.hits matches 1.. run " + heal_cmd(2).splitlines()[1]),
                at(16, "execute if score @s v5.hits matches 1.. run " + heal_cmd(2).splitlines()[2]),
            ],
        )
        # 3: ImmortalUndyingSurge (U, 3 hollow shells burst spaced 8t from t30, 11 HP)
        write_move(
            "ImmortalUndyingSurge",
            ["playsound minecraft:item.totem.use hostile @a[distance=..48] ~ ~ ~ 0.9 0.5"],
            [
                *[
                    line
                    for t, dx, dz in ((30, -3.5, 4), (38, 3.5, 4), (46, 0, 8))
                    for line in (
                        at(t, hit_cmd(11, guard=f"positioned ^{dx:.1f} ^1 ^{dz:.1f} as @a[gamemode=survival,distance=..2.6]")),
                        at(t, f"particle minecraft:soul_fire_flame ^{dx:.1f} ^1.0 ^{dz:.1f} 1.4 0.6 1.4 0.05 18 normal @a[distance=..44]"),
                    )
                ],
            ],
        )
        # 4: ImmortalGrasp (t20 closing corridor 2x4, slow 1s, 7 HP)
        write_move(
            "ImmortalGrasp",
            ["playsound minecraft:entity.zombie_villager.converted hostile @a[distance=..40] ~ ~ ~ 1.0 0.6"],
            [
                at(20, hit_cmd(7, guard="positioned ^ ^1 ^4 as @a[gamemode=survival,distance=..2.0]")),
                at(20, "execute positioned ^ ^1 ^4 run effect give @a[gamemode=survival,distance=..2.0] minecraft:slowness 1 1 true"),
            ],
        )
        # 5: ImmortalHusk (leave decoy husk, true body steps back 4, husk falls forward 5b at t26, 9 HP)
        write_move(
            "ImmortalHusk",
            [
                f"execute if block ^ ^1 ^-3.5 {OPEN} run tp @s ^ ^ ^-3.5",
                "playsound minecraft:block.bone_block.break hostile @a[distance=..40] ~ ~ ~ 1.2 0.6",
            ],
            [
                at(26, hit_cmd(9, guard="positioned ^ ^1 ^4.5 as @a[gamemode=survival,distance=..2.4]")),
                at(26, "particle minecraft:poof ^ ^0.8 ^4.5 1.2 0.4 2.0 0.06 16 normal @a[distance=..40]"),
            ],
        )

    elif boss_id == "grimgar_bugbear":
        # 1: GrimgarEarthquakeSmash (3 radial branches 7b at t20, 9 HP)
        write_move(
            "GrimgarEarthquakeSmash",
            ["playsound minecraft:entity.ravager.step hostile @a[distance=..40] ~ ~ ~ 1.3 0.5"],
            [
                *[
                    at(20, hit_cmd(9, guard=f"positioned ^{math.sin(math.radians(ang)) * d:.2f} ^0.8 ^{math.cos(math.radians(ang)) * d:.2f} as @a[gamemode=survival,distance=..1.6]"))
                    for ang in (-35, 0, 35)
                    for d in (3, 6)
                ],
                at(20, "particle minecraft:explosion ^ ^0.6 ^4 1.2 0.4 1.2 0.04 4 normal @a[distance=..40]"),
            ],
        )
        # 2: GrimgarFrenzyCleave (diagonal cleave t18 + reverse pull t30, 8 HP)
        write_move(
            "GrimgarFrenzyCleave",
            ["playsound minecraft:entity.player.attack.strong hostile @a[distance=..40] ~ ~ ~ 1.2 0.6"],
            [
                at(18, hit_cmd(8, guard="positioned ^ ^1 ^3.5 as @a[gamemode=survival,distance=..2.8]")),
                at(30, hit_cmd(8, guard="positioned ^ ^1 ^3.5 as @a[gamemode=survival,distance=..2.8]")),
                at(30, "particle minecraft:sweep_attack ^ ^1.2 ^3.5 1.4 0.3 1.4 0.02 6 normal @a[distance=..40]"),
            ],
        )
        # 3: GrimgarWarlordRampage (U, L-path slam at t30 & t46 r=2.5, 12 HP)
        write_move(
            "GrimgarWarlordRampage",
            ["playsound minecraft:event.raid.horn hostile @a[distance=..48] ~ ~ ~ 1.2 0.7"],
            [
                at(30, hit_cmd(12, guard="positioned ^0 ^1 ^6 as @a[gamemode=survival,distance=..2.5]")),
                at(46, hit_cmd(12, guard="positioned ^5 ^1 ^6 as @a[gamemode=survival,distance=..2.5]")),
                at(46, "particle minecraft:explosion ^5 ^1 ^6 0.6 0.4 0.6 0.02 4 normal @a[distance=..48]"),
            ],
        )
        # 4: GrimgarBoulder (rolling bounce marks at t22 z=6 and t34 z=10, 8 HP)
        write_move(
            "GrimgarBoulder",
            ["playsound minecraft:block.stone.break hostile @a[distance=..40] ~ ~ ~ 1.2 0.5"],
            [
                at(22, hit_cmd(8, guard="positioned ^ ^1 ^6 as @a[gamemode=survival,distance=..2.0]")),
                at(34, hit_cmd(8, guard="positioned ^ ^1 ^10 as @a[gamemode=survival,distance=..2.0]")),
            ],
        )
        # 5: GrimgarDrum (3 drum waves rotating 80 deg arcs every 10t, 9 HP)
        write_move(
            "GrimgarDrum",
            ["playsound minecraft:block.note_block.basedrum hostile @a[distance=..44] ~ ~ ~ 1.4 0.5"],
            [
                *[
                    line
                    for t, ang in ((24, -60), (34, 0), (44, 60))
                    for line in (
                        at(t, hit_cmd(9, guard=f"positioned ^{math.sin(math.radians(ang)) * 6:.2f} ^1 ^{math.cos(math.radians(ang)) * 6:.2f} as @a[gamemode=survival,distance=..3.4]")),
                        at(t, f"particle minecraft:poof ^{math.sin(math.radians(ang)) * 6:.2f} ^0.6 ^{math.cos(math.radians(ang)) * 6:.2f} 1.5 0.3 1.5 0.05 14 normal @a[distance=..44]"),
                    )
                ],
            ],
        )

    elif boss_id == "morbex_feared":
        # 1: MorbexDreadBarrage (5 skull rays spaced 15 deg, middle gap empty, t20, 7 HP)
        write_move(
            "MorbexDreadBarrage",
            ["playsound minecraft:entity.wither.shoot hostile @a[distance=..44] ~ ~ ~ 1.1 0.8"],
            [
                *[
                    at(20, hit_cmd(7, guard=f"positioned ^{math.sin(math.radians(ang)) * 8:.2f} ^1.2 ^{math.cos(math.radians(ang)) * 8:.2f} as @a[gamemode=survival,distance=..1.6]"))
                    for ang in (-30, -15, 15, 30)
                ],
                at(20, "particle minecraft:soul ^ ^1.2 ^8 3.0 0.3 2.0 0.04 16 normal @a[distance=..44]"),
            ],
        )
        # 2: MorbexVoidRitual (4 seals diagonals t26 -> center collapse t38, 9 HP)
        write_move(
            "MorbexVoidRitual",
            ["playsound minecraft:entity.evoker.prepare_summon hostile @a[distance=..40] ~ ~ ~ 1.2 0.7"],
            [
                at(26, hit_cmd(9, guard="positioned ^-3 ^1 ^3 as @a[gamemode=survival,distance=..1.8]")),
                at(26, hit_cmd(9, guard="positioned ^3 ^1 ^9 as @a[gamemode=survival,distance=..1.8]")),
                at(38, hit_cmd(9, guard="positioned ^0 ^1 ^6 as @a[gamemode=survival,distance=..2.6]")),
            ],
        )
        # 3: MorbexSoulHarvest (U, shadow line 2b wide back to boss at t32, heals +2 HP, 11 HP)
        write_move(
            "MorbexSoulHarvest",
            ["playsound minecraft:entity.evoker.cast_spell hostile @a[distance=..48] ~ ~ ~ 1.3 0.6"],
            [
                at(32, hit_cmd(11, guard="positioned ^ ^1 ^4 as @a[gamemode=survival,distance=..2.0]")),
                at(32, hit_cmd(11, guard="positioned ^ ^1 ^8 as @a[gamemode=survival,distance=..2.0]")),
                at(32, "execute if score @s v5.hits matches 1.. run " + heal_cmd(2).splitlines()[0]),
                at(32, "execute if score @s v5.hits matches 1.. run " + heal_cmd(2).splitlines()[1]),
                at(32, "execute if score @s v5.hits matches 1.. run " + heal_cmd(2).splitlines()[2]),
            ],
        )
        # 4: MorbexLantern (rear lantern shoots triangle toward boss 7b at t22, 7 HP)
        write_move(
            "MorbexLantern",
            ["playsound minecraft:block.lantern.hit hostile @a[distance=..40] ~ ~ ~ 1.2 0.8"],
            [
                at(22, hit_cmd(7, guard="positioned ^ ^1 ^5 as @a[gamemode=survival,distance=..2.4]")),
                at(22, "particle minecraft:soul_fire_flame ^ ^1.2 ^6 1.2 0.3 2.0 0.04 14 normal @a[distance=..40]"),
            ],
        )
        # 5: MorbexTithe (two orbs converge at center z=6 t26, blast r=2.2, 9 HP)
        write_move(
            "MorbexTithe",
            ["playsound minecraft:block.bell.use hostile @a[distance=..40] ~ ~ ~ 1.1 1.4"],
            [
                at(26, hit_cmd(9, guard="positioned ^ ^1 ^6 as @a[gamemode=survival,distance=..2.2]")),
                at(26, "particle minecraft:witch ^ ^1.2 ^6 1.4 0.5 1.4 0.06 20 normal @a[distance=..40]"),
            ],
        )

    elif boss_id == "blighted_marrow":
        # 1: MarrowPlagueNova (t22 spore cone 100 deg, 7 HP)
        write_move(
            "MarrowPlagueNova",
            ["playsound minecraft:entity.husk.ambient hostile @a[distance=..40] ~ ~ ~ 1.2 0.5"],
            [
                at(22, hit_cmd(7, guard="positioned ^ ^1 ^3.5 as @a[gamemode=survival,distance=..3.2]")),
                at(22, "particle minecraft:spore_blossom_air ^ ^1.0 ^3.5 2.0 0.5 2.0 0.04 20 normal @a[distance=..40]"),
            ],
        )
        # 2: MarrowBlightCleave (t16 bone blade arc, 8 HP)
        write_move(
            "MarrowBlightCleave",
            ["playsound minecraft:entity.wither_skeleton.hurt hostile @a[distance=..40] ~ ~ ~ 1.1 0.7"],
            [
                at(16, hit_cmd(8, guard="positioned ^ ^1 ^3.0 as @a[gamemode=survival,distance=..2.8]")),
            ],
        )
        # 3: MarrowPestilenceStorm (U, twin opposing clouds leaving 3b white-flower corridor, t32..68, 11 HP)
        write_move(
            "MarrowPestilenceStorm",
            ["playsound minecraft:entity.wither.spawn hostile @a[distance=..48] ~ ~ ~ 0.9 1.2"],
            [
                *[
                    line
                    for t in (32, 44, 56, 68)
                    for line in (
                        at(t, hit_cmd(11, guard="positioned ^-3.8 ^1 ^6 as @a[gamemode=survival,distance=..2.2]")),
                        at(t, hit_cmd(11, guard="positioned ^3.8 ^1 ^6 as @a[gamemode=survival,distance=..2.2]")),
                        at(t, "particle minecraft:spore_blossom_air ^0 ^0.4 ^6 0.8 0.1 2.5 0.01 6 force @a[distance=..44]"),
                    )
                ],
            ],
        )
        # 4: MarrowPods (3 staggered bursts t24/34/44 r=2, 7 HP)
        write_move(
            "MarrowPods",
            ["playsound minecraft:block.slime_block.break hostile @a[distance=..40] ~ ~ ~ 1.2 0.6"],
            [
                *[
                    at(t, hit_cmd(7, guard=f"positioned ^{dx} ^1 ^{dz} as @a[gamemode=survival,distance=..2.0]"))
                    for t, dx, dz in ((24, -3, 5), (34, 0, 7.5), (44, 3, 10))
                ],
            ],
        )
        # 5: MarrowGraft (rib cage closing 6x4 leaving 2 staggered door gaps, t28, 9 HP)
        fn(
            "marrowgraft/mark_gap",
            f"tag @a[tag={gap_tag},distance=..48] remove {gap_tag}",
            f"execute positioned ^-2 ^ ^6 run tag @a[gamemode=survival,distance=..1.4] add {gap_tag}",
            f"execute positioned ^2 ^ ^6 run tag @a[gamemode=survival,distance=..1.4] add {gap_tag}",
        )
        write_move(
            "MarrowGraft",
            ["playsound minecraft:block.bone_block.place hostile @a[distance=..40] ~ ~ ~ 1.3 0.5"],
            [
                at(28, f"{call}marrowgraft/mark_gap"),
                at(28, hit_cmd(9, guard=f"positioned ^ ^1 ^6 as @a[gamemode=survival,tag=!{gap_tag},distance=..3.4]")),
                at(28, f"tag @a[tag={gap_tag},distance=..48] remove {gap_tag}"),
            ],
        )

    elif boss_id == "blazing_devil":
        # 1: DevilHellfireTrident (throw t20, 3-prong fire burst t30, 9 HP)
        write_move(
            "DevilHellfireTrident",
            ["playsound minecraft:item.trident.throw hostile @a[distance=..40] ~ ~ ~ 1.2 0.6"],
            [
                at(20, hit_cmd(9, guard="positioned ^ ^1 ^7 as @a[gamemode=survival,distance=..1.8]")),
                *[
                    at(30, hit_cmd(9, guard=f"positioned ^{math.sin(math.radians(ang)) * 3:.2f} ^1 ^{7 + math.cos(math.radians(ang)) * 3:.2f} as @a[gamemode=survival,distance=..1.6]"))
                    for ang in (-35, 0, 35)
                ],
                at(30, "particle minecraft:flame ^ ^1.0 ^7 1.6 0.4 1.6 0.06 20 normal @a[distance=..44]"),
            ],
        )
        # 2: DevilInfernoDive (diagonal strip 2x8 at t26, 10 HP)
        write_move(
            "DevilInfernoDive",
            ["playsound minecraft:entity.blaze.shoot hostile @a[distance=..44] ~ ~ ~ 1.3 0.5"],
            [
                at(26, hit_cmd(10, guard="positioned ^ ^1 ^4 as @a[gamemode=survival,distance=..2.0]")),
                at(26, hit_cmd(10, guard="positioned ^ ^1 ^8 as @a[gamemode=survival,distance=..2.0]")),
                at(26, "particle minecraft:lava ^ ^1.0 ^6 0.8 0.3 3.5 0.05 16 normal @a[distance=..44]"),
            ],
        )
        # 3: DevilBrimstoneNova (U, 3 petals t30, rotated +30 deg second wave t46, 12 HP)
        write_move(
            "DevilBrimstoneNova",
            ["playsound minecraft:entity.generic.explode hostile @a[distance=..48] ~ ~ ~ 1.1 0.5"],
            [
                *[
                    at(30, hit_cmd(12, guard=f"positioned ^{math.sin(math.radians(ang)) * d:.2f} ^1 ^{math.cos(math.radians(ang)) * d:.2f} as @a[gamemode=survival,distance=..2.0]"))
                    for ang in (0, 120, 240)
                    for d in (4, 8)
                ],
                *[
                    at(46, hit_cmd(12, guard=f"positioned ^{math.sin(math.radians(ang)) * d:.2f} ^1 ^{math.cos(math.radians(ang)) * d:.2f} as @a[gamemode=survival,distance=..2.0]"))
                    for ang in (30, 150, 270)
                    for d in (4, 8)
                ],
            ],
        )
        # 4: DevilBrand (3-claw rear tail brand at t22, 7 HP)
        write_move(
            "DevilBrand",
            ["playsound minecraft:entity.blaze.burn hostile @a[distance=..40] ~ ~ ~ 1.1 0.8"],
            [
                *[
                    at(22, hit_cmd(7, guard=f"positioned ^{dx:.1f} ^1 ^-4 as @a[gamemode=survival,distance=..1.4]"))
                    for dx in (-2.0, 0.0, 2.0)
                ],
            ],
        )
        # 5: DevilKiln (chains from flanks leaving safe cooled center 3b, t26, 9 HP)
        fn(
            "devilkiln/mark_gap",
            f"tag @a[tag={gap_tag},distance=..48] remove {gap_tag}",
            f"execute positioned ^ ^ ^4 run tag @a[gamemode=survival,distance=..1.8] add {gap_tag}",
        )
        write_move(
            "DevilKiln",
            ["playsound minecraft:block.chain.break hostile @a[distance=..40] ~ ~ ~ 1.2 0.6"],
            [
                at(26, f"{call}devilkiln/mark_gap"),
                at(26, hit_cmd(9, guard=f"positioned ^ ^1 ^4 as @a[gamemode=survival,tag=!{gap_tag},distance=..5.0]")),
                at(26, f"tag @a[tag={gap_tag},distance=..48] remove {gap_tag}"),
            ],
        )

    elif boss_id == "mimic":
        from v5_mimic import BITE, COINS, JAW_RADIUS, LAND, LASH, LASH_RADIUS, ROW

        # Test visibility before applying the hit. Only the two contact volumes
        # can enter this function. Keep the pull scoped to that same victim.
        lash = call + "mimictonguelash/"
        fn(
            "mimictonguelash/trace",
            f"execute unless block ~ ~ ~ {OPEN} run return 0",
            "execute positioned ~ ~-1.45 ~ if entity @s[distance=..0.56] run return run scoreboard players set #visible v5.hits 1",
            "scoreboard players remove #steps v5.hits 1",
            f"execute if score #steps v5.hits matches 1.. positioned ^ ^ ^0.25 run {lash}trace",
        )
        fn(
            "mimictonguelash/attempt",
            "scoreboard players set #visible v5.hits 0",
            "scoreboard players set #steps v5.hits 32",
            lash + "trace",
            "execute unless score #visible v5.hits matches 1 run return 0",
            f"{lash}connect with storage {store_hit}",
        )
        fn(
            "mimictonguelash/connect",
            "$execute if entity @s[tag=tm.v5.hit.$(uid).$(turn)] run return 0",
            f"{call}hit_apply with storage {store_hit}",
            f"execute at @s facing entity @n[type=minecraft:{carrier},tag={cast_tag},distance=..24] feet rotated ~ 0 run {lash}pull",
        )
        safe_slide("mimictonguelash/pull", (0.375, 0.75, 1.125, 1.5))
        write_move(
            "MimicTongueLash",
            ["playsound minecraft:entity.frog.tongue hostile @a[distance=..40] ~ ~ ~ 0.9 0.65"],
            [
                at(8, "particle minecraft:dripping_honey ^ ^1.75 ^1.5 0.14 0.1 0.12 0 4 normal @a[distance=..36]"),
                at(12, "playsound minecraft:entity.fishing_bobber.throw hostile @a[distance=..40] ~ ~ ~ 1.1 0.72"),
                at(16, f"data modify storage {store_hit} dmg set value 7"),
                *[at(16, f"execute positioned ^ ^1 ^{z} as @a[gamemode=survival,distance=..{LASH_RADIUS}] positioned ^ ^ ^-{z} facing entity @s eyes run {lash}attempt") for z in LASH],
                at(16, "playsound minecraft:entity.slime.attack hostile @a[distance=..40] ^ ^1 ^6 1.1 0.9"),
                at(18, "particle minecraft:item_slime ^ ^1 ^6 0.44 0.22 0.37 0.11 10 normal @a[distance=..36]"),
                at(24, "playsound minecraft:entity.fishing_bobber.retrieve hostile @a[distance=..40] ~ ~ ~ 0.85 0.72"),
            ],
        )
        write_move(
            "MimicLeapingChomp",
            ["playsound minecraft:block.chest.locked hostile @a[distance=..40] ~ ~ ~ 1.1 0.68"],
            [
                at(10, "playsound minecraft:entity.goat.long_jump hostile @a[distance=..40] ~ ~ ~ 0.92 0.8"),
                at(12, "particle minecraft:poof ~ ~0.2 ~ 0.73 0.1 0.38 0.06 9 normal @a[distance=..36]"),
                at(20, "playsound minecraft:block.iron_trapdoor.open hostile @a[distance=..40] ^ ^2 ^4 0.8 0.74"),
                at(24, hit_cmd(9, guard=f"positioned ^ ^0.9 ^{LAND} as @a[gamemode=survival,distance=..{JAW_RADIUS}]")),
                at(24, "playsound minecraft:entity.zombie.attack_wooden_door hostile @a[distance=..40] ^ ^1 ^4 1.1 0.8"),
                at(24, "particle minecraft:block{block_state:'minecraft:spruce_planks'} ^ ^0.3 ^4 0.91 0.16 0.91 0.18 18 normal @a[distance=..36]"),
                at(26, "execute if score @s v5.hits matches 0 run scoreboard players set @s v5.rec_t 24"),
                at(26, "execute if score @s v5.hits matches 0 run tag @s add tm.v4.open"),
                at(28, "execute if score @s v5.hits matches 0 run playsound minecraft:block.chain.break hostile @a[distance=..40] ^ ^1 ^4 0.82 0.65"),
                at(46, "playsound minecraft:block.wood.fall hostile @a[distance=..40] ~ ~ ~ 0.85 0.76"),
            ],
        )
        for idx in range(1, len(COINS)+1):
            bind_mark(f"mimiccointrap/bind_{idx}", "tm.v5.coin_live")
        write_move(
            "MimicCoinTrap",
            [
                *[f"execute positioned ^{dx} ^ ^{ROW} summon minecraft:marker run {call}mimiccointrap/bind_{i}" for i, dx in enumerate(COINS, 1)],
                "playsound minecraft:block.chain.hit hostile @a[distance=..40] ~ ~ ~ 0.88 1.6",
            ],
            [
                *[at(t, f"playsound minecraft:block.amethyst_block.hit hostile @a[distance=..40] ^{x} ^2 ^2 0.84 {pitch}") for t,x,pitch in ((6,-1,0.87),(10,0,1.52),(14,1,1.14))],
                at(18, f"execute as @e[type=marker,tag=tm.v5.coin_live,distance=..48] {TURN} at @s run particle minecraft:electric_spark ~ ~0.28 ~ 0.54 0.12 0.54 0.05 8 normal @a[distance=..36]"),
                at(22, f"execute as @e[type=marker,tag=tm.v5.coin_live,distance=..48] {TURN} at @s run {call}mimiccointrap/bite"),
                at(26, f"execute as @e[type=marker,tag=tm.v5.coin_live,distance=..48] {TURN} run kill @s"),
                at(32, "playsound minecraft:entity.item.pickup hostile @a[distance=..40] ^ ^0.4 ^4 0.72 0.52"),
            ],
        )
        fn(
            "mimiccointrap/bite",
            hit_cmd(6, guard=f"as @a[gamemode=survival,distance=..{BITE}]"),
            "playsound minecraft:entity.evoker_fangs.attack hostile @a[distance=..36] ~ ~ ~ 0.92 1.4",
            "particle minecraft:wax_on ~ ~0.6 ~ 0.39 0.35 0.39 0.1 8 normal @a[distance=..36]",
        )

    elif boss_id == "royal_guard":
        from v5_guard import FRONT, HEIGHT, RADIUS, STANDARD, STEPS, THRUST, WEDGE

        # Build the union before applying contact. A target in overlapping
        # samples can be shoved once per step and damaged only once per cast.
        def contact(path, samples, damage, push=False):
            tag = "tm.v5.guard_contact"
            marked = f"@a[gamemode=survival,tag={tag},distance=..12]"
            fn(
                path,
                f"tag {marked} remove {tag}",
                *[
                    f"execute positioned ^{x} ^{HEIGHT} ^{z} run tag @a[gamemode=survival,distance=..{RADIUS}] add {tag}"
                    for x,z in samples
                ],
                f"data modify storage {store_hit} dmg set value {damage}",
                f"execute as {marked} run {call}hit_apply with storage {store_hit}",
                # positioned as keeps the fixed yaw, even for a fleeing victim.
                *([f"execute as {marked} positioned as @s run {call}guardphalanxwall/push"] if push else []),
                f"tag {marked} remove {tag}",
            )

        contact("guardspearthrust/strike", THRUST, 8)
        write_move(
            "GuardSpearThrust",
            ["playsound minecraft:item.armor.equip_chain hostile @a[distance=..40] ~ ~ ~ 0.94 0.84"],
            [
                at(8, "playsound minecraft:item.trident.return hostile @a[distance=..40] ^ ^2 ^2 0.91 1.47"),
                at(12, "particle minecraft:electric_spark ^ ^1.5 ^3.5 0.1 0.1 0.04 0.07 4 normal @a[distance=..36]"),
                at(14, "playsound minecraft:item.trident.throw hostile @a[distance=..40] ^ ^1 ^4 1.1 0.89"),
                at(16, call+"guardspearthrust/strike"),
                at(16, "particle minecraft:crit ^ ^1 ^5.25 0.31 0.26 0.4 0.14 12 normal @a[distance=..36]"),
                at(16, "playsound minecraft:item.trident.hit_ground hostile @a[distance=..40] ^ ^1 ^5 0.88 1.33"),
                at(24, "playsound minecraft:block.grindstone.use hostile @a[distance=..40] ^ ^1 ^2 0.52 1.74"),
            ],
        )
        safe_slide("guardphalanxwall/push", (0.25, 0.5, 0.75, 1.0))
        for t,z in STEPS:
            contact(f"guardphalanxwall/front_{t}", [(x,z) for x in FRONT], 6, push=True)
        write_move(
            "GuardPhalanxWall",
            ["playsound minecraft:item.shield.block hostile @a[distance=..40] ~ ~ ~ 1.15 0.62"],
            [
                at(10, "playsound minecraft:block.iron_trapdoor.open hostile @a[distance=..40] ^ ^1 ^1 1.02 0.69"),
                at(16, "playsound minecraft:block.chain.place hostile @a[distance=..40] ^ ^1 ^2 0.9 0.82"),
                *[
                    line
                    for (t,z),pitch in zip(STEPS,(1.18,0.96,0.68))
                    for line in (
                        at(t, f"{call}guardphalanxwall/front_{t}"),
                        at(t, f"playsound minecraft:block.anvil.land hostile @a[distance=..40] ^ ^1 ^{z} 0.74 {pitch}"),
                        at(t, f"particle minecraft:poof ^ ^0.24 ^{z} 1.2 0.11 0.12 0.04 9 normal @a[distance=..36]"),
                    )
                ],
                at(38, "playsound minecraft:block.iron_trapdoor.close hostile @a[distance=..40] ^ ^1 ^5 0.83 0.61"),
            ],
        )
        bind_mark("guardbannerpin/bind_banner", "tm.v5.banner")
        contact("guardbannerpin/return_wave", WEDGE, 8)
        write_move(
            "GuardBannerPin",
            [
                f"execute positioned ^ ^ ^{STANDARD} summon minecraft:marker run {call}guardbannerpin/bind_banner",
                "playsound minecraft:block.bell.use hostile @a[distance=..40] ^ ^0.5 ^6 0.77 1.18",
            ],
            [
                at(12, "playsound minecraft:entity.breeze.shoot hostile @a[distance=..40] ^ ^5 ^4 1 0.78"),
                at(20, f"execute as @e[type=marker,tag=tm.v5.banner,distance=..16] {TURN} at @s run particle minecraft:campfire_cosy_smoke ~ ~0.1 ~ 0.31 0.04 0.31 0.01 2 normal @a[distance=..36]"),
                at(20, "playsound minecraft:item.trident.hit_ground hostile @a[distance=..40] ^ ^ ^6 1.04 0.58"),
                at(22, "playsound minecraft:entity.evoker.prepare_attack hostile @a[distance=..40] ^ ^1 ^5 0.75 1.88"),
                at(24, call+"guardbannerpin/return_wave"),
                at(24, "playsound minecraft:entity.evoker_fangs.attack hostile @a[distance=..40] ^ ^0.5 ^2 1.06 0.74"),
                at(24, "particle minecraft:wax_off ^ ^0.65 ^2 1.15 0.28 0.58 0.09 15 normal @a[distance=..36]"),
                at(40, "playsound minecraft:block.wool.break hostile @a[distance=..40] ^ ^2 ^6 0.94 0.56"),
                at(48, f"execute as @e[type=marker,tag=tm.v5.banner,distance=..16] {TURN} run kill @s"),
            ],
        )

    elif boss_id == "witch_kaidaia":
        from v5_coven import CANDLES, FIRE, FOCUS, GLASS, REFLECTIONS, REFUGE, SISTERS, SPLASH

        def cue(sound, pitch, point="^ ^1.6 ^", volume=1.0):
            return f"playsound minecraft:{sound} hostile @a[distance=..40] {point} {volume} {pitch}"

        # Sample the full witch footprint at the actual gate, in the locked
        # cast frame. A blocked gate fizzles without moving to an unmarked tile.
        gates = [at(4, cue("item.book.page_turn", 0.73)), at(22, cue("item.book.page_turn", 1.24))]
        for t, x, z, sister in SISTERS:
            site = f"^{x} ^ ^{z}"
            key = f"witchsummonsisters/{sister}"
            guards = []
            for dx in (-0.31, 0.31):
                for dz in (-0.31, 0.31):
                    guards.append(f"execute unless block ~{dx} ~-0.1 ~{dz} #{NS}:v4_floor run return 0")
                    for dy in (0, 1, 1.96):
                        guards.append(f"execute unless block ~{dx} ~{dy} ~{dz} {OPEN} run return 0")
            fn(key, *guards, f"function {NS}:dp_boss/spawn/{sister}",
               cue("entity.illusioner.mirror_move", 0.8 if x < 0 else 1.3, "~ ~1 ~"),
               "particle minecraft:reverse_portal ~ ~1 ~ 0.44 0.82 0.24 0.04 17 normal @a[distance=..40]")
            gates.extend([
                at(t-8, cue("block.enchantment_table.use", 0.8 if x < 0 else 1.2, site)),
                at(t, f"execute unless entity @e[type=minecraft:witch,tag=tm.bid.{sister},distance=..32] positioned {site} run {call}{key}"),
            ])
        write_move("WitchSummonSisters", ["tag @s add tm.v5.intro_done"], gates)

        focus = f"^ ^1 ^{FOCUS}"
        splash = f"@a[gamemode=survival,distance=..{SPLASH}]"
        write_move(
            "WitchHexPotion",
            [cue("item.bottle.fill", 1.27)],
            [
                at(14, cue("entity.witch.throw", 0.89)),
                at(22, cue("item.bottle.empty", 1.73, "^ ^3.34 ^4.5", 0.6)),
                at(26, hit_cmd(6, guard=f"positioned {focus} as {splash}")),
                at(26, f"execute positioned {focus} run effect give {splash} minecraft:poison 2 0 true"),
                at(26, cue("entity.splash_potion.break", 0.79, focus, 1.2)),
                at(26, f"particle minecraft:witch {focus} 0.77 0.38 0.77 0.04 21 normal @a[distance=..40]"),
                at(32, cue("block.brewing_stand.brew", 1.5, focus, 0.49)),
            ],
        )
        lights = []
        for i, (t, x, z) in enumerate(CANDLES):
            tip = f"^{x} ^1.7 ^{FOCUS+z:.2f}"
            lights.extend([
                at(t, cue("item.flintandsteel.use", 0.71 + i * 0.32, tip)),
                at(t, f"particle minecraft:flame {tip} 0.11 0.17 0.11 0.014 5 normal @a[distance=..40]"),
                at(34+4*i, cue("block.candle.extinguish", 1.3 - i * 0.26, tip, 0.67)),
            ])
        write_move(
            "WitchCovenRitual",
            [cue("block.beacon.activate", 1.42, focus, 0.66)],
            [
                *lights,
                at(24, hit_cmd(8, guard=f"positioned {focus} as @a[gamemode=survival,distance={REFUGE}..{FIRE}]")),
                at(24, cue("item.firecharge.use", 0.54, focus, 1.32)),
            ],
        )
        # Two individual footprints, one debt per UID and turn.
        mirrors = []
        for t, x in REFLECTIONS:
            point = f"^{x} ^1 ^{FOCUS}"
            mirrors.extend([
                at(t-18, cue("block.amethyst_block.chime", 1.51 if x == 0 else 0.9, point)),
                at(t-2, cue("entity.sheep.shear", 1.2 if x == 0 else 0.77, point)),
                at(t, hit_cmd(7, guard=f"positioned {point} as @a[gamemode=survival,distance=..{GLASS}]")),
                at(t, cue("block.glass.break", 1.43 if x == 0 else 0.71, point, 1.18)),
                at(t, f"particle minecraft:end_rod {point} 0.38 0.59 0.26 0.096 12 normal @a[distance=..40]"),
            ])
        write_move("WitchMirrorDebt", [cue("block.chain.place", 1.4)], mirrors)

    elif boss_id == "fair_challenger":
        from v5_challenger import DASH, FAN, GATE, HALF, LANE, LENGTH, PAN, REACH, WAVES

        def cue(sound, pitch, point="^ ^2 ^", volume=1):
            return f"playsound minecraft:{sound} hostile @a[distance=..44] {point} {volume} {pitch}"

        # Clip the target's feet against local planes. A distant sphere is
        # tangent to each plane. Sagitta < 0.005 blocks over the 6-block arena.
        # Only @s is queried. No entity or chunk is loaded at the far point.
        def plane(x, y, z, limit=0):
            d = 4096
            center = " ".join(f"^{a*d:.6f}" for a in (x, y, z))
            return f"execute positioned {center} unless entity @s[distance=..{d+limit+.002:.4f}] run return 0"

        def slab(axis, half):
            return [plane(*(s * v for v in axis), half) for s in (-1, 1)]

        apply = f"{call}hit_apply with storage {store_hit}"
        height = slab((0, 1, 0), 1.75)
        a = math.radians(FAN)
        fn(
            "challengerroyalcleave/contact",
            *height,
            plane(math.cos(a), 0, math.sin(a)),
            plane(-math.cos(a), 0, math.sin(a)),
            apply,
        )
        fn(
            "challengerroyalcleave/strike",
            f"data modify storage {store_hit} dmg set value 8",
            f"execute as @a[gamemode=survival,distance=..{REACH}] run {call}challengerroyalcleave/contact",
        )
        write_move(
            "ChallengerRoyalCleave",
            [cue("item.armor.equip_gold", 1.31)],
            [
                at(8, cue("entity.experience_orb.pickup", 1.45, "^0.56 ^3.66 ^1.46", 0.55)),
                at(14, cue("block.chain.hit", 1.64, "^ ^2.86 ^1.82")),
                at(16, cue("entity.player.attack.sweep", 0.66)),
                at(18, call + "challengerroyalcleave/strike"),
                at(18, cue("item.trident.hit_ground", 1.28, "^ ^2 ^3")),
                at(18, "particle minecraft:crit ^ ^2 ^3.6 0.52 0.18 0.29 0.12 9 normal @a[distance=..40]"),
                at(32, cue("item.armor.equip_leather", 0.79)),
            ],
        )

        # Half-block slices advance from the caster, stopping on the first
        # obstruction. Each slice is in the immutable attack frame. Validate
        # the wider entity footprint and floor separately before the lunge.
        path = "challengerjudgmentthrust/"
        fn(path + "slice", *height, *slab((1, 0, 0), LANE), *slab((0, 0, 1), 0.25), apply)
        safe_slide(path + "dash", [i / 4 for i in range(1, 4 * DASH + 1)])
        fn(
            path + "block",
            cue("item.shield.block", 0.82, "~ ~1 ~"),
            "particle minecraft:crit ~ ~1 ~ 0.17 0.24 0.17 0.09 10 normal @a[distance=..40]",
            f"execute as @e[type=item_display,tag=tm.v5.cast.challengerjudgmentthrust,distance=..20] {TURN} run kill @s",
        )
        sweep = [f"data modify storage {store_hit} dmg set value 9"]
        for i in range(2 * LENGTH):
            mid = i / 2 + 0.25
            for dy in (0, 1):
                sweep.append(
                    f"execute positioned ^ ^ ^{mid} unless block ~ ~{dy} ~ {OPEN} run return run {call}{path}block"
                )
            sweep.append(
                f"execute positioned ^ ^ ^{mid} as @a[gamemode=survival,distance=..2] run {call}{path}slice"
            )
            if i + 1 == 2 * DASH:
                sweep.append(call + path + "dash")
        sweep.append(cue("block.decorated_pot.shatter", 1.38, f"^ ^2.4 ^{LENGTH}"))
        fn(path + "strike", *sweep)
        write_move(
            "ChallengerJudgmentThrust",
            [cue("item.armor.equip_iron", 1.32)],
            [
                at(8, cue("block.piston.extend", 1.66, f"^ ^2.4 ^{LENGTH}", 0.58)),
                at(16, cue("item.crossbow.loading_end", 1.24)),
                at(18, cue("entity.breeze.shoot", 1.37)),
                at(20, call + path + "strike"),
                at(30, cue("block.amethyst_cluster.break", 0.78, f"^ ^0.3 ^{LENGTH}", 0.63)),
            ],
        )
        x, z = PAN
        fn("challengerscale/contact", *height, *slab((1, 0, 0), HALF), *slab((0, 0, 1), HALF), apply)
        fn(
            "challengerscale/strike",
            f"data modify storage {store_hit} dmg set value 7",
            f"execute positioned ^{x} ^ ^{z} as @a[gamemode=survival,distance=..3] run {call}challengerscale/contact",
        )
        write_move(
            "ChallengerScale",
            [cue("block.chain.place", 0.72)],
            [
                at(8, cue("block.iron_trapdoor.open", 0.74, f"^ ^4 ^{z}")),
                at(14, cue("block.chain.step", 1.47, f"^{x} ^3 ^{z}")),
                at(18, cue("block.chain.break", 0.81, f"^{x} ^3 ^{z}")),
                at(22, call + "challengerscale/strike"),
                at(22, cue("block.anvil.land", 0.59, f"^{x} ^ ^{z}", 1.15)),
                at(
                    22,
                    f"particle minecraft:poof ^{x} ^0.12 ^{z} 0.73 0.04 0.73 0.046 14 normal @a[distance=..40]",
                ),
                at(34, cue("block.iron_trapdoor.close", 1.26, f"^ ^4 ^{z}", 0.65)),
            ],
        )

        path = "challengerduel/"
        fn(path + "mark_gap", plane(0, 0, 1), *slab((1, 0, 0), GATE), f"tag @s add {gap_tag}")
        safe_slide(path + "pull", (0.25, 0.5, 0.75, 1))
        fn(
            path + "contact",
            "$execute if entity @s[tag=tm.v5.hit.$(uid).$(turn)] run return 0",
            apply,
            f"execute facing entity @s feet rotated ~180 0 positioned as @s run {call}{path}pull",
        )
        beats = []
        for (t, lo, hi), pitch in zip(WAVES, (0.66, 1.0, 1.43)):
            beats.extend(
                [
                    at(t - 4, cue("item.lead.break", pitch)),
                    at(t, cue("block.bell.use", pitch, "^ ^1 ^", 1.26)),
                    at(t, f"execute as @a[gamemode=survival,distance=..{hi}] run {call}{path}mark_gap"),
                    at(t, f"data modify storage {store_hit} dmg set value 8"),
                    at(
                        t,
                        f"execute as @a[gamemode=survival,tag=!{gap_tag},distance={lo}..{hi}] run {call}{path}contact with storage {store_hit}",
                    ),
                    at(t, f"tag @a[tag={gap_tag},distance=..48] remove {gap_tag}"),
                ]
            )
        write_move(
            "ChallengerDuel",
            [cue("block.note_block.chime", 0.58)],
            [
                at(10, cue("block.wool.place", 0.86, "^ ^2 ^4")),
                at(18, cue("item.trident.return", 0.79)),
                at(26, cue("item.trident.hit_ground", 0.66)),
                *beats,
                at(52, cue("block.beacon.deactivate", 1.62, "^ ^1 ^", 0.55)),
            ],
        )

    elif boss_id == "farseer":
        # 1: FarseerPsychicBeam (t18 1b beam up to 12b, 7 HP)
        write_move(
            "FarseerPsychicBeam",
            ["playsound minecraft:entity.guardian.attack hostile @a[distance=..40] ~ ~ ~ 1.1 1.2"],
            [
                at("0..16", "particle minecraft:end_rod ^ ^1.4 ^6 0.1 0.1 4.5 0.01 6 normal @a[distance=..40]"),
                *[
                    at(18, hit_cmd(7, guard=f"positioned ^ ^1 ^{d} as @a[gamemode=survival,distance=..1.4]"))
                    for d in (3, 6, 9, 12)
                ],
            ],
        )
        # 2: FarseerMindShatter (t22 4x4 crush from sides, front/back open ends safe, 8 HP)
        fn(
            "farseermindshatter/mark_gap",
            f"tag @a[tag={gap_tag},distance=..48] remove {gap_tag}",
            f"execute positioned ^ ^ ^4 run tag @a[gamemode=survival,distance=..1.4] add {gap_tag}",
            f"execute positioned ^ ^ ^8 run tag @a[gamemode=survival,distance=..1.4] add {gap_tag}",
        )
        write_move(
            "FarseerMindShatter",
            ["playsound minecraft:block.glass.break hostile @a[distance=..40] ~ ~ ~ 1.2 0.6"],
            [
                at(22, f"{call}farseermindshatter/mark_gap"),
                at(22, hit_cmd(8, guard=f"positioned ^ ^1 ^6 as @a[gamemode=survival,tag=!{gap_tag},distance=..2.8]")),
                at(22, f"tag @a[tag={gap_tag},distance=..48] remove {gap_tag}"),
            ],
        )
        # 3: FarseerAfterimage (3 sequential footprint pops t24/30/36 r=1.6, 6 HP)
        write_move(
            "FarseerAfterimage",
            ["playsound minecraft:entity.enderman.teleport hostile @a[distance=..40] ~ ~ ~ 1.1 1.3"],
            [
                *[
                    line
                    for t, dx, dz in ((24, -2.0, 5), (30, 0.0, 7.5), (36, 2.0, 10))
                    for line in (
                        at(t, hit_cmd(6, guard=f"positioned ^{dx:.1f} ^1 ^{dz:.1f} as @a[gamemode=survival,distance=..1.6]")),
                        at(t, f"particle minecraft:reverse_portal ^{dx:.1f} ^1.0 ^{dz:.1f} 0.6 0.4 0.6 0.05 12 normal @a[distance=..40]"),
                    )
                ],
            ],
        )
        # 4: FarseerEclipse (sliding crescent t26/32/38 with lit safe notch, 9 HP)
        fn(
            "farseereclipse/mark_gap",
            f"tag @a[tag={gap_tag},distance=..48] remove {gap_tag}",
            f"execute positioned ^ ^ ^7 run tag @a[gamemode=survival,distance=..1.6] add {gap_tag}",
        )
        write_move(
            "FarseerEclipse",
            ["playsound minecraft:entity.warden.ambient hostile @a[distance=..44] ~ ~ ~ 1.0 1.4"],
            [
                *[
                    line
                    for t, dz in ((26, 9.0), (32, 7.0), (38, 5.0))
                    for line in (
                        at(t, f"{call}farseereclipse/mark_gap"),
                        at(t, hit_cmd(9, guard=f"positioned ^ ^1 ^{dz:.1f} as @a[gamemode=survival,tag=!{gap_tag},distance=..3.4]")),
                        at(t, f"tag @a[tag={gap_tag},distance=..48] remove {gap_tag}"),
                    )
                ],
            ],
        )

    else:  # magnetron
        # 1: MagnetronMagneticPull (pull t20..30 along rails if OPEN, slam r=2.2 at t32, 6 HP)
        write_move(
            "MagnetronMagneticPull",
            ["playsound minecraft:block.beacon.ambient hostile @a[distance=..40] ~ ~ ~ 1.2 1.4"],
            [
                *[
                    at(t, f"execute as @a[gamemode=survival,distance=2.2..10.0] at @s facing entity @n[type=minecraft:{carrier},tag={cast_tag},distance=..24] feet rotated ~ 0 if block ^ ^ ^0.5 {OPEN} run tp @s ^ ^ ^0.5")
                    for t in range(20, 31, 2)
                ],
                at(32, hit_cmd(6, guard="as @a[gamemode=survival,distance=..2.2]")),
                at(32, "particle minecraft:electric_spark ~ ~1.0 ~ 1.2 0.5 1.2 0.08 18 normal @a[distance=..40]"),
            ],
        )
        # 2: MagnetronPolarityBeam (t18 8b lightning beam between poles x=-4..4, 8 HP)
        write_move(
            "MagnetronPolarityBeam",
            ["playsound minecraft:entity.lightning_bolt.thunder hostile @a[distance=..44] ~ ~ ~ 0.9 1.3"],
            [
                at("0..16", "particle minecraft:electric_spark ^ ^1.2 ^5 2.5 0.2 0.2 0.02 6 normal @a[distance=..40]"),
                *[
                    at(18, hit_cmd(8, guard=f"positioned ^{dx:.1f} ^1 ^5 as @a[gamemode=survival,distance=..1.5]"))
                    for dx in (-4.0, -2.0, 0.0, 2.0, 4.0)
                ],
            ],
        )
        # 3: MagnetronScrap (t24..52 orbiting ring distance=3.0..5.0, safe close or far, 8 HP)
        write_move(
            "MagnetronScrap",
            ["playsound minecraft:block.iron_block.place hostile @a[distance=..40] ~ ~ ~ 1.2 0.8"],
            [
                *[
                    line
                    for t in range(24, 53, 4)
                    for line in (
                        at(t, hit_cmd(8, guard="as @a[gamemode=survival,distance=3.0..5.0]")),
                        at(t, "particle minecraft:crit ~ ~1.1 ~ 2.4 0.3 2.4 0.02 10 normal @a[distance=..40]"),
                    )
                ],
            ],
        )
        # 4: MagnetronRail (t28 forward shot + t40 rebound along twin rails x=+/-2.2, 9 HP)
        write_move(
            "MagnetronRail",
            ["playsound minecraft:block.anvil.use hostile @a[distance=..40] ~ ~ ~ 1.2 1.2"],
            [
                at(28, hit_cmd(9, guard="positioned ^-2.2 ^1 ^6 as @a[gamemode=survival,distance=..1.6]")),
                at(28, hit_cmd(9, guard="positioned ^2.2 ^1 ^6 as @a[gamemode=survival,distance=..1.6]")),
                at(40, hit_cmd(9, guard="positioned ^-2.2 ^1 ^4 as @a[gamemode=survival,distance=..1.6]")),
                at(40, hit_cmd(9, guard="positioned ^2.2 ^1 ^4 as @a[gamemode=survival,distance=..1.6]")),
                at(40, "particle minecraft:electric_spark ^ ^1.0 ^4 2.2 0.3 1.2 0.08 18 normal @a[distance=..40]"),
            ],
        )
