#!/usr/bin/env python3
"""
Trip Monogatari — Warden / Hell / Quartz Equipment System Builder (Paper 26.3 · Zero-Shader)
Implements `TRIP_MONOGATARI_WARDEN_HELL_QUARTZ_EQUIPMENT_DESIGN.md` with user rules:
  - 3 Smithing Templates (`echo`, `wither`, `prismatic`) CANNOT be crafted from scratch:
    ONLY discovered from thematic structures/encounters, and duplicated via 7 Diamonds + Catalyst + Template -> 2 Templates.
  - 3 Upgrade Cores (`echo_core`, `wither_core`, `prismatic_core`).
  - 3 Full 4-Piece Netherite Upgrade Armor Sets (`warden`, `hell`, `quartz`) with native MC 26.3
    `equipment/*.json` (Zero-OptiFine, Zero-Shader, exact 20 Defense / 12 Toughness / 40% KB Res).
  - 11 Branch Weapons & Tools (`echo_greatsword`, `sonic_hammer`, `sculk_pickaxe`,
    `witherblade`, `soul_reaper`, `infernal_axe`, `hell_pickaxe`,
    `prismatic_sword`, `crystal_rapier`, `quartz_bow`, `prism_pickaxe`).
  - Zero-conflict discovery advancements (`player_generates_container_loot` & `player_killed_entity`)
    + Codex Guide Book (`whq_codex`).
  - Zero edits to Stellarity's 4 sets (Chorus Champion, Floral, Hallowed, Shulker).
"""
from __future__ import annotations

import io
import json
import zipfile
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
PACKS = ROOT / "external-packs" / "resourcepacks-26.3"
RP = ROOT / "resourcepack" / "trip_monogatari" / "assets" / "trip_monogatari"
DP = ROOT / "datapack" / "trip_monogatari" / "data" / "trip_monogatari"
NS = "trip_monogatari"


