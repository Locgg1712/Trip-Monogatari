"""Boss V5 adaptive weighted AI engine and Datapack emitter (Luxtructosaurus pilot)."""

from __future__ import annotations

from dataclasses import dataclass, field
import json
import math
from pathlib import Path
import random
from typing import Callable

ROOT = Path(__file__).resolve().parents[1]
SKILLS_JSON = ROOT / "boss_studio/v5/skills.json"

DODGE_STYLE_IDS = {
    "corridor": 1,
    "circle_drop": 2,
    "sector_wave": 3,
    "cone_side": 4,
    "rear_sweep": 5,
    "lane_pocket": 6,
    "lane_shift": 7,
    "node_radial": 8,
    # World Bosses wave 2
    "beam_line": 9,
    "coil_gap": 10,
    "rift_collapse": 11,
    "portal_lunge": 12,
    "boomerang_fan": 13,
    "zig_stitch": 14,
    "sweep_beam": 15,
    "rear_arc": 16,
    "outer_rings": 17,
    "spine_lanes": 18,
    "zig_fault": 19,
    "orb_blast": 20,
    "lunge_tube": 21,
    "vortex_pull": 22,
    "pressure_bubble": 23,
    "vertical_bolts": 24,
    "surface_waves": 25,
    "wreck_beams": 26,
    # Wave 3: Apex 6-move remainder & 5-move Dungeon Lords
    "sonic_cone": 27,
    "shadow_pounce": 28,
    "sound_waves": 29,
    "echo_bounce": 30,
    "decoy_bell": 31,
    "buried_columns": 32,
    "hollow_slam": 33,
    "spray_sweep": 34,
    "blood_vee": 35,
    "larva_drop": 36,
    "rotor_ring": 37,
    "siphon_beam": 38,
    "leap_double": 39,
    "iron_charge": 40,
    "quake_lanes": 41,
    "chain_sweep": 42,
    "buckler_arc": 43,
    "tee_slam": 44,
    "mine_tri": 45,
    "circuit_burst": 46,
    "piston_pinch": 47,
    "fuse_zig": 48,
    "iaido_dash": 49,
    "parry_stance": 50,
    "blade_lanes": 51,
    "delayed_x": 52,
    "twin_moon": 53,
    "burrow_ambush": 54,
    "soul_bite": 55,
    "shell_surge": 56,
    "grave_grasp": 57,
    "decoy_husk": 58,
    "tri_smash": 59,
    "twin_cleave": 60,
    "ell_rampage": 61,
    "bounce_rock": 62,
    "drum_arcs": 63,
    "skull_fan": 64,
    "ritual_square": 65,
    "harvest_line": 66,
    "lantern_cone": 67,
    "tithe_pinch": 68,
    "spore_fan": 69,
    "blight_cleave": 70,
    "storm_corridor": 71,
    "pod_trail": 72,
    "rib_cage": 73,
    "trident_fork": 74,
    "inferno_dive": 75,
    "brimstone_petals": 76,
    "claw_brand": 77,
    "kiln_chain": 78,
    # Wave 4: Mini-bosses & Coven (6 bosses, 22 moves)
    "tongue_lash": 79,
    "leaping_chomp": 80,
    "coin_trap": 81,
    "spear_thrust": 82,
    "phalanx_wall": 83,
    "banner_pin": 84,
    "summon_sisters": 85,
    "hex_potion": 86,
    "coven_ritual": 87,
    "mirror_debt": 88,
    "royal_cleave": 89,
    "judgment_thrust": 90,
    "scale_slam": 91,
    "duel_ring": 92,
    "psychic_beam": 93,
    "mind_shatter": 94,
    "afterimage_pop": 95,
    "eclipse_arc": 96,
    "magnetic_pull": 97,
    "polarity_beam": 98,
    "scrap_orbit": 99,
    "rail_rebound": 100,
}


@dataclass(frozen=True)
class V5Move:
    id: str
    slot: int
    key: str
    title: str
    unlock: str
    is_ultimate: bool
    is_cc: bool
    dodge_style: str
    min_reach: float
    max_reach: float
    cooldown_t: int
    contact_t: int
    recovery_t: int
    total_t: int
    damage_cap: int
    aoe: bool
    is_new: bool
    requires_ceiling: float = 0.0
    requires_lateral: float = 0.0
    requires_solid_floor: bool = False
    requires_safe_sector: bool = False

    @property
    def style_id(self) -> int:
        return DODGE_STYLE_IDS[self.dodge_style]


# Exact per-ID tuning aligned with boss_studio/v5/skills.json, CHIEU.md, and DEV.md.
_LUX_TUNING: dict[str, dict[str, object]] = {
    "LuxVolcanicEruption": dict(
        slot=1, dodge_style="corridor", min_reach=0.0, max_reach=14.0,
        recovery_t=30, total_t=98, aoe=True, is_cc=False,
        requires_solid_floor=True,
    ),
    "LuxMeteorStomp": dict(
        slot=2, dodge_style="circle_drop", min_reach=4.0, max_reach=14.0,
        recovery_t=32, total_t=78, aoe=True, is_cc=False,
        requires_ceiling=10.2,
    ),
    "LuxExtinctionCataclysm": dict(
        slot=3, dodge_style="sector_wave", min_reach=0.0, max_reach=16.0,
        recovery_t=60, total_t=136, aoe=True, is_cc=True,
        requires_safe_sector=True,
    ),
    "LuxBasaltJaw": dict(
        slot=4, dodge_style="cone_side", min_reach=0.0, max_reach=5.0,
        recovery_t=18, total_t=46, aoe=False, is_cc=False,
    ),
    "LuxTailKiln": dict(
        slot=5, dodge_style="rear_sweep", min_reach=0.0, max_reach=9.0,
        recovery_t=20, total_t=62, aoe=False, is_cc=False,
        requires_solid_floor=True,
    ),
    "LuxAshLung": dict(
        slot=6, dodge_style="lane_pocket", min_reach=6.0, max_reach=14.0,
        recovery_t=24, total_t=64, aoe=True, is_cc=False,
    ),
    "LuxObsidianRain": dict(
        slot=7, dodge_style="lane_shift", min_reach=0.0, max_reach=14.0,
        recovery_t=30, total_t=66, aoe=True, is_cc=False,
        requires_lateral=8.0,
    ),
    "LuxHeartFracture": dict(
        slot=8, dodge_style="node_radial", min_reach=0.0, max_reach=14.0,
        recovery_t=30, total_t=80, aoe=True, is_cc=False,
        requires_safe_sector=True,
    ),
}

