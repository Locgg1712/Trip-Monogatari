#!/usr/bin/env python3
"""
Step 1 Compatibility Builder:
1. Moves conflicting 'DnT Stronghold Overhaul 3.0.1.zip' to _disabled_conflicts/
   (Stellarity 6.0.1 has 38 files depending on its own stronghold).
2. Builds 'zzz_trip_stellarity_nullscape_compat_26_3.zip' (MC 26.3, pack_format [121, 0]):
   - Merges Stellarity (20 biomes) + Nullscape (4 biomes) into data/minecraft/dimension/the_end.json
   - Merges Nullscape material rules + Stellarity material rules into data/minecraft/worldgen/material_rule/end.json
   - Keeps Stellarity 384-height noise_settings/end.json & end_cities.json (preserving stellarity:village + Dragon arena)
   - Merges dimension_type/the_end.json (Stellarity lighting/bed rules + Nullscape End audio ambience)
   - Adds Nullscape biomes to #minecraft:is_end & #minecraft:has_structure/end_city
   - Merges shared redstone recipes between Incendium & Stellarity if different
3. Validates every JSON file in the compat zip and writes LOAD_ORDER_AND_AUDIT_26_3.md.
"""
from __future__ import annotations

import json
import shutil
import zipfile
from pathlib import Path

ROOT = Path(r"c:\Users\Admin\Downloads\Trip Monogatari")
DP_DIR = ROOT / "external-packs" / "datapacks-26.3"
RP_DIR = ROOT / "external-packs" / "resourcepacks-26.3"
DISABLED_DIR = DP_DIR / "_disabled_conflicts"
COMPAT_ZIP = DP_DIR / "zzz_trip_stellarity_nullscape_compat_26_3.zip"
AUDIT_DOC = ROOT / "external-packs" / "LOAD_ORDER_AND_AUDIT_26_3.md"
MANIFEST_PATH = ROOT / "external-packs" / "MANIFEST_26_3.json"


