#!/usr/bin/env python3
"""
Step 2 Foundation Builder for Trip Monogatari (Paper 26.3):
1. Creates clean workspace structure:
   - datapack/trip_monogatari/
   - resourcepack/trip_monogatari/
   - plugin-config/MythicMobs/{Mobs,Skills,DropTables}/
   - plugin-config/Oraxen/{items,recipes}/
   - plugin-source/
2. Imports all 119 3D melee weapon models & textures from Blades Of Majestica.zip
   into clean trip_monogatari: namespace (bom/) with native 26.3 items/*.json.
3. Extracts ONLY the 4 missing curated asset sets from ServerPack.zip:
   - Visual Enchantments (44 font icons, merged font/default.json with Stellarity,
     lang/en_us.json, enchanted_book.json + 44 models + 48 textures)
   - Ranged / Magic / Trident 3D (11 items + pulling/blocking/tooting states)
   - 3D Shields (3 shields + blocking states)
   - RPG Hats (8 hats) + Fishing Rod textures (16 files)
   Explicitly excludes old melee weapons, meme hats, and OpenGL shaders.
4. Writes inventory/ASSET_MAP_STEP2.md.
"""
from __future__ import annotations

import json
import shutil
import zipfile
from pathlib import Path

ROOT = Path(r"c:\Users\Admin\Downloads\Trip Monogatari")
DP = ROOT / "datapack" / "trip_monogatari"
RP = ROOT / "resourcepack" / "trip_monogatari"
BOM_ZIP = ROOT / "external-packs" / "resourcepacks-26.3" / "Blades Of Majestica.zip"
STELLARITY_RP = ROOT / "external-packs" / "resourcepacks-26.3" / "Stellarity-6.0.1-RP.zip"
SERVERPACK_ZIP = ROOT / "ServerPack.zip"
ASSET_MAP_DOC = ROOT / "inventory" / "ASSET_MAP_STEP2.md"

NS = "trip_monogatari"

# Curated ServerPack.zip subsets to extract (explicitly excluding old melee & meme hats)
SP_RANGED = [
    ("freya_bow", ["freya_bow", "freya_bow_pulling_0", "freya_bow_pulling_1", "freya_bow_pulling_2"], "bow"),
    ("anubis_staff", ["anubis_staff"], "static"),
    ("loki_staff", ["loki_staff"], "static"),
    ("jormungandr_staff", ["jormungandr_staff"], "static"),
    ("ankh_scepter", ["ankh_scepter"], "static"),
    ("osiris_scepter", ["osiris_scepter"], "static"),
    ("magic_staff", ["magic_staff", "magic_staff_blocking"], "using"),
    ("aegir_trident", ["aegir_trident"], "static"),
    ("heimdall_horn", ["heimdall_horn", "heimdall_horn_tooting"], "using"),
    ("cuuvi_fan", ["cuuvi_fan"], "static"),
    ("chimera_whip", ["chimera_whip"], "static"),
]

SP_SHIELDS = [
    ("tyr_shield", ["tyr_shield", "tyr_shield_blocking"]),
    ("medusa_shield", ["medusa_shield", "medusa_shield_blocking"]),
    ("holy_well_shield", ["holy_well_shield", "holy_well_shield_blocking"]),
]

SP_HATS = [
    "witch_hat",
    "swimming_goggles",
    "miner_hat",
    "chef_hat",
    "boss_helmet",
    "demon_horn",
    "halo",
    "straw_hat",
]


def write_json(path: Path, obj: dict | list) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.strip() + "\n", encoding="utf-8")