_BOSS_TUNING: dict[str, dict[str, dict[str, object]]] = {
    "luxtructosaurus": _LUX_TUNING,
    "void_worm": {
        "VoidWormBeam": dict(
            slot=1, dodge_style="beam_line", min_reach=0.0, max_reach=16.0,
            recovery_t=18, total_t=48, aoe=False, is_cc=False,
        ),
        "VoidWormCoilCrush": dict(
            slot=2, dodge_style="coil_gap", min_reach=0.0, max_reach=10.0,
            recovery_t=24, total_t=58, aoe=True, is_cc=False,
            requires_safe_sector=True,
        ),
        "VoidWormRiftCollapse": dict(
            slot=3, dodge_style="rift_collapse", min_reach=0.0, max_reach=15.0,
            recovery_t=60, total_t=84, aoe=True, is_cc=True,
        ),
        "VoidTwinGate": dict(
            slot=4, dodge_style="portal_lunge", min_reach=4.0, max_reach=14.0,
            recovery_t=24, total_t=62, aoe=False, is_cc=False,
            requires_solid_floor=True,
        ),
        "VoidMolt": dict(
            slot=5, dodge_style="boomerang_fan", min_reach=4.0, max_reach=14.0,
            recovery_t=22, total_t=64, aoe=True, is_cc=False,
        ),
        "VoidStitch": dict(
            slot=6, dodge_style="zig_stitch", min_reach=0.0, max_reach=14.0,
            recovery_t=26, total_t=68, aoe=True, is_cc=False,
        ),
    },
    "tremorzilla": {
        "TremorAtomicBreath": dict(
            slot=1, dodge_style="sweep_beam", min_reach=4.0, max_reach=17.0,
            recovery_t=20, total_t=56, aoe=True, is_cc=False,
        ),
        "TremorTailQuake": dict(
            slot=2, dodge_style="rear_arc", min_reach=0.0, max_reach=9.0,
            recovery_t=20, total_t=52, aoe=True, is_cc=False,
        ),
        "TremorNuclearMeltdown": dict(
            slot=3, dodge_style="outer_rings", min_reach=0.0, max_reach=15.0,
            recovery_t=36, total_t=96, aoe=True, is_cc=False,
        ),
        "TremorSpines": dict(
            slot=4, dodge_style="spine_lanes", min_reach=5.0, max_reach=12.0,
            recovery_t=22, total_t=58, aoe=True, is_cc=False,
        ),
        "TremorFault": dict(
            slot=5, dodge_style="zig_fault", min_reach=0.0, max_reach=12.0,
            recovery_t=22, total_t=60, aoe=True, is_cc=False,
            requires_solid_floor=True,
        ),
        "TremorReactor": dict(
            slot=6, dodge_style="orb_blast", min_reach=0.0, max_reach=14.0,
            recovery_t=26, total_t=64, aoe=True, is_cc=False,
        ),
    },
    "hullbreaker": {
        "HullbreakerAbyssalLunge": dict(
            slot=1, dodge_style="lunge_tube", min_reach=4.0, max_reach=12.0,
            recovery_t=18, total_t=52, aoe=False, is_cc=False,
        ),
        "HullbreakerMaelstrom": dict(
            slot=2, dodge_style="vortex_pull", min_reach=0.0, max_reach=12.0,
            recovery_t=24, total_t=68, aoe=True, is_cc=True,
        ),
        "HullbreakerDepthCrush": dict(
            slot=3, dodge_style="pressure_bubble", min_reach=0.0, max_reach=15.0,
            recovery_t=54, total_t=88, aoe=True, is_cc=False,
            requires_safe_sector=True,
        ),
        "HullbreakerHarpoon": dict(
            slot=4, dodge_style="vertical_bolts", min_reach=6.0, max_reach=15.0,
            recovery_t=18, total_t=52, aoe=False, is_cc=False,
        ),
        "HullbreakerBreach": dict(
            slot=5, dodge_style="surface_waves", min_reach=0.0, max_reach=12.0,
            recovery_t=22, total_t=60, aoe=True, is_cc=False,
            requires_ceiling=6.0,
        ),
        "HullbreakerWreck": dict(
            slot=6, dodge_style="wreck_beams", min_reach=0.0, max_reach=12.0,
            recovery_t=26, total_t=68, aoe=True, is_cc=False,
            requires_solid_floor=True,
        ),
    },
    # Wave 3: Apex 6-move remainder (forsaken, warped_mosco)
    "forsaken": {
        "ForsakenSonicScreech": dict(
            slot=1, dodge_style="sonic_cone", min_reach=0.0, max_reach=15.0,
            recovery_t=20, total_t=50, aoe=True, is_cc=False,
        ),
        "ForsakenShadowPounce": dict(
            slot=2, dodge_style="shadow_pounce", min_reach=3.0, max_reach=10.0,
            recovery_t=22, total_t=56, aoe=True, is_cc=False,
        ),
        "ForsakenAbyssalDarkness": dict(
            slot=3, dodge_style="sound_waves", min_reach=0.0, max_reach=15.0,
            recovery_t=40, total_t=92, aoe=True, is_cc=True,
            requires_safe_sector=True,
        ),
        "ForsakenEcho": dict(
            slot=4, dodge_style="echo_bounce", min_reach=3.0, max_reach=12.0,
            recovery_t=18, total_t=52, aoe=False, is_cc=False,
        ),
        "ForsakenBell": dict(
            slot=5, dodge_style="decoy_bell", min_reach=0.0, max_reach=14.0,
            recovery_t=24, total_t=62, aoe=True, is_cc=False,
        ),
        "ForsakenBurial": dict(
            slot=6, dodge_style="buried_columns", min_reach=0.0, max_reach=12.0,
            recovery_t=24, total_t=68, aoe=True, is_cc=False,
            requires_solid_floor=True,
        ),
    },
    "warped_mosco": {
        "MoscoPounceSlam": dict(
            slot=1, dodge_style="hollow_slam", min_reach=3.0, max_reach=10.0,
            recovery_t=22, total_t=60, aoe=True, is_cc=False,
        ),
        "MoscoHemolymphSpray": dict(
            slot=2, dodge_style="spray_sweep", min_reach=0.0, max_reach=12.0,
            recovery_t=20, total_t=58, aoe=True, is_cc=False,
        ),
        "MoscoBloodFrenzy": dict(
            slot=3, dodge_style="blood_vee", min_reach=0.0, max_reach=15.0,
            recovery_t=40, total_t=84, aoe=True, is_cc=False,
            requires_lateral=8.0,
        ),
        "MoscoLarva": dict(
            slot=4, dodge_style="larva_drop", min_reach=0.0, max_reach=14.0,
            recovery_t=22, total_t=66, aoe=True, is_cc=True,
            requires_ceiling=5.0,
        ),
        "MoscoRotor": dict(
            slot=5, dodge_style="rotor_ring", min_reach=0.0, max_reach=8.0,
            recovery_t=22, total_t=66, aoe=True, is_cc=False,
        ),
        "MoscoSiphon": dict(
            slot=6, dodge_style="siphon_beam", min_reach=0.0, max_reach=10.0,
            recovery_t=24, total_t=72, aoe=False, is_cc=False,
        ),
    },
    # Wave 3: 5-move Dungeon Lords
    "mega_knight": {
        "MegaLeapSlam": dict(
            slot=1, dodge_style="leap_double", min_reach=2.0, max_reach=9.0,
            recovery_t=22, total_t=56, aoe=True, is_cc=False,
            requires_ceiling=6.0,
        ),
        "MegaIronCharge": dict(
            slot=2, dodge_style="iron_charge", min_reach=3.0, max_reach=11.0,
            recovery_t=20, total_t=52, aoe=False, is_cc=False,
        ),
        "MegaQuakeCombo": dict(
            slot=3, dodge_style="quake_lanes", min_reach=0.0, max_reach=13.0,
            recovery_t=36, total_t=82, aoe=True, is_cc=False,
            requires_lateral=8.0,
        ),
        "MegaChain": dict(
            slot=4, dodge_style="chain_sweep", min_reach=4.0, max_reach=12.0,
            recovery_t=22, total_t=60, aoe=True, is_cc=False,
        ),
        "MegaBuckler": dict(
            slot=5, dodge_style="buckler_arc", min_reach=0.0, max_reach=8.0,
            recovery_t=24, total_t=62, aoe=True, is_cc=False,
            requires_safe_sector=True,
        ),
    },
    "redstone_golem": {
        "RedstoneSlam": dict(
            slot=1, dodge_style="tee_slam", min_reach=0.0, max_reach=8.0,
            recovery_t=20, total_t=48, aoe=True, is_cc=False,
            requires_solid_floor=True,
        ),
        "RedstoneMineField": dict(
            slot=2, dodge_style="mine_tri", min_reach=0.0, max_reach=12.0,
            recovery_t=22, total_t=88, aoe=True, is_cc=False,
        ),
        "RedstoneOverload": dict(
            slot=3, dodge_style="circuit_burst", min_reach=0.0, max_reach=13.0,
            recovery_t=36, total_t=82, aoe=True, is_cc=False,
            requires_safe_sector=True,
        ),
        "RedstonePiston": dict(
            slot=4, dodge_style="piston_pinch", min_reach=0.0, max_reach=10.0,
            recovery_t=22, total_t=56, aoe=True, is_cc=False,
            requires_lateral=8.0,
        ),
        "RedstoneFuse": dict(
            slot=5, dodge_style="fuse_zig", min_reach=0.0, max_reach=12.0,
            recovery_t=24, total_t=64, aoe=True, is_cc=False,
        ),
    },
    "master_samurai": {
        "ShogunIaidoDash": dict(
            slot=1, dodge_style="iaido_dash", min_reach=2.0, max_reach=9.0,
            recovery_t=18, total_t=48, aoe=False, is_cc=False,
        ),
        "ShogunParryCounter": dict(
            slot=2, dodge_style="parry_stance", min_reach=0.0, max_reach=7.0,
            recovery_t=20, total_t=62, aoe=False, is_cc=False,
        ),
        "ShogunCrimsonStorm": dict(
            slot=3, dodge_style="blade_lanes", min_reach=0.0, max_reach=13.0,
            recovery_t=38, total_t=88, aoe=True, is_cc=False,
            requires_lateral=8.0,
        ),
        "ShogunSheath": dict(
            slot=4, dodge_style="delayed_x", min_reach=2.0, max_reach=11.0,
            recovery_t=22, total_t=58, aoe=True, is_cc=False,
        ),
        "ShogunMoon": dict(
            slot=5, dodge_style="twin_moon", min_reach=0.0, max_reach=12.0,
            recovery_t=24, total_t=64, aoe=True, is_cc=False,
            requires_lateral=8.0,
        ),
    },
    "the_immortal": {
        "ImmortalBurrowAmbush": dict(
            slot=1, dodge_style="burrow_ambush", min_reach=2.0, max_reach=10.0,
            recovery_t=20, total_t=56, aoe=True, is_cc=True,
            requires_solid_floor=True,
        ),
        "ImmortalSoulBite": dict(
            slot=2, dodge_style="soul_bite", min_reach=0.0, max_reach=6.0,
            recovery_t=18, total_t=48, aoe=False, is_cc=False,
        ),
        "ImmortalUndyingSurge": dict(
            slot=3, dodge_style="shell_surge", min_reach=0.0, max_reach=13.0,
            recovery_t=38, total_t=82, aoe=True, is_cc=False,
        ),
        "ImmortalGrasp": dict(
            slot=4, dodge_style="grave_grasp", min_reach=0.0, max_reach=10.0,
            recovery_t=22, total_t=54, aoe=True, is_cc=True,
            requires_solid_floor=True,
        ),
        "ImmortalHusk": dict(
            slot=5, dodge_style="decoy_husk", min_reach=0.0, max_reach=9.0,
            recovery_t=24, total_t=60, aoe=True, is_cc=False,
        ),
    },
    "grimgar_bugbear": {
        "GrimgarEarthquakeSmash": dict(
            slot=1, dodge_style="tri_smash", min_reach=2.0, max_reach=10.0,
            recovery_t=20, total_t=52, aoe=True, is_cc=False,
        ),
        "GrimgarFrenzyCleave": dict(
            slot=2, dodge_style="twin_cleave", min_reach=0.0, max_reach=7.0,
            recovery_t=20, total_t=54, aoe=True, is_cc=False,
        ),
        "GrimgarWarlordRampage": dict(
            slot=3, dodge_style="ell_rampage", min_reach=0.0, max_reach=12.0,
            recovery_t=36, total_t=76, aoe=True, is_cc=False,
        ),
        "GrimgarBoulder": dict(
            slot=4, dodge_style="bounce_rock", min_reach=4.0, max_reach=13.0,
            recovery_t=20, total_t=60, aoe=True, is_cc=False,
        ),
        "GrimgarDrum": dict(
            slot=5, dodge_style="drum_arcs", min_reach=0.0, max_reach=12.0,
            recovery_t=24, total_t=70, aoe=True, is_cc=False,
        ),
    },
    "morbex_feared": {
        "MorbexDreadBarrage": dict(
            slot=1, dodge_style="skull_fan", min_reach=3.0, max_reach=15.0,
            recovery_t=18, total_t=50, aoe=True, is_cc=False,
        ),
        "MorbexVoidRitual": dict(
            slot=2, dodge_style="ritual_square", min_reach=0.0, max_reach=12.0,
            recovery_t=22, total_t=66, aoe=True, is_cc=False,
        ),
        "MorbexSoulHarvest": dict(
            slot=3, dodge_style="harvest_line", min_reach=0.0, max_reach=14.0,
            recovery_t=38, total_t=76, aoe=True, is_cc=False,
        ),
        "MorbexLantern": dict(
            slot=4, dodge_style="lantern_cone", min_reach=0.0, max_reach=11.0,
            recovery_t=20, total_t=56, aoe=True, is_cc=False,
        ),
        "MorbexTithe": dict(
            slot=5, dodge_style="tithe_pinch", min_reach=0.0, max_reach=12.0,
            recovery_t=24, total_t=64, aoe=True, is_cc=False,
        ),
    },
    "blighted_marrow": {
        "MarrowPlagueNova": dict(
            slot=1, dodge_style="spore_fan", min_reach=0.0, max_reach=9.0,
            recovery_t=20, total_t=68, aoe=True, is_cc=False,
        ),
        "MarrowBlightCleave": dict(
            slot=2, dodge_style="blight_cleave", min_reach=0.0, max_reach=7.0,
            recovery_t=18, total_t=50, aoe=False, is_cc=False,
        ),
        "MarrowPestilenceStorm": dict(
            slot=3, dodge_style="storm_corridor", min_reach=0.0, max_reach=13.0,
            recovery_t=38, total_t=92, aoe=True, is_cc=False,
            requires_lateral=8.0,
        ),
        "MarrowPods": dict(
            slot=4, dodge_style="pod_trail", min_reach=0.0, max_reach=12.0,
            recovery_t=22, total_t=74, aoe=True, is_cc=False,
        ),
        "MarrowGraft": dict(
            slot=5, dodge_style="rib_cage", min_reach=0.0, max_reach=11.0,
            recovery_t=24, total_t=66, aoe=True, is_cc=False,
            requires_lateral=8.0,
        ),
    },
    "blazing_devil": {
        "DevilHellfireTrident": dict(
            slot=1, dodge_style="trident_fork", min_reach=3.0, max_reach=13.0,
            recovery_t=20, total_t=56, aoe=True, is_cc=False,
        ),
        "DevilInfernoDive": dict(
            slot=2, dodge_style="inferno_dive", min_reach=2.0, max_reach=12.0,
            recovery_t=22, total_t=62, aoe=True, is_cc=False,
            requires_ceiling=5.0,
        ),
        "DevilBrimstoneNova": dict(
            slot=3, dodge_style="brimstone_petals", min_reach=0.0, max_reach=13.0,
            recovery_t=38, total_t=82, aoe=True, is_cc=False,
        ),
        "DevilBrand": dict(
            slot=4, dodge_style="claw_brand", min_reach=0.0, max_reach=9.0,
            recovery_t=20, total_t=56, aoe=True, is_cc=False,
        ),
        "DevilKiln": dict(
            slot=5, dodge_style="kiln_chain", min_reach=0.0, max_reach=12.0,
            recovery_t=24, total_t=64, aoe=True, is_cc=False,
        ),
    },
    # Wave 4: Mini-bosses & Coven (6 bosses, 22 moves)
    "mimic": {
        "MimicTongueLash": dict(
            slot=1, dodge_style="tongue_lash", min_reach=0.0, max_reach=9.0,
            recovery_t=18, total_t=42, aoe=False, is_cc=True,
        ),
        "MimicLeapingChomp": dict(
            slot=2, dodge_style="leaping_chomp", min_reach=2.0, max_reach=8.0,
            recovery_t=20, total_t=50, aoe=True, is_cc=False,
            requires_solid_floor=True,
        ),
        "MimicCoinTrap": dict(
            slot=3, dodge_style="coin_trap", min_reach=0.0, max_reach=10.0,
            recovery_t=22, total_t=54, aoe=True, is_cc=False,
            requires_solid_floor=True,
        ),
    },
    "royal_guard": {
        "GuardSpearThrust": dict(
            slot=1, dodge_style="spear_thrust", min_reach=0.0, max_reach=8.0,
            recovery_t=18, total_t=42, aoe=False, is_cc=False,
        ),
        "GuardPhalanxWall": dict(
            slot=2, dodge_style="phalanx_wall", min_reach=0.0, max_reach=7.0,
            recovery_t=20, total_t=54, aoe=True, is_cc=True,
        ),
        "GuardBannerPin": dict(
            slot=3, dodge_style="banner_pin", min_reach=2.0, max_reach=10.0,
            recovery_t=22, total_t=54, aoe=True, is_cc=False,
            requires_solid_floor=True,
        ),
    },
    "witch_kaidaia": {
        "WitchSummonSisters": dict(
            slot=1, dodge_style="summon_sisters", min_reach=0.0, max_reach=16.0,
            recovery_t=10, total_t=36, aoe=False, is_cc=False,
        ),
        "WitchHexPotion": dict(
            slot=2, dodge_style="hex_potion", min_reach=2.0, max_reach=14.0,
            recovery_t=18, total_t=52, aoe=True, is_cc=False,
        ),
        "WitchCovenRitual": dict(
            slot=3, dodge_style="coven_ritual", min_reach=0.0, max_reach=12.0,
            recovery_t=22, total_t=56, aoe=True, is_cc=False,
        ),
        "WitchMirrorDebt": dict(
            slot=4, dodge_style="mirror_debt", min_reach=0.0, max_reach=12.0,
            recovery_t=22, total_t=58, aoe=True, is_cc=False,
        ),
    },
    "fair_challenger": {
        "ChallengerRoyalCleave": dict(
            slot=1, dodge_style="royal_cleave", min_reach=0.0, max_reach=7.0,
            recovery_t=18, total_t=44, aoe=True, is_cc=False,
        ),
        "ChallengerJudgmentThrust": dict(
            slot=2, dodge_style="judgment_thrust", min_reach=2.0, max_reach=9.0,
            recovery_t=20, total_t=48, aoe=False, is_cc=False,
        ),
        "ChallengerScale": dict(
            slot=3, dodge_style="scale_slam", min_reach=0.0, max_reach=10.0,
            recovery_t=20, total_t=50, aoe=True, is_cc=False,
        ),
        "ChallengerDuel": dict(
            slot=4, dodge_style="duel_ring", min_reach=0.0, max_reach=12.0,
            recovery_t=24, total_t=68, aoe=True, is_cc=False,
            requires_lateral=8.0,
        ),
    },
    "farseer": {
        "FarseerPsychicBeam": dict(
            slot=1, dodge_style="psychic_beam", min_reach=2.0, max_reach=15.0,
            recovery_t=18, total_t=46, aoe=False, is_cc=False,
        ),
        "FarseerMindShatter": dict(
            slot=2, dodge_style="mind_shatter", min_reach=0.0, max_reach=12.0,
            recovery_t=20, total_t=50, aoe=True, is_cc=False,
            requires_lateral=8.0,
        ),
        "FarseerAfterimage": dict(
            slot=3, dodge_style="afterimage_pop", min_reach=0.0, max_reach=12.0,
            recovery_t=22, total_t=58, aoe=True, is_cc=False,
        ),
        "FarseerEclipse": dict(
            slot=4, dodge_style="eclipse_arc", min_reach=3.0, max_reach=14.0,
            recovery_t=22, total_t=60, aoe=True, is_cc=False,
        ),
    },
    "magnetron": {
        "MagnetronMagneticPull": dict(
            slot=1, dodge_style="magnetic_pull", min_reach=2.0, max_reach=12.0,
            recovery_t=18, total_t=54, aoe=True, is_cc=True,
        ),
        "MagnetronPolarityBeam": dict(
            slot=2, dodge_style="polarity_beam", min_reach=0.0, max_reach=12.0,
            recovery_t=20, total_t=48, aoe=True, is_cc=False,
        ),
        "MagnetronScrap": dict(
            slot=3, dodge_style="scrap_orbit", min_reach=0.0, max_reach=10.0,
            recovery_t=22, total_t=68, aoe=True, is_cc=False,
            requires_lateral=8.0,
        ),
        "MagnetronRail": dict(
            slot=4, dodge_style="rail_rebound", min_reach=0.0, max_reach=12.0,
            recovery_t=24, total_t=62, aoe=True, is_cc=False,
            requires_lateral=8.0,
        ),
    },
}


