#!/usr/bin/env python3
"""
Trip Monogatari (Paper 26.3) — Wave D1: Four Elements & Spirit Awakening Generator.
Implements:
  1. Spirit Realm Custom Dimension, 5 Biomes, Noise Settings, 6 GZIP NBT Structures,
     Template Pools, Structures & Structure Sets (verified MC 26.3 schemas).
  2. Resource Pack (Zero-Shader):
     - 4 Spirit 3D Voxel Models + 4 Trial Guardian 3D Models (64x64 RGBA + JSON models + items)
     - 20 Custom 16x16 Pixel-Art Item Icons (8 Spirit items + 12 Bending Skill Gems)
  3. Spirit Realm Systems:
     - Spirit Gate & 3 Spirit Fragments discovery, Spirit Cartographer, Torn Spirit Map & Dialog
     - 4 Spirits (Cinderheart, Nymara, Zephyra, Terrava) + 4 complete 3-stage Elemental Trials
     - Heart of Spirits 6s convergence ritual & atomic bridge to TripMonogatariCore
  4. 12 Datapack-First Elemental Bending Skills (Fire, Water, Air, Earth x 3)
     with validation, virtual projectiles, safe allowlisted Earth temporary blocks & auto-restore
  5. 4 Avatar-Faithful Celestial Events (Solar Eclipse, Full Moon, Lunar Eclipse, Sozin's Comet)

STRICT OWNERSHIP: Does NOT touch plugin-source/, tests/validate.py, init.mcfunction, or main.mcfunction.
"""
from __future__ import annotations

import gzip
import json
import math
import struct
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
DP = ROOT / "datapack" / "trip_monogatari" / "data" / "trip_monogatari"
RP = ROOT / "resourcepack" / "trip_monogatari" / "assets" / "trip_monogatari"
NS = "trip_monogatari"

# ==============================================================================
# HELPERS
# ==============================================================================
def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [ln.rstrip() for ln in text.strip("\n").splitlines()]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def hex_rgba(h: str, a: int = 255) -> tuple[int, int, int, int]:
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


def shade(rgba: tuple[int, int, int, int], factor: float) -> tuple[int, int, int, int]:
    r, g, b, a = rgba
    return (
        max(0, min(255, int(r * factor))),
        max(0, min(255, int(g * factor))),
        max(0, min(255, int(b * factor))),
        a,
    )


# ==============================================================================
# PURE-PYTHON MINECRAFT NBT WRITER (for 26.3 Structure .nbt)
# ==============================================================================
TAG_END = 0
TAG_BYTE = 1
TAG_SHORT = 2
TAG_INT = 3
TAG_LONG = 4
TAG_FLOAT = 5
TAG_DOUBLE = 6
TAG_STRING = 8
TAG_LIST = 9
TAG_COMPOUND = 10


def _nbt_str(s: str) -> bytes:
    b = s.encode("utf-8")
    return struct.pack(">H", len(b)) + b


def _nbt_payload(tag_type: int, val: Any) -> bytes:
    if tag_type == TAG_BYTE:
        return struct.pack(">b", val)
    if tag_type == TAG_SHORT:
        return struct.pack(">h", val)
    if tag_type == TAG_INT:
        return struct.pack(">i", val)
    if tag_type == TAG_LONG:
        return struct.pack(">q", val)
    if tag_type == TAG_FLOAT:
        return struct.pack(">f", val)
    if tag_type == TAG_DOUBLE:
        return struct.pack(">d", val)
    if tag_type == TAG_STRING:
        return _nbt_str(val)
    if tag_type == TAG_LIST:
        elem_type, items = val
        out = bytearray(struct.pack(">bi", elem_type, len(items)))
        for it in items:
            out.extend(_nbt_payload(elem_type, it))
        return bytes(out)
    if tag_type == TAG_COMPOUND:
        out = bytearray()
        for k, (tt, v) in val.items():
            out.append(tt)
            out.extend(_nbt_str(k))
            out.extend(_nbt_payload(tt, v))
        out.append(TAG_END)
        return bytes(out)
    raise ValueError(f"Unsupported NBT tag: {tag_type}")