def build_datapack_core() -> None:
    if DP.exists():
        shutil.rmtree(DP)
    DP.mkdir(parents=True, exist_ok=True)

    # pack.mcmeta (native MC 26.3 format 121)
    write_json(
        DP / "pack.mcmeta",
        {
            "pack": {
                "description": [
                    {"text": "Trip Monogatari", "color": "gold", "bold": True},
                    {"text": " — Core RPG Datapack (26.3)", "color": "gray"},
                ],
                "min_format": [121, 0],
                "max_format": [121, 99],
            }
        },
    )

    # load & tick tags
    write_json(DP / "data/minecraft/tags/function/load.json", {"values": [f"{NS}:init"]})
    write_json(DP / "data/minecraft/tags/function/tick.json", {"values": [f"{NS}:main"]})

    # Smithed-compatible invalid targets tag
    write_json(
        DP / f"data/{NS}/tags/entity_type/invalid_targets.json",
        {
            "replace": False,
            "values": [
                "minecraft:item",
                "minecraft:experience_orb",
                "minecraft:area_effect_cloud",
                "minecraft:marker",
                "minecraft:armor_stand",
                "minecraft:item_frame",
                "minecraft:glow_item_frame",
                "minecraft:painting",
                "minecraft:item_display",
                "minecraft:block_display",
                "minecraft:text_display",
                "minecraft:interaction",
                "minecraft:arrow",
                "minecraft:spectral_arrow",
                "minecraft:trident",
                "minecraft:lightning_bolt",
            ],
        },
    )

    # Custom RPG damage type (for macro damage engine)
    write_json(
        DP / f"data/{NS}/damage_type/rpg_magic.json",
        {
            "exhaustion": 0.1,
            "message_id": "trip_monogatari.rpg_magic",
            "scaling": "when_caused_by_living_non_player",
        },
    )
    write_json(
        DP / f"data/{NS}/damage_type/rpg_pierce.json",
        {
            "exhaustion": 0.1,
            "message_id": "trip_monogatari.rpg_pierce",
            "scaling": "when_caused_by_living_non_player",
        },
    )
    write_json(
        DP / "data/minecraft/tags/damage_type/bypasses_armor.json",
        {"replace": False, "values": [f"{NS}:rpg_pierce"]},
    )

    # init.mcfunction
    write_text(
        DP / f"data/{NS}/function/init.mcfunction",
        f"""
# Trip Monogatari Core Init (MC 26.3)
scoreboard objectives add tm.misc dummy
scoreboard objectives add tm.clock dummy
scoreboard objectives add tm.cfg dummy
scoreboard objectives add tm.dmg dummy
scoreboard objectives add tm.dmg_ap dummy
scoreboard objectives add tm.fld_cd dummy
scoreboard objectives add tm_dialog trigger

# Default configuration (preserve existing user settings across reloads)
execute unless score #fast_leaf_decay tm.cfg matches 0..1 run scoreboard players set #fast_leaf_decay tm.cfg 1
execute unless score #end_remastered tm.cfg matches 0..1 run scoreboard players set #end_remastered tm.cfg 1
execute unless score #sol_carrot tm.cfg matches 0..1 run scoreboard players set #sol_carrot tm.cfg 1
execute unless score #initialized tm.misc matches 1 run scoreboard players set #initialized tm.misc 1

# Enable dialog menu trigger for online players
scoreboard players enable @a tm_dialog
tellraw @a[tag=tm.admin] [{{"text":"[Trip Monogatari] ","color":"gold","bold":true}},{{"text":"Core Datapack 26.3 đã tải thành công!","color":"green"}}]
""",
    )

    # main.mcfunction (3-layer staggered dispatch — zero idle @e scans!)
    write_text(
        DP / f"data/{NS}/function/main.mcfunction",
        f"""
# Global tick counter
scoreboard players add #tick tm.clock 1
execute if score #tick tm.clock matches 20.. run scoreboard players set #tick tm.clock 0

# Modular dispatch
function {NS}:mechanic/main
function {NS}:item/main
function {NS}:entity/main

# Unified single marker loop (all world altars / temporary VFX markers run here)
execute as @e[type=minecraft:marker,tag=tm.marker] at @s run function {NS}:loop/marker/main

# Staggered player clocks
execute as @a at @s run function {NS}:loop/player/main_1t
execute if score #tick tm.clock matches 0 run execute as @a at @s run function {NS}:loop/player/main_1s
""",
    )

    # Modular entry points
    write_text(
        DP / f"data/{NS}/function/item/main.mcfunction",
        """
# Item passive hooks (Steps 3, 5, 6 will register active triggers here; prefer zero-tick enchantments & advancements)
""",
    )
    write_text(
        DP / f"data/{NS}/function/entity/main.mcfunction",
        """
# Entity / Boss helper hooks (Step 4 Summon Altars & Boss event bridges)
""",
    )
    write_text(
        DP / f"data/{NS}/function/mechanic/main.mcfunction",
        f"""
# Dialog trigger handler
execute as @a[scores={{tm_dialog=1..}}] run function {NS}:dialog/handle_trigger
""",
    )
    write_text(
        DP / f"data/{NS}/function/loop/marker/main.mcfunction",
        """
# Unified marker dispatch (Summon Altars, Craft Altars, Fast Leaf Decay sweep markers)
execute if entity @s[tag=tm.fld_anchor] run function trip_monogatari:mechanic/fast_leaf_decay/tick_anchor
""",
    )
    write_text(
        DP / f"data/{NS}/function/loop/player/main_1t.mcfunction",
        """
# 1-tick player handler (keep ultra-light!)
""",
    )
    write_text(
        DP / f"data/{NS}/function/loop/player/main_1s.mcfunction",
        f"""
# 1-second staggered player loop (re-enable trigger + lightweight Fast Leaf Decay nearby sweep)
scoreboard players enable @s tm_dialog
execute if score #fast_leaf_decay tm.cfg matches 1 if score @s tm.fld_cd matches 1.. run scoreboard players remove @s tm.fld_cd 1
execute if score #fast_leaf_decay tm.cfg matches 1 unless score @s tm.fld_cd matches 1.. if items entity @s weapon.mainhand #minecraft:axes run function {NS}:mechanic/fast_leaf_decay/sweep_around
""",
    )

    # Zero-lag Fast Leaf Decay (replaces FastLeafDecay mod cleanly — respects player-placed leaves via persistent=false,distance=7!)
    write_text(
        DP / f"data/{NS}/function/mechanic/fast_leaf_decay/sweep_around.mcfunction",
        f"""
# Only sweeps unanchored naturally decaying leaves (distance=7, persistent=false) around a player holding an axe
scoreboard players set @s tm.fld_cd 2
execute positioned ~-3 ~1 ~-3 run function {NS}:mechanic/fast_leaf_decay/check_column
execute positioned ~0 ~1 ~-3 run function {NS}:mechanic/fast_leaf_decay/check_column
execute positioned ~3 ~1 ~-3 run function {NS}:mechanic/fast_leaf_decay/check_column
execute positioned ~-3 ~1 ~0 run function {NS}:mechanic/fast_leaf_decay/check_column
execute positioned ~0 ~1 ~0 run function {NS}:mechanic/fast_leaf_decay/check_column
execute positioned ~3 ~1 ~0 run function {NS}:mechanic/fast_leaf_decay/check_column
execute positioned ~-3 ~1 ~3 run function {NS}:mechanic/fast_leaf_decay/check_column
execute positioned ~0 ~1 ~3 run function {NS}:mechanic/fast_leaf_decay/check_column
execute positioned ~3 ~1 ~3 run function {NS}:mechanic/fast_leaf_decay/check_column
""",
    )
    write_text(
        DP / f"data/{NS}/function/mechanic/fast_leaf_decay/check_column.mcfunction",
        f"""
execute positioned ~ ~0 ~ if block ~ ~ ~ #minecraft:leaves[distance=7,persistent=false] run setblock ~ ~ ~ minecraft:air destroy
execute positioned ~ ~2 ~ if block ~ ~ ~ #minecraft:leaves[distance=7,persistent=false] run setblock ~ ~ ~ minecraft:air destroy
execute positioned ~ ~4 ~ if block ~ ~ ~ #minecraft:leaves[distance=7,persistent=false] run setblock ~ ~ ~ minecraft:air destroy
execute positioned ~ ~6 ~ if block ~ ~ ~ #minecraft:leaves[distance=7,persistent=false] run setblock ~ ~ ~ minecraft:air destroy
""",
    )
    write_text(
        DP / f"data/{NS}/function/mechanic/fast_leaf_decay/tick_anchor.mcfunction",
        """
# Reserved anchor for targeted tree-felling decay bursts (self-cleans after 40 ticks)
scoreboard players add @s tm.fld_cd 1
execute if score @s tm.fld_cd matches 40.. run kill @s
""",
    )

    # Reusable Macro Custom Damage Engine
    write_text(
        DP / f"data/{NS}/function/damage/apply_macro.mcfunction",
        """
# Call with storage macro: {amount: <float>, type: "trip_monogatari:rpg_magic"}
$damage @s $(amount) $(type)
""",
    )

    # Native 26.3 Dialog Menu (/trigger tm_dialog)
    write_json(
        DP / f"data/{NS}/dialog/main.json",
        {
            "type": "minecraft:multi_action",
            "title": {"text": "Trip Monogatari — Sổ Tay & Cấu Hình", "color": "gold", "bold": True},
            "body": [
                {
                    "type": "minecraft:plain_message",
                    "contents": {
                        "text": "Bảng điều khiển lõi Trip Monogatari (Paper 26.3). Chọn mục bên dưới để bật/tắt tính năng hoặc xem hướng dẫn.",
                        "color": "gray",
                    },
                }
            ],
            "columns": 2,
            "actions": [
                {
                    "label": {"text": "Bật/Tắt Rụng Lá Nhanh", "color": "green"},
                    "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 10"},
                },
                {
                    "label": {"text": "Xem Trạng Thái Hệ Thống", "color": "aqua"},
                    "action": {"type": "minecraft:run_command", "command": "trigger tm_dialog set 20"},
                },
            ],
        },
    )
    write_text(
        DP / f"data/{NS}/function/dialog/handle_trigger.mcfunction",
        f"""
execute if score @s tm_dialog matches 1 run dialog show @s {NS}:main
execute if score @s tm_dialog matches 10 run function {NS}:dialog/toggle_fast_leaf_decay
execute if score @s tm_dialog matches 20 run function {NS}:dialog/show_status
scoreboard players set @s tm_dialog 0
scoreboard players enable @s tm_dialog
""",
    )
    write_text(
        DP / f"data/{NS}/function/dialog/toggle_fast_leaf_decay.mcfunction",
        """
execute store result score #tmp tm.misc run scoreboard players get #fast_leaf_decay tm.cfg
execute if score #tmp tm.misc matches 1 run scoreboard players set #fast_leaf_decay tm.cfg 0
execute if score #tmp tm.misc matches 0 run scoreboard players set #fast_leaf_decay tm.cfg 1
execute if score #fast_leaf_decay tm.cfg matches 1 run tellraw @s [{"text":"[Trip Monogatari] ","color":"gold"},{"text":"Rụng Lá Nhanh: BẬT","color":"green"}]
execute if score #fast_leaf_decay tm.cfg matches 0 run tellraw @s [{"text":"[Trip Monogatari] ","color":"gold"},{"text":"Rụng Lá Nhanh: TẮT","color":"red"}]
""",
    )
    write_text(
        DP / f"data/{NS}/function/dialog/show_status.mcfunction",
        """
tellraw @s [{"text":"=== Trip Monogatari Core 26.3 ===","color":"gold","bold":true}]
execute if score #fast_leaf_decay tm.cfg matches 1 run tellraw @s [{"text":" • Rụng Lá Nhanh: ","color":"gray"},{"text":"BẬT","color":"green"}]
execute if score #fast_leaf_decay tm.cfg matches 0 run tellraw @s [{"text":" • Rụng Lá Nhanh: ","color":"gray"},{"text":"TẮT","color":"red"}]
execute if score #end_remastered tm.cfg matches 1 run tellraw @s [{"text":" • 12 Mắt Ender: ","color":"gray"},{"text":"Sẵn sàng (Bước 3)","color":"yellow"}]
execute if score #sol_carrot tm.cfg matches 1 run tellraw @s [{"text":" • Ăn Đa Dạng (SOL): ","color":"gray"},{"text":"Sẵn sàng (Bước 6)","color":"yellow"}]
""",
    )

    # Clean uninstall command
    write_text(
        DP / f"data/{NS}/function/_cmd/uninstall.mcfunction",
        """
scoreboard objectives remove tm.misc
scoreboard objectives remove tm.clock
scoreboard objectives remove tm.cfg
scoreboard objectives remove tm.dmg
scoreboard objectives remove tm.dmg_ap
scoreboard objectives remove tm.fld_cd
scoreboard objectives remove tm_dialog
kill @e[type=minecraft:marker,tag=tm.marker]
tellraw @s [{"text":"[Trip Monogatari] ","color":"gold"},{"text":"Đã gỡ bỏ sạch dữ liệu lõi.","color":"yellow"}]
""",
    )