def load_boss_moves(boss_id: str, skills_path: Path = SKILLS_JSON) -> tuple[V5Move, ...]:
    raw = json.loads(skills_path.read_text(encoding="utf-8"))
    tune_map = _BOSS_TUNING[boss_id]
    entries = [row for row in raw if row.get("boss") == boss_id]
    if len(entries) != len(tune_map):
        raise ValueError(f"Expected {len(tune_map)} {boss_id} V5 entries in {skills_path}, got {len(entries)}")
    moves: list[V5Move] = []
    for row in entries:
        mid = row["id"]
        tune = tune_map[mid]
        unlock = str(row["unlock"])
        moves.append(
            V5Move(
                id=mid,
                slot=int(tune["slot"]),
                key=mid.lower(),
                title=str(row["title"]),
                unlock=unlock,
                is_ultimate=(unlock == "U"),
                is_cc=bool(tune["is_cc"]),
                dodge_style=str(tune["dodge_style"]),
                min_reach=float(tune["min_reach"]),
                max_reach=float(tune["max_reach"]),
                cooldown_t=int(row["cooldown_s"]) * 20,
                contact_t=int(row["contact_tick"]),
                recovery_t=int(tune["recovery_t"]),
                total_t=int(tune["total_t"]),
                damage_cap=int(row["damage_cap_hp"]),
                aoe=bool(tune["aoe"]),
                is_new=bool(row.get("new", False)),
                requires_ceiling=float(tune.get("requires_ceiling", 0.0)),
                requires_lateral=float(tune.get("requires_lateral", 0.0)),
                requires_solid_floor=bool(tune.get("requires_solid_floor", False)),
                requires_safe_sector=bool(tune.get("requires_safe_sector", False)),
            )
        )
    moves.sort(key=lambda m: m.slot)
    return tuple(moves)


