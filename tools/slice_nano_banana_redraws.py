#!/usr/bin/env python3
"""Slice the 3 Nano Banana redraw sprite sheets (3 Totems, 4 Arrows, 6 Boss Summon Relics)
into razor-sharp, transparent, Jappa-style 16x16 Vanilla Minecraft RGBA PNGs.

Uses connected-component/grid slicing + outline-preserving downsample from `slice_nano_banana_items.py`,
writes directly into `resourcepack/trip_monogatari/assets/trip_monogatari/textures/item/`,
and saves an 8x magnified MC-slot QA contact sheet for visual verification.
"""
from __future__ import annotations

import sys
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
RP_ITEM = ROOT / "resourcepack" / "trip_monogatari" / "assets" / "trip_monogatari" / "textures" / "item"
ARCHIVE = ROOT / "out" / "item_audit" / "sheets"
QA_OUT = ROOT / "out" / "item_audit" / "redraw_13_icons_qa.png"

sys.path.insert(0, str(ROOT / "tools"))
from slice_nano_banana_items import to_minecraft_16px  # noqa: E402

SHEETS = [
    (
        "redraw_totems.jpg", 3, 1,
        [
            ("mod_wave1/totem_of_void", 0, 12, False),
            ("mod_wave1/totem_of_inferno", 0, 12, False),
            ("mod_wave1/totem_of_gale", 0, 12, False),
        ],
    ),
    (
        "redraw_arrows.jpg", 2, 2,
        [
            ("mod_wave1/frost_arrow", 0, 10, False),
            ("mod_wave1/lightning_arrow", 0, 10, False),
            ("mod_wave1/blaze_arrow", 0, 10, False),
            ("mod_wave1/piercing_arrow", 0, 10, False),
        ],
    ),
    (
        "redraw_summons.jpg", 3, 2,
        [
            ("summon/abyssal_pearl_summon", 0, 12, True),
            ("summon/amber_curiosity_summon", 1, 11, False),
            ("summon/coven_chalice_summon", 0, 12, False),
            ("summon/hemolymph_sac", 1, 12, False),
            ("summon/mysterious_worm", 1, 11, False),
            ("summon/nuclear_core_summon", 1, 11, False),
        ],
    ),
]


def main() -> int:
    generated: list[tuple[str, Path]] = []
    for fname, cols, rows, entries in SHEETS:
        sheet = Image.open(ARCHIVE / fname).convert("RGB")
        sw, sh = sheet.size
        cw, ch = sw / cols, sh / rows
        for idx, (rel, pad, max_c, punch) in enumerate(entries):
            r, c = divmod(idx, cols)
            mx, my = cw * 0.02, ch * 0.02
            box = (
                int(round(c * cw + mx)),
                int(round(r * ch + my)),
                int(round((c + 1) * cw - mx)),
                int(round((r + 1) * ch - my)),
            )
            cell = sheet.crop(box)
            icon = to_minecraft_16px(cell, target=16, pad=pad, max_colors=max_c, punch_holes=punch)
            out_path = RP_ITEM / f"{rel}.png"
            out_path.parent.mkdir(parents=True, exist_ok=True)
            icon.save(out_path, "PNG")
            generated.append((rel, out_path))

    # Build magnified QA contact sheet on classic MC GUI grey AND dark obsidian slot side-by-side
    cols_qa = 5
    cell_w, cell_h = 164, 118
    rows_qa = (len(generated) + cols_qa - 1) // cols_qa
    canvas = Image.new("RGB", (cols_qa * cell_w, rows_qa * cell_h), (40, 38, 46))
    draw = ImageDraw.Draw(canvas)

    for i, (rel, p) in enumerate(generated):
        rr, cc = divmod(i, cols_qa)
        x0, y0 = cc * cell_w + 8, rr * cell_h + 8
        im = Image.open(p).convert("RGBA").resize((64, 64), Image.Resampling.NEAREST)

        # Light MC inventory slot
        draw.rectangle([x0, y0, x0 + 68, y0 + 68], fill=(139, 139, 139), outline=(220, 220, 220))
        canvas.paste(im, (x0 + 2, y0 + 2), im)

        # Dark Wiki slot
        dx = x0 + 76
        draw.rectangle([dx, y0, dx + 68, y0 + 68], fill=(19, 17, 23), outline=(140, 112, 60))
        canvas.paste(im, (dx + 2, y0 + 2), im)

        draw.text((x0 + 2, y0 + 78), rel.split("/")[-1], fill=(234, 228, 217))
        draw.text((x0 + 2, y0 + 93), f"16x16 ({rel.split('/')[0]})", fill=(171, 162, 151))

    QA_OUT.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(QA_OUT, "PNG")
    print(f"[OK] Sliced {len(generated)} Nano Banana 16x16 RGBA icons. QA sheet: {QA_OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