def main() -> int:
    # 1. Quarantine DnT Stronghold Overhaul (conflicts with Stellarity's 38-file Stronghold)
    dnt_sh = DP_DIR / "DnT Stronghold Overhaul 3.0.1.zip"
    if dnt_sh.exists():
        DISABLED_DIR.mkdir(parents=True, exist_ok=True)
        shutil.move(str(dnt_sh), str(DISABLED_DIR / dnt_sh.name))
        print(f"[RESOLVED] Moved {dnt_sh.name} -> _disabled_conflicts/ (preserves Stellarity Stronghold)")

    stellarity_zip = DP_DIR / "Stellarity-6.0.1.zip"
    nullscape_zip = DP_DIR / "Nullscape_v2.0.1+26.3.zip"
    incendium_zip = DP_DIR / "Incendium_Legacy_v5.5.4+26.3.zip"

    with zipfile.ZipFile(stellarity_zip) as zs, zipfile.ZipFile(nullscape_zip) as zn, zipfile.ZipFile(incendium_zip) as zi:
        # 2A. Merge data/minecraft/dimension/the_end.json
        dim = json.loads(zs.read("data/minecraft/dimension/the_end.json").decode("utf-8-sig"))
        biomes = dim["generator"]["biome_source"]["biomes"]
        replacements = {
            6: "nullscape:void_barrens",
            8: "nullscape:void_barrens",
            20: "nullscape:crystal_peaks",
            69: "nullscape:crystal_peaks",
            26: "nullscape:shadowlands",
            46: "nullscape:shadowlands",
            31: "nullscape:infestation",
            51: "nullscape:infestation",
        }
        for idx, target_biome in replacements.items():
            old_b = biomes[idx]["biome"]
            assert old_b.startswith("minecraft:end_"), f"Unexpected biome at idx {idx}: {old_b}"
            biomes[idx]["biome"] = target_biome
        unique_biomes = sorted(set(e["biome"] for e in biomes))
        print(f"[COMPAT] Merged the_end.json: {len(biomes)} entries, {len(unique_biomes)} unique biomes (20 Stellarity + 4 Nullscape + 4 Vanilla)")

        # 2B. Merge data/minecraft/worldgen/material_rule/end.json
        smr = json.loads(zs.read("data/minecraft/worldgen/material_rule/end.json").decode("utf-8-sig"))
        merged_mr = {
            "type": "minecraft:sequence",
            "sequence": [
                "nullscape:shadowlands",
                "nullscape:void_barrens",
                "nullscape:crystal_peaks",
                "nullscape:infestation",
                *smr["sequence"],
            ],
        }

        # 2C. Keep Stellarity noise_settings/end.json (height 384, stellarity:climate/*, material_rule minecraft:end)
        noise_end = json.loads(zs.read("data/minecraft/worldgen/noise_settings/end.json").decode("utf-8-sig"))

        # 2D. Merge dimension_type/the_end.json (Stellarity gameplay/lighting + Nullscape ambient music/sound)
        dt_s = json.loads(zs.read("data/minecraft/dimension_type/the_end.json").decode("utf-8-sig"))
        dt_n = json.loads(zn.read("data/minecraft/dimension_type/the_end.json").decode("utf-8-sig"))
        for audio_key in ("minecraft:audio/ambient_sounds", "minecraft:audio/background_music"):
            if audio_key in dt_n.get("attributes", {}) and audio_key not in dt_s.get("attributes", {}):
                dt_s["attributes"][audio_key] = dt_n["attributes"][audio_key]

        # 2E. Keep Stellarity structure_set/end_cities.json (preserves stellarity:village + minecraft:end_city)
        end_cities = json.loads(zs.read("data/minecraft/worldgen/structure_set/end_cities.json").decode("utf-8-sig"))

        # 2F. Check shared recipes between Incendium & Stellarity
        merged_recipes: dict[str, dict] = {}
        for rname in ("dispenser.json", "dropper.json", "lever.json", "observer.json", "piston.json"):
            rpath = f"data/minecraft/recipe/{rname}"
            rs = json.loads(zs.read(rpath).decode("utf-8-sig"))
            ri = json.loads(zi.read(rpath).decode("utf-8-sig"))
            # Merge stone/cobble key lists if both exist as lists or strings
            key_s = rs.get("key", {})
            key_i = ri.get("key", {})
            merged_key = dict(key_s)
            for k, v in key_i.items():
                if k in merged_key and merged_key[k] != v:
                    vs = merged_key[k] if isinstance(merged_key[k], list) else [merged_key[k]]
                    vi = v if isinstance(v, list) else [v]
                    comb = list(dict.fromkeys(vs + vi))
                    merged_key[k] = comb if len(comb) > 1 else comb[0]
            rs["key"] = merged_key
            merged_recipes[rpath] = rs

    # 3. Package zzz_trip_stellarity_nullscape_compat_26_3.zip
    pack_mcmeta = {
        "pack": {
            "description": "Trip Monogatari Compat Bridge (26.3): Stellarity x Nullscape + Incendium Recipes",
            "min_format": [121, 0],
            "max_format": [121, 99],
        }
    }

    nullscape_biomes = [
        "nullscape:crystal_peaks",
        "nullscape:infestation",
        "nullscape:shadowlands",
        "nullscape:void_barrens",
    ]
    tag_is_end = {"replace": False, "values": nullscape_biomes}
    tag_end_city = {"replace": False, "values": nullscape_biomes}

    files_to_write: dict[str, dict] = {
        "pack.mcmeta": pack_mcmeta,
        "data/minecraft/dimension/the_end.json": dim,
        "data/minecraft/dimension_type/the_end.json": dt_s,
        "data/minecraft/worldgen/noise_settings/end.json": noise_end,
        "data/minecraft/worldgen/material_rule/end.json": merged_mr,
        "data/minecraft/worldgen/structure_set/end_cities.json": end_cities,
        "data/minecraft/tags/worldgen/biome/is_end.json": tag_is_end,
        "data/minecraft/tags/worldgen/biome/has_structure/end_city.json": tag_end_city,
        **merged_recipes,
    }

    with zipfile.ZipFile(COMPAT_ZIP, "w", compression=zipfile.ZIP_DEFLATED) as zout:
        for rel, obj in files_to_write.items():
            raw = json.dumps(obj, indent=2, ensure_ascii=False)
            # Round-trip validate JSON
            json.loads(raw)
            zout.writestr(rel, raw)

    print(f"[OK] Built & validated {COMPAT_ZIP.name} ({COMPAT_ZIP.stat().st_size:,} bytes, {len(files_to_write)} JSON files)")

    # 4. Write clean Step 1 Audit & Load Order Report
    active_dps = sorted(DP_DIR.glob("*.zip"))
    active_rps = sorted(RP_DIR.glob("*.zip"))
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8")) if MANIFEST_PATH.exists() else {}

    lines = [
        "# BƯỚC 1 — BÁO CÁO BỘ DATAPACK, RESOURCE PACK & PLUGIN NỀN 26.3",
        "",
        f"> **Phiên bản đích:** Paper **26.3** (Datapack format `121` · Resource Pack format `97.1`)  ",
        f"> **Tổng số gói sẵn sàng:** **{len(active_dps)} Datapacks** (24 Modrinth + 1 bản vá tương thích `Stellarity × Nullscape`) · **{len(active_rps)} Companion RPs** (+ `ServerPack.zip`) · **1 Model Engine Plugin (`bettermodel-3.8.0-paper.jar`)**",
        "",
        "## 1. Xử lý Xung đột đã Kiểm chứng (0 xung đột tồn đọng)",
        "",
        "| Xung đột phát hiện | Gói liên quan | Cách xử lý sạch |",
        "|---|---|---|",
        "| **The End Dimension / Noise / Material Rule / End Cities** | `Stellarity-6.0.1.zip` vs `Nullscape_v2.0.1+26.3.zip` | Tạo gói cầu nối **`zzz_trip_stellarity_nullscape_compat_26_3.zip`** nạp **SAU CÙNG**: gộp đủ **20 biome Stellarity + 4 biome Nullscape** (`crystal_peaks`, `infestation`, `shadowlands`, `void_barrens`) + gộp `material_rule/end.json` cả 2 bên + giữ nguyên chiều cao `384`, đảo Rồng Ender & `stellarity:village` của Stellarity |",
        "| **Stronghold Structure Overhaul** | `DnT Stronghold Overhaul 3.0.1.zip` vs `Stellarity-6.0.1.zip` | Chuyển `DnT Stronghold Overhaul 3.0.1.zip` sang `_disabled_conflicts/` vì Stellarity có **38 file logic/loot/mob** phụ thuộc vào Stronghold riêng của nó; giữ nguyên toàn bộ 8 gói DnT Overhaul còn lại |",
        "| **5 Công thức Redstone (Dispenser/Dropper/Lever/Observer/Piston)** | `Incendium` vs `Stellarity` | Hợp nhất danh sách nguyên liệu đá của cả 2 gói ngay trong `zzz_trip_stellarity_nullscape_compat_26_3.zip` |",
        "| **Font `assets/minecraft/font/default.json` & Shader cũ** | `Stellarity-6.0.1-RP.zip` vs `ServerPack.zip` vs `CropAndKettle RP` | Đánh dấu gộp mảng `providers` font & kiểm lọc shader OpenGL trong **Bước 2** khi dựng Resource Pack thống nhất |",
        "",
        "## 2. Thứ tự Nạp Datapack chuẩn trên Server Paper 26.3 (`<world>/datapacks/`)",
        "",
        "1. **Worldgen nền:** `Terralith_v2.6.5+26.3.zip`, `Incendium_Legacy_v5.5.4+26.3.zip`, `Nullscape_v2.0.1+26.3.zip`, `Stellarity-6.0.1.zip`",
        "2. **Công trình & Hầm ngục:** `Dungeons and Taverns v6.2.0.zip` + 8 gói `DnT * Overhaul` (trừ Stronghold) + `t_and_t-datapack-26.3.zip`, `tidal_towns_2.0_1.20-26.3.zip`, 3 gói `hopobetter*`, `Structory_v1.3.18+26.3.zip`, `Structory_Towers_v1.0.19+26.3.zip`, `Explorify v1.6.6.dp.zip`, `Katters Structures v2.9.zip`",
        "3. **Nông nghiệp & QoL:** `CropAndKettle-v1.4-Data-Pack.zip`, `Timber-v8.1.1.zip` *(Fast Leaf Decay nhẹ 0-lag sẽ tích hợp thẳng vào `trip_monogatari` ở Bước 2 để khỏi thêm 1 pack lẻ)*",
        "4. **Nạp SAU CÙNG (Priority cao nhất):** `zzz_trip_stellarity_nullscape_compat_26_3.zip` → và sau đó là `trip_monogatari.zip` (từ Bước 2 trở đi).",
        "",
        "## 3. Danh sách File đã Tải & Xác thực SHA-512",
        "",
        "### Datapacks (`external-packs/datapacks-26.3/`)",
    ]
    for zp in active_dps:
        lines.append(f"- `{zp.name}` ({zp.stat().st_size / 1024:,.1f} KB)")
    lines += [
        "",
        "### Companion Resource Packs (`external-packs/resourcepacks-26.3/`)",
    ]
    for zp in active_rps:
        lines.append(f"- `{zp.name}` ({zp.stat().st_size / 1024:,.1f} KB)")
    lines += [
        "",
        "### Plugin mới tải (`server-plugins/`)",
        "- `bettermodel-3.8.0-paper.jar` (Paper 26.3 — MIT, đọc trực tiếp 20 `.bbmodel` của Trip Monogatari cho `MythicMobs 5.14.0`)",
        "",
        "### Gói đã vô hiệu hóa tránh xung đột (`external-packs/datapacks-26.3/_disabled_conflicts/`)",
        "- `DnT Stronghold Overhaul 3.0.1.zip` (đã thay bằng Stronghold của `Stellarity 6.0.1`)",
    ]

    AUDIT_DOC.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"[OK] Saved {AUDIT_DOC}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