def load_lux_moves(skills_path: Path = SKILLS_JSON) -> tuple[V5Move, ...]:
    return load_boss_moves("luxtructosaurus", skills_path)


WAVE3_BOSS_IDS: tuple[str, ...] = (
    "forsaken",
    "warped_mosco",
    "mega_knight",
    "redstone_golem",
    "master_samurai",
    "the_immortal",
    "grimgar_bugbear",
    "morbex_feared",
    "blighted_marrow",
    "blazing_devil",
)
WAVE4_BOSS_IDS: tuple[str, ...] = (
    "mimic",
    "royal_guard",
    "witch_kaidaia",
    "fair_challenger",
    "farseer",
    "magnetron",
)
WORLD_BOSS_MOVES: dict[str, tuple[V5Move, ...]] = {
    boss_id: load_boss_moves(boss_id)
    for boss_id in ("luxtructosaurus", "void_worm", "tremorzilla", "hullbreaker")
}
ALL_V5_MOVES: dict[str, tuple[V5Move, ...]] = {
    **WORLD_BOSS_MOVES,
    **{boss_id: load_boss_moves(boss_id) for boss_id in (*WAVE3_BOSS_IDS, *WAVE4_BOSS_IDS)},
}
LUX_MOVES: tuple[V5Move, ...] = WORLD_BOSS_MOVES["luxtructosaurus"]
LUX_BY_SLOT: dict[int, V5Move] = {m.slot: m for m in LUX_MOVES}
LUX_BY_ID: dict[str, V5Move] = {m.id: m for m in LUX_MOVES}


@dataclass
class V5Target:
    uid: int
    distance: float
    in_arena: bool = True
    alive: bool = True
    survival: bool = True
    has_los: bool = True
    behind_boss: bool = False
    air_lock_t: int = 0
    x: float = 0.0
    z: float = 0.0


@dataclass
class V5Env:
    ceiling_clear: float = 16.0
    lateral_space: float = 12.0
    solid_floor: bool = True
    has_escape_route: bool = True
    has_safe_sector: bool = True
    shelter_count: int = 0
    corridors_ok: bool = True
    caster_alive: bool = True
    body_clearance_ok: bool = True
    chest_exposed: bool = False


@dataclass
class V5State:
    uid: int = 1
    turn: int = 0
    hp_pct: float = 100.0
    p1: bool = True
    p2: bool = False
    pu: bool = False
    p3: bool = False
    intro_done: bool = False
    cooldowns: dict[int, int] = field(default_factory=lambda: {i: 0 for i in range(1, 9)})
    prev1: int = 0
    prev2: int = 0
    prev3: int = 0
    prev_style: int = 0
    prev_was_u: bool = False
    prev_was_cc: bool = False
    last_target: int = 0
    wait_count: int = 0

    def latch_phases(self) -> None:
        self.p1 = True
        if self.hp_pct < 65.0:
            self.p2 = True
        if self.hp_pct < 45.0:
            self.pu = True
        if self.hp_pct < 35.0:
            self.p3 = True

    def phase_unlocked(self, move: V5Move) -> bool:
        if move.unlock == "0":
            return not self.intro_done
        if move.unlock == "1":
            return self.p1
        if move.unlock == "2":
            return self.p2
        if move.unlock == "U":
            return self.pu
        if move.unlock == "3":
            return self.p3
        return False

    def advance_time(self, ticks: int) -> None:
        for slot in self.cooldowns:
            self.cooldowns[slot] = max(0, self.cooldowns[slot] - ticks)

    def commit_move(self, move: V5Move, target_uid: int) -> None:
        self.turn += 1
        if move.unlock == "0":
            self.intro_done = True
        self.prev3 = self.prev2
        self.prev2 = self.prev1
        self.prev1 = move.slot
        self.prev_style = move.style_id
        self.prev_was_u = move.is_ultimate
        self.prev_was_cc = move.is_cc
        self.last_target = target_uid
        self.wait_count = 0
        self.cooldowns[move.slot] = move.cooldown_t


@dataclass
class V5Decision:
    uid: int
    turn: int
    target_uid: int | None
    chosen: V5Move | None
    action: str  # "cast" | "wait_reposition" | "reposition"
    candidates: list[int]
    weights: list[int]
    roll: int
    rejections: dict[str, list[str]]
    dual_meteor: bool = False


def _targets_spread_enough(targets: list[V5Target], min_sep: float = 9.0) -> bool:
    if len(targets) < 2:
        return False
    for i, a in enumerate(targets):
        for b in targets[i + 1 :]:
            if math.hypot(a.x - b.x, a.z - b.z) >= min_sep:
                return True
    return False


def _situational_match(
    move: V5Move,
    target: V5Target,
    live_targets: list[V5Target],
    env: V5Env,
    state: V5State,
) -> bool:
    match move.id:
        # Luxtructosaurus
        case "LuxVolcanicEruption":
            return env.solid_floor and env.corridors_ok and (env.shelter_count == 0 or target.distance <= 12.0)
        case "LuxMeteorStomp":
            return _targets_spread_enough(live_targets, 9.0) and env.ceiling_clear >= 10.2
        case "LuxExtinctionCataclysm":
            return env.shelter_count >= 1 and state.pu and env.ceiling_clear >= 6.0
        case "LuxBasaltJaw":
            return (not target.behind_boss) and target.distance <= 5.0
        case "LuxTailKiln":
            return target.behind_boss and target.distance <= 9.0
        case "LuxAshLung":
            return 6.0 <= target.distance <= 14.0
        case "LuxObsidianRain":
            return env.lateral_space >= 8.0 and (env.shelter_count >= 1 or state.p3)
        case "LuxHeartFracture":
            return state.p3 and (env.chest_exposed or env.has_safe_sector)
        # Void Worm
        case "VoidWormBeam":
            return target.has_los and 4.0 <= target.distance <= 16.0
        case "VoidWormCoilCrush":
            return target.distance <= 8.0 and env.has_safe_sector
        case "VoidWormRiftCollapse":
            return state.pu and env.lateral_space >= 8.0
        case "VoidTwinGate":
            return env.solid_floor and target.distance >= 6.0
        case "VoidMolt":
            return 6.0 <= target.distance <= 14.0
        case "VoidStitch":
            return state.p3 and target.has_los
        # Tremorzilla
        case "TremorAtomicBreath":
            return target.has_los and target.distance >= 6.0
        case "TremorTailQuake":
            return target.behind_boss or target.distance <= 7.0
        case "TremorNuclearMeltdown":
            return state.pu and env.has_escape_route
        case "TremorSpines":
            return 5.0 <= target.distance <= 12.0
        case "TremorFault":
            return env.solid_floor and env.lateral_space >= 8.0
        case "TremorReactor":
            return state.p3 and target.has_los and target.distance <= 12.0
        # Hullbreaker
        case "HullbreakerAbyssalLunge":
            return target.has_los and 6.0 <= target.distance <= 12.0
        case "HullbreakerMaelstrom":
            return target.distance <= 10.0 and env.lateral_space >= 8.0
        case "HullbreakerDepthCrush":
            return state.pu and env.has_safe_sector
        case "HullbreakerHarpoon":
            return target.distance > 6.0
        case "HullbreakerBreach":
            return env.ceiling_clear >= 6.0 and target.distance <= 10.0
        case "HullbreakerWreck":
            return state.p3 and env.solid_floor
        # Forsaken
        case "ForsakenSonicScreech":
            return target.has_los and target.distance <= 12.0
        case "ForsakenShadowPounce":
            return 4.0 <= target.distance <= 8.0
        case "ForsakenAbyssalDarkness":
            return state.pu and env.has_safe_sector
        case "ForsakenEcho":
            return target.distance >= 3.0 and target.distance <= 10.0
        case "ForsakenBell":
            return len(live_targets) >= 2 or target.distance >= 6.0
        case "ForsakenBurial":
            return state.p3 and env.solid_floor
        # Warped Mosco
        case "MoscoPounceSlam":
            return 4.0 <= target.distance <= 7.0
        case "MoscoHemolymphSpray":
            return target.distance <= 12.0 and target.has_los
        case "MoscoBloodFrenzy":
            return state.pu and env.lateral_space >= 8.0
        case "MoscoLarva":
            return env.ceiling_clear >= 5.0 and (len(live_targets) >= 2 or target.distance >= 6.0)
        case "MoscoRotor":
            return target.distance <= 5.0
        case "MoscoSiphon":
            return state.p3 and target.distance <= 8.0
        # Mega Knight
        case "MegaLeapSlam":
            return env.ceiling_clear >= 6.0 and 3.0 <= target.distance <= 6.0
        case "MegaIronCharge":
            return target.has_los and target.distance >= 5.0
        case "MegaQuakeCombo":
            return state.pu and env.lateral_space >= 8.0
        case "MegaChain":
            return 5.0 <= target.distance <= 9.0
        case "MegaBuckler":
            return state.p3 and (target.behind_boss or target.distance <= 5.0)
        # Redstone Golem
        case "RedstoneSlam":
            return env.solid_floor and target.distance <= 6.0
        case "RedstoneMineField":
            return target.distance <= 10.0
        case "RedstoneOverload":
            return state.pu and env.has_safe_sector
        case "RedstonePiston":
            return env.lateral_space >= 8.0 and target.distance <= 8.0
        case "RedstoneFuse":
            return state.p3 and target.distance <= 10.0
        # Shogun (master_samurai)
        case "ShogunIaidoDash":
            return 3.5 <= target.distance <= 6.0 and target.has_los
        case "ShogunParryCounter":
            return (not target.behind_boss) and target.distance <= 5.0
        case "ShogunCrimsonStorm":
            return state.pu and env.lateral_space >= 8.0
        case "ShogunSheath":
            return target.distance >= 4.0 and target.distance <= 10.0
        case "ShogunMoon":
            return state.p3 and env.lateral_space >= 8.0
        # The Immortal
        case "ImmortalBurrowAmbush":
            return env.solid_floor and 3.0 <= target.distance <= 9.0
        case "ImmortalSoulBite":
            return target.distance <= 4.0
        case "ImmortalUndyingSurge":
            return state.pu and env.has_escape_route
        case "ImmortalGrasp":
            return env.solid_floor and target.distance <= 8.0
        case "ImmortalHusk":
            return state.p3 and target.distance <= 7.0
        # Grimgar
        case "GrimgarEarthquakeSmash":
            return 3.0 <= target.distance <= 7.0
        case "GrimgarFrenzyCleave":
            return target.distance <= 5.0
        case "GrimgarWarlordRampage":
            return state.pu and env.has_escape_route
        case "GrimgarBoulder":
            return 6.0 <= target.distance <= 11.0
        case "GrimgarDrum":
            return state.p3 and (_targets_spread_enough(live_targets, 6.0) or target.distance >= 6.0)
        # Morbex
        case "MorbexDreadBarrage":
            return 5.0 <= target.distance <= 14.0
        case "MorbexVoidRitual":
            return target.distance <= 10.0 and env.solid_floor
        case "MorbexSoulHarvest":
            return state.pu and target.has_los
        case "MorbexLantern":
            return target.distance <= 9.0
        case "MorbexTithe":
            return state.p3 and target.distance <= 8.0
        # Blighted Marrow
        case "MarrowPlagueNova":
            return target.distance <= 5.0
        case "MarrowBlightCleave":
            return (not target.behind_boss) and target.distance <= 5.0
        case "MarrowPestilenceStorm":
            return state.pu and env.lateral_space >= 8.0
        case "MarrowPods":
            return 4.0 <= target.distance <= 11.0
        case "MarrowGraft":
            return state.p3 and env.lateral_space >= 8.0
        # Blazing Devil
        case "DevilHellfireTrident":
            return 5.0 <= target.distance <= 12.0
        case "DevilInfernoDive":
            return env.ceiling_clear >= 5.0 and target.distance <= 10.0
        case "DevilBrimstoneNova":
            return state.pu and env.has_escape_route
        case "DevilBrand":
            return target.behind_boss or target.distance <= 7.0
        case "DevilKiln":
            return state.p3 and target.has_los
        # Mimic
        case "MimicTongueLash":
            return (not target.behind_boss) and target.distance <= 6.0
        case "MimicLeapingChomp":
            return 3.0 <= target.distance <= 5.0
        case "MimicCoinTrap":
            return state.p2 and target.distance <= 8.0
        # Royal Guard
        case "GuardSpearThrust":
            return (not target.behind_boss) and target.distance <= 5.0
        case "GuardPhalanxWall":
            return target.distance <= 4.0
        case "GuardBannerPin":
            return state.p2 and env.solid_floor
        # Witch Kaidaia
        case "WitchSummonSisters":
            return not state.intro_done
        case "WitchHexPotion":
            return 4.0 <= target.distance <= 12.0
        case "WitchCovenRitual":
            return target.distance <= 10.0
        case "WitchMirrorDebt":
            return state.p2 and target.distance <= 10.0
        # Fair Challenger
        case "ChallengerRoyalCleave":
            return target.distance <= 4.0
        case "ChallengerJudgmentThrust":
            return 3.0 <= target.distance <= 6.0
        case "ChallengerScale":
            return state.p2 and target.distance <= 8.0
        case "ChallengerDuel":
            return state.p2 and env.lateral_space >= 8.0
        # Farseer
        case "FarseerPsychicBeam":
            return target.has_los and 5.0 <= target.distance <= 14.0
        case "FarseerMindShatter":
            return target.distance <= 9.0
        case "FarseerAfterimage":
            return state.p2 and target.distance <= 10.0
        case "FarseerEclipse":
            return state.p2 and target.distance > 6.0
        # Magnetron
        case "MagnetronMagneticPull":
            return 3.0 <= target.distance <= 10.0
        case "MagnetronPolarityBeam":
            return target.distance <= 10.0
        case "MagnetronScrap":
            return state.p2 and env.lateral_space >= 8.0
        case "MagnetronRail":
            return state.p2 and target.distance >= 3.0
    return False


