#!/usr/bin/env python3
"""
Trip Monogatari — Clean Handheld Upgradeable 3D Backpack Builder (100% Valid PNG · Zero-Shader)
1. Cleans up removed expansion categories (`armor`, `arsenal`, `props`, `night_vision_goggles`,
   `equipment`, unused `ref_clean/` textures & old multi-backpack recipes/loot tables).
2. Preserves the upgraded 3D `miner_hat` model (existing Artifact from Step 5).
3. Builds ONE unified Upgradeable Handheld 3D Backpack (`trip_monogatari:item/backpack/traveler_backpack`)
   backed by 16 clean 100%-valid-PNG 3D backpack skin models (`trip_monogatari:backpack/<skin>`):
   - Strictly handheld (NO `minecraft:equippable`, never wearable on head/armor slots).
   - Right-click: open portable SQLite storage (`9 → 18 → 27 → 36 → 45 → 54` slots).
   - Shift + Right-click (or `/trip backpack`): open Upgrade & 16-Skin 3D GUI.
   - Craftable in Survival: 8 Leather + 1 Chest (`recipe/backpack_traveler.json`).
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
REF_ASSETS = ROOT / "server-resourcepack tham khao" / "assets"
DST_RP = ROOT / "resourcepack" / "trip_monogatari" / "assets" / "trip_monogatari"
DST_DP = ROOT / "datapack" / "trip_monogatari" / "data" / "trip_monogatari"

ALLOWED_MODEL_KEYS = {
    "parent",
    "textures",
    "texture_size",
    "elements",
    "display",
    "gui_light",
    "ambientocclusion",
    "groups",
}

BACKPACK_SKINS: list[tuple[str, str]] = [
    ("explorer_default", "Ba Lô Thám Hiểm"),
    ("explorer_cargo", "Ba Lô Hàng Hóa"),
    ("explorer_tactical", "Ba Lô Chiến Thuật"),
    ("recruit_cartographer", "Ba Lô Bản Đồ"),
    ("recruit_medic", "Ba Lô Y Tế"),
    ("scavenger_default", "Ba Lô Thu Nhặt"),
    ("scavenger_adventurer", "Ba Lô Phiêu Lưu"),
    ("scavenger_survivalist", "Ba Lô Sinh Tồn"),
    ("nomad_default", "Ba Lô Du Mục"),
    ("nomad_wanderers", "Ba Lô Lữ Hành"),
    ("nomad_caravan", "Ba Lô Thương Nhân"),
    ("nomad_frost", "Ba Lô Băng Giá"),
    ("nomad_flesh", "Ba Lô Huyết Quái"),
    ("nomad_radio", "Ba Lô Bộ Đàm"),
    ("nomad_expanded_caravan", "Đại Ba Lô Thương Hội"),
    ("nomad_expanded_frost", "Đại Ba Lô Bắc Cực"),
]


def verify_and_copy_png(src: Path, dst: Path) -> None:
    if not src.exists():
        raise FileNotFoundError(f"Missing PNG: {src}")
    with Image.open(src) as im:
        im.load()
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)
    mcmeta = Path(f"{src}.mcmeta")
    if mcmeta.exists():
        shutil.copy2(mcmeta, Path(f"{dst}.mcmeta"))


def copy_clean_model(
    src_rel: str,
    dst_model_rel: str,
    override_display: dict | None = None,
    depth: int = 0,
) -> str:
    if depth > 6:
        raise RuntimeError(f"Parent recursion too deep: {src_rel}")
    src_path = REF_ASSETS / src_rel
    if not src_path.exists():
        raise FileNotFoundError(f"Missing model JSON: {src_path}")

    raw = json.loads(src_path.read_text(encoding="utf-8-sig"))
    cleaned = {k: v for k, v in raw.items() if k in ALLOWED_MODEL_KEYS}

    parent = cleaned.get("parent")
    if isinstance(parent, str) and not parent.startswith(
        ("minecraft:", "item/", "block/", "builtin/")
    ):
        p_ns, sep, p_path = parent.partition(":")
        if not sep:
            p_ns, p_path = "minecraft", parent
        if p_ns in ("zombies", "newgenfactions"):
            p_src_rel = f"{p_ns}/models/{p_path}.json"
            p_dst_rel = f"item/ref_parents/{p_ns}_{p_path.replace('/', '_')}"
            copy_clean_model(p_src_rel, p_dst_rel, depth=depth + 1)
            cleaned["parent"] = f"trip_monogatari:{p_dst_rel}"

    tex_out: dict[str, str] = {}
    for k, tref in (cleaned.get("textures") or {}).items():
        if not isinstance(tref, str):
            continue
        if tref.startswith("#") or tref.startswith("minecraft:"):
            tex_out[k] = tref
            continue
        t_ns, sep, t_path = tref.partition(":")
        if not sep:
            tex_out[k] = tref
            continue
        if t_ns not in ("zombies", "newgenfactions"):
            raise ValueError(f"Refusing non-clean namespace texture '{tref}' in {src_rel}")
        src_png = REF_ASSETS / t_ns / "textures" / f"{t_path}.png"
        slug = f"{t_ns}_{t_path}".replace("/", "_").replace("-", "_").lower()
        dst_png = DST_RP / "textures" / "item" / "ref_clean" / f"{slug}.png"
        verify_and_copy_png(src_png, dst_png)
        tex_out[k] = f"trip_monogatari:item/ref_clean/{slug}"

    if tex_out:
        cleaned["textures"] = tex_out

    if override_display is not None:
        disp = dict(cleaned.get("display") or {})
        disp.update(override_display)
        cleaned["display"] = disp

    dst_path = DST_RP / "models" / f"{dst_model_rel}.json"
    dst_path.parent.mkdir(parents=True, exist_ok=True)
    dst_path.write_text(json.dumps(cleaned, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return f"trip_monogatari:{dst_model_rel}"


def purge_removed_expansion_assets() -> None:
    """Remove armor, arsenal, props, night_vision_goggles & stale ref_clean files cleanly."""
    rp_dirs = [
        DST_RP / "items" / "armor",
        DST_RP / "items" / "arsenal",
        DST_RP / "items" / "props",
        DST_RP / "items" / "backpack",
        DST_RP / "models" / "item" / "armor",
        DST_RP / "models" / "item" / "arsenal",
        DST_RP / "models" / "item" / "props",
        DST_RP / "models" / "item" / "backpack",
        DST_RP / "models" / "item" / "ref_parents",
        DST_RP / "equipment",
        DST_RP / "textures" / "entity" / "equipment",
        DST_RP / "textures" / "item" / "ref_clean",
    ]
    for d in rp_dirs:
        if d.exists():
            shutil.rmtree(d)

    for fp in [
        DST_RP / "items" / "hat" / "night_vision_goggles.json",
        DST_RP / "models" / "item" / "hat" / "night_vision_goggles.json",
        DST_DP / "loot_table" / "item" / "artifact" / "night_vision_goggles.json",
        DST_DP / "recipe" / "hat_night_vision_goggles.json",
    ]:
        if fp.exists():
            fp.unlink()

    dp_dirs = [
        DST_DP / "loot_table" / "item" / "armor",
        DST_DP / "loot_table" / "item" / "arsenal",
        DST_DP / "loot_table" / "item" / "props",
        DST_DP / "loot_table" / "item" / "backpack",
    ]
    for d in dp_dirs:
        if d.exists():
            shutil.rmtree(d)

    rec_dir = DST_DP / "recipe"
    if rec_dir.exists():
        for rf in list(rec_dir.glob("*.json")):
            if rf.name.startswith(("armor_", "arsenal_", "prop_", "backpack_")):
                rf.unlink()

    print("[CLEAN] Purged armor, arsenal, props, night_vision_goggles & old expansion recipes/textures.")


def build_miner_hat_and_upgradeable_backpack() -> None:
    # 1. Re-copy clean 3D miner_hat texture/model (existing Artifact from Step 5)
    copy_clean_model("zombies/models/item/wearable/rusty_miner_helm/normal.json", "item/hat/miner_hat")

    # 2. Copy all 16 clean 3D handheld backpack visual models (for skin switching in GUI)
    handheld_disp = {
        "thirdperson_righthand": {"rotation": [10, 180, 0], "translation": [0, 1.5, 1.0], "scale": [0.52, 0.52, 0.52]},
        "thirdperson_lefthand": {"rotation": [10, 180, 0], "translation": [0, 1.5, 1.0], "scale": [0.52, 0.52, 0.52]},
        "firstperson_righthand": {"rotation": [0, 145, 0], "translation": [1.5, 2.0, 0], "scale": [0.45, 0.45, 0.45]},
        "firstperson_lefthand": {"rotation": [0, 145, 0], "translation": [1.5, 2.0, 0], "scale": [0.45, 0.45, 0.45]},
        "gui": {"rotation": [25, 140, 0], "translation": [0, 1.0, 0], "scale": [0.78, 0.78, 0.78]},
    }

    items_bp_dir = DST_RP / "items" / "backpack"
    items_bp_dir.mkdir(parents=True, exist_ok=True)
    for skin_id, _ in BACKPACK_SKINS:
        m_ref = copy_clean_model(
            f"zombies/models/item/wearable/backpack/{skin_id}.json",
            f"item/backpack/{skin_id}",
            override_display=handheld_disp,
        )
        (items_bp_dir / f"{skin_id}.json").write_text(
            json.dumps({"model": {"type": "minecraft:model", "model": m_ref}}, indent=2) + "\n",
            encoding="utf-8",
        )

    # 3. Single unified Upgradeable Handheld Backpack item (`traveler_backpack`)
    comps = {
        "minecraft:item_name": {"text": "Ba Lô Thám Hiểm • Bậc I (9 Ô)", "color": "#4ADE80", "bold": True},
        "minecraft:item_model": "trip_monogatari:backpack/explorer_default",
        "minecraft:max_stack_size": 1,
        "minecraft:rarity": "rare",
        # Intentionally NO minecraft:equippable — strictly handheld portable storage!
        "minecraft:custom_data": {
            "trip_monogatari:item": "traveler_backpack",
            "trip_monogatari:is_backpack": True,
            "trip_monogatari:backpack_id": "main",
            "trip_monogatari:backpack_slots": 9,
            "trip_monogatari:backpack_skin": "explorer_default",
        },
    }
    lore = [
        {"text": "Ba Lô Cầm Tay 3D • Mở Rộng 6 Bậc (9 → 18 → 27 → 45 → 90 → 180 Ô)", "color": "gold", "italic": False},
        {"text": "✦ Chuột Phải: Mở kho đồ di động (HỖ TRỢ ĐỂ CẢ HỘP SHULKER!).", "color": "#4ADE80", "italic": False},
        {"text": "✦ Bọc full Sắt/Vàng/Kim Cương/Netherite quanh Ba Lô để lên Bậc II–V (5 giao diện chung).", "color": "#38BDF8", "italic": False},
        {"text": "✦ Bậc VI (180 Ô • 4 Trang): 3 Sao Nether + 1 Vật Phẩm Đặc Biệt → 11 giao diện riêng!", "color": "#C084FC", "italic": False},
        {"text": "Shift + Chuột Phải (hoặc /trip backpack) để xem công thức & nâng trực tiếp.", "color": "gray", "italic": True},
    ]

    lt = {
        "pools": [
            {
                "rolls": 1,
                "entries": [
                    {
                        "type": "minecraft:item",
                        "name": "minecraft:book",
                        "modifier": [
                            {"type": "minecraft:set_components", "components": comps},
                            {"type": "minecraft:set_lore", "entity": "this", "mode": "replace_all", "lore": lore},
                        ],
                    }
                ],
            }
        ]
    }
    lt_path = DST_DP / "loot_table" / "item" / "backpack" / "traveler_backpack.json"
    lt_path.parent.mkdir(parents=True, exist_ok=True)
    lt_path.write_text(json.dumps(lt, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    rec_comps = dict(comps)
    rec_comps["minecraft:lore"] = lore
    recipe = {
        "type": "minecraft:crafting_shaped",
        "category": "equipment",
        "pattern": ["LLL", "LCL", "LLL"],
        "key": {"L": "minecraft:leather", "C": "minecraft:chest"},
        "result": {"id": "minecraft:book", "count": 1, "components": rec_comps},
    }
    rec_path = DST_DP / "recipe" / "backpack_traveler.json"
    rec_path.parent.mkdir(parents=True, exist_ok=True)
    rec_path.write_text(json.dumps(recipe, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(f"[BACKPACK] Built 1 upgradeable handheld backpack (`traveler_backpack`) + {len(BACKPACK_SKINS)} 3D skins.")


def main() -> int:
    purge_removed_expansion_assets()
    build_miner_hat_and_upgradeable_backpack()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