def write_nbt_gz(path: Path, root_compound: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = bytes([TAG_COMPOUND]) + _nbt_str("") + _nbt_payload(TAG_COMPOUND, root_compound)
    with gzip.open(path, "wb") as f:
        f.write(raw)


class StructureBuilder:
    def __init__(self, w: int, h: int, d: int) -> None:
        self.w, self.h, self.d = w, h, d
        self.palette: list[tuple[str, dict[str, str]]] = []
        self.palette_map: dict[tuple[str, tuple[tuple[str, str], ...]], int] = {}
        self.blocks: dict[tuple[int, int, int], int] = {}
        self.entities: list[dict[str, Any]] = []

    def _state(self, name: str, props: dict[str, str] | None = None) -> int:
        props = props or {}
        key = (name, tuple(sorted(props.items())))
        if key not in self.palette_map:
            self.palette_map[key] = len(self.palette)
            self.palette.append((name, props))
        return self.palette_map[key]

    def set(self, x: int, y: int, z: int, name: str, props: dict[str, str] | None = None) -> None:
        if 0 <= x < self.w and 0 <= y < self.h and 0 <= z < self.d:
            self.blocks[(x, y, z)] = self._state(name, props)

    def fill(self, x1: int, y1: int, z1: int, x2: int, y2: int, z2: int, name: str, props: dict[str, str] | None = None) -> None:
        for x in range(min(x1, x2), max(x1, x2) + 1):
            for y in range(min(y1, y2), max(y1, y2) + 1):
                for z in range(min(z1, z2), max(z1, z2) + 1):
                    self.set(x, y, z, name, props)

    def add_marker(self, x: int, y: int, z: int, tags: list[str]) -> None:
        self.entities.append({
            "blockPos": (TAG_LIST, (TAG_INT, [x, y, z])),
            "pos": (TAG_LIST, (TAG_DOUBLE, [x + 0.5, float(y), z + 0.5])),
            "nbt": (TAG_COMPOUND, {
                "id": (TAG_STRING, "minecraft:marker"),
                "Tags": (TAG_LIST, (TAG_STRING, tags)),
            }),
        })

    def save(self, path: Path) -> None:
        nbt_palette = []
        for name, props in self.palette:
            entry: dict[str, Any] = {"Name": (TAG_STRING, name)}
            if props:
                entry["Properties"] = (TAG_COMPOUND, {k: (TAG_STRING, v) for k, v in props.items()})
            nbt_palette.append(entry)
        nbt_blocks = [
            {"pos": (TAG_LIST, (TAG_INT, [x, y, z])), "state": (TAG_INT, st)}
            for (x, y, z), st in sorted(self.blocks.items())
        ]
        root = {
            "DataVersion": (TAG_INT, 4189),
            "size": (TAG_LIST, (TAG_INT, [self.w, self.h, self.d])),
            "palette": (TAG_LIST, (TAG_COMPOUND, nbt_palette)),
            "blocks": (TAG_LIST, (TAG_COMPOUND, nbt_blocks)),
            "entities": (TAG_LIST, (TAG_COMPOUND, self.entities)),
        }
        write_nbt_gz(path, root)


# ==============================================================================
# 1. WORLDGEN & SPIRIT REALM DIMENSION (STRICT MC 26.3 SCHEMAS)
# ==============================================================================
def build_worldgen_and_dimension() -> None:
    # 1.1 dimension_type/spirit_realm.json (MC 26.3 verified against Terralith/Stellarity 26.3)
    write_json(DP / "dimension_type" / "spirit_realm.json", {
        "ambient_light": 0.18,
        "attributes": {
            "minecraft:audio/ambient_sounds": {
                "mood": {
                    "block_search_extent": 8,
                    "offset": 2.0,
                    "sound": "minecraft:ambient.soul_sand_valley.mood",
                    "tick_delay": 6000,
                }
            },
            "minecraft:audio/background_music": {
                "default": {
                    "max_delay": 24000,
                    "min_delay": 12000,
                    "replace_current_music": False,
                    "sound": "minecraft:music.overworld.cherry_grove",
                }
            },
            "minecraft:gameplay/bed_rule": {
                "can_set_spawn": "never",
                "can_sleep": "never",
                "destroy_on_use": False,
            },
            "minecraft:gameplay/can_start_raid": False,
            "minecraft:gameplay/piglins_zombify": False,
            "minecraft:gameplay/respawn_anchor_works": False,
            "minecraft:gameplay/water_evaporates": False,
            "minecraft:visual/ambient_light_color": "#455873",
            "minecraft:visual/cloud_color": "#bbd4ebff",
            "minecraft:visual/cloud_height": 180.0,
            "minecraft:visual/fog_color": "#2d4363",
            "minecraft:visual/sky_color": "#1a2f4f",
            "minecraft:visual/sky_light_color": "#b7dcff",
            "minecraft:visual/sky_light_factor": 0.9,
        },
        "coordinate_scale": 1.0,
        "default_clock": "minecraft:overworld",
        "has_ceiling": False,
        "has_ender_dragon_fight": False,
        "has_fixed_time": False,
        "has_skylight": True,
        "height": 256,
        "infiniburn": "#minecraft:infiniburn_overworld",
        "logical_height": 256,
        "min_y": 0,
        "monster_spawn_block_light_limit": 0,
        "monster_spawn_light_level": {
            "type": "minecraft:uniform",
            "min_inclusive": 0,
            "max_inclusive": 7,
        },
        "skybox": "overworld",
        "timelines": "#minecraft:in_overworld",
    })

    # 1.2 worldgen/noise_settings/spirit_realm.json (MC 26.3 exact noise_router + material_rule)
    def biome_surface(biome_id: str, top_blk: str, sub_blk: str) -> dict[str, Any]:
        return {
            "type": "minecraft:condition",
            "if_true": {"type": "minecraft:biome", "biome_is": [biome_id]},
            "then_run": {
                "type": "minecraft:sequence",
                "sequence": [
                    {
                        "type": "minecraft:condition",
                        "if_true": {
                            "type": "minecraft:stone_depth",
                            "offset": 0,
                            "surface_type": "floor",
                            "add_surface_depth": False,
                            "secondary_depth_range": 0,
                        },
                        "then_run": {"type": "minecraft:block", "result_state": top_blk},
                    },
                    {
                        "type": "minecraft:condition",
                        "if_true": {
                            "type": "minecraft:stone_depth",
                            "offset": 3,
                            "surface_type": "floor",
                            "add_surface_depth": False,
                            "secondary_depth_range": 0,
                        },
                        "then_run": {"type": "minecraft:block", "result_state": sub_blk},
                    },
                ],
            },
        }

    # Pure vanilla MC 26.3 density functions (zero external Terralith dependency)
    spirit_base_density = {
        "type": "minecraft:add",
        "left": {
            "type": "minecraft:gradient",
            "axis": "y",
            "from_coordinate": 52,
            "to_coordinate": 112,
            "from_value": 1.0,
            "to_value": -1.0,
        },
        "right": {
            "type": "minecraft:mul",
            "left": 0.35,
            "right": {
                "type": "minecraft:noise",
                "noise": "minecraft:continentalness",
                "xz_scale": 0.35,
                "y_scale": 0.15,
            },
        },
    }

    write_json(DP / "worldgen" / "noise_settings" / "spirit_realm.json", {
        "sea_level": 63,
        "disable_mob_generation": False,
        "legacy_random_source": False,
        "default_block": "minecraft:stone",
        "default_fluid": "minecraft:water",
        "noise": {
            "min_y": 0,
            "height": 256,
        },
        "noise_router": {
            "chunk_surface_level": {
                "type": "minecraft:find_top_surface",
                "density": spirit_base_density,
                "upper_bound": 128,
                "lower_bound": 0,
                "cell_height": 8,
            },
            "continents": 0,
            "depth": 0,
            "erosion": 0,
            "final_density": spirit_base_density,
            "ridges": 0,
            "temperature": {
                "type": "minecraft:noise",
                "noise": "minecraft:temperature",
                "xz_scale": 0.25,
                "y_scale": 0,
                "shift_x": "minecraft:shift_x",
                "shift_y": 0,
                "shift_z": "minecraft:shift_z",
            },
            "vegetation": {
                "type": "minecraft:noise",
                "noise": "minecraft:vegetation",
                "xz_scale": 0.25,
                "y_scale": 0,
                "shift_x": "minecraft:shift_x",
                "shift_y": 0,
                "shift_z": "minecraft:shift_z",
            },
        },
        "spawn_target": [],
        "material_rule": {
            "type": "minecraft:sequence",
            "sequence": [
                {
                    "type": "minecraft:condition",
                    "if_true": {
                        "type": "minecraft:vertical_gradient",
                        "random_name": "minecraft:bedrock_floor",
                        "true_at_and_below": {"absolute": 0},
                        "false_at_and_above": {"absolute": 5},
                    },
                    "then_run": {"type": "minecraft:block", "result_state": "minecraft:bedrock"},
                },
                biome_surface(f"{NS}:verdant_ember_sanctum", "minecraft:basalt", "minecraft:blackstone"),
                biome_surface(f"{NS}:moonwell_sanctum", "minecraft:moss_block", "minecraft:prismarine"),
                biome_surface(f"{NS}:skyborne_monastery", "minecraft:grass_block", "minecraft:calcite"),
                biome_surface(f"{NS}:rootbound_citadel", "minecraft:rooted_dirt", "minecraft:deepslate"),
                biome_surface(f"{NS}:heart_of_spirits", "minecraft:grass_block", "minecraft:dirt"),
            ],
        },
    })

    # 1.3 Five Spirit Realm Biomes (MC 26.3 exact schema: attributes + effects + carvers + 11 features)
    biome_defs = [
        {
            "id": "heart_of_spirits",
            "temperature": 0.7,
            "downfall": 0.5,
            "has_precipitation": False,
            "fog_color": 0x4E7A9E,
            "sky_color": 0x35648F,
            "water_fog_color": 0x1E4B6E,
            "water_color": 0x4EC5E8,
            "grass_color": 0x62C99A,
            "foliage_color": 0x56B88C,
            "particle": "minecraft:end_rod",
            "particle_prob": 0.0008,
            "trees": ["minecraft:trees_cherry", "minecraft:patch_grass_plain", "minecraft:flower_default"],
        },
        {
            "id": "verdant_ember_sanctum",
            "temperature": 1.6,
            "downfall": 0.0,
            "has_precipitation": False,
            "fog_color": 0x5C2B22,
            "sky_color": 0x421A14,
            "water_fog_color": 0x3B1D1A,
            "water_color": 0x8F4030,
            "grass_color": 0x7A4936,
            "foliage_color": 0x8E3B26,
            "particle": "minecraft:ash",
            "particle_prob": 0.004,
            "trees": ["minecraft:patch_fire"],
        },
        {
            "id": "moonwell_sanctum",
            "temperature": 0.4,
            "downfall": 0.9,
            "has_precipitation": True,
            "fog_color": 0x1D5475,
            "sky_color": 0x143D5C,
            "water_fog_color": 0x0F324D,
            "water_color": 0x3ACAE3,
            "grass_color": 0x3E9E9C,
            "foliage_color": 0x30828C,
            "particle": "minecraft:glow",
            "particle_prob": 0.0018,
            "trees": ["minecraft:patch_waterlily", "minecraft:glow_lichen"],
        },
        {
            "id": "skyborne_monastery",
            "temperature": 0.2,
            "downfall": 0.3,
            "has_precipitation": False,
            "fog_color": 0xB8E8E2,
            "sky_color": 0x8AD6D0,
            "water_fog_color": 0x529EA3,
            "water_color": 0x7AE5E0,
            "grass_color": 0x88D9B8,
            "foliage_color": 0xA2E3CA,
            "particle": "minecraft:white_ash",
            "particle_prob": 0.0022,
            "trees": ["minecraft:trees_birch", "minecraft:patch_grass_plain"],
        },
        {
            "id": "rootbound_citadel",
            "temperature": 0.6,
            "downfall": 0.7,
            "has_precipitation": False,
            "fog_color": 0x3B4732,
            "sky_color": 0x2B3624,
            "water_fog_color": 0x24331F,
            "water_color": 0x4A7856,
            "grass_color": 0x5D8247,
            "foliage_color": 0x4F703B,
            "particle": "minecraft:spore_blossom_air",
            "particle_prob": 0.0025,
            "trees": ["minecraft:trees_old_growth_spruce_taiga", "minecraft:patch_large_fern"],
        },
    ]

    for b in biome_defs:
        features: list[list[str]] = [[] for _ in range(11)]
        features[9] = b["trees"]
        write_json(DP / "worldgen" / "biome" / f"{b['id']}.json", {
            "temperature": b["temperature"],
            "downfall": b["downfall"],
            "has_precipitation": b["has_precipitation"],
            "attributes": {
                "minecraft:visual/fog_color": b["fog_color"],
                "minecraft:visual/sky_color": b["sky_color"],
                "minecraft:visual/water_fog_color": b["water_fog_color"],
                "minecraft:visual/ambient_particles": {
                    "modifier": "override",
                    "argument": [
                        {
                            "particle": {"type": b["particle"]},
                            "probability": b["particle_prob"],
                        }
                    ],
                },
                "minecraft:gameplay/natural_mob_spawns": {
                    "spawn_costs": {},
                    "spawns_by_category": {
                        "ambient": [],
                        "axolotls": [],
                        "creature": [],
                        "misc": [],
                        "monster": [],
                        "underground_water_creature": [],
                        "water_ambient": [],
                        "water_creature": [],
                    },
                },
            },
            "effects": {
                "water_color": b["water_color"],
                "grass_color": b["grass_color"],
                "foliage_color": b["foliage_color"],
            },
            "carvers": [],
            "features": features,
        })

    # 1.4 dimension/spirit_realm.json (tiles all 5 biomes cleanly over [-1, 1] climate space)
    def multi_entry(biome: str, temp: list[float], hum: list[float]) -> dict[str, Any]:
        return {
            "biome": f"{NS}:{biome}",
            "parameters": {
                "temperature": temp,
                "humidity": hum,
                "continentalness": [-1.0, 1.0],
                "erosion": [-1.0, 1.0],
                "weirdness": [-1.0, 1.0],
                "depth": 0.0,
                "offset": 0.0,
            },
        }

    write_json(DP / "dimension" / "spirit_realm.json", {
        "type": f"{NS}:spirit_realm",
        "generator": {
            "type": "minecraft:noise",
            "settings": f"{NS}:spirit_realm",
            "biome_source": {
                "type": "minecraft:multi_noise",
                "biomes": [
                    multi_entry("heart_of_spirits", [-0.25, 0.25], [-0.25, 0.25]),
                    multi_entry("verdant_ember_sanctum", [0.25, 1.0], [-1.0, 0.25]),
                    multi_entry("moonwell_sanctum", [-1.0, 0.25], [0.25, 1.0]),
                    multi_entry("skyborne_monastery", [-1.0, -0.25], [-1.0, 0.25]),
                    multi_entry("rootbound_citadel", [0.25, 1.0], [0.25, 1.0]),
                ],
            },
        },
    })

    # 1.5 Build 6 Compact GZIP NBT Structures
    _build_all_structures_nbt()

    # 1.6 Worldgen template_pool, structure, structure_set & biome tags
    write_json(DP / "tags" / "worldgen" / "biome" / "has_structure" / "ancient_spirit_shrine.json", {
        "replace": False,
        "values": [
            "#minecraft:is_forest",
            "#minecraft:is_taiga",
            "#minecraft:is_mountain",
            "minecraft:plains",
            "minecraft:meadow",
            "minecraft:cherry_grove",
            "minecraft:sunflower_plains",
        ],
    })

    struct_specs = [
        ("heart_of_spirits", f"{NS}:heart_of_spirits", "beard_thin", 0),
        ("ember_sanctum", f"{NS}:verdant_ember_sanctum", "beard_thin", -1),
        ("moonwell_sanctum", f"{NS}:moonwell_sanctum", "beard_thin", -1),
        ("skyborne_monastery", f"{NS}:skyborne_monastery", "none", 16),
        ("rootbound_citadel", f"{NS}:rootbound_citadel", "beard_box", -1),
        ("ancient_spirit_shrine", f"#{NS}:has_structure/ancient_spirit_shrine", "beard_thin", 0),
    ]

    for sname, biomes_ref, adapt, y_off in struct_specs:
        write_json(DP / "worldgen" / "template_pool" / f"{sname}.json", {
            "name": f"{NS}:{sname}",
            "fallback": "minecraft:empty",
            "elements": [
                {
                    "weight": 1,
                    "element": {
                        "location": f"{NS}:{sname}",
                        "processors": "minecraft:empty",
                        "projection": "rigid",
                        "element_type": "minecraft:single_pool_element",
                    },
                }
            ],
        })
        write_json(DP / "worldgen" / "structure" / f"{sname}.json", {
            "type": "minecraft:jigsaw",
            "biomes": biomes_ref,
            "spawn_overrides": {},
            "start_pool": f"{NS}:{sname}",
            "size": 1,
            "step": "surface_structures",
            "terrain_adaptation": adapt,
            "start_height": {"absolute": y_off},
            "project_start_to_heightmap": "WORLD_SURFACE_WG",
            "max_distance_from_center": 48,
            "use_expansion_hack": False,
        })

    write_json(DP / "worldgen" / "structure_set" / "spirit_realm_sanctums.json", {
        "structures": [
            {"structure": f"{NS}:heart_of_spirits", "weight": 2},
            {"structure": f"{NS}:ember_sanctum", "weight": 2},
            {"structure": f"{NS}:moonwell_sanctum", "weight": 2},
            {"structure": f"{NS}:skyborne_monastery", "weight": 2},
            {"structure": f"{NS}:rootbound_citadel", "weight": 2},
        ],
        "placement": {
            "type": "minecraft:random_spread",
            "spacing": 22,
            "separation": 8,
            "salt": 94827153,
        },
    })

    write_json(DP / "worldgen" / "structure_set" / "overworld_spirit_shrine.json", {
        "structures": [
            {"structure": f"{NS}:ancient_spirit_shrine", "weight": 1},
        ],
        "placement": {
            "type": "minecraft:random_spread",
            "spacing": 36,
            "separation": 14,
            "salt": 61842907,
        },
    })


def _build_all_structures_nbt() -> None:
    sdir = DP / "structure"

    # A) Heart of Spirits (19x12x19): reflective pool + 4 elemental pedestals + return gate
    sb = StructureBuilder(19, 12, 19)
    cx, cz = 9, 9
    for x in range(19):
        for z in range(19):
            dist = math.hypot(x - cx, z - cz)
            if dist <= 9.2:
                for y in range(2, 12):
                    sb.set(x, y, z, "minecraft:air")
                sb.set(x, 0, z, "minecraft:polished_deepslate")
                if dist <= 3.2:
                    sb.set(x, 1, z, "minecraft:water")
                elif dist <= 4.3:
                    sb.set(x, 1, z, "minecraft:quartz_bricks")
                elif dist <= 7.8:
                    sb.set(x, 1, z, "minecraft:moss_block" if (x + z) % 3 == 0 else "minecraft:polished_diorite")
                else:
                    sb.set(x, 1, z, "minecraft:stone_bricks")
    # Center lotus lantern
    sb.set(cx, 1, cz, "minecraft:sea_lantern")
    sb.set(cx, 2, cz, "minecraft:quartz_slab", {"type": "bottom"})
    sb.add_marker(cx, 3, cz, ["tm.marker", "tm.spirit_return_gate", "tm.sp_needs_init", "smithed.entity"])
    # 4 Elemental Pedestals (N=FIRE, E=WATER, S=AIR, W=EARTH)
    pedestals = [
        (cx, 2, 3, "FIRE", "minecraft:magma_block", "minecraft:polished_blackstone_bricks"),
        (15, 2, cz, "WATER", "minecraft:sea_lantern", "minecraft:prismarine_bricks"),
        (cx, 2, 15, "AIR", "minecraft:quartz_pillar", "minecraft:calcite"),
        (3, 2, cz, "EARTH", "minecraft:mossy_stone_bricks", "minecraft:deepslate_bricks"),
    ]
    for px, py, pz, el, core, base in pedestals:
        sb.set(px, 1, pz, base)
        sb.set(px, py, pz, core)
        sb.set(px, py + 1, pz, "minecraft:chiseled_quartz_block")
        sb.add_marker(px, py + 2, pz, [
            "tm.marker", "tm.spirit_pedestal_anchor", f"tm.spirit_pedestal.{el}", "tm.sp_needs_init", "smithed.entity"
        ])
    # 4 Corner Pillars
    for px, pz in [(4, 4), (14, 4), (4, 14), (14, 14)]:
        for y in range(2, 8):
            sb.set(px, y, pz, "minecraft:quartz_pillar")
        sb.set(px, 8, pz, "minecraft:sea_lantern")
    sb.save(sdir / "heart_of_spirits.nbt")

    # B) Ember Sanctum (19x12x19): half-extinguished crater + Ember Altar (Cinderheart)
    sb = StructureBuilder(19, 12, 19)
    for x in range(19):
        for z in range(19):
            dist = math.hypot(x - cx, z - cz)
            if dist <= 9.2:
                for y in range(2, 12):
                    sb.set(x, y, z, "minecraft:air")
                sb.set(x, 0, z, "minecraft:blackstone")
                if dist <= 2.4:
                    sb.set(x, 1, z, "minecraft:polished_blackstone_bricks")
                elif 5.8 <= dist <= 6.8 and abs(x - cx) > 1 and abs(z - cz) > 1:
                    sb.set(x, 1, z, "minecraft:magma_block")
                elif dist >= 7.8 and abs(x - cx) > 2 and abs(z - cz) > 2:
                    sb.set(x, 1, z, "minecraft:basalt")
                    for y in range(2, 5 + ((x + z) % 2)):
                        sb.set(x, y, z, "minecraft:blackstone" if y < 4 else "minecraft:basalt")
                else:
                    sb.set(x, 1, z, "minecraft:deepslate_tiles" if (x + z) % 2 == 0 else "minecraft:polished_basalt")
    sb.set(cx, 2, cz, "minecraft:gilded_blackstone")
    sb.add_marker(cx, 3, cz, ["tm.marker", "tm.spirit_anchor", "tm.spirit_anchor.cinderheart", "tm.sp_needs_init", "smithed.entity"])
    sb.save(sdir / "ember_sanctum.nbt")

    # C) Moonwell Sanctum (19x12x19): circular clear pool + 4 water pillars (Nymara)
    sb = StructureBuilder(19, 12, 19)
    for x in range(19):
        for z in range(19):
            dist = math.hypot(x - cx, z - cz)
            if dist <= 9.2:
                for y in range(2, 12):
                    sb.set(x, y, z, "minecraft:air")
                sb.set(x, 0, z, "minecraft:dark_prismarine")
                if 2.2 < dist <= 5.5 and abs(x - cx) > 1 and abs(z - cz) > 1:
                    sb.set(x, 1, z, "minecraft:water")
                elif dist <= 2.2:
                    sb.set(x, 1, z, "minecraft:prismarine_bricks")
                else:
                    sb.set(x, 1, z, "minecraft:prismarine" if (x + z) % 2 == 0 else "minecraft:moss_block")
    for px, pz in [(cx, 3), (cx, 15), (3, cz), (15, cz)]:
        for y in range(2, 6):
            sb.set(px, y, pz, "minecraft:prismarine_bricks")
        sb.set(px, 6, pz, "minecraft:sea_lantern")
    sb.set(cx, 2, cz, "minecraft:sea_lantern")
    sb.add_marker(cx, 3, cz, ["tm.marker", "tm.spirit_anchor", "tm.spirit_anchor.nymara", "tm.sp_needs_init", "smithed.entity"])
    sb.save(sdir / "moonwell_sanctum.nbt")

    # D) Skyborne Monastery (19x13x19): elevated wind-courtyard + feather pillars (Zephyra)
    sb = StructureBuilder(19, 13, 19)
    for x in range(19):
        for z in range(19):
            dist = math.hypot(x - cx, z - cz)
            if dist <= 9.2:
                for y in range(2, 13):
                    sb.set(x, y, z, "minecraft:air")
                if dist <= 8.5:
                    sb.set(x, 0, z, "minecraft:calcite")
                    sb.set(x, 1, z, "minecraft:smooth_quartz" if dist <= 4.0 else "minecraft:calcite")
                if 7.6 <= dist <= 8.5 and (x + z) % 2 == 0 and abs(x - cx) > 2 and abs(z - cz) > 2:
                    sb.set(x, 2, z, "minecraft:quartz_slab", {"type": "bottom"})
    for px, pz in [(5, 5), (13, 5), (5, 13), (13, 13)]:
        for y in range(2, 9):
            sb.set(px, y, pz, "minecraft:quartz_pillar")
        sb.set(px, 9, pz, "minecraft:glowstone")
    sb.set(cx, 2, cz, "minecraft:chiseled_quartz_block")
    sb.add_marker(cx, 3, cz, ["tm.marker", "tm.spirit_anchor", "tm.spirit_anchor.zephyra", "tm.sp_needs_init", "smithed.entity"])
    sb.save(sdir / "skyborne_monastery.nbt")

    # E) Rootbound Citadel (19x12x19): deep stone hall + root arches + crystals (Terrava)
    sb = StructureBuilder(19, 12, 19)
    for x in range(19):
        for z in range(19):
            dist = math.hypot(x - cx, z - cz)
            if dist <= 9.2:
                for y in range(2, 12):
                    sb.set(x, y, z, "minecraft:air")
                sb.set(x, 0, z, "minecraft:deepslate_bricks")
                sb.set(x, 1, z, "minecraft:mossy_stone_bricks" if (x + z) % 3 == 0 else "minecraft:polished_deepslate")
                if dist >= 7.8 and abs(x - cx) > 2 and abs(z - cz) > 2:
                    for y in range(2, 6):
                        sb.set(x, y, z, "minecraft:deepslate_bricks" if y != 3 else "minecraft:mossy_cobblestone")
    for px, pz in [(5, 5), (13, 5), (5, 13), (13, 13)]:
        for y in range(2, 7):
            sb.set(px, y, pz, "minecraft:oak_log")
        sb.set(px, 7, pz, "minecraft:shroomlight")
    sb.set(cx, 2, cz, "minecraft:chiseled_deepslate")
    sb.add_marker(cx, 3, cz, ["tm.marker", "tm.spirit_anchor", "tm.spirit_anchor.terrava", "tm.sp_needs_init", "smithed.entity"])
    sb.save(sdir / "rootbound_citadel.nbt")

    # F) Overworld Ancient Spirit Shrine (15x11x15): Spirit Gate arch + 3 Fragment pedestals + Cartographer
    sb = StructureBuilder(15, 11, 15)
    scx, scz = 7, 7
    for x in range(15):
        for z in range(15):
            dist = math.hypot(x - scx, z - scz)
            if dist <= 7.0:
                for y in range(2, 11):
                    sb.set(x, y, z, "minecraft:air")
                sb.set(x, 0, z, "minecraft:cobblestone")
                sb.set(x, 1, z, "minecraft:mossy_stone_bricks" if (x + z) % 3 == 0 else "minecraft:stone_bricks")
    # Portal Arch along z=scz (x=5..9, y=2..7)
    for y in range(2, 8):
        sb.set(5, y, scz, "minecraft:crying_obsidian" if y % 2 == 0 else "minecraft:polished_deepslate")
        sb.set(9, y, scz, "minecraft:crying_obsidian" if y % 2 == 0 else "minecraft:polished_deepslate")
    for x in range(5, 10):
        sb.set(x, 7, scz, "minecraft:chiseled_stone_bricks")
    sb.set(scx, 8, scz, "minecraft:sea_lantern")
    # 3 Fragment Pedestals in front of arch
    for px, pz in [(5, scz + 3), (7, scz + 4), (9, scz + 3)]:
        sb.set(px, 2, pz, "minecraft:chiseled_stone_bricks")
    sb.add_marker(scx, 2, scz, ["tm.marker", "tm.spirit_gate_core", "tm.sp_needs_init", "smithed.entity"])
    sb.add_marker(scx - 4, 2, scz + 3, ["tm.marker", "tm.spirit_cartographer_anchor", "tm.sp_needs_init", "smithed.entity"])
    sb.save(sdir / "ancient_spirit_shrine.nbt")


# ==============================================================================
# 2. RESOURCE PACK: 8 3D SPIRIT/GUARDIAN VOXEL MODELS + 20 16x16 ITEM ICONS
# ==============================================================================
def _paint_tile(draw: ImageDraw.ImageDraw, x0: int, y0: int, w: int, h: int, base: tuple[int, int, int, int], accent: tuple[int, int, int, int], pattern: str = "stone") -> None:
    dark = shade(base, 0.72)
    light = shade(base, 1.18)
    for y in range(y0, y0 + h):
        for x in range(x0, x0 + w):
            lx, ly = x - x0, y - y0
            if lx == 0 or ly == 0:
                c = light
            elif lx == w - 1 or ly == h - 1:
                c = dark
            elif pattern == "glow" and (w // 4 <= lx < 3 * w // 4) and (h // 4 <= ly < 3 * h // 4):
                c = accent
            elif pattern == "rune" and ((lx + ly) % 5 == 0 or (lx == w // 2 and ly % 2 == 0)):
                c = accent
            elif (lx * 7 + ly * 13) % 9 == 0:
                c = dark
            elif (lx * 11 + ly * 3) % 11 == 0:
                c = light
            else:
                c = base
            draw.point((x, y), fill=c)


def _make_spirit_atlas(path: Path, pal: list[str]) -> None:
    """Builds a crisp 64x64 4-quadrant RGBA voxel texture atlas (0..31, 32..63) using exact spec palettes."""
    img = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    dr = ImageDraw.Draw(img)
    cols = [hex_rgba(c) for c in pal]
    c0, c1, c2, c3, c4 = cols[0], cols[1], cols[2], cols[3], cols[4]
    # Top-left (0..31, 0..31): Primary body/armor + rune seams
    _paint_tile(dr, 0, 0, 32, 32, c0, c1, "rune")
    # Top-right (32..63, 0..31): Secondary limbs/shoulders
    _paint_tile(dr, 32, 0, 32, 32, c1, c4, "stone")
    # Bottom-left (0..31, 32..63): Elemental energy / crest / ribbons
    _paint_tile(dr, 0, 32, 32, 32, c2, c3, "glow")
    # Bottom-right (32..63, 32..63): Bright core & face eyes
    _paint_tile(dr, 32, 32, 32, 32, c4, c3, "glow")
    # Crisp glowing eyes strip at (40..55, 42..47)
    for ex in (42, 43, 44, 51, 52, 53):
        for ey in (43, 44, 45):
            dr.point((ex, ey), fill=c3)
    path.parent.mkdir(parents=True, exist_ok=True)
    img.save(path, "PNG")


def _cube(f: list[float], t: list[float], region: str, rot: dict[str, Any] | None = None) -> dict[str, Any]:
    """Creates a valid MC model cube with coords clamped in [-16, 32] and UVs in [0, 16]."""
    uv_map = {
        "body": [0, 0, 8, 8],
        "limb": [8, 0, 16, 8],
        "energy": [0, 8, 8, 16],
        "core": [8, 8, 16, 16],
        "face": [10, 10, 14, 12],
    }
    uv = uv_map[region]
    faces = {d: {"uv": uv, "texture": "#0"} for d in ("north", "south", "east", "west", "up", "down")}
    if region == "face":
        for d in ("north", "east", "west", "up", "down"):
            faces[d]["uv"] = uv_map["body"]
        faces["south"]["uv"] = [10, 10, 14, 12]
    el: dict[str, Any] = {
        "from": [max(-16.0, min(32.0, float(v))) for v in f],
        "to": [max(-16.0, min(32.0, float(v))) for v in t],
        "faces": faces,
    }
    if rot:
        el["rotation"] = rot
    return el


def build_spirit_3d_models() -> None:
    # Exact Spec Section 7 palettes!
    palettes = {
        "cinderheart": ["#302B32", "#713A32", "#F07824", "#FFD45A", "#8E2525"],
        "nymara": ["#164C70", "#238FB5", "#70DCEB", "#D5FFFF", "#12334F"],
        "zephyra": ["#E8F0E8", "#8ED8D0", "#B8F5E8", "#718D91", "#E9DFA5"],
        "terrava": ["#594638", "#77766A", "#536D42", "#8CBF65", "#C9A45B"],
        # 4 Trial Guardians sharing canonical elemental palettes
        "flame_sentinel": ["#2B252C", "#8E2525", "#F07824", "#FFD45A", "#54221E"],
        "water_warden": ["#12334F", "#164C70", "#238FB5", "#70DCEB", "#D5FFFF"],
        "gale_spirit": ["#718D91", "#8ED8D0", "#E8F0E8", "#B8F5E8", "#E9DFA5"],
        "stone_guardian": ["#594638", "#4D4C45", "#536D42", "#C9A45B", "#8CBF65"],
    }

    geometries: dict[str, list[dict[str, Any]]] = {
        # Cinderheart: Torso 8x10x5, Head 6x6x6, 2 Shoulder rocks, 2 Arms, Lower body, 3 Flame crown, Chest core
        "cinderheart": [
            _cube([4, 10, 5.5], [12, 20, 10.5], "body"),
            _cube([6, 13, 5.0], [10, 17, 11.0], "core"),
            _cube([5, 21, 5], [11, 27, 11], "face"),
            _cube([5, 2, 6], [11, 10, 10], "limb"),
            _cube([1, 16, 5.5], [4, 21, 10.5], "limb"),
            _cube([12, 16, 5.5], [15, 21, 10.5], "limb"),
            _cube([0.5, 9, 6.5], [3.5, 16, 9.5], "body"),
            _cube([12.5, 9, 6.5], [15.5, 16, 9.5], "body"),
            _cube([7, 27, 7], [9, 32, 9], "energy"),
            _cube([4.5, 26, 7], [6.5, 30.5, 9], "energy", {"angle": 22.5, "axis": "z", "origin": [6, 27, 8]}),
            _cube([9.5, 26, 7], [11.5, 30.5, 9], "energy", {"angle": -22.5, "axis": "z", "origin": [10, 27, 8]}),
        ],
        # Nymara: Torso 7x10x4, Head 6x6x5, 2 Arms, Lower body, 2 Water crests, 4 Floating droplets, 4 Water ring
        "nymara": [
            _cube([4.5, 10, 6], [11.5, 20, 10], "body"),
            _cube([6.5, 13.5, 5.5], [9.5, 17.5, 10.5], "core"),
            _cube([5, 21, 5.5], [11, 27, 10.5], "face"),
            _cube([5.5, 2, 6.5], [10.5, 10, 9.5], "limb"),
            _cube([1.5, 10, 6.5], [4.0, 19, 9.5], "limb"),
            _cube([12.0, 10, 6.5], [14.5, 19, 9.5], "limb"),
            _cube([4, 26, 7], [6, 31, 9], "energy", {"angle": 22.5, "axis": "z", "origin": [5, 26, 8]}),
            _cube([10, 26, 7], [12, 31, 9], "energy", {"angle": -22.5, "axis": "z", "origin": [11, 26, 8]}),
            # 4 Water ring arcs + 4 droplets
            _cube([2, 6, 2], [14, 7.5, 3.5], "energy"),
            _cube([2, 6, 12.5], [14, 7.5, 14], "energy"),
            _cube([2, 6, 3.5], [3.5, 7.5, 12.5], "energy"),
            _cube([12.5, 6, 3.5], [14, 7.5, 12.5], "energy"),
            _cube([-1, 18, 7], [0.8, 20.5, 8.8], "core"),
            _cube([15.2, 18, 7], [17.0, 20.5, 8.8], "core"),
            _cube([7, 14, 0.5], [9, 16.5, 2.3], "core"),
            _cube([7, 14, 13.7], [9, 16.5, 15.5], "core"),
        ],
        # Zephyra: Torso 6x9x4, Head 5x5x5, 2 Arms, Lower body, 4 Shoulder feathers, 4 Wind ribbons, 3 Floating feathers
        "zephyra": [
            _cube([5, 10, 6], [11, 19, 10], "body"),
            _cube([6.5, 13, 5.5], [9.5, 16.5, 10.5], "core"),
            _cube([5.5, 20, 5.5], [10.5, 25, 10.5], "face"),
            _cube([6, 3, 6.5], [10, 10, 9.5], "limb"),
            _cube([2.2, 10.5, 6.8], [4.5, 18, 9.2], "limb"),
            _cube([11.5, 10.5, 6.8], [13.8, 18, 9.2], "limb"),
            # 4 Shoulder feathers
            _cube([-1, 17, 7], [4.5, 20, 9], "energy", {"angle": 22.5, "axis": "z", "origin": [4, 18, 8]}),
            _cube([11.5, 17, 7], [17, 20, 9], "energy", {"angle": -22.5, "axis": "z", "origin": [12, 18, 8]}),
            _cube([-2, 14, 7.2], [3.5, 16.5, 8.8], "energy", {"angle": 22.5, "axis": "z", "origin": [3, 15, 8]}),
            _cube([12.5, 14, 7.2], [18, 16.5, 8.8], "energy", {"angle": -22.5, "axis": "z", "origin": [13, 15, 8]}),
            # Wind ribbons + floating feathers
            _cube([1, 5, 4], [15, 6.2, 5.2], "energy"),
            _cube([1, 8, 10.8], [15, 9.2, 12], "energy"),
            _cube([7, 26, 7.2], [9, 29.5, 8.8], "core"),
            _cube([0, 22, 7.2], [1.6, 25, 8.8], "core"),
            _cube([14.4, 22, 7.2], [16, 25, 8.8], "core"),
        ],
        # Terrava: Torso 9x10x6, Head 7x6x6, 2 Shoulder plates, 2 Arms, Lower body, 3 Crystal crown, 4 Roots, Chest stone
        "terrava": [
            _cube([3.5, 10, 5], [12.5, 20, 11], "body"),
            _cube([6, 13, 4.5], [10, 17.5, 11.5], "core"),
            _cube([4.5, 20.5, 5], [11.5, 26.5, 11], "face"),
            _cube([4, 1, 5.5], [12, 10, 10.5], "limb"),
            _cube([0, 16, 4.5], [3.8, 21.5, 11.5], "limb"),
            _cube([12.2, 16, 4.5], [16, 21.5, 11.5], "limb"),
            _cube([-0.5, 6, 5.8], [3.2, 16, 10.2], "body"),
            _cube([12.8, 6, 5.8], [16.5, 16, 10.2], "body"),
            # 3 Crystal crown shards
            _cube([7, 26.5, 7], [9, 31.5, 9], "energy"),
            _cube([4.5, 26, 7], [6.5, 30, 9], "energy", {"angle": 22.5, "axis": "z", "origin": [6, 26.5, 8]}),
            _cube([9.5, 26, 7], [11.5, 30, 9], "energy", {"angle": -22.5, "axis": "z", "origin": [10, 26.5, 8]}),
            # 4 Roots
            _cube([2, 0, 2.5], [4.5, 3, 5.5], "energy"),
            _cube([11.5, 0, 2.5], [14, 3, 5.5], "energy"),
            _cube([2, 0, 10.5], [4.5, 3, 13.5], "energy"),
            _cube([11.5, 0, 10.5], [14, 3, 13.5], "energy"),
        ],
        # 4 Trial Guardians
        "flame_sentinel": [
            _cube([3.5, 9, 5], [12.5, 20, 11], "body"),
            _cube([6, 12, 4.5], [10, 17, 11.5], "energy"),
            _cube([5, 20, 5.5], [11, 26, 10.5], "face"),
            _cube([4, 0, 6], [7.2, 9, 10], "limb"),
            _cube([8.8, 0, 6], [12, 9, 10], "limb"),
            _cube([0, 15, 5], [3.5, 21, 11], "limb"),
            _cube([12.5, 15, 5], [16, 21, 11], "limb"),
            _cube([0.5, 7, 6.5], [3, 15, 9.5], "body"),
            _cube([13, 5, 6.5], [15.5, 15, 9.5], "energy"),
            _cube([4, 26, 7], [6, 30, 9], "energy"),
            _cube([10, 26, 7], [12, 30, 9], "energy"),
        ],
        "water_warden": [
            _cube([4, 9, 5.5], [12, 19.5, 10.5], "body"),
            _cube([6, 12.5, 5], [10, 16.5, 11], "core"),
            _cube([5, 20, 5.5], [11, 26, 10.5], "face"),
            _cube([5, 1, 6], [11, 9, 10], "limb"),
            _cube([0.5, 10, 6], [3.8, 19, 10], "energy"),
            _cube([12.2, 10, 6], [15.5, 19, 10], "energy"),
            _cube([6.5, 26, 6], [9.5, 31, 10], "energy"),
            _cube([2, 12, 2.5], [14, 14, 4], "core"),
        ],
        "gale_spirit": [
            _cube([5, 10, 6], [11, 18.5, 10], "body"),
            _cube([6.5, 12.5, 5.5], [9.5, 16, 10.5], "core"),
            _cube([5.5, 19, 5.5], [10.5, 24.5, 10.5], "face"),
            _cube([6.5, 3, 6.5], [9.5, 10, 9.5], "energy"),
            _cube([-3, 14, 7], [5, 21, 9], "energy", {"angle": 22.5, "axis": "z", "origin": [5, 17, 8]}),
            _cube([11, 14, 7], [19, 21, 9], "energy", {"angle": -22.5, "axis": "z", "origin": [11, 17, 8]}),
            _cube([7, 25, 7], [9, 29, 9], "core"),
        ],
        "stone_guardian": [
            _cube([2.5, 9, 4.5], [13.5, 21, 11.5], "body"),
            _cube([6, 13, 4], [10, 18, 12], "energy"),
            _cube([4.5, 21, 5], [11.5, 27, 11], "face"),
            _cube([3, 0, 5.5], [7, 9, 10.5], "limb"),
            _cube([9, 0, 5.5], [13, 9, 10.5], "limb"),
            _cube([-1.5, 14, 4.5], [2.5, 22, 11.5], "limb"),
            _cube([13.5, 14, 4.5], [17.5, 22, 11.5], "limb"),
            _cube([-1.5, 5, 5.5], [2.5, 14, 10.5], "body"),
            _cube([13.5, 5, 5.5], [17.5, 14, 10.5], "body"),
            _cube([6.5, 27, 6.5], [9.5, 31.5, 9.5], "core"),
        ],
    }

    # Delegate 8 3D Spirit & Trial Guardian models to V2 Blockbench Redesign Spec builder
    import build_spirit_realm_models_v2 as _v2_models
    _v2_models.main()
    return

    for name, pal in palettes.items():
        _make_spirit_atlas(RP / "textures" / "entity" / "spirit" / f"{name}.png", pal)
        write_json(RP / "models" / "spirit" / f"{name}.json", {
            "credit": "Trip Monogatari Wave D1 — Zero-Shader Voxel Entity",
            "texture_size": [64, 64],
            "textures": {
                "0": f"{NS}:entity/spirit/{name}",
                "particle": f"{NS}:entity/spirit/{name}",
            },
            "elements": geometries[name],
            "display": {
                "fixed": {"rotation": [0, 0, 0], "translation": [0, 0, 0], "scale": [1, 1, 1]},
                "gui": {"rotation": [20, 145, 0], "translation": [0, -3, 0], "scale": [0.55, 0.55, 0.55]},
            },
        })
        write_json(RP / "items" / "spirit" / f"{name}.json", {
            "model": {
                "type": "minecraft:model",
                "model": f"{NS}:spirit/{name}",
            }
        })


def _draw_16x16_grid(path: Path, grid: list[str], legend: dict[str, tuple[int, int, int, int]]) -> None:
    img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    px = img.load()
    for y, row in enumerate(grid[:16]):
        for x, ch in enumerate(row[:16]):
            if ch in legend:
                px[x, y] = legend[ch]
    path.parent.mkdir(parents=True, exist_ok=True)
    img.save(path, "PNG")


def build_20_item_icons() -> None:
    # Shared Spirit Soul crystal silhouette (Spec Section 8)
    soul_grid = [
        ".......OO.......",
        "......OSSO......",
        ".....OSHHSO.....",
        "....OSHMMHSO....",
        "...O.OMCCMO.O...",
        "..OA.OMCCMO.AO..",
        ".OAAOOMCCMOAAO..",
        ".OA.OOMCCMO.AO..",
        "..O..OMCCMO..O..",
        "...O.OMDDMO.O...",
        "....OOMDDMOO....",
        ".....OODDOO.....",
        "......ODDO......",
        ".......OO.......",
        "....AA....AA....",
        "................",
    ]

    frag_grid = [
        "................",
        ".......OO.......",
        "......OSSO......",
        ".....OSHMSO.....",
        "....OSHMMMO.....",
        "....OHMCCMO.....",
        "...O.HMCCMO.....",
        "...OHMCCMDO.....",
        "....OMMMDO......",
        "....OMMDDO......",
        ".....ODDO.......",
        "......OO........",
        "................",
        "................",
        "................",
        "................",
    ]

    map_grid = [
        "................",
        "..OOOOOOOOOOOO..",
        ".OPPPPPPPPPPPPO.",
        ".OPPRRPPPBBPPPO.",
        ".OPPRRPPPBBPPPO.",
        ".OPPPPPPDPPPPPO.",
        ".OPPPPPDDPPPPPO.",
        ".OPPPPDDDPPPPPO.",
        ".OPPPPDWDPPPPPO.",
        ".OPPPPDDDPPPPPO.",
        ".OPPPGGPPCCPPPO.",
        ".OPPPGGPPCCPPPO.",
        ".OPPPPPPPPPPPPO.",
        "..OOOOOO..OOOO..",
        "................",
        "................",
    ]

    # 8 Spirit Items
    spirit_icons: list[tuple[str, list[str], dict[str, str]]] = [
        ("spirit_fragment_1", frag_grid, {"O": "#3B1712", "S": "#FFD45A", "H": "#F07824", "M": "#B83B1F", "C": "#FFF1B0", "D": "#6E2318"}),
        ("spirit_fragment_2", frag_grid, {"O": "#0E243B", "S": "#D5FFFF", "H": "#70DCEB", "M": "#238FB5", "C": "#FFFFFF", "D": "#164C70"}),
        ("spirit_fragment_3", frag_grid, {"O": "#1C3325", "S": "#E9DFA5", "H": "#B8F5E8", "M": "#53A876", "C": "#FFFFFF", "D": "#3B6B4D"}),
        ("torn_spirit_map", map_grid, {"O": "#4A3623", "P": "#E6D2A2", "D": "#8A6D46", "W": "#FFF5D6", "R": "#F07824", "B": "#238FB5", "G": "#536D42", "C": "#8ED8D0"}),
        ("spirit_soul_flame", soul_grid, {"O": "#302B32", "S": "#FFD45A", "H": "#FF9E3D", "M": "#F07824", "C": "#FFF3B0", "D": "#8E2525", "A": "#F07824"}),
        ("spirit_soul_tide", soul_grid, {"O": "#12334F", "S": "#D5FFFF", "H": "#70DCEB", "M": "#238FB5", "C": "#E8FFFF", "D": "#164C70", "A": "#70DCEB"}),
        ("spirit_soul_gale", soul_grid, {"O": "#425E63", "S": "#FFFFFF", "H": "#E8F0E8", "M": "#B8F5E8", "C": "#FFFBE0", "D": "#8ED8D0", "A": "#E9DFA5"}),
        ("spirit_soul_stone", soul_grid, {"O": "#332820", "S": "#E8C87A", "H": "#8CBF65", "M": "#536D42", "C": "#C9A45B", "D": "#594638", "A": "#C9A45B"}),
    ]

    for name, grid, pal in spirit_icons:
        _draw_16x16_grid(RP / "textures" / "item" / "spirit" / f"{name}.png", grid, {k: hex_rgba(v) for k, v in pal.items()})
        write_json(RP / "models" / "item" / "spirit" / f"{name}.json", {
            "parent": "minecraft:item/generated",
            "textures": {"layer0": f"{NS}:item/spirit/{name}"},
        })
        write_json(RP / "items" / "spirit" / f"{name}.json", {
            "model": {"type": "minecraft:model", "model": f"{NS}:item/spirit/{name}"},
        })

    # 12 Bending Skill Gems (distinct silhouettes per skill!)
    skill_grids = {
        # Fire 1: Fire Blast (comet orb)
        "fire_1": [
            "................",
            "..........OO....",
            "........OOHHO...",
            ".......OHHCCO...",
            ".....OOHHCCCDO..",
            "....OHHCCCCMDO..",
            "...OHHCCCCMMDO..",
            "...OHCCCCMMMDO..",
            "....OMMMMMMDO...",
            "...O.OMMMMDO....",
            "..OHO..OOOO.....",
            ".OHO............",
            "..O.............",
            "................",
            "................",
            "................",
        ],
        # Fire 2: Flame Wave (sweeping arc)
        "fire_2": [
            "................",
            "......OOOO......",
            "....OOHHHHOO....",
            "...OHHCCCCHHO...",
            "..OHCCMMMMCCHO..",
            ".OHCMDOOOODMCHO.",
            ".OHMO......OMHO.",
            "..OO..OHO...OO..",
            ".....OHCCO......",
            "....OHCMMHO.....",
            "...O.OMMMO.O....",
            "......OOO.......",
            "................",
            "................",
            "................",
            "................",
        ],
        # Fire 3: Dragon's Breath (fierce twin-horn beam crest)
        "fire_3": [
            "................",
            "..OO........OO..",
            ".OHHO......OHHO.",
            "..OHHO....OHHO..",
            "...OHHOOOOHHO...",
            "..OOHHCCCCHHOO..",
            ".OHHCCCCCCCCCHO.",
            ".OHCCCCWWCCCCHO.",
            "..OOHHCCCCHHOO..",
            "...OOMMMMMMOO...",
            "....OOMDDMOO....",
            ".....OODDOO.....",
            "......ODDO......",
            ".......OO.......",
            "................",
            "................",
        ],
        # Water 1: Water Whip (curving hydro lash)
        "water_1": [
            "................",
            ".......OOOO.....",
            ".....OOHHHHO....",
            "....OHCCMMHHO...",
            "...OHCMO..OMHO..",
            "...OHMO....OHO..",
            "....OO....OHCO..",
            ".........OHCMO..",
            ".......OOHCMO...",
            ".....OOHCCMO....",
            "....OHCCMMO.....",
            "...OHCMMOO......",
            "..OHMOO.........",
            "..OO............",
            "................",
            "................",
        ],
        # Water 2: Water Shield (orbiting sapphire barrier)
        "water_2": [
            "................",
            ".....OOOOOO.....",
            "...OOHHHHHHOO...",
            "..OHHCCCCCCCHO..",
            ".OHCMOOOOOOMCHO.",
            ".OHCO..OO..OCHO.",
            ".OHCO.OWWO.OCHO.",
            ".OHCO.OWWO.OCHO.",
            ".OHCO..OO..OCHO.",
            ".OHDMOOOOOOMDHO.",
            "..OHDMMMMMMDHO..",
            "...OODDDDDDOO...",
            ".....OOOOOO.....",
            "................",
            "................",
            "................",
        ],
        # Water 3: Tidal Push (surging crested wave)
        "water_3": [
            "................",
            "......OOOOO.....",
            "....OOWWWWWO....",
            "...OWWCCCCHHO...",
            "..OWCCMMMMHHHO..",
            ".OWCMMOO..OMHHO.",
            ".OWCMO....OMHHO.",
            ".OOHMOOOOOMMHHO.",
            ".OHHCCCCCCCCCHO.",
            ".OHMMMMMMMMMMHO.",
            "..ODDDDDDDDDDO..",
            "...OOOOOOOOOO...",
            "................",
            "................",
            "................",
            "................",
        ],
        # Air 1: Air Shield (swirling wind dome)
        "air_1": [
            "................",
            ".....OOOOOO.....",
            "...OOWWWWWWO....",
            "..OWWCCCCCCWO...",
            ".OWCMMOOOOOMWO..",
            ".OWCO.OCCC.OWO..",
            ".OWCO.OCWO.OWO..",
            ".OWCO.OCCC.OWO..",
            ".OWCO..OOO.OWO..",
            ".OWCMOOOOOOMWO..",
            "..OWWCCCCCCWO...",
            "...OOWWWWWWO....",
            ".....OOOOOO.....",
            "................",
            "................",
            "................",
        ],
        # Air 2: Gale Dash (winged slipstream arrow)
        "air_2": [
            "................",
            ".........OO.....",
            "........OWWO....",
            ".......OWCCWO...",
            "......OWCCMMWO..",
            "..OOOOWCCMMMMWO.",
            ".OWWWWCCCCCCCMWO",
            "..OOOOWCCMMMMWO.",
            "......OWCCMMWO..",
            ".......OWCCWO...",
            "........OWWO....",
            ".........OO.....",
            "..OOOO..........",
            "...OOOOOO.......",
            "................",
            "................",
        ],
        # Air 3: Repelling Gust (outward spiral shockwave)
        "air_3": [
            "................",
            "..OO........OO..",
            ".OWWO..OO..OWWO.",
            "..OWW.OCCO.WWO..",
            "....O.OCWO.O....",
            "..OO..OCCO..OO..",
            ".OCCO.OWWO.OCCO.",
            ".OCWOOOWWOOOWCO.",
            ".OCCO.OWWO.OCCO.",
            "..OO..OCCO..OO..",
            "....O.OCWO.O....",
            "..OWW.OCCO.WWO..",
            ".OWWO..OO..OWWO.",
            "..OO........OO..",
            "................",
            "................",
        ],
        # Earth 1: Stone Wall (three rising monolith slabs)
        "earth_1": [
            "................",
            "......OOOO......",
            ".....OHHHHO.....",
            "..OO.OHMMHO.OO..",
            ".OHHOOHMMHOOHHO.",
            ".OHMHOHMCHOOHMO.",
            ".OHMHOHMCHOOHMO.",
            ".OHMHOHMCHOOHMO.",
            ".OHMDOHMDDHOHDMO",
            ".OHMDOHMDDHOHDMO",
            ".ODMDODDDDOODMO.",
            ".ODDDDDDDDDDDDO.",
            "..OOOOOOOOOOOO..",
            "................",
            "................",
            "................",
        ],
        # Earth 2: Seismic Stomp (jagged basalt fissure spikes)
        "earth_2": [
            "................",
            ".......OO.......",
            "......OHHO......",
            "......OHMO......",
            "...OO.OHMO.OO...",
            "..OHHOOHMOOHHO..",
            "..OHMOHMMHOHMO..",
            "..OHMOHCMHOHMO..",
            ".OOHMMHCMHMMHOO.",
            ".OHMMMDCCDDMMHO.",
            ".ODDDDDDDDDDDDO.",
            "..OOOOOOOOOOOO..",
            "................",
            "................",
            "................",
            "................",
        ],
        # Earth 3: Boulder Shot (rune-carved flying boulder)
        "earth_3": [
            "................",
            ".....OOOOOO.....",
            "...OOHHHHHHOO...",
            "..OHHMMCCMMHHO..",
            ".OHMMMCCCCMMMHO.",
            ".OHMMCWCCWCMMHO.",
            ".OHMMMCCCCMMMHO.",
            ".OHMMMDCCDDMMHO.",
            "..ODMMMMMMMMDO..",
            "...OODDDDDDOO...",
            "..OO.OOOOOO.....",
            ".OHO............",
            "..O.............",
            "................",
            "................",
            "................",
        ],
    }

    el_pal = {
        "fire": {"O": "#302B32", "H": "#F07824", "C": "#FFD45A", "M": "#B83B1F", "D": "#713A32", "W": "#FFFBE0"},
        "water": {"O": "#12334F", "H": "#70DCEB", "C": "#B8F7FF", "M": "#238FB5", "D": "#164C70", "W": "#FFFFFF"},
        "air": {"O": "#425E63", "H": "#B8F5E8", "C": "#E8F0E8", "M": "#8ED8D0", "D": "#718D91", "W": "#FFFBE0"},
        "earth": {"O": "#332820", "H": "#8CBF65", "C": "#C9A45B", "M": "#77766A", "D": "#594638", "W": "#F0DF9E"},
    }

    for sid, grid in skill_grids.items():
        el = sid.split("_")[0]
        pal = {k: hex_rgba(v) for k, v in el_pal[el].items()}
        _draw_16x16_grid(RP / "textures" / "item" / "bending" / f"{sid}.png", grid, pal)
        write_json(RP / "models" / "item" / "bending" / f"{sid}.json", {
            "parent": "minecraft:item/generated",
            "textures": {"layer0": f"{NS}:item/bending/{sid}"},
        })
        write_json(RP / "items" / "bending" / f"{sid}.json", {
            "model": {"type": "minecraft:model", "model": f"{NS}:item/bending/{sid}"},
        })


# ==============================================================================
# 3. BLOCK TAGS, LOOT TABLES (20 ITEMS), DIALOG & ADVANCEMENTS (MC 26.3)
# ==============================================================================
def build_tags_items_dialog_advancements() -> None:
    # 3.1 Block Tags
    write_json(DP / "tags" / "block" / "bending_replaceable.json", {
        "replace": False,
        "values": [
            "minecraft:air",
            "minecraft:cave_air",
            "minecraft:void_air",
            "minecraft:short_grass",
            "minecraft:tall_grass",
            "minecraft:fern",
            "minecraft:large_fern",
            "minecraft:snow",
            "minecraft:dead_bush",
        ],
    })
    write_json(DP / "tags" / "block" / "water_sources.json", {
        "replace": False,
        "values": [
            "minecraft:water",
            "minecraft:bubble_column",
            "minecraft:kelp",
            "minecraft:kelp_plant",
            "minecraft:seagrass",
            "minecraft:tall_seagrass",
            "minecraft:ice",
            "minecraft:packed_ice",
            "minecraft:blue_ice",
            "minecraft:water_cauldron",
        ],
    })

    # 3.2 Spirit Item Loot Tables (MC 26.3 "modifier" + "type"!)
    def make_item_lt(path: Path, base: str, name: str, color: str, model: str, custom_data: dict[str, Any], lore_lines: list[tuple[str, str, bool]], use_cd: tuple[float, str] | None = None, rarity: str = "epic", glint: bool = True) -> None:
        comps: dict[str, Any] = {
            "minecraft:item_name": {"text": name, "color": color, "bold": True},
            "minecraft:item_model": model,
            "minecraft:max_stack_size": 1,
            "minecraft:rarity": rarity,
            "minecraft:enchantment_glint_override": glint,
            "minecraft:damage_resistant": {"types": "#minecraft:is_fire"},
            "minecraft:custom_data": custom_data,
            "minecraft:lore": [{"text": txt, "color": col, "italic": it} for txt, col, it in lore_lines],
        }
        if base == "minecraft:carrot_on_a_stick":
            comps["minecraft:unbreakable"] = {}
            comps["minecraft:tooltip_display"] = {"hidden_components": ["minecraft:unbreakable"]}
        if use_cd is not None:
            comps["minecraft:use_cooldown"] = {"seconds": use_cd[0], "cooldown_group": use_cd[1]}
        write_json(path, {
            "pools": [{
                "rolls": 1,
                "entries": [{
                    "type": "minecraft:item",
                    "name": base,
                    "modifier": [{
                        "type": "minecraft:set_components",
                        "components": comps,
                    }],
                }],
            }]
        })

    spirit_items = [
        ("spirit_fragment_1", "minecraft:flint", "Mảnh Linh Giới I — Tro Tàn", "#F07824", "rare", None,
         {"trip_monogatari:item": "spirit_fragment_1", "trip_monogatari:spirit_fragment": 1},
         [("Mảnh cổ vật thứ nhất mở khóa Cổng Spirit Gate.", "gray", False), ("Đem tới Ancient Spirit Shrine để nạp vào cổng.", "#FFD45A", False)]),
        ("spirit_fragment_2", "minecraft:flint", "Mảnh Linh Giới II — Ánh Trăng", "#70DCEB", "rare", None,
         {"trip_monogatari:item": "spirit_fragment_2", "trip_monogatari:spirit_fragment": 2},
         [("Mảnh cổ vật thứ hai mở khóa Cổng Spirit Gate.", "gray", False), ("Đem tới Ancient Spirit Shrine để nạp vào cổng.", "#70DCEB", False)]),
        ("spirit_fragment_3", "minecraft:flint", "Mảnh Linh Giới III — Gió & Rễ", "#8CBF65", "rare", None,
         {"trip_monogatari:item": "spirit_fragment_3", "trip_monogatari:spirit_fragment": 3},
         [("Mảnh cổ vật thứ ba mở khóa Cổng Spirit Gate.", "gray", False), ("Đem tới Ancient Spirit Shrine để nạp vào cổng.", "#B8F5E8", False)]),
        ("torn_spirit_map", "minecraft:carrot_on_a_stick", "Bản Đồ Linh Giới Rách (Torn Spirit Map)", "#E9DFA5", "uncommon", (1.0, f"{NS}:torn_spirit_map"),
         {"trip_monogatari:item": "torn_spirit_map", "trip_monogatari:is_spirit_map": True},
         [("Chuột phải để mở Nhật Ký Linh Giới & manh mối 4 Linh Thể.", "#B8F5E8", False), ("Bốn dấu ấn mờ dẫn lối về cõi giới nằm giữa hai thế giới.", "gray", True)]),
        ("spirit_soul_flame", "minecraft:flint", "Spirit Soul: Flame", "#F07824", "epic", None,
         {"trip_monogatari:item": "spirit_soul_flame", "trip_monogatari:spirit_soul": "FIRE", "trip_monogatari:soul_bound": True},
         [("Linh Hồn Nguyên Tố Hỏa do Cinderheart trao tặng.", "#FFD45A", False), ("Mang tới Điện Tâm Linh (Heart of Spirits) để liên kết Hỏa.", "gray", False), ("❝ Ngọn lửa mạnh nhất biết mình cần bảo vệ điều gì. ❞", "#AAAAAA", True)]),
        ("spirit_soul_tide", "minecraft:flint", "Spirit Soul: Tide", "#70DCEB", "epic", None,
         {"trip_monogatari:item": "spirit_soul_tide", "trip_monogatari:spirit_soul": "WATER", "trip_monogatari:soul_bound": True},
         [("Linh Hồn Nguyên Tố Thủy do Nymara trao tặng.", "#D5FFFF", False), ("Mang tới Điện Tâm Linh (Heart of Spirits) để liên kết Thủy.", "gray", False), ("❝ Nước tìm con đường để tiếp tục chảy. ❞", "#AAAAAA", True)]),
        ("spirit_soul_gale", "minecraft:flint", "Spirit Soul: Gale", "#B8F5E8", "epic", None,
         {"trip_monogatari:item": "spirit_soul_gale", "trip_monogatari:spirit_soul": "AIR", "trip_monogatari:soul_bound": True},
         [("Linh Hồn Nguyên Tố Phong do Zephyra trao tặng.", "#E8F0E8", False), ("Mang tới Điện Tâm Linh (Heart of Spirits) để liên kết Phong.", "gray", False), ("❝ Biết khi nào tiến lên và khi nào buông mình theo gió. ❞", "#AAAAAA", True)]),
        ("spirit_soul_stone", "minecraft:flint", "Spirit Soul: Stone", "#8CBF65", "epic", None,
         {"trip_monogatari:item": "spirit_soul_stone", "trip_monogatari:spirit_soul": "EARTH", "trip_monogatari:soul_bound": True},
         [("Linh Hồn Nguyên Tố Thổ do Terrava trao tặng.", "#C9A45B", False), ("Mang tới Điện Tâm Linh (Heart of Spirits) để liên kết Thổ.", "gray", False), ("❝ Đứng lên sau mỗi lần mặt đất rung chuyển. ❞", "#AAAAAA", True)]),
    ]
    for iid, base, name, col, rar, cd, cdata, lore in spirit_items:
        make_item_lt(
            DP / "loot_table" / "item" / "spirit" / f"{iid}.json",
            base, name, col, f"{NS}:spirit/{iid}", cdata, lore, use_cd=cd, rarity=rar,
        )

    # 3.3 12 Hotbar Bending Skill Gems (carrot_on_a_stick + use_cooldown + distinct cooldown_group!)
    bending_defs = [
        ("fire_1", "FIRE", 1, "Hỏa Ấn I — Fire Blast", "#F07824", 6.0, "6s", "Nhìn mục tiêu + Chuột Phải: phóng cầu lửa nhanh (không cháy lan, Boss ×0.50)."),
        ("fire_2", "FIRE", 2, "Hỏa Ấn II — Flame Wave", "#FF9E3D", 14.0, "14s", "Đứng trên mặt đất + Chuột Phải: quét quạt lửa 6b (1 hit/mục tiêu, bị tường chặn)."),
        ("fire_3", "FIRE", 3, "Hỏa Ấn III — Dragon's Breath", "#FFD45A", 1.5, "22s", "Sneak + Đứng yên + Chuột Phải: tụ lực 1s phun tia lửa rồng 10b (di chuyển sẽ hủy)."),
        ("water_1", "WATER", 1, "Thủy Ấn I — Water Whip", "#70DCEB", 1.0, "10s", "Gần nguồn nước (6b) + Chuột Phải: quất roi nước 8b làm chậm (chỗ khô không trừ CD)."),
        ("water_2", "WATER", 2, "Thủy Ấn II — Water Shield", "#238FB5", 20.0, "20s", "Chuột Phải (Sneak tăng thủ): vòng nước 5s giảm sát thương & chặn đạn (không bất tử)."),
        ("water_3", "WATER", 3, "Thủy Ấn III — Tidal Push", "#D5FFFF", 1.0, "18s", "Gần nguồn nước (6b) + Chuột Phải: sóng thủy triều đẩy lùi địch (Boss kháng đẩy)."),
        ("air_1", "AIR", 1, "Phong Ấn I — Air Shield", "#E8F0E8", 1.5, "18s", "Sneak + Đứng yên + Chuột Phải: màn gió phòng thủ 4s tại chỗ (rời vị trí sẽ tắt)."),
        ("air_2", "AIR", 2, "Phong Ấn II — Gale Dash", "#8ED8D0", 12.0, "12s", "Sprint / nhìn tới + Chuột Phải: lướt gió tối đa 7b (tự dừng trước tường đặc)."),
        ("air_3", "AIR", 3, "Phong Ấn III — Repelling Gust", "#B8F5E8", 14.0, "14s", "Nhìn địch gần + Chuột Phải: luồng gió đẩy lùi 6b (giảm knockback Boss/PvP)."),
        ("earth_1", "EARTH", 1, "Thổ Ấn I — Stone Wall", "#8CBF65", 1.5, "20s", "Đứng nền đất + Chuột Phải: dựng tường đá tạm 5s (chỉ thay block an toàn, khôi phục 100%)."),
        ("earth_2", "EARTH", 2, "Thổ Ấn II — Seismic Stomp", "#C9A45B", 1.5, "16s", "Sneak trên nền đất + Chuột Phải: dậm đất dựng 4 gai đá tuần tự (khôi phục 100%)."),
        ("earth_3", "EARTH", 3, "Thổ Ấn III — Boulder Shot", "#A39D8A", 10.0, "10s", "Đứng nền đất + Chuột Phải: phóng khối đá ảo 18b (không đục phá block thế giới)."),
    ]
    for bid, elem, slot, name, col, item_cd, real_cd, desc in bending_defs:
        make_item_lt(
            DP / "loot_table" / "item" / "bending" / f"{bid}.json",
            "minecraft:carrot_on_a_stick",
            name, col, f"{NS}:bending/{bid}",
            {
                "trip_monogatari:item": f"bending_{bid}",
                "trip_monogatari:bending_skill": bid,
                "trip_monogatari:bending_element": elem,
                "trip_monogatari:bending_slot": slot,
            },
            [
                (f"Kỹ Năng Điều Khiển Nguyên Tố • Hồi chiêu: {real_cd}", "gold", False),
                (desc, "#E5E7EB", False),
                ("Gắn trực tiếp trên Hotbar — Chuột Phải để thi triển.", "gray", True),
            ],
            use_cd=(item_cd, f"{NS}:bending_{bid}"),
            rarity="rare",
        )

    # 3.4 Native MC 26.3 Dialog: dialog/spirit_journal.json (zero exact coordinates spoiled!)
    write_json(DP / "dialog" / "spirit_journal.json", {
        "type": "minecraft:multi_action",
        "title": {"text": "✦ Nhật Ký Linh Giới — Four Spirits", "color": "aqua", "bold": True},
        "body": [
            {
                "type": "minecraft:plain_message",
                "contents": {
                    "text": "Có một cõi giới nằm giữa thế giới vật chất và thế giới linh hồn. Bốn dòng nguyên tố được canh giữ bởi bốn Linh Thể cổ xưa — mỗi người chỉ có thể liên kết với một Linh Hồn Nguyên Tố duy nhất.\n\n• Hỏa (Cinderheart — Verdant Ember Sanctum): Tìm nơi tro bay xoáy giữa rừng cháy, vách đá đen nứt cam và miệng núi lửa tắt một nửa.\n• Thủy (Nymara — Moonwell Sanctuary): Lắng nghe tiếng chuông nước, tìm dòng nước phát sáng xanh lam và hồ trăng cổ.\n• Phong (Zephyra — Skyborne Monastery): Quan sát hướng lá bay, vòng bụi gió và những cột đá khắc lông vũ vươn cao trên mây.\n• Thổ (Terrava — Rootbound Citadel): Cảm nhận mặt đất rung nhẹ, rễ cây cổ xuyên qua đá sâu và những tinh thể nâu lục.\n\nKhi vượt qua Thử Thách và nhận Spirit Soul, hãy mang tới Điện Tâm Linh (Heart of Spirits) để làm lễ liên kết.",
                    "color": "gray",
                },
            }
        ],
        "columns": 2,
        "actions": [
            {
                "label": {"text": "📜 Xem Tiến Độ Mảnh & Thử Thách", "color": "gold"},
                "action": {"type": "minecraft:run_command", "command": "trigger tm_spirit set 1"},
            },
            {
                "label": {"text": "💎 Khôi Phục Spirit Soul Bị Mất", "color": "aqua"},
                "action": {"type": "minecraft:run_command", "command": "trigger tm_spirit set 2"},
            },
            {
                "label": {"text": "⚡ Nhận Lại 3 Ấn Bending", "color": "green"},
                "action": {"type": "minecraft:run_command", "command": "trigger tm_spirit set 3"},
            },
            {
                "label": {"text": "🌀 Thoát Kẹt Thử Thách / Về Overworld", "color": "red"},
                "action": {"type": "minecraft:run_command", "command": "trigger tm_spirit set 4"},
            },
        ],
    })

    # 3.5 Event Advancements (MC 26.3 schemas, all self-revoking!)
    write_json(DP / "advancement" / "event" / "spirit_fragment_discover.json", {
        "parent": f"{NS}:event/root",
        "criteria": {
            "c1": {"trigger": "minecraft:player_generates_container_loot", "conditions": {"loot_tables": "minecraft:chests/jungle_temple"}},
            "c2": {"trigger": "minecraft:player_generates_container_loot", "conditions": {"loot_tables": "minecraft:chests/desert_pyramid"}},
            "c3": {"trigger": "minecraft:player_generates_container_loot", "conditions": {"loot_tables": "minecraft:chests/simple_dungeon"}},
            "c4": {"trigger": "minecraft:player_generates_container_loot", "conditions": {"loot_tables": "minecraft:chests/stronghold_library"}},
            "c5": {"trigger": "minecraft:player_generates_container_loot", "conditions": {"loot_tables": "minecraft:chests/ancient_city"}},
            "c6": {"trigger": "minecraft:player_generates_container_loot", "conditions": {"loot_tables": "minecraft:chests/ruined_portal"}},
            "c7": {"trigger": "minecraft:player_generates_container_loot", "conditions": {"loot_tables": "minecraft:chests/underwater_ruin_big"}},
            "c8": {"trigger": "minecraft:player_generates_container_loot", "conditions": {"loot_tables": "minecraft:chests/woodland_mansion"}},
        },
        "requirements": [["c1", "c2", "c3", "c4", "c5", "c6", "c7", "c8"]],
        "rewards": {"function": f"{NS}:spirit_realm/gate/fragment_loot"},
    })

    write_json(DP / "advancement" / "event" / "spirit_interact_npc.json", {
        "parent": f"{NS}:event/root",
        "criteria": {
            "interact": {
                "trigger": "minecraft:player_interacted_with_entity",
                "conditions": {
                    "entity": {
                        "type": "minecraft:entity_properties",
                        "entity": "this",
                        "predicate": {
                            "entity_type": "minecraft:interaction",
                            "nbt": "{Tags:[\"tm.spirit_interact\"]}",
                        },
                    }
                },
            }
        },
        "rewards": {"function": f"{NS}:spirit_realm/on_interact_dispatch"},
    })

    write_json(DP / "advancement" / "event" / "spirit_enter_realm.json", {
        "parent": f"{NS}:event/root",
        "criteria": {
            "enter": {
                "trigger": "minecraft:changed_dimension",
                "conditions": {"to": f"{NS}:spirit_realm"},
            }
        },
        "rewards": {"function": f"{NS}:spirit_realm/on_enter_realm"},
    })

    for elem in ("fire", "water", "air", "earth"):
        write_json(DP / "advancement" / "event" / f"bending_use_{elem}.json", {
            "parent": f"{NS}:event/root",
            "criteria": {
                "use_block": {
                    "trigger": "minecraft:item_used_on_block",
                    "conditions": {
                        "location": [
                            {
                                "type": "minecraft:match_tool",
                                "predicate": {
                                    "items": "minecraft:carrot_on_a_stick",
                                    "predicates": {
                                        "minecraft:custom_data": {
                                            "trip_monogatari:bending_element": elem.upper()
                                        }
                                    },
                                },
                            }
                        ]
                    },
                }
            },
            "rewards": {"function": f"{NS}:ability/on_block_use_dispatch"},
        })


# ==============================================================================
# 4. SPIRIT REALM FUNCTIONS (GATE, CARTOGRAPHER, 4 SPIRITS, 4x3 TRIALS, RITUAL)
# ==============================================================================
def build_spirit_realm_functions() -> None:
    sr = DP / "function" / "spirit_realm"

    # 4.1 spirit_realm/init.mcfunction
    write_text(sr / "init.mcfunction", """
# Wave D1 — Spirit Realm & Celestial Events Scoreboard Initialization
scoreboard objectives add tm_spirit trigger
scoreboard objectives add tm.sr_frags dummy
scoreboard objectives add tm.sr_f1 dummy
scoreboard objectives add tm.sr_f2 dummy
scoreboard objectives add tm.sr_f3 dummy
scoreboard objectives add tm.sr_gate_open dummy
scoreboard objectives add tm.sr_trial_id dummy
scoreboard objectives add tm.sr_trial_stage dummy
scoreboard objectives add tm.sr_trial_prog dummy
scoreboard objectives add tm.sr_trial_t dummy
scoreboard objectives add tm.sr_trial_cd dummy
scoreboard objectives add tm.sr_ritual_t dummy
scoreboard objectives add tm.sr_ritual_el dummy
scoreboard objectives add tm.sr_cinder_done dummy
scoreboard objectives add tm.sr_nymara_done dummy
scoreboard objectives add tm.sr_zephyra_done dummy
scoreboard objectives add tm.sr_terrava_done dummy
scoreboard objectives add tm.sr_soul_elem dummy
scoreboard objectives add tm.sr_ret_x dummy
scoreboard objectives add tm.sr_ret_y dummy
scoreboard objectives add tm.sr_ret_z dummy
scoreboard objectives add tm.sr_chk_x dummy
scoreboard objectives add tm.sr_chk_y dummy
scoreboard objectives add tm.sr_chk_z dummy
scoreboard objectives add tm.sr_node_id dummy
scoreboard players enable @a tm_spirit
function trip_monogatari:ability/init
function trip_monogatari:celestial/init
""")

    # 4.2 spirit_realm/tick_1s.mcfunction
    write_text(sr / "tick_1s.mcfunction", """
# Wave D1 — Spirit Realm 1-second loop (markers, ambient idle VFX, trials, rituals, menu trigger)
scoreboard players enable @a tm_spirit
execute as @a[scores={tm_spirit=1..}] at @s run function trip_monogatari:spirit_realm/trigger_menu

# Initialize newly generated structure anchors when a player is nearby
execute as @e[type=minecraft:marker,tag=tm.sp_needs_init] at @s if entity @p[distance=..48] run function trip_monogatari:spirit_realm/init_anchor

# Ambient Spirit idle VFX (<= 10 particles each, player-proximity gated!)
execute at @e[type=minecraft:interaction,tag=tm.spirit_npc.cinderheart] if entity @p[distance=..28] run particle minecraft:flame ~ ~1.2 ~ 0.45 0.55 0.45 0.015 8
execute at @e[type=minecraft:interaction,tag=tm.spirit_npc.nymara] if entity @p[distance=..28] run particle minecraft:bubble_pop ~ ~1.2 ~ 0.5 0.5 0.5 0.02 8
execute at @e[type=minecraft:interaction,tag=tm.spirit_npc.zephyra] if entity @p[distance=..28] run particle minecraft:cloud ~ ~1.3 ~ 0.45 0.45 0.45 0.015 6
execute at @e[type=minecraft:interaction,tag=tm.spirit_npc.terrava] if entity @p[distance=..28] run particle minecraft:happy_villager ~ ~1.2 ~ 0.55 0.55 0.55 0.02 8
execute at @e[type=minecraft:interaction,tag=tm.spirit_gate_interact] if entity @p[distance=..24] run particle minecraft:portal ~ ~1.4 ~ 0.6 0.9 0.6 0.08 14
execute at @e[type=minecraft:interaction,tag=tm.spirit_return_interact] if entity @p[distance=..24] run particle minecraft:end_rod ~ ~1.0 ~ 0.5 0.6 0.5 0.02 10

# Tick active elemental trials & rituals
execute as @a[scores={tm.sr_trial_id=1..4}] at @s run function trip_monogatari:spirit_realm/trials/tick_player_1s
execute as @a[scores={tm.sr_ritual_t=1..}] at @s run function trip_monogatari:spirit_realm/ritual/tick_1s

# Tick Celestial Events
function trip_monogatari:celestial/tick_1s
""")

    # 4.3 spirit_realm/init_anchor.mcfunction
    write_text(sr / "init_anchor.mcfunction", """
tag @s remove tm.sp_needs_init
execute if entity @s[tag=tm.spirit_gate_core] run function trip_monogatari:spirit_realm/gate/spawn_gate
execute if entity @s[tag=tm.spirit_cartographer_anchor] run function trip_monogatari:spirit_realm/cartographer/spawn
execute if entity @s[tag=tm.spirit_return_gate] run function trip_monogatari:spirit_realm/gate/spawn_return
execute if entity @s[tag=tm.spirit_anchor.cinderheart] run function trip_monogatari:spirit_realm/spirits/spawn_cinderheart
execute if entity @s[tag=tm.spirit_anchor.nymara] run function trip_monogatari:spirit_realm/spirits/spawn_nymara
execute if entity @s[tag=tm.spirit_anchor.zephyra] run function trip_monogatari:spirit_realm/spirits/spawn_zephyra
execute if entity @s[tag=tm.spirit_anchor.terrava] run function trip_monogatari:spirit_realm/spirits/spawn_terrava
execute if entity @s[tag=tm.spirit_pedestal.FIRE] run function trip_monogatari:spirit_realm/ritual/spawn_pedestal_fire
execute if entity @s[tag=tm.spirit_pedestal.WATER] run function trip_monogatari:spirit_realm/ritual/spawn_pedestal_water
execute if entity @s[tag=tm.spirit_pedestal.AIR] run function trip_monogatari:spirit_realm/ritual/spawn_pedestal_air
execute if entity @s[tag=tm.spirit_pedestal.EARTH] run function trip_monogatari:spirit_realm/ritual/spawn_pedestal_earth
""")

    # 4.4 spirit_realm/on_enter_realm.mcfunction
    write_text(sr / "on_enter_realm.mcfunction", """
advancement revoke @s only trip_monogatari:event/spirit_enter_realm
title @s title {"text":"✦ SPIRIT REALM ✦","color":"aqua","bold":true}
title @s subtitle {"text":"Cõi Giới Của Bốn Linh Thể Cổ Xưa","color":"gray"}
playsound minecraft:block.beacon.activate player @s ~ ~ ~ 0.9 1.15
effect give @s minecraft:slow_falling 5 0 true
tellraw @s [{"text":"[Spirit Realm] ","color":"aqua","bold":true},{"text":"Hãy quan sát dấu hiệu môi trường để tìm bốn Linh Thể, hoặc mở Bản Đồ Linh Giới Rách để đọc lại manh mối.","color":"gray"}]
""")

    # 4.5 spirit_realm/trigger_menu.mcfunction
    write_text(sr / "trigger_menu.mcfunction", """
scoreboard players operation #act tm.misc = @s tm_spirit
scoreboard players set @s tm_spirit 0
scoreboard players enable @s tm_spirit

# 1: Status readout (no exact coordinates spoiled)
execute if score #act tm.misc matches 1 run tellraw @s [{"text":"━━━ Tiến Độ Linh Giới ━━━\n","color":"aqua","bold":true},{"text":"• Mảnh Linh Giới đã tìm: ","color":"gray"},{"score":{"name":"@s","objective":"tm.sr_frags"},"color":"gold","bold":true},{"text":"/3\n• Hỏa (Cinderheart): ","color":"gray"},{"score":{"name":"@s","objective":"tm.sr_cinder_done"},"color":"gold"},{"text":" | Thủy (Nymara): ","color":"gray"},{"score":{"name":"@s","objective":"tm.sr_nymara_done"},"color":"aqua"},{"text":"\n• Phong (Zephyra): ","color":"gray"},{"score":{"name":"@s","objective":"tm.sr_zephyra_done"},"color":"white"},{"text":" | Thổ (Terrava): ","color":"gray"},{"score":{"name":"@s","objective":"tm.sr_terrava_done"},"color":"green"}]

# 2: Safe Spirit Soul Recovery (only if trial done AND no element bound yet!)
execute if score #act tm.misc matches 2 if score @s tm.elem_id matches 1..4 run tellraw @s [{"text":"[Spirit Realm] ","color":"aqua","bold":true},{"text":"Bạn đã liên kết Nguyên Tố rồi — không cần khôi phục Spirit Soul.","color":"yellow"}]
execute if score #act tm.misc matches 2 unless score @s tm.elem_id matches 1..4 run function trip_monogatari:spirit_realm/ritual/recover_soul

# 3: Recover 3 Hotbar Bending Skill Gems for current bound Element
execute if score #act tm.misc matches 3 run function trip_monogatari:spirit_realm/ritual/reissue_bending_gems

# 4: Anti-softlock Trial Reset or Safe Return to Overworld
execute if score #act tm.misc matches 4 if score @s tm.sr_trial_id matches 1..4 run return run function trip_monogatari:spirit_realm/trials/reset_current
execute if score #act tm.misc matches 4 run function trip_monogatari:spirit_realm/gate/return_overworld
""")

    # 4.6 spirit_realm/on_interact_dispatch.mcfunction
    write_text(sr / "on_interact_dispatch.mcfunction", """
advancement revoke @s only trip_monogatari:event/spirit_interact_npc
# Route interaction based on nearest interaction entity within 5.5b
execute if entity @e[type=minecraft:interaction,tag=tm.spirit_gate_interact,distance=..5.5] run return run function trip_monogatari:spirit_realm/gate/on_interact_gate
execute if entity @e[type=minecraft:interaction,tag=tm.spirit_return_interact,distance=..5.5] run return run function trip_monogatari:spirit_realm/gate/return_overworld
execute if entity @e[type=minecraft:interaction,tag=tm.spirit_cartographer_interact,distance=..5.5] run return run function trip_monogatari:spirit_realm/cartographer/on_interact
execute if entity @e[type=minecraft:interaction,tag=tm.spirit_pedestal,distance=..5.5] run return run function trip_monogatari:spirit_realm/ritual/on_interact_pedestal
execute if entity @e[type=minecraft:interaction,tag=tm.spirit_trial_node,distance=..5.5] run return run function trip_monogatari:spirit_realm/trials/on_interact_node
execute if entity @e[type=minecraft:interaction,tag=tm.spirit_npc,distance=..5.5] run return run function trip_monogatari:spirit_realm/spirits/on_interact_spirit
""")

    # 4.7 Gate & Fragment Discovery
    gate = sr / "gate"
    write_text(gate / "spawn_gate.mcfunction", """
summon minecraft:interaction ~ ~ ~ {Tags:["tm.spirit_interact","tm.spirit_gate_interact","smithed.entity"],width:2.4f,height:3.6f,response:true}
summon minecraft:text_display ~ ~4.2 ~ {Tags:["tm.spirit_vis","smithed.entity"],billboard:"center",background:1073741824,text:{text:"✦ Spirit Gate — Cổng Vào Linh Giới",color:"aqua",bold:true}}
""")
    write_text(gate / "spawn_return.mcfunction", """
summon minecraft:interaction ~ ~ ~ {Tags:["tm.spirit_interact","tm.spirit_return_interact","smithed.entity"],width:1.8f,height:2.4f,response:true}
summon minecraft:text_display ~ ~2.8 ~ {Tags:["tm.spirit_vis","smithed.entity"],billboard:"center",background:1073741824,text:{text:"🌀 Cổng Trở Về Overworld",color:"green",bold:true}}
""")
    write_text(gate / "fragment_loot.mcfunction", """
advancement revoke @s only trip_monogatari:event/spirit_fragment_discover
execute if score @s tm.sr_frags matches 3.. run return 0
execute unless score @s tm.sr_f1 matches 1 run scoreboard players set @s tm.sr_f1 1
execute if score @s tm.sr_f1 matches 1 unless score @s tm.sr_frags matches 1.. run scoreboard players set @s tm.sr_frags 1
execute if score @s tm.sr_frags matches 1 unless tag @s[tag=tm.sr_got_f1] run loot give @s loot trip_monogatari:item/spirit/spirit_fragment_1
execute if score @s tm.sr_frags matches 1 unless tag @s[tag=tm.sr_got_f1] run tellraw @s [{"text":"[Spirit Realm] ","color":"aqua","bold":true},{"text":"Bạn tìm thấy Mảnh Linh Giới I (1/3)! Khám phá thêm di tích cổ để tìm đủ 3 mảnh mở Spirit Gate.","color":"gold"}]
execute if score @s tm.sr_frags matches 1 unless tag @s[tag=tm.sr_got_f1] run playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ 1 1.2
execute if score @s tm.sr_frags matches 1 unless tag @s[tag=tm.sr_got_f1] run tag @s add tm.sr_got_f1
execute if score @s tm.sr_frags matches 1 run return 1

execute if score @s tm.sr_frags matches 1..1 run return 0
execute unless score @s tm.sr_f2 matches 1 if score @s tm.sr_frags matches 1..2 run scoreboard players set @s tm.sr_f2 1
execute if score @s tm.sr_f2 matches 1 unless tag @s[tag=tm.sr_got_f2] run scoreboard players set @s tm.sr_frags 2
execute if score @s tm.sr_f2 matches 1 unless tag @s[tag=tm.sr_got_f2] run loot give @s loot trip_monogatari:item/spirit/spirit_fragment_2
execute if score @s tm.sr_f2 matches 1 unless tag @s[tag=tm.sr_got_f2] run tellraw @s [{"text":"[Spirit Realm] ","color":"aqua","bold":true},{"text":"Bạn tìm thấy Mảnh Linh Giới II (2/3)! Chỉ còn 1 mảnh nữa để kích hoạt Spirit Core.","color":"aqua"}]
execute if score @s tm.sr_f2 matches 1 unless tag @s[tag=tm.sr_got_f2] run playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ 1 1.35
execute if score @s tm.sr_f2 matches 1 unless tag @s[tag=tm.sr_got_f2] run tag @s add tm.sr_got_f2
execute if score @s tm.sr_frags matches 2 run return 1

execute unless score @s tm.sr_f3 matches 1 run scoreboard players set @s tm.sr_f3 1
execute unless tag @s[tag=tm.sr_got_f3] run scoreboard players set @s tm.sr_frags 3
execute unless tag @s[tag=tm.sr_got_f3] run loot give @s loot trip_monogatari:item/spirit/spirit_fragment_3
execute unless tag @s[tag=tm.sr_got_f3] run tellraw @s [{"text":"[Spirit Realm] ","color":"aqua","bold":true},{"text":"Đã đủ 3/3 Mảnh Linh Giới! Hãy mang tới Ancient Spirit Shrine để kích hoạt Spirit Gate!","color":"green","bold":true}]
execute unless tag @s[tag=tm.sr_got_f3] run playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 0.9 1.1
execute unless tag @s[tag=tm.sr_got_f3] run tag @s add tm.sr_got_f3
""")
    # Fix clean sequential logic in fragment_loot.mcfunction!
    write_text(gate / "fragment_loot.mcfunction", """
advancement revoke @s only trip_monogatari:event/spirit_fragment_discover
execute if score @s tm.sr_frags matches 3.. run return 0
execute if score @s tm.sr_frags matches 2 run function trip_monogatari:spirit_realm/gate/grant_f3
execute if score @s tm.sr_frags matches 1 run function trip_monogatari:spirit_realm/gate/grant_f2
execute unless score @s tm.sr_frags matches 1.. run function trip_monogatari:spirit_realm/gate/grant_f1
""")
    write_text(gate / "grant_f1.mcfunction", """
scoreboard players set @s tm.sr_f1 1
scoreboard players set @s tm.sr_frags 1
loot give @s loot trip_monogatari:item/spirit/spirit_fragment_1
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ 1 1.2
tellraw @s [{"text":"[Spirit Realm] ","color":"aqua","bold":true},{"text":"Bạn tìm thấy Mảnh Linh Giới I (1/3)! Khám phá thêm di tích cổ để tìm đủ 3 mảnh mở Spirit Gate.","color":"gold"}]
""")
    write_text(gate / "grant_f2.mcfunction", """
scoreboard players set @s tm.sr_f2 1
scoreboard players set @s tm.sr_frags 2
loot give @s loot trip_monogatari:item/spirit/spirit_fragment_2
playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ 1 1.35
tellraw @s [{"text":"[Spirit Realm] ","color":"aqua","bold":true},{"text":"Bạn tìm thấy Mảnh Linh Giới II (2/3)! Chỉ còn 1 mảnh nữa để kích hoạt Spirit Core.","color":"aqua"}]
""")
    write_text(gate / "grant_f3.mcfunction", """
scoreboard players set @s tm.sr_f3 1
scoreboard players set @s tm.sr_frags 3
loot give @s loot trip_monogatari:item/spirit/spirit_fragment_3
playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 0.9 1.1
tellraw @s [{"text":"[Spirit Realm] ","color":"aqua","bold":true},{"text":"Đã đủ 3/3 Mảnh Linh Giới! Hãy mang tới Ancient Spirit Shrine để kích hoạt Spirit Gate!","color":"green","bold":true}]
""")

    write_text(gate / "on_interact_gate.mcfunction", """
# Check if player already unlocked Spirit Gate
execute if score @s tm.sr_gate_open matches 1 run return run function trip_monogatari:spirit_realm/gate/enter_realm
# Check if player holds or collected 3 Spirit Fragments
execute unless score @s tm.sr_frags matches 3.. run tellraw @s [{"text":"[Spirit Gate] ","color":"aqua","bold":true},{"text":"Cổng Linh Giới cần đủ 3 Mảnh Linh Giới (hiện có: ","color":"yellow"},{"score":{"name":"@s","objective":"tm.sr_frags"},"color":"gold","bold":true},{"text":"/3). Hãy gặp Spirit Cartographer gần đây để nhận Bản Đồ Rách!","color":"yellow"}]
execute unless score @s tm.sr_frags matches 3.. run playsound minecraft:block.iron_door.close player @s ~ ~ ~ 0.7 0.7
execute unless score @s tm.sr_frags matches 3.. run return 0

# Unlock Spirit Gate permanently for this player & consume fragments
clear @s minecraft:flint[minecraft:custom_data~{"trip_monogatari:item":"spirit_fragment_1"}] 1
clear @s minecraft:flint[minecraft:custom_data~{"trip_monogatari:item":"spirit_fragment_2"}] 1
clear @s minecraft:flint[minecraft:custom_data~{"trip_monogatari:item":"spirit_fragment_3"}] 1
scoreboard players set @s tm.sr_gate_open 1
particle minecraft:end_rod ~ ~1.5 ~ 0.8 1.2 0.8 0.05 40
playsound minecraft:block.end_portal.spawn player @s ~ ~ ~ 0.8 1.2
tellraw @s [{"text":"[Spirit Gate] ","color":"aqua","bold":true},{"text":"Spirit Core bừng sáng! Cổng Spirit Realm đã mở — tương tác lần nữa để bước vào Linh Giới!","color":"green","bold":true}]
""")

    write_text(gate / "enter_realm.mcfunction", """
# Save safe return coordinates in Overworld
execute store result score @s tm.sr_ret_x run data get entity @s Pos[0] 1
execute store result score @s tm.sr_ret_y run data get entity @s Pos[1] 1
execute store result score @s tm.sr_ret_z run data get entity @s Pos[2] 1
particle minecraft:portal ~ ~1 ~ 0.6 0.8 0.6 0.1 32
playsound minecraft:block.portal.travel player @s ~ ~ ~ 0.6 1.2
# Safe arrival into trip_monogatari:spirit_realm with landing platform + Slow Falling
execute if entity @a[limit=1] in trip_monogatari:spirit_realm run tp @s 0.5 110.0 0.5
execute if entity @a[limit=1] in trip_monogatari:spirit_realm run fill -2 108 -2 2 108 2 minecraft:polished_diorite keep
execute if entity @a[limit=1] in trip_monogatari:spirit_realm run fill -2 109 -2 2 112 2 minecraft:air
effect give @s minecraft:slow_falling 6 0 true
""")

    write_text(gate / "return_overworld.mcfunction", """
execute store result storage trip_monogatari:sr_ret x int 1 run scoreboard players get @s tm.sr_ret_x
execute store result storage trip_monogatari:sr_ret y int 1 run scoreboard players get @s tm.sr_ret_y
execute store result storage trip_monogatari:sr_ret z int 1 run scoreboard players get @s tm.sr_ret_z
execute if score @s tm.sr_ret_y matches 1.. run return run function trip_monogatari:spirit_realm/gate/return_macro with storage trip_monogatari:sr_ret
execute if entity @a[limit=1] in minecraft:overworld run tp @s 0.5 100.0 0.5
effect give @s minecraft:slow_falling 6 0 true
playsound minecraft:block.portal.travel player @s ~ ~ ~ 0.6 1.0
tellraw @s [{"text":"[Spirit Realm] ","color":"aqua","bold":true},{"text":"Bạn đã trở về Overworld an toàn.","color":"green"}]
""")
    write_text(gate / "return_macro.mcfunction", """
$execute if entity @a[limit=1] in minecraft:overworld run tp @s $(x) $(y) $(z)
effect give @s minecraft:slow_falling 4 0 true
playsound minecraft:block.portal.travel player @s ~ ~ ~ 0.6 1.0
tellraw @s [{"text":"[Spirit Realm] ","color":"aqua","bold":true},{"text":"Bạn đã trở về điểm xuất phát Overworld an toàn.","color":"green"}]
""")

    # 4.8 Spirit Cartographer
    cart = sr / "cartographer"
    write_text(cart / "spawn.mcfunction", """
summon minecraft:item_display ~ ~1.2 ~ {Tags:["tm.spirit_vis","tm.spirit_cartographer_vis","smithed.entity"],item:{id:"minecraft:flint",count:1,components:{"minecraft:item_model":"trip_monogatari:spirit/torn_spirit_map"}},item_display:"fixed",billboard:"vertical",brightness:{sky:15,block:15},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[1.2f,1.2f,1.2f]}}
summon minecraft:interaction ~ ~ ~ {Tags:["tm.spirit_interact","tm.spirit_cartographer_interact","smithed.entity"],width:1.4f,height:2.2f,response:true}
summon minecraft:text_display ~ ~2.4 ~ {Tags:["tm.spirit_vis","smithed.entity"],billboard:"center",background:1073741824,text:{text:"🧭 Spirit Cartographer — Người Vẽ Bản Đồ Linh Giới",color:"#E9DFA5",bold:true}}
""")
    write_text(cart / "on_interact.mcfunction", """
playsound minecraft:item.book.page_turn player @s ~ ~ ~ 1 1.0
execute unless items entity @s container.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:item":"torn_spirit_map"}] run loot give @s loot trip_monogatari:item/spirit/torn_spirit_map
tellraw @s [{"text":"[Spirit Cartographer] ","color":"#E9DFA5","bold":true},{"text":"Ta không thể trao Nguyên Tố cho ngươi — chỉ Bốn Linh Thể trong Spirit Realm mới có quyền đó. Hãy giữ lấy Bản Đồ Rách, tìm đủ 3 Mảnh Linh Giới từ các di tích cổ để mở Cổng!","color":"gray"}]
dialog show @s trip_monogatari:spirit_journal
""")

    # 4.9 Four Spirits (item_display + interaction + nameplate + dialogue)
    sp = sr / "spirits"
    spirit_meta = [
        ("cinderheart", "✦ Cinderheart — Linh Thể Hỏa", "#F07824", 1, "tm.sr_cinder_done", "FIRE", "fire"),
        ("nymara", "✦ Nymara — Linh Thể Thủy", "#70DCEB", 2, "tm.sr_nymara_done", "WATER", "water"),
        ("zephyra", "✦ Zephyra — Linh Thể Phong", "#B8F5E8", 3, "tm.sr_zephyra_done", "AIR", "air"),
        ("terrava", "✦ Terrava — Linh Thể Thổ", "#8CBF65", 4, "tm.sr_terrava_done", "EARTH", "earth"),
    ]
    for sname, label, col, tid, done_obj, el_upper, el_lower in spirit_meta:
        disp_y = "1.85" if sname == "cinderheart" else "1.35"
        hit_w, hit_h = ("1.4f", "4.2f") if sname == "cinderheart" else ("1.8f", "2.4f")
        name_y = "4.8" if sname == "cinderheart" else "2.8"
        write_text(sp / f"spawn_{sname}.mcfunction", f"""
summon minecraft:item_display ~ ~{disp_y} ~ {{Tags:["tm.spirit_vis","tm.spirit_model.{sname}","smithed.entity"],item:{{id:"minecraft:flint",count:1,components:{{"minecraft:item_model":"trip_monogatari:spirit/{sname}"}}}},item_display:"fixed",billboard:"fixed",brightness:{{sky:15,block:15}},transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[1.65f,1.65f,1.65f]}}}}
summon minecraft:interaction ~ ~ ~ {{Tags:["tm.spirit_interact","tm.spirit_npc","tm.spirit_npc.{sname}","smithed.entity"],width:{hit_w},height:{hit_h},response:true}}
summon minecraft:text_display ~ ~{name_y} ~ {{Tags:["tm.spirit_vis","smithed.entity"],billboard:"center",background:1073741824,text:{{text:"{label}",color:"{col}",bold:true}}}}
""")

    write_text(sp / "on_interact_spirit.mcfunction", """
execute if entity @e[type=minecraft:interaction,tag=tm.spirit_npc.cinderheart,distance=..5.5] run return run function trip_monogatari:spirit_realm/trials/start_fire
execute if entity @e[type=minecraft:interaction,tag=tm.spirit_npc.nymara,distance=..5.5] run return run function trip_monogatari:spirit_realm/trials/start_water
execute if entity @e[type=minecraft:interaction,tag=tm.spirit_npc.zephyra,distance=..5.5] run return run function trip_monogatari:spirit_realm/trials/start_air
execute if entity @e[type=minecraft:interaction,tag=tm.spirit_npc.terrava,distance=..5.5] run return run function trip_monogatari:spirit_realm/trials/start_earth
""")

    # 4.10 Four Complete 3-Stage Elemental Trials (with Checkpoints, Guardians & Anti-Softlock!)
    tr = sr / "trials"
    trial_info = [
        ("fire", 1, "tm.sr_cinder_done", "Cinderheart", "#F07824", "The Trial of Resolve",
         "Walk Through Ash: Kích hoạt 3 Dấu Ấn Tro Tàn trong lúc né đợt lửa nhịp!",
         "The Fading Flame: Thu thập 3 Lõi Than Thật (tránh lõi giả)!",
         "Controlled Inferno: Né đòn Flame Sentinel & thắp 3 Bệ Lửa!",
         "flame_sentinel", "Flame Sentinel", "FIRE", "spirit_soul_flame",
         "❝ Ngọn lửa mạnh nhất không phải ngọn lửa thiêu rụi tất cả, mà là ngọn lửa biết mình cần bảo vệ điều gì. ❞"),
        ("water", 2, "tm.sr_nymara_done", "Nymara", "#70DCEB", "The Trial of Adaptation",
         "Changing Currents: Vượt qua 3 Cổng Dòng Chảy đổi hướng (đã cấp Thở Dưới Nước)!",
         "The Four Reflections: Kích hoạt 4 Gương Mặt Trăng theo đúng thứ tự I → II → III → IV!",
         "Still Water: Né sóng Water Warden & chạm Lõi Hồ 3 lần vào nhịp tĩnh!",
         "water_warden", "Water Warden", "WATER", "spirit_soul_tide",
         "❝ Nước không cần thắng bằng cách chống lại mọi thứ. Nó tìm con đường để tiếp tục chảy. ❞"),
        ("air", 3, "tm.sr_zephyra_done", "Zephyra", "#B8F5E8", "The Trial of Freedom",
         "Path of the Wind: Vượt 3 Điểm Luồng Gió (Jump Boost hỗ trợ, không cần Elytra)!",
         "Listen to Silence: Thiền & chạm 3 Chuông Gió theo làn lá chuyển động!",
         "The Unbound: Né lốc xoáy Gale Spirit & rung đủ 3 Cột Chuông!",
         "gale_spirit", "Gale Spirit", "AIR", "spirit_soul_gale",
         "❝ Tự do không phải là chạy khỏi mọi thứ. Đó là biết khi nào nên tiến lên và khi nào nên buông mình theo gió. ❞"),
        ("earth", 4, "tm.sr_terrava_done", "Terrava", "#8CBF65", "The Trial of Endurance",
         "The Broken Foundation: Kích hoạt 4 Ấn Thạch cổ quanh đại sảnh (không cần đào block)!",
         "Hold the Line: Chạm 3 lần ổn định Lõi Địa Mạch giữa các đợt rung chấn!",
         "The Unmoving Mountain: Tránh chấn động Stone Guardian & kích hoạt 4 Trụ Đá!",
         "stone_guardian", "Stone Guardian", "EARTH", "spirit_soul_stone",
         "❝ Vững chãi không có nghĩa là không bao giờ thay đổi. Nó là khả năng đứng lên sau mỗi lần mặt đất rung chuyển. ❞"),
    ]

    for el, tid, done_obj, sp_name, col, title, s1_msg, s2_msg, s3_msg, g_model, g_name, el_up, soul_lt, quote in trial_info:
        s1_req = 4 if el == "earth" else 3
        s2_req = 4 if el == "water" else 3
        s3_req = 4 if el == "earth" else 3
        # Start function
        write_text(tr / f"start_{el}.mcfunction", f"""
execute if score @s {done_obj} matches 1.. run tellraw @s [{{"text":"[{sp_name}] ","color":"{col}","bold":true}},{{"text":"Ngươi đã vượt qua {title}. Nếu làm mất Spirit Soul trước khi liên kết, hãy mở Bản Đồ Linh Giới để khôi phục.","color":"gray"}}]
execute if score @s {done_obj} matches 1.. run return 0
execute if score @s tm.sr_trial_id matches {tid} run tellraw @s [{{"text":"[{sp_name}] ","color":"{col}","bold":true}},{{"text":"Thử thách đang diễn ra (Giai đoạn ","color":"yellow"}},{{"score":{{"name":"@s","objective":"tm.sr_trial_stage"}},"color":"gold"}},{{"text":"/3). Hãy hoàn thành các điểm phát sáng xung quanh!","color":"yellow"}}]
execute if score @s tm.sr_trial_id matches {tid} run return 0

# Clean previous trial nodes nearby and save safe checkpoint
function trip_monogatari:spirit_realm/trials/cleanup_nearby
execute store result score @s tm.sr_chk_x run data get entity @s Pos[0] 1
execute store result score @s tm.sr_chk_y run data get entity @s Pos[1] 1
execute store result score @s tm.sr_chk_z run data get entity @s Pos[2] 1
scoreboard players set @s tm.sr_trial_id {tid}
scoreboard players set @s tm.sr_trial_stage 1
scoreboard players set @s tm.sr_trial_prog 0
scoreboard players set @s tm.sr_trial_t 240
title @s title {{"text":"✦ {title}","color":"{col}","bold":true}}
title @s subtitle {{"text":"Giai đoạn 1/3","color":"white"}}
tellraw @s [{{"text":"[{sp_name}] ","color":"{col}","bold":true}},{{"text":"{s1_msg}","color":"white"}}]
playsound minecraft:block.bell.resonate player @s ~ ~ ~ 1 1.0
function trip_monogatari:spirit_realm/trials/{el}_spawn_s1
""")

        # Stage 1 nodes
        s1_nodes = ["~5 ~0.5 ~", "~-5 ~0.5 ~", "~ ~0.5 ~5"] + (["~ ~0.5 ~-5"] if s1_req == 4 else [])
        s1_cmds = []
        for idx, pos in enumerate(s1_nodes, 1):
            s1_cmds.append(f'summon minecraft:interaction {pos} {{Tags:["tm.spirit_interact","tm.spirit_trial_node","tm.tr_{el}_s1","tm.tr_idx_{idx}","smithed.entity"],width:1.4f,height:1.8f,response:true}}')
            s1_cmds.append(f'summon minecraft:text_display {pos} {{Tags:["tm.spirit_trial_vis","smithed.entity"],billboard:"center",background:1073741824,text:{{text:"✦ Điểm Thử Thách #{idx}",color:"{col}",bold:true}}}}')
        if el == "water":
            s1_cmds.append("effect give @s minecraft:water_breathing 120 0 true")
        if el == "air":
            s1_cmds.append("effect give @s minecraft:jump_boost 120 1 true")
        write_text(tr / f"{el}_spawn_s1.mcfunction", "\n".join(s1_cmds))

        # Stage 2 nodes (Fire has 3 real + 2 decoys; Water has ordered 1..4 reflections; Air/Earth 3 nodes)
        s2_coords = [("~4 ~0.5 ~4", 1), ("~-4 ~0.5 ~4", 2), ("~4 ~0.5 ~-4", 3)]
        if s2_req == 4:
            s2_coords.append(("~-4 ~0.5 ~-4", 4))
        s2_cmds = ["function trip_monogatari:spirit_realm/trials/cleanup_nearby",
                   f'scoreboard players set @s tm.sr_trial_stage 2',
                   f'scoreboard players set @s tm.sr_trial_prog 0',
                   f'scoreboard players set @s tm.sr_trial_t 240',
                   f'title @s subtitle {{"text":"Giai đoạn 2/3","color":"{col}"}}',
                   f'tellraw @s [{{"text":"[{sp_name}] ","color":"{col}","bold":true}},{{"text":"{s2_msg}","color":"white"}}]',
                   'playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 1 1.2']
        for pos, idx in s2_coords:
            s2_cmds.append(f'summon minecraft:interaction {pos} {{Tags:["tm.spirit_interact","tm.spirit_trial_node","tm.tr_{el}_s2","tm.tr_idx_{idx}","smithed.entity"],width:1.4f,height:1.8f,response:true}}')
            s2_cmds.append(f'summon minecraft:text_display {pos} {{Tags:["tm.spirit_trial_vis","smithed.entity"],billboard:"center",background:1073741824,text:{{text:"✦ Ấn Ký #{idx}",color:"{col}",bold:true}}}}')
        if el == "fire":
            for pos in ("~ ~0.5 ~6", "~ ~0.5 ~-6"):
                s2_cmds.append(f'summon minecraft:interaction {pos} {{Tags:["tm.spirit_interact","tm.spirit_trial_node","tm.tr_fire_decoy","smithed.entity"],width:1.3f,height:1.6f,response:true}}')
                s2_cmds.append(f'summon minecraft:text_display {pos} {{Tags:["tm.spirit_trial_vis","smithed.entity"],billboard:"center",background:1073741824,text:{{text:"• Than Mờ",color:"gray"}}}}')
        write_text(tr / f"{el}_spawn_s2.mcfunction", "\n".join(s2_cmds))

        # Stage 3 Guardian (item_display + interaction) + objective nodes
        s3_coords = [("~5 ~0.5 ~3", 1), ("~-5 ~0.5 ~3", 2), ("~ ~0.5 ~-6", 3)]
        if s3_req == 4:
            s3_coords.append(("~ ~0.5 ~6", 4))
        s3_cmds = [
            "function trip_monogatari:spirit_realm/trials/cleanup_nearby",
            "scoreboard players set @s tm.sr_trial_stage 3",
            "scoreboard players set @s tm.sr_trial_prog 0",
            "scoreboard players set @s tm.sr_trial_t 300",
            f'title @s subtitle {{"text":"Giai đoạn 3/3 — {g_name}","color":"{col}"}}',
            f'tellraw @s [{{"text":"[{sp_name}] ","color":"{col}","bold":true}},{{"text":"{s3_msg}","color":"white"}}]',
            "playsound minecraft:entity.elder_guardian.curse player @s ~ ~ ~ 0.6 1.3",
            f'summon minecraft:item_display ~ ~1.4 ~3 {{Tags:["tm.spirit_trial_vis","tm.spirit_guardian","tm.guardian_{el}","smithed.entity"],item:{{id:"minecraft:flint",count:1,components:{{"minecraft:item_model":"trip_monogatari:spirit/{g_model}"}}}},item_display:"fixed",billboard:"fixed",brightness:{{sky:15,block:15}},transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[1.6f,1.6f,1.6f]}}}}',
            f'summon minecraft:text_display ~ ~3.0 ~3 {{Tags:["tm.spirit_trial_vis","smithed.entity"],billboard:"center",background:1073741824,text:{{text:"⚔ {g_name}",color:"{col}",bold:true}}}}',
        ]
        for pos, idx in s3_coords:
            s3_cmds.append(f'summon minecraft:interaction {pos} {{Tags:["tm.spirit_interact","tm.spirit_trial_node","tm.tr_{el}_s3","tm.tr_idx_{idx}","smithed.entity"],width:1.4f,height:1.8f,response:true}}')
            s3_cmds.append(f'summon minecraft:text_display {pos} {{Tags:["tm.spirit_trial_vis","smithed.entity"],billboard:"center",background:1073741824,text:{{text:"✦ Lõi Kích Hoạt #{idx}",color:"{col}",bold:true}}}}')
        write_text(tr / f"{el}_spawn_s3.mcfunction", "\n".join(s3_cmds))

        # Reward function (Spirit Soul + trial completion tag for TripMonogatariCore!)
        write_text(tr / f"reward_{el}.mcfunction", f"""
function trip_monogatari:spirit_realm/trials/cleanup_nearby
scoreboard players set @s tm.sr_trial_id 0
scoreboard players set @s tm.sr_trial_stage 0
scoreboard players set @s tm.sr_trial_prog 0
scoreboard players set @s tm.sr_trial_t 0
scoreboard players set @s {done_obj} 1
scoreboard players set @s tm.sr_soul_elem {tid}
tag @s add tm.spirit_trial_done.{el_up}
tag @s add tm.spirit_trial_complete.{el_up}
loot give @s loot trip_monogatari:item/spirit/{soul_lt}
particle minecraft:totem_of_undying ~ ~1.5 ~ 0.6 0.8 0.6 0.15 44
playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 1 1.0
title @s title {{"text":"✦ VƯỢT QUA THỬ THÁCH ✦","color":"{col}","bold":true}}
title @s subtitle {{"text":"Đã nhận Spirit Soul — Mang tới Heart of Spirits!","color":"gold"}}
tellraw @s [{{"text":"[{sp_name}] ","color":"{col}","bold":true}},{{"text":"{quote}","color":"white","italic":true}}]
tellraw @s [{{"text":"[Spirit Realm] ","color":"aqua","bold":true}},{{"text":"Hãy mang Spirit Soul tới Điện Tâm Linh (Heart of Spirits) để thực hiện Nghi Thức Liên Kết Nguyên Tố!","color":"green"}}]
""")

    # Node interact dispatcher + puzzle validation (including Water Four Reflections order & Fire decoys!)
    write_text(tr / "on_interact_node.mcfunction", """
# Fire decoy puff
execute if entity @e[type=minecraft:interaction,tag=tm.tr_fire_decoy,distance=..4.5] run particle minecraft:smoke ~ ~1 ~ 0.3 0.3 0.3 0.02 12
execute if entity @e[type=minecraft:interaction,tag=tm.tr_fire_decoy,distance=..4.5] run playsound minecraft:block.fire.extinguish player @s ~ ~ ~ 0.8 1.2
execute if entity @e[type=minecraft:interaction,tag=tm.tr_fire_decoy,distance=..4.5] run tellraw @s [{"text":"[Trial] ","color":"gold"},{"text":"Đó là lõi than giả — hãy lắng nghe tiếng chuông & tìm ánh lửa thật!","color":"gray"}]
execute if entity @e[type=minecraft:interaction,tag=tm.tr_fire_decoy,distance=..4.5] run kill @n[type=minecraft:interaction,tag=tm.tr_fire_decoy,distance=..4.5]
execute if entity @e[type=minecraft:interaction,tag=tm.tr_fire_decoy,distance=..4.5] run return 1

# Water Stage 2 ordered puzzle (The Four Reflections: 1 -> 2 -> 3 -> 4, wrong resets gently without item loss!)
execute if score @s tm.sr_trial_id matches 2 if score @s tm.sr_trial_stage matches 2 run return run function trip_monogatari:spirit_realm/trials/water_s2_click

# Standard Trial Node Progress
execute if score @s tm.sr_trial_id matches 1..4 run function trip_monogatari:spirit_realm/trials/advance_node
""")

    write_text(tr / "water_s2_click.mcfunction", """
scoreboard players set #clicked tm.misc 0
execute if entity @n[type=minecraft:interaction,tag=tm.tr_water_s2,tag=tm.tr_idx_1,distance=..4.5] run scoreboard players set #clicked tm.misc 1
execute if entity @n[type=minecraft:interaction,tag=tm.tr_water_s2,tag=tm.tr_idx_2,distance=..4.5] run scoreboard players set #clicked tm.misc 2
execute if entity @n[type=minecraft:interaction,tag=tm.tr_water_s2,tag=tm.tr_idx_3,distance=..4.5] run scoreboard players set #clicked tm.misc 3
execute if entity @n[type=minecraft:interaction,tag=tm.tr_water_s2,tag=tm.tr_idx_4,distance=..4.5] run scoreboard players set #clicked tm.misc 4
scoreboard players operation #expect tm.misc = @s tm.sr_trial_prog
scoreboard players add #expect tm.misc 1
execute unless score #clicked tm.misc = #expect tm.misc run scoreboard players set @s tm.sr_trial_prog 0
execute unless score #clicked tm.misc = #expect tm.misc run playsound minecraft:block.water.ambient player @s ~ ~ ~ 1 0.6
execute unless score #clicked tm.misc = #expect tm.misc run tellraw @s [{"text":"[Nymara] ","color":"#70DCEB","bold":true},{"text":"Gương nước gợn sóng — hãy kích hoạt đúng thứ tự Ấn Ký #1 → #2 → #3 → #4!","color":"yellow"}]
execute unless score #clicked tm.misc = #expect tm.misc run return 0

scoreboard players add @s tm.sr_trial_prog 1
playsound minecraft:block.amethyst_cluster.chime player @s ~ ~ ~ 1 1.4
particle minecraft:bubble_pop ~ ~1 ~ 0.4 0.4 0.4 0.05 16
execute if score @s tm.sr_trial_prog matches 4.. run function trip_monogatari:spirit_realm/trials/water_spawn_s3
""")

    write_text(tr / "advance_node.mcfunction", """
kill @n[type=minecraft:interaction,tag=tm.spirit_trial_node,distance=..4.5]
scoreboard players add @s tm.sr_trial_prog 1
playsound minecraft:block.note_block.chime player @s ~ ~ ~ 1 1.35
particle minecraft:end_rod ~ ~1 ~ 0.4 0.5 0.4 0.04 16

# Fire transitions (3, 3, 3)
execute if score @s tm.sr_trial_id matches 1 if score @s tm.sr_trial_stage matches 1 if score @s tm.sr_trial_prog matches 3.. run return run function trip_monogatari:spirit_realm/trials/fire_spawn_s2
execute if score @s tm.sr_trial_id matches 1 if score @s tm.sr_trial_stage matches 2 if score @s tm.sr_trial_prog matches 3.. run return run function trip_monogatari:spirit_realm/trials/fire_spawn_s3
execute if score @s tm.sr_trial_id matches 1 if score @s tm.sr_trial_stage matches 3 if score @s tm.sr_trial_prog matches 3.. run return run function trip_monogatari:spirit_realm/trials/reward_fire

# Water transitions (3, 4, 3)
execute if score @s tm.sr_trial_id matches 2 if score @s tm.sr_trial_stage matches 1 if score @s tm.sr_trial_prog matches 3.. run return run function trip_monogatari:spirit_realm/trials/water_spawn_s2
execute if score @s tm.sr_trial_id matches 2 if score @s tm.sr_trial_stage matches 3 if score @s tm.sr_trial_prog matches 3.. run return run function trip_monogatari:spirit_realm/trials/reward_water

# Air transitions (3, 3, 3)
execute if score @s tm.sr_trial_id matches 3 if score @s tm.sr_trial_stage matches 1 if score @s tm.sr_trial_prog matches 3.. run return run function trip_monogatari:spirit_realm/trials/air_spawn_s2
execute if score @s tm.sr_trial_id matches 3 if score @s tm.sr_trial_stage matches 2 if score @s tm.sr_trial_prog matches 3.. run return run function trip_monogatari:spirit_realm/trials/air_spawn_s3
execute if score @s tm.sr_trial_id matches 3 if score @s tm.sr_trial_stage matches 3 if score @s tm.sr_trial_prog matches 3.. run return run function trip_monogatari:spirit_realm/trials/reward_air

# Earth transitions (4, 3, 4)
execute if score @s tm.sr_trial_id matches 4 if score @s tm.sr_trial_stage matches 1 if score @s tm.sr_trial_prog matches 4.. run return run function trip_monogatari:spirit_realm/trials/earth_spawn_s2
execute if score @s tm.sr_trial_id matches 4 if score @s tm.sr_trial_stage matches 2 if score @s tm.sr_trial_prog matches 3.. run return run function trip_monogatari:spirit_realm/trials/earth_spawn_s3
execute if score @s tm.sr_trial_id matches 4 if score @s tm.sr_trial_stage matches 3 if score @s tm.sr_trial_prog matches 4.. run return run function trip_monogatari:spirit_realm/trials/reward_earth
""")

    write_text(tr / "tick_player_1s.mcfunction", """
scoreboard players remove @s tm.sr_trial_t 1
# Periodic readable guardian hazard pulse every 4s in Stage 3 (<= 24 particles, fair dodgeable!)
execute if score @s tm.sr_trial_stage matches 3 if score #tick_4s tm.clock matches 0 run function trip_monogatari:spirit_realm/trials/guardian_pulse
# Subtle rhythm hazard hint in Stage 1
execute if score @s tm.sr_trial_stage matches 1 if score @s tm.sr_trial_id matches 1 if score #tick_2s tm.clock matches 0 run particle minecraft:flame ~ ~0.4 ~ 3.0 0.3 3.0 0.02 18
execute if score @s tm.sr_trial_stage matches 1 if score @s tm.sr_trial_id matches 2 if score #tick_2s tm.clock matches 0 run particle minecraft:splash ~ ~0.5 ~ 3.0 0.4 3.0 0.05 18
execute if score @s tm.sr_trial_stage matches 1 if score @s tm.sr_trial_id matches 3 if score #tick_2s tm.clock matches 0 run particle minecraft:cloud ~ ~0.5 ~ 3.0 0.5 3.0 0.03 14
execute if score @s tm.sr_trial_stage matches 1 if score @s tm.sr_trial_id matches 4 if score #tick_2s tm.clock matches 0 run particle minecraft:block{block_state:"minecraft:deepslate"} ~ ~0.4 ~ 3.0 0.2 3.0 0.04 18
# Timeout safety reset (zero softlock)
execute if score @s tm.sr_trial_t matches ..0 run function trip_monogatari:spirit_realm/trials/reset_current
""")

    write_text(tr / "guardian_pulse.mcfunction", """
execute at @e[type=minecraft:item_display,tag=tm.spirit_guardian,distance=..18] run playsound minecraft:block.bell.use player @a[distance=..16] ~ ~ ~ 0.8 0.7
execute at @e[type=minecraft:item_display,tag=tm.guardian_fire,distance=..18] run particle minecraft:flame ~ ~0.8 ~ 2.2 0.4 2.2 0.06 24
execute at @e[type=minecraft:item_display,tag=tm.guardian_water,distance=..18] run particle minecraft:splash ~ ~0.8 ~ 2.5 0.5 2.5 0.08 24
execute at @e[type=minecraft:item_display,tag=tm.guardian_air,distance=..18] run particle minecraft:cloud ~ ~0.8 ~ 2.5 0.6 2.5 0.08 20
execute at @e[type=minecraft:item_display,tag=tm.guardian_earth,distance=..18] run particle minecraft:block{block_state:"minecraft:stone"} ~ ~0.6 ~ 2.5 0.3 2.5 0.08 24
# Fair close-range pulse ONLY if player stands right on top of guardian (<3.2b)
execute at @e[type=minecraft:item_display,tag=tm.spirit_guardian,distance=..18] as @a[distance=..3.2] run damage @s 3 minecraft:magic
""")

    write_text(tr / "cleanup_nearby.mcfunction", """
kill @e[type=minecraft:interaction,tag=tm.spirit_trial_node,distance=..28]
kill @e[type=minecraft:text_display,tag=tm.spirit_trial_vis,distance=..28]
kill @e[type=minecraft:item_display,tag=tm.spirit_trial_vis,distance=..28]
""")

    write_text(tr / "reset_current.mcfunction", """
function trip_monogatari:spirit_realm/trials/cleanup_nearby
scoreboard players set @s tm.sr_trial_id 0
scoreboard players set @s tm.sr_trial_stage 0
scoreboard players set @s tm.sr_trial_prog 0
scoreboard players set @s tm.sr_trial_t 0
tellraw @s [{"text":"[Spirit Trial] ","color":"aqua","bold":true},{"text":"Đã đặt lại thử thách an toàn — bạn có thể nói chuyện lại với Linh Thể bất cứ lúc nào!","color":"yellow"}]
""")

    build_binding_ritual()


def build_binding_ritual() -> None:
    sr = DP / "function" / "spirit_realm"
    rit = sr / "ritual"
    for el, col, label in [
        ("FIRE", "#F07824", "🔥 Bệ Liên Kết Hỏa (Cinderheart)"),
        ("WATER", "#70DCEB", "💧 Bệ Liên Kết Thủy (Nymara)"),
        ("AIR", "#B8F5E8", "🌪 Bệ Liên Kết Phong (Zephyra)"),
        ("EARTH", "#8CBF65", "🪨 Bệ Liên Kết Thổ (Terrava)"),
    ]:
        write_text(rit / f"spawn_pedestal_{el.lower()}.mcfunction", f"""
summon minecraft:interaction ~ ~ ~ {{Tags:["tm.spirit_interact","tm.spirit_pedestal","tm.spirit_pedestal.{el}","smithed.entity"],width:1.4f,height:2.0f,response:true}}
summon minecraft:text_display ~ ~2.2 ~ {{Tags:["tm.spirit_vis","smithed.entity"],billboard:"center",background:1073741824,text:{{text:"{label}",color:"{col}",bold:true}}}}
""")

    write_text(rit / "on_interact_pedestal.mcfunction", """
# Guard: already running ritual or already bound an element
execute if score @s tm.sr_ritual_t matches 1.. run return 0
execute if score @s tm.elem_id matches 1..4 run tellraw @s [{"text":"[Heart of Spirits] ","color":"aqua","bold":true},{"text":"Linh hồn của bạn đã liên kết vĩnh viễn với một Nguyên Tố (chỉ Admin mới được ghi đè).","color":"red"}]
execute if score @s tm.elem_id matches 1..4 run return 0

# Match pedestal element + held Spirit Soul + completed trial!
execute if entity @e[type=minecraft:interaction,tag=tm.spirit_pedestal.FIRE,distance=..5.5] if items entity @s weapon.mainhand minecraft:flint[minecraft:custom_data~{"trip_monogatari:spirit_soul":"FIRE"}] if entity @s[tag=tm.spirit_trial_done.FIRE] run return run function trip_monogatari:spirit_realm/ritual/begin_fire
execute if entity @e[type=minecraft:interaction,tag=tm.spirit_pedestal.WATER,distance=..5.5] if items entity @s weapon.mainhand minecraft:flint[minecraft:custom_data~{"trip_monogatari:spirit_soul":"WATER"}] if entity @s[tag=tm.spirit_trial_done.WATER] run return run function trip_monogatari:spirit_realm/ritual/begin_water
execute if entity @e[type=minecraft:interaction,tag=tm.spirit_pedestal.AIR,distance=..5.5] if items entity @s weapon.mainhand minecraft:flint[minecraft:custom_data~{"trip_monogatari:spirit_soul":"AIR"}] if entity @s[tag=tm.spirit_trial_done.AIR] run return run function trip_monogatari:spirit_realm/ritual/begin_air
execute if entity @e[type=minecraft:interaction,tag=tm.spirit_pedestal.EARTH,distance=..5.5] if items entity @s weapon.mainhand minecraft:flint[minecraft:custom_data~{"trip_monogatari:spirit_soul":"EARTH"}] if entity @s[tag=tm.spirit_trial_done.EARTH] run return run function trip_monogatari:spirit_realm/ritual/begin_earth

playsound minecraft:block.note_block.bass player @s ~ ~ ~ 0.7 0.7
tellraw @s [{"text":"[Heart of Spirits] ","color":"aqua","bold":true},{"text":"Hãy cầm đúng Spirit Soul tương ứng (sau khi đã vượt qua Thử Thách của Linh Thể đó) trên tay chính để tiến hành Nghi Thức Liên Kết!","color":"yellow"}]
""")

    for el_num, el_up, el_vn, col in [(1, "FIRE", "Hỏa (Fire)", "#F07824"), (2, "WATER", "Thủy (Water)", "#70DCEB"), (3, "AIR", "Phong (Air)", "#B8F5E8"), (4, "EARTH", "Thổ (Earth)", "#8CBF65")]:
        write_text(rit / f"begin_{el_up.lower()}.mcfunction", f"""
scoreboard players set @s tm.sr_ritual_t 6
scoreboard players set @s tm.sr_ritual_el {el_num}
title @s title {{"text":"✦ NGHI THỨC LIÊN KẾT ✦","color":"{col}","bold":true}}
title @s subtitle {{"text":"Đang hòa quyện cùng Linh Hồn {el_vn}...","color":"white"}}
playsound minecraft:block.beacon.power_select player @s ~ ~ ~ 1 0.85
tellraw @s [{{"text":"[Heart of Spirits] ","color":"aqua","bold":true}},{{"text":"Giữ nguyên Spirit Soul trên tay trong 6 giây để hoàn tất liên kết nguyên tử!","color":"{col}"}}]
""")

    write_text(rit / "tick_1s.mcfunction", """
scoreboard players remove @s tm.sr_ritual_t 1
# 6-second Elemental Convergence VFX (<= 36 particles/s!)
execute if score @s tm.sr_ritual_el matches 1 run particle minecraft:flame ~ ~1.2 ~ 0.9 1.0 0.9 0.05 32
execute if score @s tm.sr_ritual_el matches 2 run particle minecraft:splash ~ ~1.2 ~ 0.9 1.0 0.9 0.08 32
execute if score @s tm.sr_ritual_el matches 3 run particle minecraft:cloud ~ ~1.2 ~ 0.9 1.0 0.9 0.05 26
execute if score @s tm.sr_ritual_el matches 4 run particle minecraft:happy_villager ~ ~1.2 ~ 0.9 1.0 0.9 0.05 28
playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.8 1.2
execute if score @s tm.sr_ritual_t matches ..0 run function trip_monogatari:spirit_realm/ritual/commit
""")

    # Check storage again at completion. Consuming the main-hand soul frees slot three.
    checks = [
        "execute if entity @s[tag=tm.core_handled_bind] run tag @s remove tm.core_handled_bind",
        "execute if score @s tm.elem_id matches 1..4 run scoreboard players set @s tm.sr_ritual_el 0",
        "execute if score @s tm.elem_id matches 1..4 run return 0",
        "scoreboard players set #empty tm.misc 0",
        *(f"execute unless items entity @s container.{slot} * run scoreboard players add #empty tm.misc 1"
          for slot in range(36)),
        "execute if score #empty tm.misc matches ..1 run scoreboard players set @s tm.sr_ritual_el 0",
        'execute if score #empty tm.misc matches ..1 run return run tellraw @s {"text":"Cần trống thêm 2 ô để nhận đủ 3 ấn. Linh hồn vẫn được giữ lại.","color":"yellow"}',
    ]
    for index, element in enumerate(("fire", "water", "air", "earth"), 1):
        upper = element.upper()
        checks.append(
            f'execute if score @s tm.sr_ritual_el matches {index} if entity @s[tag=tm.spirit_trial_done.{upper}] '
            f'if entity @e[type=minecraft:interaction,tag=tm.spirit_pedestal.{upper},distance=..5.5] '
            f'if items entity @s weapon.mainhand minecraft:flint[minecraft:custom_data~{{"trip_monogatari:spirit_soul":"{upper}"}}] '
            f'run return run function trip_monogatari:spirit_realm/ritual/finish_{element}'
        )
    checks.extend([
        "scoreboard players set @s tm.sr_ritual_el 0",
        'tellraw @s {"text":"Liên kết gián đoạn. Hãy đứng gần bệ và giữ đúng linh hồn trên tay.","color":"yellow"}',
    ])
    write_text(rit / "commit.mcfunction", "\n".join(checks))

    for el_num, el_up, el_low, soul_id, col, el_vn in [
        (1, "FIRE", "fire", "spirit_soul_flame", "#F07824", "HỎA (FIRE)"),
        (2, "WATER", "water", "spirit_soul_tide", "#70DCEB", "THỦY (WATER)"),
        (3, "AIR", "air", "spirit_soul_gale", "#B8F5E8", "PHONG (AIR)"),
        (4, "EARTH", "earth", "spirit_soul_stone", "#8CBF65", "THỔ (EARTH)"),
    ]:
        write_text(rit / f"finish_{el_low}.mcfunction", f"""
# Signal TripMonogatariCore bridge tag + consume Spirit Soul + lock Element + grant 3 Bending Gems!
execute unless items entity @s weapon.mainhand minecraft:flint[minecraft:custom_data~{{"trip_monogatari:item":"{soul_id}"}}] run return 0
item replace entity @s weapon.mainhand with minecraft:air
scoreboard players set @s tm.elem_id {el_num}
scoreboard players set @s tm.sr_ritual_el 0
tag @s add tm.spirit_bound.{el_up}
tag @s add tm.spirit_bind_request.{el_up}
function trip_monogatari:spirit_realm/ritual/reissue_bending_gems
execute unless entity @s[tag=tm.hud_off] unless score @s tm.hud_alert_cd matches 1.. run function trip_monogatari:survival/hud/render_actionbar
particle minecraft:totem_of_undying ~ ~1.4 ~ 0.8 1.0 0.8 0.2 56
playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 1 0.9
title @s title {{"text":"✦ THỨC TỈNH {el_vn} ✦","color":"{col}","bold":true}}
title @s subtitle {{"text":"Đã mở khóa trọn bộ 3 Ấn Kỹ Năng Bending!","color":"gold"}}
tellraw @s [{{"text":"[Heart of Spirits] ","color":"aqua","bold":true}},{{"text":"Liên kết thành công với nguyên tố {el_vn}! Hãy đặt 3 Ấn Bending lên thanh Hotbar và chuột phải để thi triển.","color":"green"}}]
""")

    write_text(rit / "recover_soul.mcfunction", """
execute if score @s tm.sr_cinder_done matches 1.. unless items entity @s container.* minecraft:flint[minecraft:custom_data~{"trip_monogatari:spirit_soul":"FIRE"}] unless items entity @s weapon.offhand minecraft:flint[minecraft:custom_data~{"trip_monogatari:spirit_soul":"FIRE"}] run loot give @s loot trip_monogatari:item/spirit/spirit_soul_flame
execute if score @s tm.sr_nymara_done matches 1.. unless items entity @s container.* minecraft:flint[minecraft:custom_data~{"trip_monogatari:spirit_soul":"WATER"}] unless items entity @s weapon.offhand minecraft:flint[minecraft:custom_data~{"trip_monogatari:spirit_soul":"WATER"}] run loot give @s loot trip_monogatari:item/spirit/spirit_soul_tide
execute if score @s tm.sr_zephyra_done matches 1.. unless items entity @s container.* minecraft:flint[minecraft:custom_data~{"trip_monogatari:spirit_soul":"AIR"}] unless items entity @s weapon.offhand minecraft:flint[minecraft:custom_data~{"trip_monogatari:spirit_soul":"AIR"}] run loot give @s loot trip_monogatari:item/spirit/spirit_soul_gale
execute if score @s tm.sr_terrava_done matches 1.. unless items entity @s container.* minecraft:flint[minecraft:custom_data~{"trip_monogatari:spirit_soul":"EARTH"}] unless items entity @s weapon.offhand minecraft:flint[minecraft:custom_data~{"trip_monogatari:spirit_soul":"EARTH"}] run loot give @s loot trip_monogatari:item/spirit/spirit_soul_stone
tellraw @s [{"text":"[Spirit Realm] ","color":"aqua","bold":true},{"text":"Đã kiểm tra & khôi phục Spirit Soul hợp lệ (nếu bạn đã vượt Thử Thách và làm thất lạc).","color":"green"}]
""")

    write_text(rit / "reissue_bending_gems.mcfunction", """
execute unless score @s tm.elem_id matches 1..4 run tellraw @s [{"text":"[Bending] ","color":"red"},{"text":"Bạn chưa liên kết Nguyên Tố tại Heart of Spirits!","color":"yellow"}]
execute unless score @s tm.elem_id matches 1..4 run return 0
execute if score @s tm.elem_id matches 1 unless items entity @s container.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"fire_1"}] unless items entity @s weapon.offhand minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"fire_1"}] run loot give @s loot trip_monogatari:item/bending/fire_1
execute if score @s tm.elem_id matches 1 unless items entity @s container.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"fire_2"}] unless items entity @s weapon.offhand minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"fire_2"}] run loot give @s loot trip_monogatari:item/bending/fire_2
execute if score @s tm.elem_id matches 1 unless items entity @s container.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"fire_3"}] unless items entity @s weapon.offhand minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"fire_3"}] run loot give @s loot trip_monogatari:item/bending/fire_3
execute if score @s tm.elem_id matches 2 unless items entity @s container.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"water_1"}] unless items entity @s weapon.offhand minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"water_1"}] run loot give @s loot trip_monogatari:item/bending/water_1
execute if score @s tm.elem_id matches 2 unless items entity @s container.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"water_2"}] unless items entity @s weapon.offhand minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"water_2"}] run loot give @s loot trip_monogatari:item/bending/water_2
execute if score @s tm.elem_id matches 2 unless items entity @s container.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"water_3"}] unless items entity @s weapon.offhand minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"water_3"}] run loot give @s loot trip_monogatari:item/bending/water_3
execute if score @s tm.elem_id matches 3 unless items entity @s container.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"air_1"}] unless items entity @s weapon.offhand minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"air_1"}] run loot give @s loot trip_monogatari:item/bending/air_1
execute if score @s tm.elem_id matches 3 unless items entity @s container.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"air_2"}] unless items entity @s weapon.offhand minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"air_2"}] run loot give @s loot trip_monogatari:item/bending/air_2
execute if score @s tm.elem_id matches 3 unless items entity @s container.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"air_3"}] unless items entity @s weapon.offhand minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"air_3"}] run loot give @s loot trip_monogatari:item/bending/air_3
execute if score @s tm.elem_id matches 4 unless items entity @s container.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"earth_1"}] unless items entity @s weapon.offhand minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"earth_1"}] run loot give @s loot trip_monogatari:item/bending/earth_1
execute if score @s tm.elem_id matches 4 unless items entity @s container.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"earth_2"}] unless items entity @s weapon.offhand minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"earth_2"}] run loot give @s loot trip_monogatari:item/bending/earth_2
execute if score @s tm.elem_id matches 4 unless items entity @s container.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"earth_3"}] unless items entity @s weapon.offhand minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"earth_3"}] run loot give @s loot trip_monogatari:item/bending/earth_3
tellraw @s [{"text":"[Bending] ","color":"aqua","bold":true},{"text":"Đã bổ sung các Ấn Kỹ Năng Bending còn thiếu vào túi đồ!","color":"green"}]
""")


# ==============================================================================
# 5. 12 DATAPACK-FIRST ELEMENTAL BENDING SKILLS + VALIDATION + TEMP BLOCKS
# ==============================================================================
def build_temp_stone() -> None:
    earth = DP / "function" / "ability" / "earth"
    write_text(earth / "place_temp_stone.mcfunction", """
# ONLY replaces blocks strictly in #trip_monogatari:bending_replaceable! Never containers/portals/redstone!
execute unless block ~ ~ ~ #trip_monogatari:bending_replaceable run return 0
setblock ~ ~ ~ minecraft:deepslate replace
summon minecraft:marker ~ ~ ~ {Tags:["tm.temp_block","smithed.entity"]}
execute as @n[type=minecraft:marker,tag=tm.temp_block] run scoreboard players operation @s tm.temp_ttl = #ttl tm.misc
summon minecraft:block_display ~ ~ ~ {Tags:["tm.temp_vfx","smithed.entity"],block_state:"minecraft:polished_deepslate",transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[1.02f,1.02f,1.02f]}}
execute as @n[type=minecraft:block_display,tag=tm.temp_vfx] run scoreboard players operation @s tm.temp_ttl = #ttl tm.misc
""")


def build_bending_abilities() -> None:
    ab = DP / "function" / "ability"

    # 5.1 ability/init.mcfunction
    write_text(ab / "init.mcfunction", """
scoreboard objectives add tm.used_bending minecraft.used:minecraft.carrot_on_a_stick
scoreboard objectives add tm.cd_b1 dummy
scoreboard objectives add tm.cd_b2 dummy
scoreboard objectives add tm.cd_b3 dummy
scoreboard objectives add tm.b_ok dummy
scoreboard objectives add tm.b_mod dummy
scoreboard objectives add tm.b_charge dummy
scoreboard objectives add tm.b_shield_t dummy
scoreboard objectives add tm.b_wshield_t dummy
scoreboard objectives add tm.b_step dummy
scoreboard objectives add tm.b_x dummy
scoreboard objectives add tm.b_y dummy
scoreboard objectives add tm.b_z dummy
scoreboard objectives add tm.temp_ttl dummy
scoreboard objectives add tm.proj_ttl dummy
scoreboard objectives add tm.proj_el dummy
scoreboard objectives add tm.b_fired_t dummy
""")

    # 5.2 ability/tick_1t.mcfunction (ultra-light 1t loop)
    write_text(ab / "tick_1t.mcfunction", """
# Decrement per-skill cooldowns & double-fire guard
execute as @a[scores={tm.cd_b1=1..}] run scoreboard players remove @s tm.cd_b1 1
execute as @a[scores={tm.cd_b2=1..}] run scoreboard players remove @s tm.cd_b2 1
execute as @a[scores={tm.cd_b3=1..}] run scoreboard players remove @s tm.cd_b3 1
execute as @a[scores={tm.b_fired_t=1..}] run scoreboard players remove @s tm.b_fired_t 1

# Right-click dispatch for Torn Spirit Map + 12 Bending Skill Gems
execute as @a[scores={tm.used_bending=1..}] at @s run function trip_monogatari:ability/dispatch

# Tick active channeled / stance abilities
execute as @a[scores={tm.b_charge=1..}] at @s run function trip_monogatari:ability/fire/dragons_breath_tick
execute as @a[scores={tm.b_shield_t=1..}] at @s run function trip_monogatari:ability/air/air_shield_tick
execute as @a[scores={tm.b_wshield_t=1..}] at @s run function trip_monogatari:ability/water/water_shield_tick

# Tick virtual projectiles & temporary Earth blocks/visuals
execute as @e[type=minecraft:marker,tag=tm.bending_proj] at @s run function trip_monogatari:ability/projectile/tick
execute as @e[type=minecraft:marker,tag=tm.temp_block] at @s run function trip_monogatari:ability/temporary/block_restore
execute as @e[type=minecraft:block_display,tag=tm.temp_vfx] at @s run function trip_monogatari:ability/temporary/entity_cleanup
""")

    # 5.3 Dispatch + Block-Use Adv Fallback (never double-fires!)
    write_text(ab / "on_block_use_dispatch.mcfunction", """
advancement revoke @s only trip_monogatari:event/bending_use_fire
advancement revoke @s only trip_monogatari:event/bending_use_water
advancement revoke @s only trip_monogatari:event/bending_use_air
advancement revoke @s only trip_monogatari:event/bending_use_earth
execute if score @s tm.b_fired_t matches 1.. run return 0
execute if score @s tm.used_bending matches 1.. run return 0
function trip_monogatari:ability/dispatch
""")

    write_text(ab / "dispatch.mcfunction", """
scoreboard players set @s tm.used_bending 0
execute if score @s tm.b_fired_t matches 1.. run return 0
scoreboard players set @s tm.b_fired_t 2

# Torn Spirit Map opens native 26.3 Spirit Journal dialog!
execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:item":"torn_spirit_map"}] run return run dialog show @s trip_monogatari:spirit_journal

# 12 Hotbar Bending Skill Gems
execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"fire_1"}] run return run function trip_monogatari:ability/fire/fire_blast
execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"fire_2"}] run return run function trip_monogatari:ability/fire/flame_wave
execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"fire_3"}] run return run function trip_monogatari:ability/fire/dragons_breath_start
execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"water_1"}] run return run function trip_monogatari:ability/water/water_whip
execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"water_2"}] run return run function trip_monogatari:ability/water/water_shield
execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"water_3"}] run return run function trip_monogatari:ability/water/tidal_push
execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"air_1"}] run return run function trip_monogatari:ability/air/air_shield_start
execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"air_2"}] run return run function trip_monogatari:ability/air/gale_dash
execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"air_3"}] run return run function trip_monogatari:ability/air/repelling_gust
execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"earth_1"}] run return run function trip_monogatari:ability/earth/stone_wall
execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"earth_2"}] run return run function trip_monogatari:ability/earth/seismic_stomp
execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"earth_3"}] run return run function trip_monogatari:ability/earth/boulder_shot
""")

    # 5.4 Validation helpers
    val = ab / "validation"
    write_text(val / "has_element.mcfunction", """
# Input: #req_el tm.b_ok (1=FIRE,2=WATER,3=AIR,4=EARTH) -> Output: #ok tm.b_ok (1/0)
scoreboard players set #ok tm.b_ok 0
execute if score @s tm.elem_id = #req_el tm.b_ok run scoreboard players set #ok tm.b_ok 1
execute if entity @s[tag=tm.admin] run scoreboard players set #ok tm.b_ok 1
execute if score #ok tm.b_ok matches 0 run playsound minecraft:block.note_block.bass player @s ~ ~ ~ 0.6 0.7
execute if score #ok tm.b_ok matches 0 run title @s actionbar {"text":"✦ Bạn chưa liên kết đúng Nguyên Tố cho Ấn Kỹ Năng này!","color":"red"}
execute if score #ok tm.b_ok matches 0 run scoreboard players set @s tm.hud_alert_cd 2
""")

    write_text(val / "cooldown_ready.mcfunction", """
# Input: #req_slot tm.b_ok (1..3) -> Output: #cd_ok tm.b_ok (1/0)
scoreboard players set #cd_ok tm.b_ok 1
scoreboard players set #rem tm.misc 0
execute if score #req_slot tm.b_ok matches 1 run scoreboard players operation #rem tm.misc = @s tm.cd_b1
execute if score #req_slot tm.b_ok matches 2 run scoreboard players operation #rem tm.misc = @s tm.cd_b2
execute if score #req_slot tm.b_ok matches 3 run scoreboard players operation #rem tm.misc = @s tm.cd_b3
execute if score #rem tm.misc matches 1.. run scoreboard players set #cd_ok tm.b_ok 0
execute if score #rem tm.misc matches 1.. run scoreboard players add #rem tm.misc 19
scoreboard players set #c20 tm.misc 20
execute if score #rem tm.misc matches 1.. run scoreboard players operation #rem tm.misc /= #c20 tm.misc
execute if score #cd_ok tm.b_ok matches 0 run playsound minecraft:block.note_block.bass player @s ~ ~ ~ 0.5 0.8
execute if score #cd_ok tm.b_ok matches 0 run title @s actionbar [{"text":"⏳ Đang hồi chiêu: còn ","color":"red"},{"score":{"name":"#rem","objective":"tm.misc"},"color":"gold","bold":true},{"text":"s","color":"red"}]
execute if score #cd_ok tm.b_ok matches 0 run scoreboard players set @s tm.hud_alert_cd 2
""")

    # Non-destructive 6-block radial scan for #trip_monogatari:water_sources (never removes water!)
    water_checks = ["scoreboard players set #water_ok tm.b_ok 0"]
    for dx in (-5, -3, 0, 3, 5):
        for dy in (-2, -1, 0, 1):
            for dz in (-5, -3, 0, 3, 5):
                if dx * dx + dz * dz <= 36:
                    water_checks.append(f"execute if block ~{dx} ~{dy} ~{dz} #trip_monogatari:water_sources run scoreboard players set #water_ok tm.b_ok 1")
    water_checks.extend([
        'execute if score #water_ok tm.b_ok matches 0 run playsound minecraft:block.note_block.bass player @s ~ ~ ~ 0.6 0.8',
        'execute if score #water_ok tm.b_ok matches 0 run title @s actionbar {"text":"💧 Cần đứng gần nguồn nước (sông/hồ/biển/băng trong 6b) — không trừ CD!","color":"aqua"}',
        'execute if score #water_ok tm.b_ok matches 0 run scoreboard players set @s tm.hud_alert_cd 2',
    ])
    write_text(val / "water_source_nearby.mcfunction", "\n".join(water_checks))

    write_text(val / "valid_ground.mcfunction", """
scoreboard players set #ground_ok tm.b_ok 0
execute unless block ~ ~-1 ~ #trip_monogatari:bending_replaceable run scoreboard players set #ground_ok tm.b_ok 1
execute if score #ground_ok tm.b_ok matches 0 run playsound minecraft:block.note_block.bass player @s ~ ~ ~ 0.6 0.75
execute if score #ground_ok tm.b_ok matches 0 run title @s actionbar {"text":"🪨 Cần đứng vững trên mặt đất hợp lệ — không trừ CD!","color":"yellow"}
execute if score #ground_ok tm.b_ok matches 0 run scoreboard players set @s tm.hud_alert_cd 2
""")

    write_text(val / "element_event_modifier.mcfunction", """
# Input: #req_el tm.b_ok (1=FIRE, 2=WATER, 3=AIR, 4=EARTH)
# Output: #el_sealed tm.b_mod (1=blocked), #el_boost tm.b_mod (1=boosted), #el_weak tm.b_mod (1=weakened)
scoreboard players set #el_sealed tm.b_mod 0
scoreboard players set #el_boost tm.b_mod 0
scoreboard players set #el_weak tm.b_mod 0
execute if score #req_el tm.b_ok matches 1 if score #solar_eclipse tm.cel matches 1 run scoreboard players set #el_sealed tm.b_mod 1
execute if score #req_el tm.b_ok matches 1 if score #sozin_comet tm.cel matches 1 run scoreboard players set #el_boost tm.b_mod 1
execute if score #req_el tm.b_ok matches 2 if score #full_moon tm.cel matches 1 run scoreboard players set #el_boost tm.b_mod 1
execute if score #req_el tm.b_ok matches 2 if score #lunar_eclipse tm.cel matches 1 run scoreboard players set #el_weak tm.b_mod 1
execute if score #el_sealed tm.b_mod matches 1 run playsound minecraft:block.fire.extinguish player @s ~ ~ ~ 0.8 0.7
execute if score #el_sealed tm.b_mod matches 1 run title @s actionbar {"text":"🌑 NHẬT THỰC (Solar Eclipse) — Hỏa Thuật đang bị phong ấn!","color":"red","bold":true}
execute if score #el_sealed tm.b_mod matches 1 run scoreboard players set @s tm.hud_alert_cd 2
""")

    # 5.5 FIRE SKILLS (Fire Blast, Flame Wave, Dragon's Breath)
    fire = ab / "fire"
    write_text(fire / "fire_blast.mcfunction", """
scoreboard players set #req_el tm.b_ok 1
function trip_monogatari:ability/validation/has_element
execute if score #ok tm.b_ok matches 0 run return 0
scoreboard players set #req_slot tm.b_ok 1
function trip_monogatari:ability/validation/cooldown_ready
execute if score #cd_ok tm.b_ok matches 0 run return 0
function trip_monogatari:ability/validation/element_event_modifier
execute if score #el_sealed tm.b_mod matches 1 run return 0

scoreboard players set @s tm.cd_b1 120
playsound minecraft:entity.blaze.shoot player @a[distance=..20] ~ ~ ~ 0.9 1.15
execute anchored eyes positioned ^ ^ ^1.0 run summon minecraft:marker ~ ~ ~ {Tags:["tm.bending_proj","tm.proj_fire","smithed.entity"]}
execute as @n[type=minecraft:marker,tag=tm.proj_fire] run tp @s ~ ~ ~ ~ ~
execute as @n[type=minecraft:marker,tag=tm.proj_fire] run scoreboard players set @s tm.proj_ttl 18
execute if score #el_boost tm.b_mod matches 1 as @n[type=minecraft:marker,tag=tm.proj_fire] run scoreboard players set @s tm.proj_ttl 24
execute if score #el_boost tm.b_mod matches 1 as @n[type=minecraft:marker,tag=tm.proj_fire] run tag @s add tm.proj_boosted
execute as @n[type=minecraft:marker,tag=tm.proj_fire] run scoreboard players operation @s tm.pid = @p[distance=..3] tm.pid
""")

    write_text(fire / "flame_wave.mcfunction", """
scoreboard players set #req_el tm.b_ok 1
function trip_monogatari:ability/validation/has_element
execute if score #ok tm.b_ok matches 0 run return 0
scoreboard players set #req_slot tm.b_ok 2
function trip_monogatari:ability/validation/cooldown_ready
execute if score #cd_ok tm.b_ok matches 0 run return 0
function trip_monogatari:ability/validation/valid_ground
execute if score #ground_ok tm.b_ok matches 0 run return 0
function trip_monogatari:ability/validation/element_event_modifier
execute if score #el_sealed tm.b_mod matches 1 run return 0

scoreboard players set @s tm.cd_b2 280
tag @s add tm.caster_tmp
playsound minecraft:item.firecharge.use player @a[distance=..20] ~ ~ ~ 1 0.85
# 6-block fan raycast (stops at solid walls, 1 hit/target via tm.hit_tmp, zero block fire!)
execute anchored eyes positioned ^ ^-0.3 ^1.5 if block ~ ~ ~ #trip_monogatari:bending_replaceable run function trip_monogatari:ability/fire/flame_wave_step
execute anchored eyes positioned ^ ^-0.3 ^3.0 if block ~ ~ ~ #trip_monogatari:bending_replaceable run function trip_monogatari:ability/fire/flame_wave_step
execute anchored eyes positioned ^ ^-0.3 ^4.5 if block ~ ~ ~ #trip_monogatari:bending_replaceable run function trip_monogatari:ability/fire/flame_wave_step
execute anchored eyes positioned ^ ^-0.3 ^6.0 if block ~ ~ ~ #trip_monogatari:bending_replaceable run function trip_monogatari:ability/fire/flame_wave_step
tag @e[type=!minecraft:marker,tag=tm.hit_tmp,distance=..10] remove tm.hit_tmp
tag @s remove tm.caster_tmp
""")
    write_text(fire / "flame_wave_step.mcfunction", """
particle minecraft:flame ~ ~ ~ 1.1 0.35 1.1 0.04 14
execute as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!tm.hit_tmp,tag=!trip_boss,distance=..2.6] run damage @s 7 minecraft:on_fire by @p[tag=tm.caster_tmp]
execute as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!tm.hit_tmp,tag=trip_boss,distance=..2.6] run damage @s 4 minecraft:on_fire by @p[tag=tm.caster_tmp]
execute if score #el_boost tm.b_mod matches 1 as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!tm.hit_tmp,tag=!trip_boss,distance=..2.6] run damage @s 2 minecraft:on_fire by @p[tag=tm.caster_tmp]
tag @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,distance=..2.6] add tm.hit_tmp
""")

    write_text(fire / "dragons_breath_start.mcfunction", """
scoreboard players set #req_el tm.b_ok 1
function trip_monogatari:ability/validation/has_element
execute if score #ok tm.b_ok matches 0 run return 0
scoreboard players set #req_slot tm.b_ok 3
function trip_monogatari:ability/validation/cooldown_ready
execute if score #cd_ok tm.b_ok matches 0 run return 0
function trip_monogatari:ability/validation/element_event_modifier
execute if score #el_sealed tm.b_mod matches 1 run return 0
execute unless predicate trip_monogatari:ability/is_sneaking run title @s actionbar {"text":"🔥 Hãy giữ Sneak + đứng yên để tụ lực Dragon's Breath!","color":"gold"}
execute unless predicate trip_monogatari:ability/is_sneaking run scoreboard players set @s tm.hud_alert_cd 2
execute unless predicate trip_monogatari:ability/is_sneaking run return 0

execute store result score @s tm.b_x run data get entity @s Pos[0] 1
execute store result score @s tm.b_z run data get entity @s Pos[2] 1
scoreboard players set @s tm.b_charge 20
playsound minecraft:entity.ender_dragon.growl player @a[distance=..20] ~ ~ ~ 0.6 1.4
title @s actionbar {"text":"🔥 Đang tụ lực Dragon's Breath... (Đứng yên!)","color":"#FFD45A","bold":true}
scoreboard players set @s tm.hud_alert_cd 2
""")
    write_text(fire / "dragons_breath_tick.mcfunction", """
# Cancel charge cleanly (no full CD penalty) if player stops sneaking or moves!
execute store result score #cx tm.misc run data get entity @s Pos[0] 1
execute store result score #cz tm.misc run data get entity @s Pos[2] 1
scoreboard players set #moved tm.misc 0
execute unless score #cx tm.misc = @s tm.b_x run scoreboard players set #moved tm.misc 1
execute unless score #cz tm.misc = @s tm.b_z run scoreboard players set #moved tm.misc 1
execute unless predicate trip_monogatari:ability/is_sneaking run scoreboard players set #moved tm.misc 1
execute if score #moved tm.misc matches 1 run scoreboard players set @s tm.b_charge 0
execute if score #moved tm.misc matches 1 run title @s actionbar {"text":"🔥 Đã hủy tụ lực Dragon's Breath!","color":"gray"}
execute if score #moved tm.misc matches 1 run return 0

particle minecraft:flame ~ ~1.3 ~ 0.5 0.4 0.5 0.03 6
scoreboard players remove @s tm.b_charge 1
execute if score @s tm.b_charge matches ..0 run function trip_monogatari:ability/fire/dragons_breath_fire
""")
    write_text(fire / "dragons_breath_fire.mcfunction", """
scoreboard players set @s tm.cd_b3 440
tag @s add tm.caster_tmp
playsound minecraft:entity.ender_dragon.shoot player @a[distance=..24] ~ ~ ~ 1 0.9
scoreboard players set #req_el tm.b_ok 1
function trip_monogatari:ability/validation/element_event_modifier
execute anchored eyes positioned ^ ^ ^2.0 run function trip_monogatari:ability/fire/dragons_breath_hit
execute anchored eyes positioned ^ ^ ^4.5 run function trip_monogatari:ability/fire/dragons_breath_hit
execute anchored eyes positioned ^ ^ ^7.0 run function trip_monogatari:ability/fire/dragons_breath_hit
execute anchored eyes positioned ^ ^ ^9.5 run function trip_monogatari:ability/fire/dragons_breath_hit
tag @e[type=!minecraft:marker,tag=tm.hit_tmp,distance=..14] remove tm.hit_tmp
tag @s remove tm.caster_tmp
""")
    write_text(fire / "dragons_breath_hit.mcfunction", """
particle minecraft:flame ~ ~ ~ 0.65 0.65 0.65 0.05 16
particle minecraft:dust{color:[1.0,0.83,0.35],scale:1.4} ~ ~ ~ 0.5 0.5 0.5 0 8
execute as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!tm.hit_tmp,tag=!trip_boss,distance=..2.4] run damage @s 12 minecraft:on_fire by @p[tag=tm.caster_tmp]
execute as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!tm.hit_tmp,tag=trip_boss,distance=..2.4] run damage @s 6 minecraft:on_fire by @p[tag=tm.caster_tmp]
execute if score #el_boost tm.b_mod matches 1 as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!tm.hit_tmp,tag=!trip_boss,distance=..2.4] run damage @s 3 minecraft:on_fire by @p[tag=tm.caster_tmp]
tag @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,distance=..2.4] add tm.hit_tmp
""")

    # 5.6 WATER SKILLS (Water Whip, Water Shield, Tidal Push)
    water = ab / "water"
    write_text(water / "water_whip.mcfunction", """
scoreboard players set #req_el tm.b_ok 2
function trip_monogatari:ability/validation/has_element
execute if score #ok tm.b_ok matches 0 run return 0
scoreboard players set #req_slot tm.b_ok 1
function trip_monogatari:ability/validation/cooldown_ready
execute if score #cd_ok tm.b_ok matches 0 run return 0
function trip_monogatari:ability/validation/water_source_nearby
execute if score #water_ok tm.b_ok matches 0 run return 0
function trip_monogatari:ability/validation/element_event_modifier

scoreboard players set @s tm.cd_b1 200
tag @s add tm.caster_tmp
playsound minecraft:entity.player.splash.high_speed player @a[distance=..20] ~ ~ ~ 0.9 1.3
execute anchored eyes positioned ^ ^ ^2.0 run function trip_monogatari:ability/water/water_whip_step
execute anchored eyes positioned ^ ^ ^4.0 run function trip_monogatari:ability/water/water_whip_step
execute anchored eyes positioned ^ ^ ^6.0 run function trip_monogatari:ability/water/water_whip_step
execute anchored eyes positioned ^ ^ ^8.0 run function trip_monogatari:ability/water/water_whip_step
execute if score #el_boost tm.b_mod matches 1 anchored eyes positioned ^ ^ ^10.0 run function trip_monogatari:ability/water/water_whip_step
tag @e[type=!minecraft:marker,tag=tm.hit_tmp,distance=..14] remove tm.hit_tmp
tag @s remove tm.caster_tmp
""")
    write_text(water / "water_whip_step.mcfunction", """
particle minecraft:splash ~ ~ ~ 0.35 0.35 0.35 0.08 12
particle minecraft:dust{color:[0.44,0.86,0.92],scale:1.1} ~ ~ ~ 0.25 0.25 0.25 0 6
execute unless score #el_weak tm.b_mod matches 1 as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!tm.hit_tmp,tag=!trip_boss,distance=..2.0] run damage @s 7 minecraft:magic by @p[tag=tm.caster_tmp]
execute if score #el_weak tm.b_mod matches 1 as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!tm.hit_tmp,tag=!trip_boss,distance=..2.0] run damage @s 4 minecraft:magic by @p[tag=tm.caster_tmp]
execute as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!tm.hit_tmp,tag=trip_boss,distance=..2.0] run damage @s 4 minecraft:magic by @p[tag=tm.caster_tmp]
execute if score #el_boost tm.b_mod matches 1 as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!tm.hit_tmp,tag=!trip_boss,distance=..2.0] run damage @s 2 minecraft:magic by @p[tag=tm.caster_tmp]
effect give @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!tm.hit_tmp,distance=..2.0] minecraft:slowness 3 1 false
tag @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,distance=..2.0] add tm.hit_tmp
""")

    write_text(water / "water_shield.mcfunction", """
# Always usable even during Lunar Eclipse (Addendum B: keep basic defensive skill!)
scoreboard players set #req_el tm.b_ok 2
function trip_monogatari:ability/validation/has_element
execute if score #ok tm.b_ok matches 0 run return 0
scoreboard players set #req_slot tm.b_ok 2
function trip_monogatari:ability/validation/cooldown_ready
execute if score #cd_ok tm.b_ok matches 0 run return 0
function trip_monogatari:ability/validation/element_event_modifier

scoreboard players set @s tm.cd_b2 400
scoreboard players set @s tm.b_wshield_t 100
execute if score #el_boost tm.b_mod matches 1 run scoreboard players set @s tm.b_wshield_t 120
# Resistance II (40% reduction — finite mitigation, NOT invincible!)
effect give @s minecraft:resistance 5 1 true
playsound minecraft:block.conduit.activate player @a[distance=..16] ~ ~ ~ 0.9 1.25
title @s actionbar {"text":"💧 Water Shield kích hoạt (5s — Giảm sát thương & chặn đạn)","color":"#70DCEB"}
scoreboard players set @s tm.hud_alert_cd 2
""")
    write_text(water / "water_shield_tick.mcfunction", """
scoreboard players remove @s tm.b_wshield_t 1
execute if score #tick tm.clock matches 0 run particle minecraft:bubble_pop ~ ~1.1 ~ 0.9 0.6 0.9 0.03 14
execute if score #tick tm.clock matches 10 run particle minecraft:dust{color:[0.14,0.56,0.71],scale:1.1} ~ ~1.1 ~ 0.9 0.5 0.9 0 12
# Deflect incoming hostile projectiles within 2.5b
kill @e[type=minecraft:arrow,distance=..2.5,nbt={inGround:0b}]
kill @e[type=minecraft:small_fireball,distance=..2.8]
""")

    write_text(water / "tidal_push.mcfunction", """
scoreboard players set #req_el tm.b_ok 2
function trip_monogatari:ability/validation/has_element
execute if score #ok tm.b_ok matches 0 run return 0
scoreboard players set #req_slot tm.b_ok 3
function trip_monogatari:ability/validation/cooldown_ready
execute if score #cd_ok tm.b_ok matches 0 run return 0
function trip_monogatari:ability/validation/element_event_modifier
execute if score #el_weak tm.b_mod matches 1 run title @s actionbar {"text":"🌘 NGUYỆT THỰC (Lunar Eclipse) — Tidal Push đang bị khóa tạm thời!","color":"aqua"}
execute if score #el_weak tm.b_mod matches 1 run scoreboard players set @s tm.hud_alert_cd 2
execute if score #el_weak tm.b_mod matches 1 run return 0
function trip_monogatari:ability/validation/water_source_nearby
execute if score #water_ok tm.b_ok matches 0 run return 0

scoreboard players set @s tm.cd_b3 360
tag @s add tm.caster_tmp
playsound minecraft:entity.dolphin.splash player @a[distance=..20] ~ ~ ~ 1 0.8
particle minecraft:splash ^ ^1 ^3.0 1.8 0.7 1.8 0.12 36
# Push regular mobs away (Bosses resist knockback, stops before arena walls!)
execute anchored eyes positioned ^ ^ ^3.5 as @e[type=!#trip_monogatari:invalid_targets,type=!minecraft:player,tag=!tm.caster_tmp,tag=!trip_boss,distance=..4.2] run damage @s 6 minecraft:magic by @p[tag=tm.caster_tmp]
execute anchored eyes positioned ^ ^ ^3.5 as @e[type=!#trip_monogatari:invalid_targets,type=!minecraft:player,tag=!tm.caster_tmp,tag=!trip_boss,distance=..4.2] at @s facing entity @p[tag=tm.caster_tmp] eyes run execute positioned ^ ^ ^-2.4 if block ~ ~ ~ #trip_monogatari:bending_replaceable run tp @s ~ ~0.2 ~
execute anchored eyes positioned ^ ^ ^3.5 as @e[type=!#trip_monogatari:invalid_targets,tag=trip_boss,distance=..4.2] run damage @s 4 minecraft:magic by @p[tag=tm.caster_tmp]
tag @s remove tm.caster_tmp
""")

    # 5.7 AIR SKILLS (Air Shield, Gale Dash, Repelling Gust)
    air = ab / "air"
    write_text(air / "air_shield_start.mcfunction", """
scoreboard players set #req_el tm.b_ok 3
function trip_monogatari:ability/validation/has_element
execute if score #ok tm.b_ok matches 0 run return 0
scoreboard players set #req_slot tm.b_ok 1
function trip_monogatari:ability/validation/cooldown_ready
execute if score #cd_ok tm.b_ok matches 0 run return 0
execute unless predicate trip_monogatari:ability/is_sneaking run title @s actionbar {"text":"🌪 Hãy giữ Sneak + đứng yên để mở Air Shield!","color":"#B8F5E8"}
execute unless predicate trip_monogatari:ability/is_sneaking run scoreboard players set @s tm.hud_alert_cd 2
execute unless predicate trip_monogatari:ability/is_sneaking run return 0

scoreboard players set @s tm.cd_b1 360
scoreboard players set @s tm.b_shield_t 80
execute store result score @s tm.b_x run data get entity @s Pos[0] 1
execute store result score @s tm.b_z run data get entity @s Pos[2] 1
effect give @s minecraft:resistance 4 1 true
playsound minecraft:entity.breeze.inhale player @a[distance=..18] ~ ~ ~ 0.9 1.2
title @s actionbar {"text":"🌪 Air Shield kích hoạt (Giữ Sneak tại chỗ!)","color":"#E8F0E8"}
scoreboard players set @s tm.hud_alert_cd 2
""")
    write_text(air / "air_shield_tick.mcfunction", """
execute store result score #cx tm.misc run data get entity @s Pos[0] 1
execute store result score #cz tm.misc run data get entity @s Pos[2] 1
scoreboard players set #cancel tm.misc 0
execute unless score #cx tm.misc = @s tm.b_x run scoreboard players set #cancel tm.misc 1
execute unless score #cz tm.misc = @s tm.b_z run scoreboard players set #cancel tm.misc 1
execute unless predicate trip_monogatari:ability/is_sneaking run scoreboard players set #cancel tm.misc 1
execute if score #cancel tm.misc matches 1 run scoreboard players set @s tm.b_shield_t 0
execute if score #cancel tm.misc matches 1 run effect clear @s minecraft:resistance
execute if score #cancel tm.misc matches 1 run title @s actionbar {"text":"🌪 Air Shield đã tắt do rời thế đứng yên.","color":"gray"}
execute if score #cancel tm.misc matches 1 run return 0

scoreboard players remove @s tm.b_shield_t 1
execute if score #tick tm.clock matches 0 run particle minecraft:cloud ~ ~1.1 ~ 1.1 0.6 1.1 0.03 14
execute if score #tick tm.clock matches 10 run particle minecraft:white_ash ~ ~1.2 ~ 1.1 0.6 1.1 0.02 12
kill @e[type=minecraft:arrow,distance=..2.6,nbt={inGround:0b}]
# Gentle wind push on close non-boss mobs
tag @s add tm.caster_tmp
execute as @e[type=!#trip_monogatari:invalid_targets,type=!minecraft:player,tag=!tm.caster_tmp,tag=!trip_boss,distance=..2.6] at @s facing entity @p[tag=tm.caster_tmp] eyes run execute positioned ^ ^ ^-1.2 if block ~ ~ ~ #trip_monogatari:bending_replaceable run tp @s ~ ~0.1 ~
tag @s remove tm.caster_tmp
""")

    write_text(air / "gale_dash.mcfunction", """
scoreboard players set #req_el tm.b_ok 3
function trip_monogatari:ability/validation/has_element
execute if score #ok tm.b_ok matches 0 run return 0
scoreboard players set #req_slot tm.b_ok 2
function trip_monogatari:ability/validation/cooldown_ready
execute if score #cd_ok tm.b_ok matches 0 run return 0

scoreboard players set @s tm.cd_b2 240
playsound minecraft:entity.breeze.wind_burst player @a[distance=..20] ~ ~ ~ 0.9 1.3
particle minecraft:cloud ~ ~0.8 ~ 0.4 0.4 0.4 0.08 18
# Step-by-step raycast dash up to 7b forward — STOPS immediately before any solid block/wall/door!
scoreboard players set @s tm.b_step 7
function trip_monogatari:ability/air/gale_dash_step
effect give @s minecraft:speed 2 1 true
effect give @s minecraft:slow_falling 2 0 true
""")
    write_text(air / "gale_dash_step.mcfunction", """
execute if score @s tm.b_step matches ..0 run return 0
scoreboard players remove @s tm.b_step 1
execute anchored feet positioned ^ ^ ^1.0 if block ~ ~ ~ #trip_monogatari:bending_replaceable if block ~ ~1 ~ #trip_monogatari:bending_replaceable run tp @s ~ ~ ~
execute anchored feet positioned ^ ^ ^1.0 if block ~ ~ ~ #trip_monogatari:bending_replaceable if block ~ ~1 ~ #trip_monogatari:bending_replaceable run particle minecraft:cloud ~ ~0.5 ~ 0.2 0.2 0.2 0.02 3
execute at @s if block ^ ^ ^1.0 #trip_monogatari:bending_replaceable if block ^ ^1 ^1.0 #trip_monogatari:bending_replaceable run function trip_monogatari:ability/air/gale_dash_step
""")

    write_text(air / "repelling_gust.mcfunction", """
scoreboard players set #req_el tm.b_ok 3
function trip_monogatari:ability/validation/has_element
execute if score #ok tm.b_ok matches 0 run return 0
scoreboard players set #req_slot tm.b_ok 3
function trip_monogatari:ability/validation/cooldown_ready
execute if score #cd_ok tm.b_ok matches 0 run return 0

scoreboard players set @s tm.cd_b3 280
tag @s add tm.caster_tmp
playsound minecraft:entity.breeze.wind_burst player @a[distance=..20] ~ ~ ~ 1 1.0
particle minecraft:gust_emitter_small ^ ^1 ^2.5 0.5 0.3 0.5 0 4
particle minecraft:cloud ^ ^1 ^3.0 1.4 0.6 1.4 0.12 24
execute anchored eyes positioned ^ ^ ^3.2 as @e[type=!#trip_monogatari:invalid_targets,type=!minecraft:player,tag=!tm.caster_tmp,tag=!trip_boss,distance=..3.8] run damage @s 5 minecraft:magic by @p[tag=tm.caster_tmp]
execute anchored eyes positioned ^ ^ ^3.2 as @e[type=!#trip_monogatari:invalid_targets,type=!minecraft:player,tag=!tm.caster_tmp,tag=!trip_boss,distance=..3.8] at @s facing entity @p[tag=tm.caster_tmp] eyes run execute positioned ^ ^ ^-2.8 if block ~ ~ ~ #trip_monogatari:bending_replaceable run tp @s ~ ~0.25 ~
execute anchored eyes positioned ^ ^ ^3.2 as @e[type=!#trip_monogatari:invalid_targets,tag=trip_boss,distance=..3.8] run damage @s 3 minecraft:magic by @p[tag=tm.caster_tmp]
tag @s remove tm.caster_tmp
""")

    # 5.8 EARTH SKILLS (Stone Wall, Seismic Stomp, Boulder Shot) — STRICT ALLOWLISTED TEMP BLOCKS!
    earth = ab / "earth"
    build_temp_stone()
    write_text(earth / "stone_wall.mcfunction", """
scoreboard players set #req_el tm.b_ok 4
function trip_monogatari:ability/validation/has_element
execute if score #ok tm.b_ok matches 0 run return 0
scoreboard players set #req_slot tm.b_ok 1
function trip_monogatari:ability/validation/cooldown_ready
execute if score #cd_ok tm.b_ok matches 0 run return 0
function trip_monogatari:ability/validation/valid_ground
execute if score #ground_ok tm.b_ok matches 0 run return 0

scoreboard players set @s tm.cd_b1 400
scoreboard players set #ttl tm.misc 100
playsound minecraft:block.deepslate.place player @a[distance=..20] ~ ~ ~ 1 0.7
particle minecraft:block{block_state:"minecraft:deepslate"} ^ ^0.6 ^3.0 1.5 0.6 0.5 0.1 28
# 5-wide x 3-tall temporary stone wall (5s TTL = 100t, 100% auto-restored!)
execute rotated ~ 0 positioned ^-2 ^0 ^3 run function trip_monogatari:ability/earth/place_temp_stone
execute rotated ~ 0 positioned ^-1 ^0 ^3 run function trip_monogatari:ability/earth/place_temp_stone
execute rotated ~ 0 positioned ^0 ^0 ^3 run function trip_monogatari:ability/earth/place_temp_stone
execute rotated ~ 0 positioned ^1 ^0 ^3 run function trip_monogatari:ability/earth/place_temp_stone
execute rotated ~ 0 positioned ^2 ^0 ^3 run function trip_monogatari:ability/earth/place_temp_stone
execute rotated ~ 0 positioned ^-2 ^1 ^3 run function trip_monogatari:ability/earth/place_temp_stone
execute rotated ~ 0 positioned ^-1 ^1 ^3 run function trip_monogatari:ability/earth/place_temp_stone
execute rotated ~ 0 positioned ^0 ^1 ^3 run function trip_monogatari:ability/earth/place_temp_stone
execute rotated ~ 0 positioned ^1 ^1 ^3 run function trip_monogatari:ability/earth/place_temp_stone
execute rotated ~ 0 positioned ^2 ^1 ^3 run function trip_monogatari:ability/earth/place_temp_stone
execute rotated ~ 0 positioned ^-1 ^2 ^3 run function trip_monogatari:ability/earth/place_temp_stone
execute rotated ~ 0 positioned ^0 ^2 ^3 run function trip_monogatari:ability/earth/place_temp_stone
execute rotated ~ 0 positioned ^1 ^2 ^3 run function trip_monogatari:ability/earth/place_temp_stone
""")

    write_text(earth / "seismic_stomp.mcfunction", """
scoreboard players set #req_el tm.b_ok 4
function trip_monogatari:ability/validation/has_element
execute if score #ok tm.b_ok matches 0 run return 0
scoreboard players set #req_slot tm.b_ok 2
function trip_monogatari:ability/validation/cooldown_ready
execute if score #cd_ok tm.b_ok matches 0 run return 0
function trip_monogatari:ability/validation/valid_ground
execute if score #ground_ok tm.b_ok matches 0 run return 0
execute unless predicate trip_monogatari:ability/is_sneaking run title @s actionbar {"text":"🪨 Hãy giữ Sneak trên mặt đất để dậm Seismic Stomp!","color":"#C9A45B"}
execute unless predicate trip_monogatari:ability/is_sneaking run scoreboard players set @s tm.hud_alert_cd 2
execute unless predicate trip_monogatari:ability/is_sneaking run return 0

scoreboard players set @s tm.cd_b2 320
scoreboard players set #ttl tm.misc 40
tag @s add tm.caster_tmp
playsound minecraft:entity.ravager.roar player @a[distance=..20] ~ ~ ~ 0.7 0.75
execute rotated ~ 0 positioned ^ ^0 ^2.0 run function trip_monogatari:ability/earth/stomp_pillar
execute rotated ~ 0 positioned ^ ^0 ^4.0 run function trip_monogatari:ability/earth/stomp_pillar
execute rotated ~ 0 positioned ^ ^0 ^6.0 run function trip_monogatari:ability/earth/stomp_pillar
execute rotated ~ 0 positioned ^ ^0 ^8.0 run function trip_monogatari:ability/earth/stomp_pillar
tag @e[type=!minecraft:marker,tag=tm.hit_tmp,distance=..12] remove tm.hit_tmp
tag @s remove tm.caster_tmp
""")
    write_text(earth / "stomp_pillar.mcfunction", """
function trip_monogatari:ability/earth/place_temp_stone
execute positioned ~ ~1 ~ run function trip_monogatari:ability/earth/place_temp_stone
particle minecraft:block{block_state:"minecraft:stone"} ~ ~1.2 ~ 0.4 0.5 0.4 0.08 12
execute as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!tm.hit_tmp,tag=!trip_boss,distance=..2.2] run damage @s 8 minecraft:mob_attack by @p[tag=tm.caster_tmp]
execute as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!tm.hit_tmp,tag=trip_boss,distance=..2.2] run damage @s 4 minecraft:mob_attack by @p[tag=tm.caster_tmp]
effect give @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!tm.hit_tmp,distance=..2.2] minecraft:levitation 1 2 true
tag @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,distance=..2.2] add tm.hit_tmp
""")

    write_text(earth / "boulder_shot.mcfunction", """
scoreboard players set #req_el tm.b_ok 4
function trip_monogatari:ability/validation/has_element
execute if score #ok tm.b_ok matches 0 run return 0
scoreboard players set #req_slot tm.b_ok 3
function trip_monogatari:ability/validation/cooldown_ready
execute if score #cd_ok tm.b_ok matches 0 run return 0
function trip_monogatari:ability/validation/valid_ground
execute if score #ground_ok tm.b_ok matches 0 run return 0

scoreboard players set @s tm.cd_b3 200
playsound minecraft:block.stone.break player @a[distance=..20] ~ ~ ~ 1 0.7
# Virtual boulder projectile (ZERO world block digging!)
execute anchored eyes positioned ^ ^ ^1.2 run summon minecraft:marker ~ ~ ~ {Tags:["tm.bending_proj","tm.proj_earth","smithed.entity"]}
execute as @n[type=minecraft:marker,tag=tm.proj_earth] run tp @s ~ ~ ~ ~ ~
execute as @n[type=minecraft:marker,tag=tm.proj_earth] run scoreboard players set @s tm.proj_ttl 18
execute as @n[type=minecraft:marker,tag=tm.proj_earth] run scoreboard players operation @s tm.pid = @p[distance=..3] tm.pid
""")

    # 5.9 Virtual Projectiles + Temporary Block Auto-Restore + Sneaking Predicate
    write_text(ab / "projectile" / "tick.mcfunction", """
scoreboard players remove @s tm.proj_ttl 1
execute if score @s tm.proj_ttl matches ..0 run return run kill @s
# Advance 1.1b along facing vector; stop if hitting solid block
execute positioned ^ ^ ^1.1 unless block ~ ~ ~ #trip_monogatari:bending_replaceable run particle minecraft:smoke ~ ~ ~ 0.3 0.3 0.3 0.04 10
execute positioned ^ ^ ^1.1 unless block ~ ~ ~ #trip_monogatari:bending_replaceable run return run kill @s
tp @s ^ ^ ^1.1

# VFX trail (<= 8 particles/tick)
execute if entity @s[tag=tm.proj_fire] run particle minecraft:flame ~ ~ ~ 0.18 0.18 0.18 0.01 6
execute if entity @s[tag=tm.proj_earth] run particle minecraft:block{block_state:"minecraft:cobblestone"} ~ ~ ~ 0.25 0.25 0.25 0.04 8

# Exclude shooter cleanly by matching tm.pid so sprinting forward never self-hits!
scoreboard players operation #proj_pid tm.misc = @s tm.pid
execute as @a[distance=..4.0] if score @s tm.pid = #proj_pid tm.misc run tag @s add tm.proj_owner_tmp
scoreboard players set #hit tm.misc 0
execute if entity @e[type=!#trip_monogatari:invalid_targets,tag=!tm.proj_owner_tmp,distance=..1.8] run scoreboard players set #hit tm.misc 1
execute if score #hit tm.misc matches 1 if entity @s[tag=tm.proj_fire] as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.proj_owner_tmp,tag=!trip_boss,distance=..2.2] run damage @s 7 minecraft:on_fire
execute if score #hit tm.misc matches 1 if entity @s[tag=tm.proj_fire,tag=tm.proj_boosted] as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.proj_owner_tmp,tag=!trip_boss,distance=..2.2] run damage @s 2 minecraft:on_fire
execute if score #hit tm.misc matches 1 if entity @s[tag=tm.proj_fire] as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.proj_owner_tmp,tag=trip_boss,distance=..2.2] run damage @s 4 minecraft:on_fire
execute if score #hit tm.misc matches 1 if entity @s[tag=tm.proj_earth] as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.proj_owner_tmp,tag=!trip_boss,distance=..2.2] run damage @s 9 minecraft:mob_attack
execute if score #hit tm.misc matches 1 if entity @s[tag=tm.proj_earth] as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.proj_owner_tmp,tag=trip_boss,distance=..2.2] run damage @s 5 minecraft:mob_attack
execute if score #hit tm.misc matches 1 if entity @s[tag=tm.proj_earth] run effect give @e[type=!#trip_monogatari:invalid_targets,tag=!tm.proj_owner_tmp,distance=..2.2] minecraft:slowness 2 1 false
tag @a[tag=tm.proj_owner_tmp] remove tm.proj_owner_tmp
execute if score #hit tm.misc matches 1 run playsound minecraft:entity.generic.explode player @a[distance=..18] ~ ~ ~ 0.5 1.4
execute if score #hit tm.misc matches 1 run kill @s
""")

    write_text(ab / "temporary" / "block_restore.mcfunction", """
scoreboard players remove @s tm.temp_ttl 1
execute if score @s tm.temp_ttl matches 1.. run return 0
# Restore ONLY temporary deepslate back to air (100% safe!)
execute if block ~ ~ ~ minecraft:deepslate run setblock ~ ~ ~ minecraft:air replace
particle minecraft:block{block_state:"minecraft:deepslate"} ~ ~0.5 ~ 0.3 0.3 0.3 0.04 6
kill @s
""")

    write_text(ab / "temporary" / "entity_cleanup.mcfunction", """
scoreboard players remove @s tm.temp_ttl 1
execute if score @s tm.temp_ttl matches 1.. run return 0
kill @s
""")

    # MC 26.3 Predicate for sneaking (zero raw NBT in tick loop!)
    write_json(DP / "predicate" / "ability" / "is_sneaking.json", {
        "type": "minecraft:entity_properties",
        "entity": "this",
        "predicate": {
            "flags": {"is_sneaking": True}
        },
    })


# ==============================================================================
# 6. 4 AVATAR-FAITHFUL CELESTIAL EVENTS (ADDENDUM B)
# ==============================================================================
def build_celestial_events() -> None:
    cel = DP / "function" / "celestial"

    write_text(cel / "init.mcfunction", """
scoreboard objectives add tm.cel dummy
execute unless score #active_event tm.cel matches 0..4 run scoreboard players set #active_event tm.cel 0
execute unless score #solar_eclipse tm.cel matches 0..1 run scoreboard players set #solar_eclipse tm.cel 0
execute unless score #full_moon tm.cel matches 0..1 run scoreboard players set #full_moon tm.cel 0
execute unless score #lunar_eclipse tm.cel matches 0..1 run scoreboard players set #lunar_eclipse tm.cel 0
execute unless score #sozin_comet tm.cel matches 0..1 run scoreboard players set #sozin_comet tm.cel 0
execute unless score #timer_s tm.cel matches 0.. run scoreboard players set #timer_s tm.cel 0
data merge storage trip_monogatari:celestial {"tm.event.solar_eclipse":0b,"tm.event.full_moon":0b,"tm.event.lunar_eclipse":0b,"tm.event.sozin_comet":0b}
""")

    write_text(cel / "tick_1s.mcfunction", """
# Count down active celestial event
execute if score #active_event tm.cel matches 1.. run scoreboard players remove #timer_s tm.cel 1
execute if score #active_event tm.cel matches 1.. if score #timer_s tm.cel matches ..0 run function trip_monogatari:celestial/stop

# Periodic subtle ActionBar reminder every 10s when an event is active
execute if score #tick_5s tm.clock matches 0 if score #solar_eclipse tm.cel matches 1 run title @a[scores={tm.elem_id=1}] actionbar {"text":"🌑 NHẬT THỰC: Hỏa Thuật đang bị phong ấn!","color":"red"}
execute if score #tick_5s tm.clock matches 0 if score #full_moon tm.cel matches 1 run title @a[scores={tm.elem_id=2}] actionbar {"text":"🌕 TRĂNG TRÒN: Thủy Thuật đang được cộng hưởng!","color":"aqua"}
execute if score #tick_5s tm.clock matches 0 if score #lunar_eclipse tm.cel matches 1 run title @a[scores={tm.elem_id=2}] actionbar {"text":"🌘 NGUYỆT THỰC: Thủy Thuật suy yếu (giữ Water Shield)!","color":"dark_aqua"}
execute if score #tick_5s tm.clock matches 0 if score #sozin_comet tm.cel matches 1 run title @a[scores={tm.elem_id=1}] actionbar {"text":"☄ SAO CHỔI SOZIN: Hỏa Thuật bùng cháy mạnh mẽ!","color":"gold"}

# Natural automatic Full Moon check on night of Minecraft moon phase 0 (day % 8 == 0, daytime 13500..22500)
execute if score #active_event tm.cel matches 0 run function trip_monogatari:celestial/check_natural_moon
""")

    write_text(cel / "check_natural_moon.mcfunction", """
execute store result score #daytime tm.misc run time query daytime
execute unless score #daytime tm.misc matches 13500..13600 run return 0
execute store result score #day tm.misc run time query day
scoreboard players set #c8 tm.misc 8
scoreboard players operation #phase tm.misc = #day tm.misc
scoreboard players operation #phase tm.misc %= #c8 tm.misc
execute if score #phase tm.misc matches 0 run function trip_monogatari:celestial/full_moon
""")

    write_text(cel / "stop.mcfunction", """
scoreboard players set #active_event tm.cel 0
scoreboard players set #solar_eclipse tm.cel 0
scoreboard players set #full_moon tm.cel 0
scoreboard players set #lunar_eclipse tm.cel 0
scoreboard players set #sozin_comet tm.cel 0
scoreboard players set #timer_s tm.cel 0
data merge storage trip_monogatari:celestial {"tm.event.solar_eclipse":0b,"tm.event.full_moon":0b,"tm.event.lunar_eclipse":0b,"tm.event.sozin_comet":0b}
tellraw @a [{"text":"[Thiên Văn] ","color":"aqua","bold":true},{"text":"Bầu trời đã trở lại cân bằng — dòng chảy bốn nguyên tố ổn định bình thường.","color":"gray"}]
""")

    write_text(cel / "solar_eclipse.mcfunction", """
function trip_monogatari:celestial/stop
scoreboard players set #active_event tm.cel 1
scoreboard players set #solar_eclipse tm.cel 1
scoreboard players set #timer_s tm.cel 180
data merge storage trip_monogatari:celestial {"tm.event.solar_eclipse":1b}
title @a title {"text":"🌑 NHẬT THỰC (SOLAR ECLIPSE)","color":"dark_red","bold":true}
title @a subtitle {"text":"Hỏa Thuật bị phong ấn trong 3 phút!","color":"red"}
playsound minecraft:ambient.cave player @a ~ ~ ~ 1 0.6
tellraw @a [{"text":"[Thiên Văn] ","color":"red","bold":true},{"text":"Mặt Trăng che khuất Mặt Trời (Day of Black Sun)! Mọi kỹ năng Hỏa tạm thời bị phong ấn trong 180 giây.","color":"yellow"}]
""")

    write_text(cel / "full_moon.mcfunction", """
function trip_monogatari:celestial/stop
scoreboard players set #active_event tm.cel 2
scoreboard players set #full_moon tm.cel 1
scoreboard players set #timer_s tm.cel 300
data merge storage trip_monogatari:celestial {"tm.event.full_moon":1b}
title @a title {"text":"🌕 TRĂNG TRÒN (FULL MOON)","color":"aqua","bold":true}
title @a subtitle {"text":"Nymara cộng hưởng — Thủy Thuật tăng cường (5 phút)!","color":"white"}
playsound minecraft:block.conduit.activate player @a ~ ~ ~ 0.9 1.15
tellraw @a [{"text":"[Thiên Văn] ","color":"aqua","bold":true},{"text":"Ánh Trăng Tròn chiếu rọi! Tầm và hiệu lực của Thủy Thuật được tăng cường trong 300 giây.","color":"white"}]
""")

    write_text(cel / "lunar_eclipse.mcfunction", """
function trip_monogatari:celestial/stop
scoreboard players set #active_event tm.cel 3
scoreboard players set #lunar_eclipse tm.cel 1
scoreboard players set #timer_s tm.cel 180
data merge storage trip_monogatari:celestial {"tm.event.lunar_eclipse":1b}
title @a title {"text":"🌘 NGUYỆT THỰC (LUNAR ECLIPSE)","color":"dark_aqua","bold":true}
title @a subtitle {"text":"Thủy Thuật suy yếu & khóa tạm Tidal Push (3 phút)!","color":"gray"}
playsound minecraft:ambient.cave player @a ~ ~ ~ 1 0.75
tellraw @a [{"text":"[Thiên Văn] ","color":"dark_aqua","bold":true},{"text":"Nguyệt Thực bao phủ bầu trời! Thủy Thuật suy yếu và tạm khóa Tidal Push (vẫn giữ Water Shield) trong 180 giây.","color":"gray"}]
""")

    write_text(cel / "sozin_comet.mcfunction", """
function trip_monogatari:celestial/stop
scoreboard players set #active_event tm.cel 4
scoreboard players set #sozin_comet tm.cel 1
scoreboard players set #timer_s tm.cel 240
data merge storage trip_monogatari:celestial {"tm.event.sozin_comet":1b}
title @a title {"text":"☄ SAO CHỔI SOZIN (SOZIN'S COMET)","color":"gold","bold":true}
title @a subtitle {"text":"Hỏa Thuật tăng cường tầm & uy lực (4 phút)!","color":"yellow"}
playsound minecraft:entity.ender_dragon.growl player @a ~ ~ ~ 0.7 0.85
tellraw @a [{"text":"[Thiên Văn] ","color":"gold","bold":true},{"text":"Sao Chổi Sozin rực sáng trên bầu trời! Kỹ năng Hỏa được cường hóa mạnh mẽ trong 240 giây.","color":"yellow"}]
""")


def main() -> int:
    print("[Wave D1] Building Spirit Realm dimension, biomes, noise_settings & 6 NBT structures...")
    build_worldgen_and_dimension()
    print("[Wave D1] Building 8 Zero-Shader 3D Spirit/Guardian voxel models & 20 16x16 pixel-art icons...")
    build_spirit_3d_models()
    build_20_item_icons()
    print("[Wave D1] Building block tags, 20 loot tables, spirit_journal dialog & event advancements...")
    build_tags_items_dialog_advancements()
    print("[Wave D1] Building Spirit Realm quests, 4x3 Elemental Trials & Heart of Spirits atomic bridge...")
    build_spirit_realm_functions()
    print("[Wave D1] Building 12 Datapack-First Elemental Bending Skills & safe temp-block restore...")
    build_bending_abilities()
    print("[Wave D1] Building 4 Avatar-faithful Celestial Events...")
    build_celestial_events()
    print("[Wave D1] Generation COMPLETE! Ready for dp_lint --target 26.3 and tests/validate.py.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