def choose_v5_move(
    boss_id: str,
    state: V5State,
    targets: list[V5Target],
    env: V5Env,
    rng: random.Random,
    *,
    moves: tuple[V5Move, ...] | None = None,
) -> V5Decision:
    """Reference V5 selector following boss_studio/v5/DEV.md for any registered boss."""
    active_moves = moves if moves is not None else ALL_V5_MOVES[boss_id]
    by_slot = {m.slot: m for m in active_moves}
    state.latch_phases()
    rejections: dict[str, list[str]] = {}

    if not env.caster_alive:
        return V5Decision(state.uid, state.turn + 1, None, None, "reposition", [], [], 0, {"ALL": ["caster_dead"]})

    # Consider at most 4 live Survival targets inside arena; prefer a different target than last turn.
    eligible = [t for t in targets if t.alive and t.survival and t.in_arena]
    eligible.sort(key=lambda t: t.distance)
    eligible = eligible[:4]
    if not eligible:
        return V5Decision(state.uid, state.turn + 1, None, None, "reposition", [], [], 0, {"ALL": ["no_target"]})

    preferred = [t for t in eligible if t.uid != state.last_target]
    target = preferred[0] if preferred else eligible[0]

    # Hard filters per DEV.md.
    valid: list[V5Move] = []
    for m in active_moves:
        reasons: list[str] = []
        if not state.phase_unlocked(m):
            reasons.append(f"phase_{m.unlock}_locked")
        if state.cooldowns.get(m.slot, 0) > 0:
            reasons.append("on_cooldown")
        if not (m.min_reach <= target.distance <= m.max_reach):
            reasons.append("out_of_range")
        if not target.has_los:
            reasons.append("no_los")
        if not env.body_clearance_ok:
            reasons.append("no_body_clearance")
        if not env.has_escape_route:
            reasons.append("no_escape_route")
        if m.requires_ceiling > 0 and env.ceiling_clear < m.requires_ceiling:
            reasons.append("ceiling_too_low")
        if m.requires_lateral > 0 and env.lateral_space < m.requires_lateral:
            reasons.append("lateral_too_narrow")
        if m.requires_solid_floor and (not env.solid_floor or not env.corridors_ok):
            reasons.append("floor_or_corridor_invalid")
        if m.requires_safe_sector and not env.has_safe_sector:
            reasons.append("no_safe_sector")
        if m.is_ultimate and state.prev_was_u:
            reasons.append("consecutive_ultimate")
        if m.is_cc and state.prev_was_cc:
            reasons.append("consecutive_cc")
        if m.is_cc and target.air_lock_t > 0:
            reasons.append("target_air_locked")
        if reasons:
            rejections[m.id] = reasons
        else:
            valid.append(m)

    if not valid:
        state.wait_count += 1
        return V5Decision(state.uid, state.turn + 1, target.uid, None, "reposition", [], [], 0, rejections)

    intro_ready = [m for m in valid if m.unlock == "0"]
    if intro_ready:
        chosen = intro_ready[0]
        state.commit_move(chosen, target.uid)
        return V5Decision(state.uid, state.turn, target.uid, chosen, "cast", [chosen.slot], [100], 1, rejections)

    non_prev = [m for m in valid if m.slot != state.prev1]
    if non_prev:
        if any(m.slot == state.prev1 for m in valid) and state.prev1 in by_slot:
            rejections[by_slot[state.prev1].id] = ["avoid_immediate_repeat"]
        pool = non_prev
    else:
        only = valid[0]
        if state.wait_count < 2:
            state.wait_count += 1
            rejections[only.id] = ["only_prev_move_wait_12t"]
            return V5Decision(state.uid, state.turn + 1, target.uid, None, "wait_reposition", [], [], 0, rejections)
        if only.is_ultimate:
            rejections[only.id] = ["never_repeat_ultimate"]
            return V5Decision(state.uid, state.turn + 1, target.uid, None, "reposition", [], [], 0, rejections)
        pool = [only]

    weights: list[int] = []
    recent = {state.prev1, state.prev2, state.prev3} - {0}
    for m in pool:
        w = 10
        if _situational_match(m, target, eligible, env, state):
            w += 10
        if m.slot not in recent:
            w += 5
        if m.style_id == state.prev_style:
            w -= 6
        if m.slot == state.prev2:
            w = w // 2
        weights.append(max(1, w))

    total = sum(weights)
    roll = rng.randint(1, total)
    acc = 0
    chosen = pool[-1]
    for m, w in zip(pool, weights):
        acc += w
        if roll <= acc:
            chosen = m
            break

    dual = (
        chosen.id == "LuxMeteorStomp"
        and state.p3
        and _targets_spread_enough(eligible, 9.0)
        and env.ceiling_clear >= 10.2
    )
    state.commit_move(chosen, target.uid)
    return V5Decision(
        uid=state.uid,
        turn=state.turn,
        target_uid=target.uid,
        chosen=chosen,
        action="cast",
        candidates=[m.slot for m in pool],
        weights=weights,
        roll=roll,
        rejections=rejections,
        dual_meteor=dual,
    )


def choose_lux_move(
    state: V5State,
    targets: list[V5Target],
    env: V5Env,
    rng: random.Random,
    *,
    moves: tuple[V5Move, ...] = LUX_MOVES,
) -> V5Decision:
    return choose_v5_move("luxtructosaurus", state, targets, env, rng, moves=moves)