def write_json(path: Path, data: dict | list) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def write_text(path: Path, lines: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def read_zip_png(zp: zipfile.ZipFile, member: str) -> Image.Image:
    im = Image.open(io.BytesIO(zp.read(member))).convert("RGBA")
    im.load()
    return im


def bake_emissive(base: Image.Image, emissive: Image.Image | None) -> Image.Image:
    """Alpha-composite OptiFine `_e.png` emissive highlights cleanly into base RGBA for Zero-Shader Vanilla."""
    if emissive is None:
        return base
    out = base.copy()
    if emissive.size != out.size:
        emissive = emissive.resize(out.size, Image.NEAREST)
    out.alpha_composite(emissive)
    return out


def paint_grid_16(rows: list[str], palette: dict[str, tuple[int, int, int, int]]) -> Image.Image:
    assert len(rows) == 16 and all(len(r) == 16 for r in rows), "Sprite must be 16x16"
    im = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    px = im.load()
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch in palette:
                px[x, y] = palette[ch]
    return im


def generate_custom_sprites() -> None:
    tex_dir = RP / "textures" / "item" / "whq"
    tex_dir.mkdir(parents=True, exist_ok=True)

    # 1. Echo Smithing Template — standing diamond/sensor tablet, 2 top Sculk horns, spear bottom, cyan Echo teardrop core
    echo_tpl = paint_grid_16([
        "....OO....OO....",
        "...OCOO..OOCO...",
        "...ODDOOOODDO...",
        "....OODDDDOO....",
        "...ODDDCCDDDO...",
        "..ODDDCBBCddDO..".replace("d", "D"),
        ".OODDCBBBBCDDOO.",
        ".OCDDCBLWBCDDCO.",
        ".OODDCBBBBCDDOO.",
        "..ODDDCBBCDDDO..",
        "...ODDDCCDDDO...",
        "....ODDDDDDO....",
        ".....ODCDDO.....",
        "......ODDO......",
        ".......OO.......",
        "................",
    ], {
        "O": (9, 20, 26, 255),
        "D": (16, 46, 58, 255),
        "C": (22, 128, 146, 255),
        "B": (41, 223, 235, 255),
        "L": (146, 252, 255, 255),
        "W": (235, 255, 255, 255),
    })
    echo_tpl.save(tex_dir / "echo_smithing_template.png")

    # 2. Wither Smithing Template — 3-peaked Wither skull tablet, rib sides, corroded tip, dark purple + Soul Fire core
    wither_tpl = paint_grid_16([
        "..OO...OO...OO..",
        ".OAAO.OAAO.OAAO.",
        ".OAAOOOAAOOOAAO.",
        "..OAAAAAAAAAO...",
        ".OOAADDGGDDAAOO.",
        "OAAADPPPPPDDAAAO",
        ".OOADPPFFPPDAOO.",
        "..OADPPSSPPDAO..",
        ".OOADPPFFPPDAOO.",
        "OAAADPPPPPDDAAAO",
        ".OOAADDDDDDAAOO.",
        "...OAAADDAAAO...",
        "....OAAADAAO....",
        ".....OAAAAO.....",
        "......OAAO......",
        ".......OO.......",
    ], {
        "O": (15, 12, 18, 255),
        "A": (42, 37, 48, 255),
        "D": (72, 64, 82, 255),
        "G": (118, 108, 130, 255),
        "P": (108, 38, 168, 255),
        "F": (245, 132, 34, 255),
        "S": (92, 235, 245, 255),
    })
    wither_tpl.save(tex_dir / "wither_smithing_template.png")

    # 3. Prismatic Smithing Template — hexagonal crystal tablet, silver/white edges, symmetric prism wings, ivory+amethyst core
    prismatic_tpl = paint_grid_16([
        "......OOOO......",
        ".....OSSSSO.....",
        "....OSWWWWSo....".replace("o", "O"),
        "...OSWWPPWWSO...",
        "..OOSWPLLPWSOO..",
        ".OSSOQWPLWQOSSO.",
        ".OSQSWWLLWWSQSO.",
        ".OSQSWLWWLWSQSO.",
        ".OSQSWWLLWWSQSO.",
        ".OSSOQWPLWQOSSO.",
        "..OOSWPLLPWSOO..",
        "...OSWWPPWWSO...",
        "....OSWWWWSo....".replace("o", "O"),
        ".....OSSSSO.....",
        "......OOOO......",
        "................",
    ], {
        "O": (72, 66, 92, 255),
        "S": (168, 174, 194, 255),
        "Q": (222, 224, 236, 255),
        "W": (250, 246, 242, 255),
        "P": (146, 78, 214, 255),
        "L": (212, 148, 255, 255),
    })
    prismatic_tpl.save(tex_dir / "prismatic_smithing_template.png")

    # 4. Echo Core — glowing Sculk resonant heart
    echo_core = paint_grid_16([
        "................",
        "......OOOO......",
        "....OODCCDOO....",
        "...ODDCBBCDDO...",
        "..ODDCBLLBCDDO..",
        "..ODCBLWWLBCDO..",
        ".ODCBLWWWWLBCDO.",
        ".ODCBLWWWWLBCDO.",
        ".ODCBLWWWWLBCDO.",
        "..ODCBLWWLBCDO..",
        "..ODDCBLLBCDDO..",
        "...ODDCBBCDDO...",
        "....OODCCDOO....",
        "......OOOO......",
        "................",
        "................",
    ], {
        "O": (7, 18, 24, 255),
        "D": (14, 44, 56, 255),
        "C": (20, 128, 148, 255),
        "B": (46, 226, 238, 255),
        "L": (152, 252, 255, 255),
        "W": (240, 255, 255, 255),
    })
    echo_core.save(tex_dir / "echo_core.png")

    # 5. Wither Core — charred soul-flame orb
    wither_core = paint_grid_16([
        "................",
        ".....OOOOOO.....",
        "...OOAADAAAO....",
        "..OADPPPPPDAO...",
        "..ODPPFFFFPDO...",
        ".OADPFSSSSFPDO..",
        ".ODPFSWWWWFSPO..",
        ".ODPFSWWWWFSPO..",
        ".OADPFSSSSFPDO..",
        "..ODPPFFFFPDO...",
        "..OADPPPPPDAO...",
        "...OOAADAAAO....",
        ".....OOOOOO.....",
        "................",
        "................",
        "................",
    ], {
        "O": (16, 12, 20, 255),
        "A": (46, 40, 54, 255),
        "D": (82, 72, 94, 255),
        "P": (122, 42, 188, 255),
        "F": (248, 124, 34, 255),
        "S": (86, 228, 242, 255),
        "W": (235, 252, 255, 255),
    })
    wither_core.save(tex_dir / "wither_core.png")

    # 6. Prismatic Core — faceted Quartz + Amethyst crystal core
    prismatic_core = paint_grid_16([
        "................",
        ".......OO.......",
        "......OQQO......",
        ".....OQWWQO.....",
        "....OQWLLWQO....",
        "...OQWLPPLWQO...",
        "..OQWLPWWPLWQO..",
        "..OWLLWWWWLLWO..",
        "..OQWLPWWPLWQO..",
        "...OQWLPPLWQO...",
        "....OQWLLWQO....",
        ".....OQWWQO.....",
        "......OQQO......",
        ".......OO.......",
        "................",
        "................",
    ], {
        "O": (76, 68, 98, 255),
        "Q": (196, 200, 218, 255),
        "W": (252, 248, 246, 255),
        "P": (148, 72, 224, 255),
        "L": (222, 158, 255, 255),
    })
    prismatic_core.save(tex_dir / "prismatic_core.png")

    # 7. Crystal Rapier — sleek fencing blade matching Quartz palette
    crystal_rapier = paint_grid_16([
        "..............OW",
        ".............OWW",
        "............OWLO",
        "...........OWLO.",
        "..........OWPO..",
        ".........OWLO...",
        "........OWWO....",
        ".......OWLO.....",
        "......OWPO......",
        "....OOSWO.......",
        "...OSPPWO.......",
        "..OSSPPSO.......",
        "..O..SPO........",
        ".O..OSSO........",
        "OO.OO...........",
        "O...............",
    ], {
        "O": (70, 62, 92, 255),
        "S": (176, 182, 202, 255),
        "W": (250, 246, 242, 255),
        "P": (152, 78, 222, 255),
        "L": (220, 160, 255, 255),
    })
    crystal_rapier.save(tex_dir / "crystal_rapier.png")


def extract_modrinth_pack_textures() -> None:
    tex_item = RP / "textures" / "item" / "whq"
    tex_hum = RP / "textures" / "entity" / "equipment" / "humanoid"
    tex_leg = RP / "textures" / "entity" / "equipment" / "humanoid_leggings"
    for d in (tex_item, tex_hum, tex_leg):
        d.mkdir(parents=True, exist_ok=True)

    # 1. WARDEN PACK
    with zipfile.ZipFile(PACKS / "warden-pack.zip") as z:
        read_zip_png(z, "assets/minecraft/textures/models/armor/netherite_layer_1.png").save(tex_hum / "warden.png")
        read_zip_png(z, "assets/minecraft/textures/models/armor/netherite_layer_2.png").save(tex_leg / "warden.png")
        for piece in ("helmet", "chestplate", "leggings", "boots"):
            read_zip_png(z, f"assets/minecraft/textures/item/netherite_{piece}.png").save(tex_item / f"warden_{piece}.png")
        read_zip_png(z, "assets/minecraft/textures/item/netherite_sword.png").save(tex_item / "echo_greatsword.png")
        read_zip_png(z, "assets/minecraft/textures/item/netherite_axe.png").save(tex_item / "sonic_hammer.png")
        read_zip_png(z, "assets/minecraft/textures/item/netherite_pickaxe.png").save(tex_item / "sculk_pickaxe.png")

    # 2. HELL PACK (bake OptiFine `_e.png` emissive highlights cleanly into base texture for Zero-Shader Vanilla!)
    with zipfile.ZipFile(PACKS / "hell-pack.zip") as z:
        names = set(z.namelist())
        def get_baked(base_path: str) -> Image.Image:
            b = read_zip_png(z, base_path)
            e_path = base_path.replace(".png", "_e.png")
            e = read_zip_png(z, e_path) if e_path in names else None
            return bake_emissive(b, e)

        get_baked("assets/minecraft/textures/models/armor/netherite_layer_1.png").save(tex_hum / "hell.png")
        get_baked("assets/minecraft/textures/models/armor/netherite_layer_2.png").save(tex_leg / "hell.png")
        for piece in ("helmet", "chestplate", "leggings", "boots"):
            get_baked(f"assets/minecraft/textures/item/netherite_{piece}.png").save(tex_item / f"hell_{piece}.png")
        get_baked("assets/minecraft/textures/item/netherite_sword.png").save(tex_item / "witherblade.png")
        get_baked("assets/minecraft/textures/item/netherite_hoe.png").save(tex_item / "soul_reaper.png")
        get_baked("assets/minecraft/textures/item/netherite_axe.png").save(tex_item / "infernal_axe.png")
        get_baked("assets/minecraft/textures/item/netherite_pickaxe.png").save(tex_item / "hell_pickaxe.png")

    # 3. QUARTZ PACK (convert OptiFine CIT textures -> native MC 26.3 equipment & item models!)
    with zipfile.ZipFile(PACKS / "quartz-pack.zip") as z:
        base_q = "assets/minecraft/optifine/cit/quartz"
        read_zip_png(z, f"{base_q}/quartz_layer_1.png").save(tex_hum / "quartz.png")
        read_zip_png(z, f"{base_q}/quartz_layer_2.png").save(tex_leg / "quartz.png")
        for piece in ("helmet", "chestplate", "leggings", "boots"):
            read_zip_png(z, f"{base_q}/quartz_{piece}.png").save(tex_item / f"quartz_{piece}.png")
        read_zip_png(z, f"{base_q}/quartz_sword.png").save(tex_item / "prismatic_sword.png")
        read_zip_png(z, f"{base_q}/quartz_pickaxe.png").save(tex_item / "prism_pickaxe.png")
        read_zip_png(z, f"{base_q}/quartz_bow.png").save(tex_item / "quartz_bow.png")
        for idx in (0, 1, 2):
            read_zip_png(z, f"{base_q}/quartz_bow_pulling_{idx}.png").save(tex_item / f"quartz_bow_pulling_{idx}.png")

    # Native MC 26.3 equipment/*.json for all 3 sets
    for branch in ("warden", "hell", "quartz"):
        write_json(RP / "equipment" / f"{branch}.json", {
            "layers": {
                "humanoid": [{"texture": f"{NS}:{branch}"}],
                "humanoid_leggings": [{"texture": f"{NS}:{branch}"}],
            }
        })


def build_rp_models_and_items() -> None:
    generated_ids = [
        "echo_smithing_template", "wither_smithing_template", "prismatic_smithing_template",
        "echo_core", "wither_core", "prismatic_core",
        "warden_helmet", "warden_chestplate", "warden_leggings", "warden_boots",
        "hell_helmet", "hell_chestplate", "hell_leggings", "hell_boots",
        "quartz_helmet", "quartz_chestplate", "quartz_leggings", "quartz_boots",
    ]
    handheld_ids = [
        "echo_greatsword", "sonic_hammer", "sculk_pickaxe",
        "witherblade", "soul_reaper", "infernal_axe", "hell_pickaxe",
        "prismatic_sword", "crystal_rapier", "prism_pickaxe",
    ]

    for iid in generated_ids:
        write_json(RP / "models" / "item" / "whq" / f"{iid}.json", {
            "parent": "minecraft:item/generated",
            "textures": {"layer0": f"{NS}:item/whq/{iid}"},
        })
        write_json(RP / "items" / "whq" / f"{iid}.json", {
            "model": {"type": "minecraft:model", "model": f"{NS}:item/whq/{iid}"}
        })

    for iid in handheld_ids:
        write_json(RP / "models" / "item" / "whq" / f"{iid}.json", {
            "parent": "minecraft:item/handheld",
            "textures": {"layer0": f"{NS}:item/whq/{iid}"},
        })
        write_json(RP / "items" / "whq" / f"{iid}.json", {
            "model": {"type": "minecraft:model", "model": f"{NS}:item/whq/{iid}"}
        })

    # Animated Quartz Bow (MC 26.3 using_item + range_dispatch pulling 0/1/2)
    bow_disp = {
        "thirdperson_righthand": {"rotation": [-80, 260, -40], "translation": [-1, -2, 2.5], "scale": [0.9, 0.9, 0.9]},
        "thirdperson_lefthand": {"rotation": [-80, -280, 40], "translation": [-1, -2, 2.5], "scale": [0.9, 0.9, 0.9]},
        "firstperson_righthand": {"rotation": [0, -90, 25], "translation": [1.13, 3.2, 1.13], "scale": [0.68, 0.68, 0.68]},
        "firstperson_lefthand": {"rotation": [0, 90, -25], "translation": [1.13, 3.2, 1.13], "scale": [0.68, 0.68, 0.68]},
    }
    for suffix in ("", "_pulling_0", "_pulling_1", "_pulling_2"):
        write_json(RP / "models" / "item" / "whq" / f"quartz_bow{suffix}.json", {
            "parent": "minecraft:item/generated",
            "textures": {"layer0": f"{NS}:item/whq/quartz_bow{suffix}"},
            "display": bow_disp,
        })
    write_json(RP / "items" / "whq" / "quartz_bow.json", {
        "model": {
            "type": "minecraft:condition",
            "property": "minecraft:using_item",
            "on_false": {"type": "minecraft:model", "model": f"{NS}:item/whq/quartz_bow"},
            "on_true": {
                "type": "minecraft:range_dispatch",
                "property": "minecraft:use_duration",
                "scale": 0.05,
                "fallback": {"type": "minecraft:model", "model": f"{NS}:item/whq/quartz_bow_pulling_0"},
                "entries": [
                    {"threshold": 0.65, "model": {"type": "minecraft:model", "model": f"{NS}:item/whq/quartz_bow_pulling_1"}},
                    {"threshold": 0.90, "model": {"type": "minecraft:model", "model": f"{NS}:item/whq/quartz_bow_pulling_2"}},
                ],
            },
        }
    })


def write_item_loot(rel: str, base_id: str, components: dict, lore: list[dict], attr_mods: list[dict] | None = None) -> None:
    modifiers: list[dict] = [
        {"type": "minecraft:set_components", "components": components},
        {"type": "minecraft:set_lore", "entity": "this", "mode": "replace_all", "lore": lore},
    ]
    if attr_mods:
        modifiers.append({"type": "minecraft:set_attributes", "modifiers": attr_mods})
    write_json(DP / "loot_table" / "item" / f"{rel}.json", {
        "pools": [{"rolls": 1, "entries": [{"type": "minecraft:item", "name": base_id, "modifier": modifiers}]}]
    })


def build_datapack_items_and_discovery() -> None:
    # -------------------------------------------------------------------------
    # 1. 3 SMITHING TEMPLATES (NO from-scratch recipe — ONLY loot + duplication!)
    # -------------------------------------------------------------------------
    templates = [
        (
            "echo_smithing_template", "warden", "Echo Smithing Template", "#22D3EE",
            "Nhặt tại Rương Ancient City / thử thách Warden (không thể tự chế tạo).",
            "Nhân bản (Bàn Chế Tạo 3×3): Template (giữa trên) + 1 Sculk Catalyst (giữa) + 7 Kim Cương → 2 Template.",
            "Bàn Rèn (Smithing Table): Đồ Netherite + Echo Template + Echo Core → Bộ Warden.",
        ),
        (
            "wither_smithing_template", "hell", "Wither Smithing Template", "#F97316",
            "Nhặt tại Rương Nether Fortress / Bastion / hạ Wither (không thể tự chế tạo).",
            "Nhân bản (Bàn Chế Tạo 3×3): Template (giữa trên) + 1 Đầu Wither Skeleton (giữa) + 7 Kim Cương → 2 Template.",
            "Bàn Rèn (Smithing Table): Đồ Netherite + Wither Template + Wither Core → Bộ Hell.",
        ),
        (
            "prismatic_smithing_template", "quartz", "Prismatic Smithing Template", "#E879F9",
            "Nhặt tại Rương Dungeon / Mineshaft / Stronghold / Geode Overworld (không thể tự chế tạo).",
            "Nhân bản (Bàn Chế Tạo 3×3): Template (giữa trên) + 1 Khối Thạch Anh Tím (giữa) + 7 Kim Cương → 2 Template.",
            "Bàn Rèn (Smithing Table): Đồ Netherite/Cung + Prismatic Template + Prismatic Core → Bộ Quartz.",
        ),
    ]
    for tid, branch, name, color, src_line, dup_line, smith_line in templates:
        write_item_loot(
            f"whq/{tid}",
            "minecraft:netherite_upgrade_smithing_template",
            {
                "minecraft:item_name": {"text": name, "color": color, "bold": True},
                "minecraft:item_model": f"{NS}:whq/{tid}",
                "minecraft:rarity": "epic",
                "minecraft:custom_data": {
                    "trip_monogatari:item": tid,
                    "trip_monogatari:whq_template": branch,
                },
            },
            [
                {"text": "Mảnh Nâng Cấp Smithing Template • Chỉ Nhặt & Nhân Bản", "color": "gold", "italic": False},
                {"text": "✦ " + src_line, "color": "aqua", "italic": False},
                {"text": "✦ " + dup_line, "color": "yellow", "italic": False},
                {"text": "✦ " + smith_line, "color": "gray", "italic": False},
            ],
        )

    # -------------------------------------------------------------------------
    # 2. 3 UPGRADE CORES (echo_core, wither_core, prismatic_core)
    # -------------------------------------------------------------------------
    cores = [
        ("echo_core", "warden", "Lõi Cộng Hưởng Echo (Echo Core)", "minecraft:echo_shard", "#22D3EE",
         "Nhặt tại Ancient City / thưởng thử thách Warden — đặt ô 3 Bàn Rèn cùng Echo Template."),
        ("wither_core", "hell", "Lõi Linh Hồn Wither (Wither Core)", "minecraft:flint", "#F97316",
         "Rơi từ Wither / rương Pháo Đài Nether — đặt ô 3 Bàn Rèn cùng Wither Template."),
        ("prismatic_core", "quartz", "Lõi Lăng Kính Tinh Thể (Prismatic Core)", "minecraft:amethyst_shard", "#E879F9",
         "Chế từ 4 Khối Amethyst + 4 Khối Quartz + 1 Kim Cương (hoặc rương Dungeon) — đặt ô 3 Bàn Rèn cùng Prismatic Template."),
    ]
    for cid, branch, name, base_id, color, desc in cores:
        comps = {
            "minecraft:item_name": {"text": name, "color": color, "bold": True},
            "minecraft:item_model": f"{NS}:whq/{cid}",
            "minecraft:max_stack_size": 16,
            "minecraft:rarity": "rare",
            "minecraft:custom_data": {
                "trip_monogatari:item": cid,
                "trip_monogatari:whq_core": branch,
            },
        }
        lore = [
            {"text": "Lõi Nâng Cấp Smithing Table • Nhánh " + branch.upper(), "color": "gold", "italic": False},
            {"text": desc, "color": "gray", "italic": False},
        ]
        write_item_loot(f"whq/{cid}", base_id, comps, lore)

        # ONLY Prismatic Core is craftable per spec 4.5 (NO Enderite, NO Stellarity Altar!)
        if cid == "prismatic_core":
            r_comps = dict(comps)
            r_comps["minecraft:lore"] = lore
            write_json(DP / "recipe" / "whq_prismatic_core.json", {
                "type": "minecraft:crafting_shaped",
                "category": "misc",
                "pattern": ["AQA", "QDQ", "AQA"],
                "key": {
                    "A": "minecraft:amethyst_block",
                    "Q": "minecraft:quartz_block",
                    "D": "minecraft:diamond",
                },
                "result": {"id": base_id, "count": 1, "components": r_comps},
            })

    # -------------------------------------------------------------------------
    # 3. 12 ARMOR PIECES (3 Full Sets — Exact Netherite 20 Def / 12 Tough / 40% KB Res)
    # -------------------------------------------------------------------------
    armor_defs = [
        # WARDEN (Echo / Control)
        ("warden", "helmet", "Mũ Cộng Hưởng Warden", "#22D3EE", 3, "head", "Thuộc bộ Warden • Kích hoạt mốc 2/4 & 4/4", []),
        ("warden", "chestplate", "Áo Giáp Cộng Hưởng Warden", "#22D3EE", 8, "chest", "Thuộc bộ Warden • Kích hoạt mốc 2/4 & 4/4", []),
        ("warden", "leggings", "Quần Cộng Hưởng Warden", "#22D3EE", 6, "legs", "Thuộc bộ Warden • Kích hoạt mốc 2/4 & 4/4", []),
        ("warden", "boots", "Giày Cộng Hưởng Warden", "#22D3EE", 3, "feet", "Thuộc bộ Warden • Kích hoạt mốc 2/4 & 4/4", []),
        # HELL (Soul / Nether Survival)
        ("hell", "helmet", "Mũ Linh Hồn Địa Ngục", "#F97316", 3, "head", "Thuộc bộ Hell • Kích hoạt mốc 2/4 & 4/4", []),
        ("hell", "chestplate", "Áo Giáp Linh Hồn Địa Ngục", "#F97316", 8, "chest", "Thuộc bộ Hell • Kích hoạt mốc 2/4 & 4/4", []),
        ("hell", "leggings", "Quần Linh Hồn Địa Ngục", "#F97316", 6, "legs", "Thuộc bộ Hell • Kích hoạt mốc 2/4 & 4/4", []),
        ("hell", "boots", "Giày Linh Hồn Địa Ngục", "#F97316", 3, "feet", "Nether Mobility: Speed I khi ở The Nether", []),
        # QUARTZ (Crystal / Counterattack)
        ("quartz", "helmet", "Mũ Tinh Thể Lăng Kính", "#E879F9", 3, "head", "Thuộc bộ Quartz • Kích hoạt mốc 2/4 & 4/4", []),
        ("quartz", "chestplate", "Áo Giáp Tinh Thể Lăng Kính", "#E879F9", 8, "chest", "Thuộc bộ Quartz • Kích hoạt mốc 2/4 & 4/4", []),
        ("quartz", "leggings", "Quần Tinh Thể Lăng Kính", "#E879F9", 6, "legs", "Thuộc bộ Quartz • Kích hoạt mốc 2/4 & 4/4", []),
        ("quartz", "boots", "Giày Tinh Thể Lăng Kính", "#E879F9", 3, "feet", "Quartz Mobility: Speed I khi ngoài giao tranh 4s", []),
    ]
    set_summaries = {
        "warden": "2/4: Echo Awareness (quái 9b, 12s CD, không xuyên tường/PvP) • 4/4: Resonant Sense (13.5b, 8s CD) + Echo Disruption (15% Slowness + sculk pop, 8s CD, giảm trên Boss).",
        "hell": "2/4: Infernal Resistance (-15% thời lượng Burning, -10% thời lượng Wither, không miễn nhiễm) • 4/4: Soul Decay (20% DoT 4s, -10% hồi máu, 8s CD).",
        "quartz": "2/4: Crystal Charge (tối đa 2 tầng khi nhận đòn, có ICD) • 4/4: Crystal Charge (tối đa 3 tầng) + Prismatic Pulse (3.5b, +2.0 DMG kỹ năng & Slowness ngắn, 12s CD).",
    }
    for branch, piece, vi_name, color, defense, slot, perk, extra_mods in armor_defs:
        iid = f"{branch}_{piece}"
        mods = [
            {"id": f"{NS}:{iid}_armor", "attribute": "minecraft:armor", "amount": float(defense), "operation": "add_value", "slot": slot},
            {"id": f"{NS}:{iid}_tough", "attribute": "minecraft:armor_toughness", "amount": 3.0, "operation": "add_value", "slot": slot},
            {"id": f"{NS}:{iid}_kb", "attribute": "minecraft:knockback_resistance", "amount": 0.1, "operation": "add_value", "slot": slot},
            *extra_mods,
        ]
        write_item_loot(
            f"whq/{iid}",
            f"minecraft:netherite_{piece}",
            {
                "minecraft:item_name": {"text": vi_name, "color": color, "bold": True},
                "minecraft:item_model": f"{NS}:whq/{iid}",
                "minecraft:max_stack_size": 1,
                "minecraft:rarity": "epic",
                "minecraft:damage_resistant": {"types": "#minecraft:is_fire"},
                "minecraft:equippable": {"slot": slot, "asset_id": f"{NS}:{branch}"},
                "minecraft:custom_data": {
                    "trip_monogatari:item": iid,
                    "trip_monogatari:whq_set": branch,
                    "trip_monogatari:whq_slot": piece,
                },
            },
            [
                {"text": f"Bộ Giáp {branch.upper()} • Nâng Cấp Từ Netherite (20 Def / 12 Tough / 40% KB)", "color": "gold", "italic": False},
                {"text": "✦ Nội tại mảnh: " + perk, "color": color, "italic": False},
                {"text": "✦ " + set_summaries[branch], "color": "gray", "italic": False},
                {"text": "Khóa nhánh cố định — không thể đổi chéo sang nhánh khác.", "color": "dark_gray", "italic": True},
            ],
            mods,
        )

    # -------------------------------------------------------------------------
    # 4. 11 BRANCH WEAPONS & TOOLS (Usable standalone + mild set synergy)
    # -------------------------------------------------------------------------
    weapons = [
        # (id, branch, vi_name, base_id, color, dmg, spd, reach_bonus, desc, synergy)
        ("echo_greatsword", "warden", "Đại Kiếm Cộng Hưởng Echo", "minecraft:netherite_sword", "#22D3EE", 7.5, -2.4, 0.0,
         "Đòn 4 nổ Sonic Boom +2.5 sát thương kỹ năng (7s CD; hệ số Boss).", "Cộng hưởng Warden 4/4: rút combo còn 3 đòn (không xóa cooldown)."),
        ("sonic_hammer", "warden", "Chiến Búa Sóng Âm Sonic", "minecraft:netherite_axe", "#22D3EE", 10.0, -3.1, 0.0,
         "20% gây Slowness II + Weakness (6s CD; giảm thời lượng trên Boss).", "Dùng độc lập • Khống chế nhịp giao tranh."),
        ("sculk_pickaxe", "warden", "Cuốc Cộng Hưởng Sculk", "minecraft:netherite_pickaxe", "#22D3EE", 6.0, -2.8, 0.0,
         "Echo Resonance: phá 10 khối Sculk hợp lệ → +1 Echo Shard (30s CD; không nhân Fortune).", "Hỗ trợ Silk Touch • Tiến trình lưu theo người chơi."),

        ("witherblade", "hell", "Hắc Kiếm Witherblade", "minecraft:netherite_sword", "#F97316", 7.0, -2.4, 0.0,
         "15% gây +1.0 sát thương kỹ năng & Weakness 3s (8s CD; giảm trên Boss).", "Dùng độc lập • Không ghi đè Weakness mạnh hơn."),
        ("soul_reaper", "hell", "Lưỡi Hái Thu Hồn Soul Reaper", "minecraft:netherite_hoe", "#F97316", 8.0, -2.8, 0.0,
         "Hạ quái hợp lệ (không tính Boss) tích 1 Soul Fragment (tối đa 3) → đòn kế tiêu thụ toàn bộ (+1.5/tầng).", "Dùng độc lập • Hệ số Boss khi xả stack."),
        ("infernal_axe", "hell", "Chiến Phủ Địa Ngục Infernal", "minecraft:netherite_axe", "#F97316", 10.0, -3.0, 0.0,
         "15% gây Thiêu Đốt 3s (7s CD; giảm trên Boss).", "Dùng độc lập • Không cộng dồn DoT vô hạn."),
        ("hell_pickaxe", "hell", "Cuốc Rèn Địa Ngục Hellforged", "minecraft:netherite_pickaxe", "#F97316", 6.0, -2.8, 0.0,
         "Infernal Auto-Smelt: tự nung drop có công thức Lò Nung vanilla (tính Fortune trước, ưu tiên Silk Touch).", "Giữ nguyên XP vanilla • Không đào lan khối."),

        ("prismatic_sword", "quartz", "Kiếm Lăng Kính Prismatic", "minecraft:netherite_sword", "#E879F9", 7.0, -2.3, 0.0,
         "Mỗi 3 đòn +2.0 sát thương kỹ năng (6s CD; hệ số Boss).", "Cộng hưởng Quartz 4/4: cooldown giảm còn 5.4s."),
        ("crystal_rapier", "quartz", "Kiếm Đâm Tinh Thể Rapier", "minecraft:netherite_sword", "#E879F9", 6.0, -2.0, 0.2,
         "Hoạt động độc lập: mỗi 4 đòn +0.75 sát thương kỹ năng & Glowing 3s (8s CD).", "Không cần mặc Quartz 4/4 • Không nhân đôi proc."),
        ("quartz_bow", "quartz", "Cung Tinh Thể Quartz", "minecraft:bow", "#E879F9", 0.0, 0.0, 0.0,
         "Mũi tên gắn Crystal Mark (tối đa 3, hết hạn 6s) → đủ 3 nổ Crystal Burst +2.5 sát thương kỹ năng (8s CD/mục tiêu).", "Dùng độc lập • Hệ số Boss, không stun/phá phase."),
        ("prism_pickaxe", "quartz", "Cuốc Lăng Kính Prism", "minecraft:netherite_pickaxe", "#E879F9", 6.0, -2.8, 0.0,
         "Phá khối Amethyst hợp lệ có 15% nhận thêm 1 Amethyst Shard (10s CD).", "Không nhân Fortune • Không kích hoạt khi có Silk Touch."),
    ]
    for wid, branch, vi_name, base_id, color, dmg, spd, reach, desc, syn in weapons:
        mods = []
        if dmg > 0:
            # Minecraft base player attack damage is 1.0, so add (dmg - 1.0)
            mods.append({"id": "minecraft:base_attack_damage", "attribute": "minecraft:attack_damage", "amount": round(dmg - 1.0, 2), "operation": "add_value", "slot": "mainhand"})
        if spd != 0:
            mods.append({"id": "minecraft:base_attack_speed", "attribute": "minecraft:attack_speed", "amount": spd, "operation": "add_value", "slot": "mainhand"})
        if reach > 0:
            mods.append({"id": f"{NS}:{wid}_reach", "attribute": "minecraft:entity_interaction_range", "amount": reach, "operation": "add_value", "slot": "mainhand"})
        item_comps = {
            "minecraft:item_name": {"text": vi_name, "color": color, "bold": True},
            "minecraft:item_model": f"{NS}:whq/{wid}",
            "minecraft:max_stack_size": 1,
            "minecraft:rarity": "epic",
            "minecraft:damage_resistant": {"types": "#minecraft:is_fire"},
            "minecraft:custom_data": {
                "trip_monogatari:item": wid,
                "trip_monogatari:whq_weapon": wid,
                "trip_monogatari:whq_set": branch,
            },
        }
        if wid == "quartz_bow":
            item_comps["minecraft:enchantments"] = {f"{NS}:_technical/quartz_crystal_mark": 1}
        write_item_loot(
            f"whq/{wid}",
            base_id,
            item_comps,
            [
                {"text": f"Vũ Khí / Công Cụ Nhánh {branch.upper()} • Nâng Từ Netherite (Bàn Tế Rèn 3D)", "color": "gold", "italic": False},
                {"text": "✦ " + desc, "color": color, "italic": False},
                {"text": "✦ " + syn, "color": "gray", "italic": False},
            ],
            mods or None,
        )

    # -------------------------------------------------------------------------
    # 5. UPGRADE CODEX BOOK (`whq_codex` — Section 8: Recipe guide only, NEVER grants templates!)
    # -------------------------------------------------------------------------
    pages = [
        {"raw": {"text": "CẨM NANG WHQ V2\nWARDEN · HELL · QUARTZ\n\n• 3 nhánh nâng từ Netherite trên Bàn Tế Rèn 3D (20 Def / 12 Tough / 40% KB).\n• Giữ 100% Phù Phép & khóa nhánh.\n• 3 Template CHỈ nhặt từ thế giới & nhân bản 7 Kim Cương → 2.", "color": "dark_blue"}},
        {"raw": {"text": "1. WARDEN (Echo/Control)\n• 2/4: Echo Awareness 9b (12s CD).\n• 4/4: Resonant Sense 13.5b + Echo Disruption 15% (8s CD).\n• Echo Greatsword: đòn 4 Sonic Boom +2.5 (4/4 còn 3 đòn, 7s CD).\n• Sonic Hammer: 20% Slow II + Weak (6s).\n• Sculk Pickaxe: 10 Sculk → +1 Echo Shard (30s).", "color": "dark_aqua"}},
        {"raw": {"text": "2. HELL (Soul/Nether)\n• 2/4: -15% Burning, -10% Wither.\n• 4/4: Soul Decay 20% DoT 4s, -10% hồi máu; Boots Speed I Nether.\n• Witherblade: 15% +1.0 & Weak 3s (8s).\n• Soul Reaper: hạ quái tích tối đa 3 (+1.5/tầng).\n• Infernal Axe: 15% đốt 3s (7s).\n• Hell Pickaxe: Auto-Smelt vanilla.", "color": "dark_red"}},
        {"raw": {"text": "3. QUARTZ (Crystal/Counter)\n• 2/4: Crystal Charge (2 tầng).\n• 4/4: Charge 3 + Prismatic Pulse 3.5b +2.0 (12s); Boots Speed I ngoài combat 4s.\n• Prismatic Sword: 3 đòn +2.0 (6s / 5.4s).\n• Crystal Rapier (độc lập): 4 đòn +0.75 & Glow 3s (8s).\n• Quartz Bow: 3 Mark → Burst +2.5 (8s).\n• Prism Pickaxe: 15% Amethyst (10s).", "color": "dark_purple"}},
    ]
    write_item_loot(
        "whq/whq_codex",
        "minecraft:written_book",
        {
            "minecraft:item_name": {"text": "Bản Đồ Rèn: Warden · Hell · Quartz", "color": "#F59E0B", "bold": True},
            "minecraft:item_model": f"{NS}:whq_codex",
            "minecraft:written_book_content": {
                "title": "Nang Cap Warden Hell Quartz",
                "author": "Trip Monogatari",
                "generation": 0,
                "pages": pages,
            },
            "minecraft:custom_data": {"trip_monogatari:item": "whq_codex"},
        },
        [
            {"text": "Sách tra cứu công thức Smithing Table & Nhân bản Template.", "color": "gray", "italic": False},
        ],
    )

    # -------------------------------------------------------------------------
    # 6. ZERO-CONFLICT WORLD DISCOVERY ADVANCEMENTS & FUNCTIONS
    #    Templates CANNOT be crafted — ONLY found in thematic chests/encounters!
    # -------------------------------------------------------------------------
    # 6A. Ancient City chest -> Echo Template (15%) & Echo Core (22%)
    write_json(DP / "advancement" / "event" / "whq_ancient_city_loot.json", {
        "parent": f"{NS}:event/root",
        "criteria": {
            "ac1": {"trigger": "minecraft:player_generates_container_loot", "conditions": {"loot_tables": "minecraft:chests/ancient_city"}},
            "ac2": {"trigger": "minecraft:player_generates_container_loot", "conditions": {"loot_tables": "minecraft:chests/ancient_city_ice_box"}},
        },
        "requirements": [["ac1", "ac2"]],
        "rewards": {"function": f"{NS}:whq/roll_ancient_city"},
    })
    write_text(DP / "function" / "whq" / "roll_ancient_city.mcfunction", [
        f"advancement revoke @s only {NS}:event/whq_ancient_city_loot",
        "execute store result score #whq_r tm.misc run random value 1..100",
        f"execute if score #whq_r tm.misc matches 1..15 run loot give @s loot {NS}:item/whq/echo_smithing_template",
        'execute if score #whq_r tm.misc matches 1..15 run tellraw @s {"text":"✦ Bạn tìm thấy Echo Smithing Template trong rương Thành Cổ!","color":"#22D3EE","bold":true}',
        "execute store result score #whq_c tm.misc run random value 1..100",
        f"execute if score #whq_c tm.misc matches 1..22 run loot give @s loot {NS}:item/whq/echo_core",
        'execute if score #whq_c tm.misc matches 1..22 run tellraw @s {"text":"✦ Bạn thu được Lõi Cộng Hưởng Echo (Echo Core) từ Thành Cổ!","color":"#22D3EE"}',
    ])

    # 6B. Nether Fortress / Bastion chest -> Wither Template (15%) & Wither Core (18%)
    write_json(DP / "advancement" / "event" / "whq_nether_loot.json", {
        "parent": f"{NS}:event/root",
        "criteria": {
            "nf": {"trigger": "minecraft:player_generates_container_loot", "conditions": {"loot_tables": "minecraft:chests/nether_bridge"}},
            "bt": {"trigger": "minecraft:player_generates_container_loot", "conditions": {"loot_tables": "minecraft:chests/bastion_treasure"}},
            "bo": {"trigger": "minecraft:player_generates_container_loot", "conditions": {"loot_tables": "minecraft:chests/bastion_other"}},
        },
        "requirements": [["nf", "bt", "bo"]],
        "rewards": {"function": f"{NS}:whq/roll_nether"},
    })
    write_text(DP / "function" / "whq" / "roll_nether.mcfunction", [
        f"advancement revoke @s only {NS}:event/whq_nether_loot",
        "execute store result score #whq_r tm.misc run random value 1..100",
        f"execute if score #whq_r tm.misc matches 1..15 run loot give @s loot {NS}:item/whq/wither_smithing_template",
        'execute if score #whq_r tm.misc matches 1..15 run tellraw @s {"text":"✦ Bạn tìm thấy Wither Smithing Template trong rương Địa Ngục!","color":"#F97316","bold":true}',
        "execute store result score #whq_c tm.misc run random value 1..100",
        f"execute if score #whq_c tm.misc matches 1..18 run loot give @s loot {NS}:item/whq/wither_core",
        'execute if score #whq_c tm.misc matches 1..18 run tellraw @s {"text":"✦ Bạn thu được Lõi Linh Hồn Wither (Wither Core)!","color":"#F97316"}',
    ])

    # 6C. Overworld Dungeon / Mineshaft / Stronghold / Buried Treasure -> Prismatic Template (20%) & Prismatic Core (15%)
    write_json(DP / "advancement" / "event" / "whq_overworld_loot.json", {
        "parent": f"{NS}:event/root",
        "criteria": {
            "d1": {"trigger": "minecraft:player_generates_container_loot", "conditions": {"loot_tables": "minecraft:chests/simple_dungeon"}},
            "d2": {"trigger": "minecraft:player_generates_container_loot", "conditions": {"loot_tables": "minecraft:chests/abandoned_mineshaft"}},
            "d3": {"trigger": "minecraft:player_generates_container_loot", "conditions": {"loot_tables": "minecraft:chests/stronghold_corridor"}},
            "d4": {"trigger": "minecraft:player_generates_container_loot", "conditions": {"loot_tables": "minecraft:chests/buried_treasure"}},
        },
        "requirements": [["d1", "d2", "d3", "d4"]],
        "rewards": {"function": f"{NS}:whq/roll_overworld"},
    })
    write_text(DP / "function" / "whq" / "roll_overworld.mcfunction", [
        f"advancement revoke @s only {NS}:event/whq_overworld_loot",
        "execute store result score #whq_r tm.misc run random value 1..100",
        f"execute if score #whq_r tm.misc matches 1..20 run loot give @s loot {NS}:item/whq/prismatic_smithing_template",
        'execute if score #whq_r tm.misc matches 1..20 run tellraw @s {"text":"✦ Bạn tìm thấy Prismatic Smithing Template trong kho báu!","color":"#E879F9","bold":true}',
        "execute store result score #whq_c tm.misc run random value 1..100",
        f"execute if score #whq_c tm.misc matches 1..15 run loot give @s loot {NS}:item/whq/prismatic_core",
        'execute if score #whq_c tm.misc matches 1..15 run tellraw @s {"text":"✦ Bạn thu được Lõi Lăng Kính Tinh Thể (Prismatic Core)!","color":"#E879F9"}',
    ])

    # 6D. Boss / Encounter Drops: Warden kill -> Echo Core (50%) + Echo Template (35%); Wither kill -> Wither Core (100% + 50% bonus) + Wither Template (35%)
    write_json(DP / "advancement" / "event" / "whq_kill_warden.json", {
        "parent": f"{NS}:event/root",
        "criteria": {
            "kill": {"trigger": "minecraft:player_killed_entity", "conditions": {"entity": {"type": "minecraft:entity_properties", "entity": "this", "predicate": {"entity_type": "minecraft:warden"}}}}
        },
        "rewards": {"function": f"{NS}:whq/kill_warden"},
    })
    write_text(DP / "function" / "whq" / "kill_warden.mcfunction", [
        f"advancement revoke @s only {NS}:event/whq_kill_warden",
        "execute store result score #whq_w1 tm.misc run random value 1..100",
        f"execute if score #whq_w1 tm.misc matches 1..50 run loot give @s loot {NS}:item/whq/echo_core",
        'execute if score #whq_w1 tm.misc matches 1..50 run tellraw @s {"text":"✦ Hạ gục Warden rơi Lõi Cộng Hưởng Echo (Echo Core)!","color":"#22D3EE","bold":true}',
        "execute store result score #whq_w2 tm.misc run random value 1..100",
        f"execute if score #whq_w2 tm.misc matches 1..35 run loot give @s loot {NS}:item/whq/echo_smithing_template",
        'execute if score #whq_w2 tm.misc matches 1..35 run tellraw @s {"text":"✦ Hạ gục Warden rơi Echo Smithing Template!","color":"#22D3EE","bold":true}',
    ])

    write_json(DP / "advancement" / "event" / "whq_kill_wither.json", {
        "parent": f"{NS}:event/root",
        "criteria": {
            "kill": {"trigger": "minecraft:player_killed_entity", "conditions": {"entity": {"type": "minecraft:entity_properties", "entity": "this", "predicate": {"entity_type": "minecraft:wither"}}}}
        },
        "rewards": {"function": f"{NS}:whq/kill_wither"},
    })
    write_text(DP / "function" / "whq" / "kill_wither.mcfunction", [
        f"advancement revoke @s only {NS}:event/whq_kill_wither",
        f"loot give @s loot {NS}:item/whq/wither_core",
        "execute store result score #whq_wc tm.misc run random value 1..100",
        f"execute if score #whq_wc tm.misc matches 1..50 run loot give @s loot {NS}:item/whq/wither_core",
        'tellraw @s {"text":"✦ Hạ gục Wither thu được Lõi Linh Hồn Wither (Wither Core)!","color":"#F97316","bold":true}',
        "execute store result score #whq_wt tm.misc run random value 1..100",
        f"execute if score #whq_wt tm.misc matches 1..35 run loot give @s loot {NS}:item/whq/wither_smithing_template",
        'execute if score #whq_wt tm.misc matches 1..35 run tellraw @s {"text":"✦ Hạ gục Wither rơi Wither Smithing Template!","color":"#F97316","bold":true}',
    ])


def main() -> int:
    generate_custom_sprites()
    extract_modrinth_pack_textures()
    build_rp_models_and_items()
    build_datapack_items_and_discovery()
    print("[WHQ] Built 3 Smithing Templates (loot+duplication only), 3 Cores, 12 Armor Pieces (3 native MC 26.3 sets), 11 Weapons/Tools, 1 Codex & 5 zero-conflict discovery events.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
