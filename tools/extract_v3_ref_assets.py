#!/usr/bin/env python3
"""
Extract curated Zero-Shader 3D models, VFX indicators, and combat .ogg sounds
from `server-resourcepack tham khao/` into `resourcepack/trip_monogatari/`.

Resolves ItemsAdder `ia:<num>` sprite aliases using BOTH:
  - assets/minecraft/atlases/blocks.json
  - ia_overlay_modern_atlas/assets/minecraft/atlases/blocks.json
and rewrites every texture reference to `trip_monogatari:item/v3_ref/<slug>`.
NEVER copies shaders (.fsh, .vsh, .glsl).
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REF_RP = ROOT / "server-resourcepack tham khao"
DST_RP = ROOT / "resourcepack" / "trip_monogatari"
DST_NS = DST_RP / "assets" / "trip_monogatari"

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

VFX_MODELS = {
    "telegraph_ring": "modelengine/models/pbws_marker/hexadecagon.json",
    "discharge_ring": "modelengine/models/pbws_vfx_discharge/circle.json",
    "discharge_spike": "modelengine/models/pbws_vfx_discharge/spike10.json",
    "heaven_beam": "modelengine/models/heavenbeam/hexadecagon.json",
    "water_bubble": "ero_element_witch_vol_2/models/vfx_bubble_v1_1.json",
    "weapon_rack": "ero_medival_furniture/models/weapon_rack_floor.json",
}

# Maps existing items/<cat>/<id>.json -> source model path inside REF_RP/assets/
WEAPON_UPGRADES = {
    "items/weapon/mjolnir.json": "tdmweaponsreforged/models/magnet_hammer.json",
    "items/weapon/powerfusehammer.json": "tdmweaponsreforged/models/molten_obsidian_hammer.json",
    "items/weapon/dragonslayingblade.json": "deka_weapons_undefined_themes_3/models/deka/weapons/undefined_themes_3/dragon_buster.json",
    "items/weapon/sculkscythe.json": "deka_weapons_warden/models/deka/weapons/warden/echoing_scythe.json",
    "items/weapon/muramasa.json": "japanese_legends/models/samurai_katana.json",
    "items/weapon/hemolymph_claws.json": "newgenmc/models/legendary/soul_gauntlet.json",
    "items/ranged/loki_staff.json": "newgenmc/models/legendary/lich_staff.json",
    "items/focus/tremor_reactor_core.json": "newgenmc/models/item/nether_reactor_core_item.json",
}

COMBAT_SOUNDS = {
    "combat.telegraph_lock": ("combat/telegraph_lock.ogg", "assets/minecraft/sounds/kfx/mark.ogg"),
    "combat.heavy_smash": ("combat/heavy_smash.ogg", "assets/minecraft/sounds/kfx/smash.ogg"),
    "combat.pierce_hit": ("combat/pierce_hit.ogg", "assets/minecraft/sounds/kfx/stab1.ogg"),
    "combat.beam_cannon": ("combat/beam_cannon.ogg", "assets/minecraft/sounds/kfx/cannon.ogg"),
    "combat.phase_shift": ("combat/phase_shift.ogg", "assets/minecraft/sounds/kfx/soul_weaver.ogg"),
    "combat.boss_victory": ("combat/boss_victory.ogg", "assets/minecraft/sounds/custom/victory.ogg"),
    "combat.aura_open": ("combat/aura_open.ogg", "assets/ero_element_witch_vol_2/sounds/aura_open.ogg"),
    "combat.water_splash": ("combat/water_splash.ogg", "assets/ero_element_witch_vol_2/sounds/aura_water_splash.ogg"),
}


def load_ia_sprite_map() -> dict[str, str]:
    ia_map: dict[str, str] = {}
    atlas_paths = [
        REF_RP / "assets/minecraft/atlases/blocks.json",
        REF_RP / "ia_overlay_modern_atlas/assets/minecraft/atlases/blocks.json",
        REF_RP / "ia_overlay_modern_atlas/assets/minecraft/atlases/items.json",
    ]
    for ap in atlas_paths:
        if not ap.exists():
            continue
        data = json.loads(ap.read_text(encoding="utf-8-sig"))
        for src in data.get("sources") or []:
            if not isinstance(src, dict):
                continue
            sprite = src.get("sprite")
            res = src.get("resource")
            if isinstance(sprite, str) and isinstance(res, str) and sprite.startswith("ia:"):
                ia_map[sprite] = res
    return ia_map


def resolve_texture_file(ref: str, ia_map: dict[str, str]) -> tuple[Path, str]:
    mapped = ia_map.get(ref, ref)
    ns, sep, path = mapped.partition(":")
    if not sep:
        ns, path = "minecraft", mapped

    candidates = [
        REF_RP / "assets" / ns / "textures" / f"{path}.png",
        REF_RP / "assets" / ns / "textures" / "item" / f"{path}.png",
        REF_RP / "ia_overlay_modern_atlas" / "assets" / ns / "textures" / f"{path}.png",
    ]
    for cand in candidates:
        if cand.exists():
            slug = f"{ns}_{path}".replace("/", "_").replace("-", "_").lower()
            slug = "".join(ch if (ch.isalnum() or ch == "_") else "_" for ch in slug)
            return cand, slug
    raise FileNotFoundError(f"Missing texture for ref='{ref}' (mapped='{mapped}') in {candidates}")


def copy_clean_model(src_rel: str, dst_model: Path, ia_map: dict[str, str], ensure_vfx_display: bool = False) -> None:
    src_path = REF_RP / "assets" / src_rel
    if not src_path.exists():
        raise FileNotFoundError(f"Missing reference model: {src_path}")
    raw = json.loads(src_path.read_text(encoding="utf-8-sig"))

    cleaned = {k: v for k, v in raw.items() if k in ALLOWED_MODEL_KEYS}
    tex_out: dict[str, str] = {}
    dst_tex_dir = DST_NS / "textures" / "item" / "v3_ref"
    dst_tex_dir.mkdir(parents=True, exist_ok=True)

    for k, tref in (cleaned.get("textures") or {}).items():
        if not isinstance(tref, str):
            continue
        if tref.startswith("#"):
            tex_out[k] = tref
            continue
        src_png, slug = resolve_texture_file(tref, ia_map)
        dst_png = dst_tex_dir / f"{slug}.png"
        shutil.copy2(src_png, dst_png)
        mcmeta_src = Path(f"{src_png}.mcmeta")
        if mcmeta_src.exists():
            shutil.copy2(mcmeta_src, Path(f"{dst_png}.mcmeta"))
        tex_out[k] = f"trip_monogatari:item/v3_ref/{slug}"

    if tex_out:
        cleaned["textures"] = tex_out

    if ensure_vfx_display:
        disp = dict(cleaned.get("display") or {})
        disp.setdefault("fixed", {"rotation": [0, 0, 0], "translation": [0, 0, 0], "scale": [1, 1, 1]})
        disp.setdefault("ground", {"rotation": [0, 0, 0], "translation": [0, 0, 0], "scale": [0.5, 0.5, 0.5]})
        disp.setdefault("head", {"rotation": [0, 0, 0], "translation": [0, 0, 0], "scale": [1, 1, 1]})
        cleaned["display"] = disp

    dst_model.parent.mkdir(parents=True, exist_ok=True)
    dst_model.write_text(json.dumps(cleaned, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def main() -> int:
    if not REF_RP.exists():
        raise SystemExit(f"Reference RP not found: {REF_RP}")

    ia_map = load_ia_sprite_map()
    print(f"[EXTRACT] Loaded {len(ia_map)} ia:<id> atlas mappings.")

    # 1. Extract VFX models & item definitions
    for name, src_rel in VFX_MODELS.items():
        dst_model = DST_NS / "models" / "item" / "vfx" / f"{name}.json"
        copy_clean_model(src_rel, dst_model, ia_map, ensure_vfx_display=True)
        item_def = DST_NS / "items" / "vfx" / f"{name}.json"
        item_def.parent.mkdir(parents=True, exist_ok=True)
        item_def.write_text(
            json.dumps({"model": {"type": "minecraft:model", "model": f"trip_monogatari:item/vfx/{name}"}}, indent=2) + "\n",
            encoding="utf-8",
        )
        print(f"  [VFX] {name} <- {src_rel}")

    # 2. Upgrade target Boss Weapon / Focus models (writing to exact existing model target!)
    for item_rel, src_rel in WEAPON_UPGRADES.items():
        item_path = DST_NS / item_rel
        item_data = json.loads(item_path.read_text(encoding="utf-8-sig"))
        model_ref = item_data["model"]["model"]
        ns, _, mpath = model_ref.partition(":")
        assert ns == "trip_monogatari", f"Unexpected namespace in {item_rel}: {model_ref}"
        dst_model = DST_NS / "models" / f"{mpath}.json"
        copy_clean_model(src_rel, dst_model, ia_map, ensure_vfx_display=False)
        print(f"  [UPGRADE] {item_rel} ({model_ref}) <- {src_rel}")

    # 3. Extract combat .ogg sounds & write assets/trip_monogatari/sounds.json
    sounds_json_path = DST_NS / "sounds.json"
    sounds_data: dict = {}
    if sounds_json_path.exists():
        sounds_data = json.loads(sounds_json_path.read_text(encoding="utf-8-sig"))

    for evt_key, (dst_ogg_rel, src_ogg_rel) in COMBAT_SOUNDS.items():
        src_ogg = REF_RP / src_ogg_rel
        if not src_ogg.exists():
            raise FileNotFoundError(f"Missing sound file: {src_ogg}")
        dst_ogg = DST_NS / "sounds" / dst_ogg_rel
        dst_ogg.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src_ogg, dst_ogg)
        sound_name = "trip_monogatari:" + dst_ogg_rel[:-4]
        sounds_data[evt_key] = {
            "category": "hostile",
            "sounds": [{"name": sound_name, "stream": False}],
        }
        print(f"  [SFX] {evt_key} <- {src_ogg_rel}")

    sounds_json_path.write_text(json.dumps(sounds_data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("[EXTRACT] Done — zero shaders touched.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