V5_OBJECTIVES = (
    "v5.mode",
    "v5.time",
    "v5.turn",
    "v5.wait",
    "v5.recheck",
    "v5.manual",
    "v5.debug",
    "v5.prev1",
    "v5.prev2",
    "v5.prev3",
    "v5.prev_style",
    "v5.prev_u",
    "v5.prev_cc",
    "v5.last_tgt",
    "v5.rng",
    "v5.total",
    "v5.acc",
    "v5.pick",
    "v5.shelters",
    "v5.ceil",
    "v5.dist",
    "v5.hits",
    "v5.air_lock",
    "v5.shelter_ttl",
    "v5.shelter_hold",
    "v5.lock_hp",
    "v5.rec_t",
    *[f"v5.cd{i}" for i in range(1, 9)],
    *[f"v5.w{i}" for i in range(1, 9)],
)


_SIT_BONUS_LINES: dict[str, str] = {
    # Luxtructosaurus
    "LuxVolcanicEruption": "execute if entity @s[tag=tm.v5.solid_ok] run scoreboard players add @s v5.w1 10",
    "LuxMeteorStomp": "execute if entity @s[tag=tm.v5.spread] run scoreboard players add @s v5.w2 10",
    "LuxExtinctionCataclysm": "execute if entity @s[tag=tm.v5.has_shelter] run scoreboard players add @s v5.w3 10",
    "LuxBasaltJaw": "execute unless entity @s[tag=tm.v5.behind] if score @s v5.dist matches ..5 run scoreboard players add @s v5.w4 10",
    "LuxTailKiln": "execute if entity @s[tag=tm.v5.behind] if score @s v5.dist matches ..9 run scoreboard players add @s v5.w5 10",
    "LuxAshLung": "execute if score @s v5.dist matches 6..14 run scoreboard players add @s v5.w6 10",
    "LuxObsidianRain": "execute if entity @s[tag=tm.v5.lat_ok] run scoreboard players add @s v5.w7 10",
    "LuxHeartFracture": "execute if entity @s[tag=tm.v5.p3] run scoreboard players add @s v5.w8 10",
    # Void Worm
    "VoidWormBeam": "execute if score @s v5.dist matches 4..16 run scoreboard players add @s v5.w1 10",
    "VoidWormCoilCrush": "execute if score @s v5.dist matches ..8 run scoreboard players add @s v5.w2 10",
    "VoidWormRiftCollapse": "execute if entity @s[tag=tm.v5.pu] if entity @s[tag=tm.v5.lat_ok] run scoreboard players add @s v5.w3 10",
    "VoidTwinGate": "execute if entity @s[tag=tm.v5.solid_ok] if score @s v5.dist matches 6..14 run scoreboard players add @s v5.w4 10",
    "VoidMolt": "execute if score @s v5.dist matches 6..14 run scoreboard players add @s v5.w5 10",
    "VoidStitch": "execute if entity @s[tag=tm.v5.p3] run scoreboard players add @s v5.w6 10",
    # Tremorzilla
    "TremorAtomicBreath": "execute if score @s v5.dist matches 6..17 run scoreboard players add @s v5.w1 10",
    "TremorTailQuake": "execute if score @s v5.dist matches ..7 run scoreboard players add @s v5.w2 10",
    "TremorNuclearMeltdown": "execute if entity @s[tag=tm.v5.pu] run scoreboard players add @s v5.w3 10",
    "TremorSpines": "execute if score @s v5.dist matches 5..12 run scoreboard players add @s v5.w4 10",
    "TremorFault": "execute if entity @s[tag=tm.v5.solid_ok] if entity @s[tag=tm.v5.lat_ok] run scoreboard players add @s v5.w5 10",
    "TremorReactor": "execute if entity @s[tag=tm.v5.p3] if score @s v5.dist matches ..12 run scoreboard players add @s v5.w6 10",
    # Hullbreaker
    "HullbreakerAbyssalLunge": "execute if score @s v5.dist matches 6..12 run scoreboard players add @s v5.w1 10",
    "HullbreakerMaelstrom": "execute if score @s v5.dist matches ..10 if entity @s[tag=tm.v5.lat_ok] run scoreboard players add @s v5.w2 10",
    "HullbreakerDepthCrush": "execute if entity @s[tag=tm.v5.pu] run scoreboard players add @s v5.w3 10",
    "HullbreakerHarpoon": "execute if score @s v5.dist matches 7..15 run scoreboard players add @s v5.w4 10",
    "HullbreakerBreach": "execute if score @s v5.ceil matches 6.. if score @s v5.dist matches ..10 run scoreboard players add @s v5.w5 10",
    "HullbreakerWreck": "execute if entity @s[tag=tm.v5.p3] if entity @s[tag=tm.v5.solid_ok] run scoreboard players add @s v5.w6 10",
    # Forsaken
    "ForsakenSonicScreech": "execute if score @s v5.dist matches ..12 run scoreboard players add @s v5.w1 10",
    "ForsakenShadowPounce": "execute if score @s v5.dist matches 4..8 run scoreboard players add @s v5.w2 10",
    "ForsakenAbyssalDarkness": "execute if entity @s[tag=tm.v5.pu] run scoreboard players add @s v5.w3 10",
    "ForsakenEcho": "execute if score @s v5.dist matches 3..10 run scoreboard players add @s v5.w4 10",
    "ForsakenBell": "execute if score @s v5.dist matches 6..14 run scoreboard players add @s v5.w5 10",
    "ForsakenBurial": "execute if entity @s[tag=tm.v5.p3] if entity @s[tag=tm.v5.solid_ok] run scoreboard players add @s v5.w6 10",
    # Warped Mosco
    "MoscoPounceSlam": "execute if score @s v5.dist matches 4..7 run scoreboard players add @s v5.w1 10",
    "MoscoHemolymphSpray": "execute if score @s v5.dist matches ..12 run scoreboard players add @s v5.w2 10",
    "MoscoBloodFrenzy": "execute if entity @s[tag=tm.v5.pu] if entity @s[tag=tm.v5.lat_ok] run scoreboard players add @s v5.w3 10",
    "MoscoLarva": "execute if score @s v5.ceil matches 5.. if score @s v5.dist matches 6..14 run scoreboard players add @s v5.w4 10",
    "MoscoRotor": "execute if score @s v5.dist matches ..5 run scoreboard players add @s v5.w5 10",
    "MoscoSiphon": "execute if entity @s[tag=tm.v5.p3] if score @s v5.dist matches ..8 run scoreboard players add @s v5.w6 10",
    # Mega Knight
    "MegaLeapSlam": "execute if score @s v5.ceil matches 6.. if score @s v5.dist matches 3..6 run scoreboard players add @s v5.w1 10",
    "MegaIronCharge": "execute if score @s v5.dist matches 5..11 run scoreboard players add @s v5.w2 10",
    "MegaQuakeCombo": "execute if entity @s[tag=tm.v5.pu] if entity @s[tag=tm.v5.lat_ok] run scoreboard players add @s v5.w3 10",
    "MegaChain": "execute if score @s v5.dist matches 5..9 run scoreboard players add @s v5.w4 10",
    "MegaBuckler": "execute if entity @s[tag=tm.v5.p3] if score @s v5.dist matches ..5 run scoreboard players add @s v5.w5 10",
    # Redstone Golem
    "RedstoneSlam": "execute if entity @s[tag=tm.v5.solid_ok] if score @s v5.dist matches ..6 run scoreboard players add @s v5.w1 10",
    "RedstoneMineField": "execute if score @s v5.dist matches ..10 run scoreboard players add @s v5.w2 10",
    "RedstoneOverload": "execute if entity @s[tag=tm.v5.pu] run scoreboard players add @s v5.w3 10",
    "RedstonePiston": "execute if entity @s[tag=tm.v5.lat_ok] if score @s v5.dist matches ..8 run scoreboard players add @s v5.w4 10",
    "RedstoneFuse": "execute if entity @s[tag=tm.v5.p3] if score @s v5.dist matches ..10 run scoreboard players add @s v5.w5 10",
    # Shogun (master_samurai)
    "ShogunIaidoDash": "execute if score @s v5.dist matches 3..6 run scoreboard players add @s v5.w1 10",
    "ShogunParryCounter": "execute unless entity @s[tag=tm.v5.behind] if score @s v5.dist matches ..5 run scoreboard players add @s v5.w2 10",
    "ShogunCrimsonStorm": "execute if entity @s[tag=tm.v5.pu] if entity @s[tag=tm.v5.lat_ok] run scoreboard players add @s v5.w3 10",
    "ShogunSheath": "execute if score @s v5.dist matches 4..10 run scoreboard players add @s v5.w4 10",
    "ShogunMoon": "execute if entity @s[tag=tm.v5.p3] if entity @s[tag=tm.v5.lat_ok] run scoreboard players add @s v5.w5 10",
    # The Immortal
    "ImmortalBurrowAmbush": "execute if entity @s[tag=tm.v5.solid_ok] if score @s v5.dist matches 3..9 run scoreboard players add @s v5.w1 10",
    "ImmortalSoulBite": "execute if score @s v5.dist matches ..4 run scoreboard players add @s v5.w2 10",
    "ImmortalUndyingSurge": "execute if entity @s[tag=tm.v5.pu] run scoreboard players add @s v5.w3 10",
    "ImmortalGrasp": "execute if entity @s[tag=tm.v5.solid_ok] if score @s v5.dist matches ..8 run scoreboard players add @s v5.w4 10",
    "ImmortalHusk": "execute if entity @s[tag=tm.v5.p3] if score @s v5.dist matches ..7 run scoreboard players add @s v5.w5 10",
    # Grimgar
    "GrimgarEarthquakeSmash": "execute if score @s v5.dist matches 3..7 run scoreboard players add @s v5.w1 10",
    "GrimgarFrenzyCleave": "execute if score @s v5.dist matches ..5 run scoreboard players add @s v5.w2 10",
    "GrimgarWarlordRampage": "execute if entity @s[tag=tm.v5.pu] run scoreboard players add @s v5.w3 10",
    "GrimgarBoulder": "execute if score @s v5.dist matches 6..11 run scoreboard players add @s v5.w4 10",
    "GrimgarDrum": "execute if entity @s[tag=tm.v5.p3] if score @s v5.dist matches 6..12 run scoreboard players add @s v5.w5 10",
    # Morbex
    "MorbexDreadBarrage": "execute if score @s v5.dist matches 5..14 run scoreboard players add @s v5.w1 10",
    "MorbexVoidRitual": "execute if entity @s[tag=tm.v5.solid_ok] if score @s v5.dist matches ..10 run scoreboard players add @s v5.w2 10",
    "MorbexSoulHarvest": "execute if entity @s[tag=tm.v5.pu] run scoreboard players add @s v5.w3 10",
    "MorbexLantern": "execute if score @s v5.dist matches ..9 run scoreboard players add @s v5.w4 10",
    "MorbexTithe": "execute if entity @s[tag=tm.v5.p3] if score @s v5.dist matches ..8 run scoreboard players add @s v5.w5 10",
    # Blighted Marrow
    "MarrowPlagueNova": "execute if score @s v5.dist matches ..5 run scoreboard players add @s v5.w1 10",
    "MarrowBlightCleave": "execute unless entity @s[tag=tm.v5.behind] if score @s v5.dist matches ..5 run scoreboard players add @s v5.w2 10",
    "MarrowPestilenceStorm": "execute if entity @s[tag=tm.v5.pu] if entity @s[tag=tm.v5.lat_ok] run scoreboard players add @s v5.w3 10",
    "MarrowPods": "execute if score @s v5.dist matches 4..11 run scoreboard players add @s v5.w4 10",
    "MarrowGraft": "execute if entity @s[tag=tm.v5.p3] if entity @s[tag=tm.v5.lat_ok] run scoreboard players add @s v5.w5 10",
    # Blazing Devil
    "DevilHellfireTrident": "execute if score @s v5.dist matches 5..12 run scoreboard players add @s v5.w1 10",
    "DevilInfernoDive": "execute if score @s v5.ceil matches 5.. if score @s v5.dist matches ..10 run scoreboard players add @s v5.w2 10",
    "DevilBrimstoneNova": "execute if entity @s[tag=tm.v5.pu] run scoreboard players add @s v5.w3 10",
    "DevilBrand": "execute if entity @s[tag=tm.v5.behind] if score @s v5.dist matches ..9 run scoreboard players add @s v5.w4 10",
    "DevilKiln": "execute if entity @s[tag=tm.v5.p3] run scoreboard players add @s v5.w5 10",
    # Mimic
    "MimicTongueLash": "execute unless entity @s[tag=tm.v5.behind] if score @s v5.dist matches ..6 run scoreboard players add @s v5.w1 10",
    "MimicLeapingChomp": "execute if score @s v5.dist matches 3..5 run scoreboard players add @s v5.w2 10",
    "MimicCoinTrap": "execute if entity @s[tag=tm.v5.p2] if score @s v5.dist matches ..8 run scoreboard players add @s v5.w3 10",
    # Royal Guard
    "GuardSpearThrust": "execute unless entity @s[tag=tm.v5.behind] if score @s v5.dist matches ..5 run scoreboard players add @s v5.w1 10",
    "GuardPhalanxWall": "execute if score @s v5.dist matches ..4 run scoreboard players add @s v5.w2 10",
    "GuardBannerPin": "execute if entity @s[tag=tm.v5.p2] if entity @s[tag=tm.v5.solid_ok] run scoreboard players add @s v5.w3 10",
    # Witch Kaidaia
    "WitchSummonSisters": "execute unless entity @s[tag=tm.v5.intro_done] run scoreboard players add @s v5.w1 10",
    "WitchHexPotion": "execute if score @s v5.dist matches 4..12 run scoreboard players add @s v5.w2 10",
    "WitchCovenRitual": "execute if score @s v5.dist matches ..10 run scoreboard players add @s v5.w3 10",
    "WitchMirrorDebt": "execute if entity @s[tag=tm.v5.p2] if score @s v5.dist matches ..10 run scoreboard players add @s v5.w4 10",
    # Fair Challenger
    "ChallengerRoyalCleave": "execute if score @s v5.dist matches ..4 run scoreboard players add @s v5.w1 10",
    "ChallengerJudgmentThrust": "execute if score @s v5.dist matches 3..6 run scoreboard players add @s v5.w2 10",
    "ChallengerScale": "execute if entity @s[tag=tm.v5.p2] if score @s v5.dist matches ..8 run scoreboard players add @s v5.w3 10",
    "ChallengerDuel": "execute if entity @s[tag=tm.v5.p2] if entity @s[tag=tm.v5.lat_ok] run scoreboard players add @s v5.w4 10",
    # Farseer
    "FarseerPsychicBeam": "execute if score @s v5.dist matches 5..14 run scoreboard players add @s v5.w1 10",
    "FarseerMindShatter": "execute if score @s v5.dist matches ..9 run scoreboard players add @s v5.w2 10",
    "FarseerAfterimage": "execute if entity @s[tag=tm.v5.p2] if score @s v5.dist matches ..10 run scoreboard players add @s v5.w3 10",
    "FarseerEclipse": "execute if entity @s[tag=tm.v5.p2] if score @s v5.dist matches 7..14 run scoreboard players add @s v5.w4 10",
    # Magnetron
    "MagnetronMagneticPull": "execute if score @s v5.dist matches 3..10 run scoreboard players add @s v5.w1 10",
    "MagnetronPolarityBeam": "execute if score @s v5.dist matches ..10 run scoreboard players add @s v5.w2 10",
    "MagnetronScrap": "execute if entity @s[tag=tm.v5.p2] if entity @s[tag=tm.v5.lat_ok] run scoreboard players add @s v5.w3 10",
    "MagnetronRail": "execute if entity @s[tag=tm.v5.p2] if score @s v5.dist matches 3..12 run scoreboard players add @s v5.w4 10",
}


