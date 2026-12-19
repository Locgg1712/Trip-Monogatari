#!/usr/bin/env python3
"""Mirror real custom Resource Pack icons into `wiki/public/assets/icons/`
and build a QA contact sheet for all 22 newly rendered 3D models.
"""
from __future__ import annotations

import shutil
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
WIKI_ASSETS = ROOT / "wiki" / "public" / "assets"
RP_ITEM = ROOT / "resourcepack" / "trip_monogatari" / "assets" / "trip_monogatari" / "textures" / "item"


def mirror_icons() -> int:
    icons_root = WIKI_ASSETS / "icons"
    count = 0
    for name in [
        "curios_pouch.png",
        "forge_altar_core.png",
        "class_codex.png",
        "boss_guide_book.png",
        "forge_codex.png",
        "whq_codex.png",
        "fishing_journal.png",
        "element_focus.png",
        "blank_codex_book.png",
    ]:
        src = RP_ITEM / name
        if src.exists():
            dst = icons_root / name
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
            count += 1

    for sub in ["summon", "trophy", "mod_wave1", "mod_wave2", "wildlife", "bending", "spirit", "whq", "focus", "relic", "artifact"]:
        sdir = RP_ITEM / sub
        if not sdir.exists():
            continue
        for p in sorted(sdir.glob("*.png")):
            dst = icons_root / sub / p.name
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(p, dst)
            count += 1

    for p in sorted(RP_ITEM.glob("fishing_*.png")):
        dst = icons_root / "fishing_v2" / p.name
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(p, dst)
        count += 1

    return count


def build_qa_sheet() -> Path:
    items = []
    for sub in ["spirits", "wildlife", "backpacks"]:
        sdir = WIKI_ASSETS / sub
        if not sdir.exists():
            continue
        for p in sorted(sdir.glob("*.png")):
            items.append((f"{sub}/{p.stem}", p))

    cols = 6
    cw, ch = 156, 174
    rows = (len(items) + cols - 1) // cols
    canvas = Image.new("RGB", (cols * cw, rows * ch), (21, 19, 25))
    draw = ImageDraw.Draw(canvas)
    for i, (label, p) in enumerate(items):
        r, c = divmod(i, cols)
        x0, y0 = c * cw + 8, r * ch + 8
        draw.rectangle([x0, y0, x0 + 138, y0 + 138], fill=(32, 28, 38), outline=(140, 112, 60))
        im = Image.open(p).convert("RGBA")
        im.thumbnail((128, 128), Image.Resampling.LANCZOS)
        canvas.paste(im, (x0 + (138 - im.width) // 2, y0 + (138 - im.height) // 2), im)
        draw.text((x0 + 2, y0 + 144), label[:22], fill=(234, 228, 217))

    out = ROOT / "out" / "item_audit" / "all_22_3d_renders_qa.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out)
    return out


def slice_wiki_bespoke_icons() -> int:
    src = ROOT / "out" / "item_audit" / "sheets" / "wiki_waystone_variants.jpg"
    if not src.exists():
        return 0
    import sys
    sys.path.insert(0, str(ROOT / "tools"))
    from slice_nano_banana_items import remove_white_bg
    sheet = Image.open(src).convert("RGB")
    sw, sh = sheet.size
    out_dir = WIKI_ASSETS / "icons"
    out_dir.mkdir(parents=True, exist_ok=True)
    for idx, name in enumerate(["waystone_lodestone", "biome_variants"]):
        cell = sheet.crop((int(idx * sw / 2 + 12), 12, int((idx + 1) * sw / 2 - 12), sh - 12))
        clean = remove_white_bg(cell, punch_holes=False)
        bbox = clean.getbbox()
        if not bbox:
            continue
        cropped = clean.crop(bbox)
        side = max(cropped.width, cropped.height)
        sq = Image.new("RGBA", (side, side), (0, 0, 0, 0))
        sq.paste(cropped, ((side - cropped.width) // 2, (side - cropped.height) // 2))
        final = sq.resize((64, 64), Image.Resampling.NEAREST)
        final.save(out_dir / f"{name}.png", "PNG")
    return 2


def main() -> int:
    n = mirror_icons()
    b = slice_wiki_bespoke_icons()
    qa = build_qa_sheet()
    print(f"[OK] Mirrored {n} custom RP icons + sliced {b} bespoke Wiki icons into wiki/public/assets/icons/")
    print(f"[OK] Built 3D render QA sheet: {qa}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