def rewrite_model_refs(model_obj: dict, tex_map: dict[str, str], parent_map: dict[str, str]) -> dict:
    """Rewrite texture and parent references inside a Minecraft item model JSON."""
    out = dict(model_obj)
    if "parent" in out and isinstance(out["parent"], str):
        p = out["parent"]
        p_norm = p if ":" in p else f"minecraft:{p}"
        if p_norm in parent_map:
            out["parent"] = parent_map[p_norm]
        elif p in parent_map:
            out["parent"] = parent_map[p]
    if "textures" in out and isinstance(out["textures"], dict):
        new_tex = {}
        for k, v in out["textures"].items():
            if isinstance(v, str) and not v.startswith("#"):
                v_norm = v if ":" in v else f"minecraft:{v}"
                if v_norm in tex_map:
                    new_tex[k] = tex_map[v_norm]
                elif v in tex_map:
                    new_tex[k] = tex_map[v]
                else:
                    new_tex[k] = v
            else:
                new_tex[k] = v
        out["textures"] = new_tex
    return out


def build_resourcepack_core() -> dict:
    if RP.exists():
        shutil.rmtree(RP)
    RP.mkdir(parents=True, exist_ok=True)

    # pack.mcmeta (native MC 26.3 RP format 97.1, 100% shader-free!)
    write_json(
        RP / "pack.mcmeta",
        {
            "pack": {
                "pack_format": 97,
                "min_format": [97, 0],
                "max_format": [97, 99],
                "description": [
                    {"text": "Trip Monogatari", "color": "gold", "bold": True},
                    {"text": " — Unified RPG Resource Pack (26.3)", "color": "gray"},
                ],
            }
        },
    )

    stats = {
        "bom_models": [],
        "bom_textures": 0,
        "sp_ranged": [],
        "sp_shields": [],
        "sp_hats": [],
        "sp_rods": 0,
        "sp_enchant_fonts": 0,
        "sp_enchant_books": 0,
    }

    # --- A. Import ALL 119 3D Melee Weapons from Blades Of Majestica.zip into trip_monogatari:bom/* ---
    with zipfile.ZipFile(BOM_ZIP) as zb:
        bnames = [n for n in zb.namelist() if not n.endswith("/")]
        tex_map: dict[str, str] = {}
        parent_map: dict[str, str] = {}

        # Copy all textures (+ .mcmeta) under assets/trip_monogatari/textures/item/bom/
        for n in bnames:
            if n.startswith("assets/minecraft/textures/"):
                rel = n[len("assets/minecraft/textures/"):]
                # Normalize under item/bom/...
                if rel.startswith("item/"):
                    sub = rel[len("item/"):]
                else:
                    sub = rel
                dst = RP / f"assets/{NS}/textures/item/bom/{sub}"
                dst.parent.mkdir(parents=True, exist_ok=True)
                dst.write_bytes(zb.read(n))
                if n.endswith(".png"):
                    stats["bom_textures"] += 1
                    old_ref = "minecraft:" + rel[:-4]
                    new_ref = f"{NS}:item/bom/{sub[:-4]}"
                    tex_map[old_ref] = new_ref
                    tex_map[rel[:-4]] = new_ref

        # Build parent map for any BoM models that reference other BoM models
        bom_model_paths = [n for n in bnames if n.startswith("assets/minecraft/models/item/") and n.endswith(".json")]
        for n in bom_model_paths:
            rel = n[len("assets/minecraft/models/item/"):-5]
            parent_map[f"minecraft:item/{rel}"] = f"{NS}:item/bom/{rel}"
            parent_map[f"item/{rel}"] = f"{NS}:item/bom/{rel}"

        # Rewrite & write all 119 BoM models + native 26.3 item definitions
        for n in sorted(bom_model_paths):
            rel = n[len("assets/minecraft/models/item/"):-5]
            raw = json.loads(zb.read(n).decode("utf-8-sig"))
            rewritten = rewrite_model_refs(raw, tex_map, parent_map)
            write_json(RP / f"assets/{NS}/models/item/bom/{rel}.json", rewritten)
            # Generate direct item_model definition: trip_monogatari:weapon/<rel>
            write_json(
                RP / f"assets/{NS}/items/weapon/{rel}.json",
                {
                    "model": {
                        "type": "minecraft:model",
                        "model": f"{NS}:item/bom/{rel}",
                    }
                },
            )
            stats["bom_models"].append(rel)

    # --- B. Extract ONLY the 4 missing curated asset sets from ServerPack.zip ---
    with zipfile.ZipFile(SERVERPACK_ZIP) as zsp, zipfile.ZipFile(STELLARITY_RP) as zst:
        sp_names = set(zsp.namelist())

        # Helper: recursively copy model + referenced textures/parents from ServerPack.zip into trip_monogatari:
        copied_sp_models: dict[str, str] = {}

        def migrate_sp_model(model_name: str, category: str) -> str:
            """Migrate assets/minecraft/models/item/custom/<model_name>.json -> assets/trip_monogatari/models/item/<category>/<model_name>.json"""
            src_key = f"assets/minecraft/models/item/custom/{model_name}.json"
            if src_key not in sp_names:
                raise FileNotFoundError(f"Missing in ServerPack.zip: {src_key}")
            target_ref = f"{NS}:item/{category}/{model_name}"
            if src_key in copied_sp_models:
                return copied_sp_models[src_key]
            copied_sp_models[src_key] = target_ref

            data = json.loads(zsp.read(src_key).decode("utf-8-sig"))
            local_parent_map: dict[str, str] = {}
            local_tex_map: dict[str, str] = {}

            # Check parent model (if custom)
            parent = data.get("parent")
            if isinstance(parent, str):
                p_clean = parent.replace("minecraft:", "")
                if p_clean.startswith("item/custom/"):
                    p_name = p_clean[len("item/custom/"):]
                    p_ref = migrate_sp_model(p_name, category)
                    local_parent_map[parent] = p_ref
                    local_parent_map[f"minecraft:{p_clean}"] = p_ref

            # Copy all referenced custom textures (+ .mcmeta)
            for tkey, tref in (data.get("textures") or {}).items():
                if not isinstance(tref, str) or tref.startswith("#"):
                    continue
                t_clean = tref.replace("minecraft:", "")
                png_zip = f"assets/minecraft/textures/{t_clean}.png"
                if png_zip in sp_names:
                    # Copy under trip_monogatari/textures/item/<category>/<basename>.png (preserving subdir if needed)
                    rel_t = t_clean.replace("item/custom/", "").replace("blockbench/", "bb_")
                    if rel_t.startswith("item/"):
                        rel_t = rel_t[len("item/"):]
                    dst_png = RP / f"assets/{NS}/textures/item/{category}/{rel_t}.png"
                    dst_png.parent.mkdir(parents=True, exist_ok=True)
                    dst_png.write_bytes(zsp.read(png_zip))
                    mcmeta_zip = png_zip + ".mcmeta"
                    if mcmeta_zip in sp_names:
                        dst_png.with_suffix(".png.mcmeta").write_bytes(zsp.read(mcmeta_zip))
                    new_tref = f"{NS}:item/{category}/{rel_t}"
                    local_tex_map[tref] = new_tref
                    local_tex_map[f"minecraft:{t_clean}"] = new_tref

            rewritten = rewrite_model_refs(data, local_tex_map, local_parent_map)
            write_json(RP / f"assets/{NS}/models/item/{category}/{model_name}.json", rewritten)
            return target_ref

        # Set 2: Ranged / Magic / Trident 3D
        for item_id, variants, kind in SP_RANGED:
            refs = [migrate_sp_model(v, "ranged") for v in variants]
            if kind == "bow":
                item_def = {
                    "model": {
                        "type": "minecraft:condition",
                        "property": "minecraft:using_item",
                        "on_false": {"type": "minecraft:model", "model": refs[0]},
                        "on_true": {
                            "type": "minecraft:range_dispatch",
                            "property": "minecraft:use_duration",
                            "scale": 0.05,
                            "fallback": {"type": "minecraft:model", "model": refs[1]},
                            "entries": [
                                {"threshold": 0.65, "model": {"type": "minecraft:model", "model": refs[2]}},
                                {"threshold": 0.90, "model": {"type": "minecraft:model", "model": refs[3]}},
                            ],
                        },
                    }
                }
            elif kind == "using":
                item_def = {
                    "model": {
                        "type": "minecraft:condition",
                        "property": "minecraft:using_item",
                        "on_false": {"type": "minecraft:model", "model": refs[0]},
                        "on_true": {"type": "minecraft:model", "model": refs[1]},
                    }
                }
            else:
                item_def = {"model": {"type": "minecraft:model", "model": refs[0]}}
            write_json(RP / f"assets/{NS}/items/ranged/{item_id}.json", item_def)
            stats["sp_ranged"].append(item_id)

        # Set 3: 3D Shields
        for item_id, variants in SP_SHIELDS:
            refs = [migrate_sp_model(v, "shield") for v in variants]
            write_json(
                RP / f"assets/{NS}/items/shield/{item_id}.json",
                {
                    "model": {
                        "type": "minecraft:condition",
                        "property": "minecraft:using_item",
                        "on_false": {"type": "minecraft:model", "model": refs[0]},
                        "on_true": {"type": "minecraft:model", "model": refs[1]},
                    }
                },
            )
            stats["sp_shields"].append(item_id)

        # Set 4A: Curated RPG Hats
        for hat_id in SP_HATS:
            ref = migrate_sp_model(hat_id, "hat")
            write_json(
                RP / f"assets/{NS}/items/hat/{hat_id}.json",
                {"model": {"type": "minecraft:model", "model": ref}},
            )
            stats["sp_hats"].append(hat_id)

        # Set 4B: Fishing Rod Textures (for Step 6 Aquaculture / Nether Lava Fishing)
        for n in sorted(sp_names):
            if n.startswith("assets/minecraft/textures/item/rods/") and not n.endswith("/"):
                rel = n[len("assets/minecraft/textures/item/rods/"):]
                dst = RP / f"assets/{NS}/textures/item/rods/{rel}"
                dst.parent.mkdir(parents=True, exist_ok=True)
                dst.write_bytes(zsp.read(n))
                if n.endswith(".png"):
                    stats["sp_rods"] += 1

        # Set 1: Visual Enchantments (44 font icons + merged font/default.json + lang + Enchanted Books)
        for n in sorted(sp_names):
            if n.startswith("assets/minecraft/textures/font/") and not n.endswith("/"):
                dst = RP / n
                dst.parent.mkdir(parents=True, exist_ok=True)
                dst.write_bytes(zsp.read(n))
                if n.endswith(".png"):
                    stats["sp_enchant_fonts"] += 1
            elif n.startswith("assets/minecraft/textures/item/enchanted_books/") and not n.endswith("/"):
                dst = RP / n
                dst.parent.mkdir(parents=True, exist_ok=True)
                dst.write_bytes(zsp.read(n))
                if n.endswith(".png"):
                    stats["sp_enchant_books"] += 1
            elif n.startswith("assets/minecraft/models/item/enchanted_book/") and not n.endswith("/"):
                dst = RP / n
                dst.parent.mkdir(parents=True, exist_ok=True)
                dst.write_bytes(zsp.read(n))

        # Copy enchanted_book.json & lang/en_us.json (enchantment icon labels)
        for exact in ("assets/minecraft/items/enchanted_book.json", "assets/minecraft/lang/en_us.json"):
            if exact in sp_names:
                dst = RP / exact
                dst.parent.mkdir(parents=True, exist_ok=True)
                dst.write_bytes(zsp.read(exact))

        # Merge assets/minecraft/font/default.json cleanly: Stellarity providers + ServerPack enchant icon providers
        st_font = json.loads(zst.read("assets/minecraft/font/default.json").decode("utf-8-sig"))
        sp_font = json.loads(zsp.read("assets/minecraft/font/default.json").decode("utf-8-sig"))
        merged_providers = list(st_font.get("providers", [])) + list(sp_font.get("providers", []))
        write_json(RP / "assets/minecraft/font/default.json", {"providers": merged_providers})

    # Clean plugin-config & plugin-source directories ready for Steps 3–7
    for sub in [
        ROOT / "plugin-config/MythicMobs/Mobs",
        ROOT / "plugin-config/MythicMobs/Skills",
        ROOT / "plugin-config/MythicMobs/DropTables",
        ROOT / "plugin-config/Oraxen/items",
        ROOT / "plugin-config/Oraxen/recipes",
        ROOT / "plugin-source",
    ]:
        sub.mkdir(parents=True, exist_ok=True)

    # Write clean Asset Map catalog
    lines = [
        "# BƯỚC 2 — DANH MỤC TÀI NGUYÊN ĐÃ TRÍCH LỌC & KHUNG DỰ ÁN (PAPER 26.3)",
        "",
        f"> **Datapack lõi:** `datapack/trip_monogatari/` (MC 26.3 format `121`, tích hợp sẵn **Fast Leaf Decay 0-lag**, Macro Damage Engine, Menu `dialog` 26.3 `/trigger tm_dialog`)  ",
        f"> **Resource Pack lõi:** `resourcepack/trip_monogatari/` (MC 26.3 format `97.1`, **0 shader OpenGL cũ**, gộp sạch `font/default.json` với `Stellarity`)",
        "",
        "## 1. Vũ khí Cận chiến 3D từ `Blades Of Majestica` (`trip_monogatari:weapon/<id>`)",
        f"- **Tổng cộng:** **{len(stats['bom_models'])} mẫu vũ khí 3D** ({stats['bom_textures']} texture PNG) — cô lập hoàn toàn trong namespace `trip_monogatari:weapon/*` (người chơi không thể dùng đe đổi tên để gian lận hình vũ khí Boss!).",
        f"- Danh sách rút gọn: `{', '.join(stats['bom_models'][:24])}` … *(tổng {len(stats['bom_models'])} mẫu)*.",
        "",
        "## 2. 4 Mảng đã trích lọc sạch từ `ServerPack.zip` (đã loại bỏ vũ khí cũ & mũ meme)",
        f"- **Vũ khí tầm xa / Trượng phép / Đinh ba (`trip_monogatari:ranged/*` — {len(stats['sp_ranged'])} mẫu):** `{'`, `'.join(stats['sp_ranged'])}`",
        f"- **Khiên 3D có tư thế đỡ (`trip_monogatari:shield/*` — {len(stats['sp_shields'])} mẫu):** `{'`, `'.join(stats['sp_shields'])}`",
        f"- **Mũ RPG chọn lọc (`trip_monogatari:hat/*` — {len(stats['sp_hats'])} mẫu):** `{'`, `'.join(stats['sp_hats'])}`",
        f"- **Visual Enchantments & Câu cá:** **{stats['sp_enchant_fonts']} icon Enchantment** trong tooltip (gộp sạch `font/default.json` với Stellarity), **{stats['sp_enchant_books']} texture sách phù phép** (`enchanted_book.json`), và **{stats['sp_rods']} texture cần câu** (`textures/item/rods/`) sẵn cho Bước 6.",
    ]
    ASSET_MAP_DOC.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return stats


def main() -> int:
    build_datapack_core()
    stats = build_resourcepack_core()
    print(
        f"[OK] Step 2 Foundation built: {len(stats['bom_models'])} BoM weapons, "
        f"{len(stats['sp_ranged'])} ranged/magic, {len(stats['sp_shields'])} shields, "
        f"{len(stats['sp_hats'])} RPG hats, {stats['sp_enchant_fonts']} enchant icons, "
        f"{stats['sp_enchant_books']} book textures, {stats['sp_rods']} rod textures."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