def emit_boss_ai(
    boss_id: str,
    carrier: str,
    moves: tuple[V5Move, ...],
    fn: Callable[..., None],
    call_prefix: str,
    uid_guard: str,
    open_tag: str,
) -> None:
    """Emit Datapack MC 26.3 functions implementing the V5 adaptive weighted selector for any boss."""
    base = call_prefix + "ai/"
    max_slot = len(moves)
    choosing_tag = f"tm.v5.choosing.{boss_id}"
    max_reach = int(max(m.max_reach for m in moves))
    ult_slot = next((m.slot for m in moves if m.is_ultimate), None)
    intro_move = next((m for m in moves if m.unlock == "0"), None)

    fn(
        "ai/init_obj",
        *[f"scoreboard objectives add {obj} dummy" for obj in V5_OBJECTIVES],
    )

    fn(
        "ai/init_boss",
        "scoreboard players set @s v5.mode 0",
        "scoreboard players set @s v5.time 0",
        "scoreboard players set @s v5.turn 0",
        f"scoreboard players set @s v5.wait {20 if intro_move else 100}",
        "scoreboard players set @s v5.recheck 0",
        "scoreboard players set @s v5.manual 0",
        "scoreboard players set @s v5.debug 0",
        "scoreboard players set @s v5.prev1 0",
        "scoreboard players set @s v5.prev2 0",
        "scoreboard players set @s v5.prev3 0",
        "scoreboard players set @s v5.prev_style 0",
        "scoreboard players set @s v5.prev_u 0",
        "scoreboard players set @s v5.prev_cc 0",
        "scoreboard players set @s v5.last_tgt 0",
        "scoreboard players set @s v5.shelters 0",
        "scoreboard players set @s v5.hits 0",
        "tag @s add tm.v5.p1",
        *[f"scoreboard players set @s v5.cd{i} 0" for i in range(1, 9)],
        *([] if ult_slot is None else [f"scoreboard players set @s v5.cd{ult_slot} 200"]),
    )

    fn(
        "ai/tick_timers",
        *[
            f"execute if score @s v5.cd{i} matches 1.. run scoreboard players remove @s v5.cd{i} 2"
            for i in range(1, max_slot + 1)
        ],
        "execute if score @s v5.wait matches 1.. run scoreboard players remove @s v5.wait 2",
        "execute if score @s tm.boss_pct matches ..64 run tag @s add tm.v5.p2",
        "execute if score @s tm.boss_pct matches ..44 run tag @s add tm.v5.pu",
        "execute if score @s tm.boss_pct matches ..34 run tag @s add tm.v5.p3",
    )

    # Measure ceiling clearance above locked point P (up to 16 blocks).
    fn(
        "ai/measure_ceiling",
        "scoreboard players set #ceil v5.ceil 0",
        *[
            f"execute if score #ceil v5.ceil matches {h - 1} if block ~ ~{h} ~ {open_tag} run scoreboard players set #ceil v5.ceil {h}"
            for h in range(1, 17)
        ],
        "scoreboard players operation @s v5.ceil = #ceil v5.ceil",
    )

    fn(
        "ai/eval_start",
        "tag @s remove tm.v5.has_alt",
        "tag @s remove tm.v5.behind",
        "tag @s remove tm.v5.spread",
        "tag @s remove tm.v5.has_shelter",
        "tag @s remove tm.v5.solid_ok",
        "tag @s remove tm.v5.lat_ok",
        "scoreboard players set @s v5.total 0",
        *[f"scoreboard players set @s v5.w{i} 0" for i in range(1, max_slot + 1)],
        "execute if score @s v5.shelters matches 1.. run tag @s add tm.v5.has_shelter",
        "execute unless block ~ ~-0.2 ~ minecraft:air unless block ~3 ~-0.2 ~ minecraft:air unless block ~-3 ~-0.2 ~ minecraft:air run tag @s add tm.v5.solid_ok",
        f"execute if block ~4 ~1 ~ {open_tag} if block ~-4 ~1 ~ {open_tag} run tag @s add tm.v5.lat_ok",
        "execute positioned ^ ^1 ^-4 if entity @a[tag=tm.v5.target,distance=..6] run tag @s add tm.v5.behind",
        f"execute as @a[tag=tm.v5.target,distance=..20] at @s if entity @a[gamemode=survival,distance=9..28] run tag @n[type={carrier},tag={choosing_tag},distance=..24] add tm.v5.spread",
    )

    dist_cap = max(17, max_reach + 1)
    fn(
        "ai/measure_dist",
        f"scoreboard players set @s v5.dist {dist_cap}",
        *[
            f"execute if entity @a[tag=tm.v5.target,distance=..{d}] run scoreboard players set @s v5.dist {d}"
            for d in range(max_reach, -1, -1)
        ],
    )

    for m in moves:
        s = m.slot
        conds: list[str] = [f"if score @s v5.cd{s} matches ..0"]
        if m.unlock == "0":
            conds.append("unless entity @s[tag=tm.v5.intro_done]")
        elif m.unlock == "2":
            conds.append("if entity @s[tag=tm.v5.p2]")
        elif m.unlock == "U":
            conds.append("if entity @s[tag=tm.v5.pu]")
        elif m.unlock == "3":
            conds.append("if entity @s[tag=tm.v5.p3]")
        conds.append(f"if score @s v5.dist matches {int(m.min_reach)}..{int(m.max_reach)}")
        if m.requires_ceiling > 0:
            conds.append(f"if score @s v5.ceil matches {math.ceil(m.requires_ceiling)}..")
        if m.requires_lateral > 0:
            conds.append("if entity @s[tag=tm.v5.lat_ok]")
        if m.requires_solid_floor and boss_id != "hullbreaker":
            conds.append("if entity @s[tag=tm.v5.solid_ok]")
        if m.is_ultimate:
            conds.append("unless score @s v5.prev_u matches 1")
        if m.is_cc:
            conds.append("unless score @s v5.prev_cc matches 1")
            conds.append("unless entity @a[tag=tm.v5.target,scores={v5.air_lock=1..}]")

        fn(
            f"ai/weight_{s}",
            f"scoreboard players set @s v5.w{s} 10",
            _SIT_BONUS_LINES[m.id],
            f"execute unless score @s v5.prev1 matches {s} unless score @s v5.prev2 matches {s} unless score @s v5.prev3 matches {s} run scoreboard players add @s v5.w{s} 5",
            f"execute if score @s v5.prev_style matches {m.style_id} run scoreboard players remove @s v5.w{s} 6",
            f"execute if score @s v5.prev2 matches {s} run scoreboard players operation @s v5.w{s} /= #two v5.rng",
            f"execute if score @s v5.w{s} matches ..0 run scoreboard players set @s v5.w{s} 1",
            f"execute unless score @s v5.prev1 matches {s} run tag @s add tm.v5.has_alt",
        )
        fn(f"ai/check_{s}", f"execute {' '.join(conds)} run {base}weight_{s}")

    fn(
        "ai/filter_repeat",
        *[
            f"execute if entity @s[tag=tm.v5.has_alt] if score @s v5.prev1 matches {i} run scoreboard players set @s v5.w{i} 0"
            for i in range(1, max_slot + 1)
        ],
        *[f"scoreboard players operation @s v5.total += @s v5.w{i}" for i in range(1, max_slot + 1)],
        "execute unless entity @s[tag=tm.v5.has_alt] if score @s v5.total matches 1.. if score @s v5.recheck matches ..1 run scoreboard players add @s v5.recheck 1",
        "execute unless entity @s[tag=tm.v5.has_alt] if score @s v5.total matches 1.. if score @s v5.recheck matches ..2 run scoreboard players set @s v5.wait 12",
        "execute unless entity @s[tag=tm.v5.has_alt] if score @s v5.total matches 1.. if score @s v5.recheck matches ..1 run scoreboard players set @s v5.total 0",
        *([] if ult_slot is None else [f"execute unless entity @s[tag=tm.v5.has_alt] if score @s v5.prev1 matches {ult_slot} run scoreboard players set @s v5.total 0"]),
    )

    fn(
        "ai/pick_macro",
        "$execute store result score #roll v5.rng run random value 1..$(total)",
        "scoreboard players operation @s v5.rng = #roll v5.rng",
        "scoreboard players set @s v5.acc 0",
        "scoreboard players set @s v5.pick 0",
        *[
            line
            for i in range(1, max_slot + 1)
            for line in (
                f"execute if score @s v5.pick matches 0 if score @s v5.w{i} matches 1.. run scoreboard players operation @s v5.acc += @s v5.w{i}",
                f"execute if score @s v5.pick matches 0 if score @s v5.w{i} matches 1.. if score @s v5.acc >= @s v5.rng run scoreboard players set @s v5.pick {i}",
            )
        ],
        f"execute if score @s v5.debug matches 1 run {base}log_debug",
        *[
            f"execute if score @s v5.pick matches {m.slot} run {call_prefix}{m.key}/begin"
            for m in moves
        ],
    )

    fn(
        "ai/log_debug",
        "execute store result storage trip_monogatari:v5_log uid int 1 run scoreboard players get @s tm.boss_uid",
        "execute store result storage trip_monogatari:v5_log turn int 1 run scoreboard players get @s v5.turn",
        "execute store result storage trip_monogatari:v5_log total int 1 run scoreboard players get @s v5.total",
        "execute store result storage trip_monogatari:v5_log roll int 1 run scoreboard players get @s v5.rng",
        "execute store result storage trip_monogatari:v5_log pick int 1 run scoreboard players get @s v5.pick",
        "execute store result storage trip_monogatari:v5_log ceil int 1 run scoreboard players get @s v5.ceil",
        "execute store result storage trip_monogatari:v5_log shelters int 1 run scoreboard players get @s v5.shelters",
        f'tellraw @a[distance=..40] ["",{{"text":"[V5 {boss_id} AI] ","color":"gold"}},{{"text":"turn=","color":"gray"}},{{"score":{{"name":"@s","objective":"v5.turn"}}}},{{"text":" pick=","color":"gray"}},{{"score":{{"name":"@s","objective":"v5.pick"}}}},{{"text":" roll=","color":"gray"}},{{"score":{{"name":"@s","objective":"v5.rng"}}}},{{"text":"/","color":"dark_gray"}},{{"score":{{"name":"@s","objective":"v5.total"}}}},{{"text":" ceil=","color":"gray"}},{{"score":{{"name":"@s","objective":"v5.ceil"}}}},{{"text":" sh=","color":"gray"}},{{"score":{{"name":"@s","objective":"v5.shelters"}}}}]',
    )

    fn(
        "ai/select",
        *([] if intro_move is None else [f"execute unless entity @s[tag=tm.v5.intro_done] run return run {call_prefix}{intro_move.key}/begin"]),
        "scoreboard players set #two v5.rng 2",
        "scoreboard players set @s v5.shelters 0",
        f"execute as @e[type=marker,tag=tm.v5.shelter,distance=..32] {uid_guard} run scoreboard players add @n[type={carrier},tag={choosing_tag},distance=..32] v5.shelters 1",
        base + "eval_start",
        base + "measure_dist",
        f"execute at @a[tag=tm.v5.target,limit=1] run {base}measure_ceiling",
        *[base + f"check_{i}" for i in range(1, max_slot + 1)],
        base + "filter_repeat",
        "execute if score @s v5.total matches ..0 run scoreboard players set @s v5.wait 12",
        "execute if score @s v5.total matches ..0 run return 0",
        "scoreboard players set @s v5.recheck 0",
        "execute store result storage trip_monogatari:v5_ai total int 1 run scoreboard players get @s v5.total",
        base + "pick_macro with storage trip_monogatari:v5_ai",
    )

    fn(
        "ai/candidate",
        f"execute unless score @n[type={carrier},tag={choosing_tag},distance=..24] v5.mode matches 0 run return 0",
        "execute unless score @s v4.last matches 1.. run scoreboard players add #next v4.last 1",
        "execute unless score @s v4.last matches 1.. run scoreboard players operation @s v4.last = #next v4.last",
        f"execute unless entity @s[tag=tm.v5.again] if score @s v4.last = @n[type={carrier},tag={choosing_tag},distance=..24] v5.last_tgt run return run tag @s add tm.v5.again",
        "tag @s add tm.v5.target",
        f"execute as @n[type={carrier},tag={choosing_tag},distance=..24] {uid_guard} run {base}select",
        f"execute unless score @n[type={carrier},tag={choosing_tag},distance=..24] v5.mode matches 0 run scoreboard players operation @n[type={carrier},tag={choosing_tag},distance=..24] v5.last_tgt = @s v4.last",
        "tag @s remove tm.v5.target",
    )

    fn(
        "ai/choose",
        "execute if score @s v5.manual matches 1 run return 0",
        f"tag @s add {choosing_tag}",
        f"execute as @a[gamemode=survival,distance=..{max_reach},sort=nearest,limit=4] facing entity @s feet rotated ~ 0 run {base}candidate",
        f"execute if score @s v5.mode matches 0 as @a[tag=tm.v5.again,gamemode=survival,distance=..{max_reach},sort=nearest,limit=4] facing entity @s feet rotated ~ 0 run {base}candidate",
        "tag @a[tag=tm.v5.again,distance=..24] remove tm.v5.again",
        f"tag @s remove {choosing_tag}",
    )


def emit_lux_ai(
    fn: Callable[..., None],
    call_prefix: str,
    uid_guard: str,
    open_tag: str,
    *,
    moves: tuple[V5Move, ...] = LUX_MOVES,
) -> None:
    emit_boss_ai("luxtructosaurus", "iron_golem", moves, fn, call_prefix, uid_guard, open_tag)
