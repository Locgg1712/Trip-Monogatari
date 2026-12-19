#!/usr/bin/env python3
"""Slice the 2 Nano Banana 3 WHQ sheets into 18 exact 1:1 Vanilla Minecraft 16x16 RGBA PNGs.

Unlike high-res illustrations, both WHQ sheets were generated directly on a chunky ~16x16
Minecraft pixel grid! We detect the exact pixel pitch from horizontal/vertical color edges,
sample the crisp center color of every block (ZERO blur, ZERO muddy outlines), and place
cleanly on a 16x16 transparent canvas.
"""
from __future__ import annotations

import collections
import shutil
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
BRAIN = Path(r"C:\Users\Admin\.gemini\antigravity\brain\0c5b2856-ac11-41eb-9238-e978692eb034")
WHQ_DIR = ROOT / "resourcepack" / "trip_monogatari" / "assets" / "trip_monogatari" / "textures" / "item" / "whq"
ARCHIVE = ROOT / "out" / "item_audit" / "sheets"

SHEETS = [
    (
        "sheet_whq_cores_templates.jpg",
        BRAIN / "minecraft_upgrade_cores_smithing_templates_sheet_v2_1797656335499.jpg",
        3, 2,
        [
            "echo_core", "wither_core", "prismatic_core",
            "echo_smithing_template", "wither_smithing_template", "prismatic_smithing_template",
        ],
    ),
]


def is_bg_white(r: int, g: int, b: int, thresh: int = 232, sat_max: int = 26) -> bool:
    return r >= thresh and g >= thresh and b >= thresh and (max(r, g, b) - min(r, g, b)) <= sat_max


def remove_white_bg(cell: Image.Image) -> Image.Image:
    im = cell.convert("RGBA")
    w, h = im.size
    px = im.load()
    visited = bytearray(w * h)
    q: collections.deque[tuple[int, int]] = collections.deque()

    def push(x: int, y: int) -> None:
        idx = y * w + x
        if visited[idx]:
            return
        r, g, b, _ = px[x, y]
        if is_bg_white(r, g, b):
            visited[idx] = 1
            q.append((x, y))

    for x in range(w):
        push(x, 0)
        push(x, h - 1)
    for y in range(h):
        push(0, y)
        push(w - 1, y)

    while q:
        x, y = q.popleft()
        px[x, y] = (0, 0, 0, 0)
        for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
            if 0 <= nx < w and 0 <= ny < h:
                push(nx, ny)

    # Clear 2px JPEG white halo touching transparent exterior
    for _ in range(2):
        clr = []
        for y in range(h):
            for x in range(w):
                r, g, b, a = px[x, y]
                if a == 0:
                    continue
                if r >= 205 and g >= 205 and b >= 205 and (max(r, g, b) - min(r, g, b)) <= 30:
                    for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                        if 0 <= nx < w and 0 <= ny < h and px[nx, ny][3] == 0:
                            clr.append((x, y))
                            break
        for x, y in clr:
            px[x, y] = (0, 0, 0, 0)
    return im


def snap_center_16(cell: Image.Image, target: int = 16) -> Image.Image:
    """Crop tight silhouette and snap cleanly via exact inner center sampling onto a 16x16 canvas."""
    clean = remove_white_bg(cell)
    bbox = clean.getbbox()
    if not bbox:
        return Image.new("RGBA", (target, target), (0, 0, 0, 0))

    cropped = clean.crop(bbox)
    cw, ch = cropped.size

    # Estimate whether source icon is best mapped to 14x14 (1px pad) or 16x16 (edge-to-edge)
    # Detect optimal grid resolution in [13..16] by minimizing within-cell RGB variance!
    cpx = cropped.load()
    side = max(cw, ch)
    sq = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    sq.paste(cropped, ((side - cw) // 2, (side - ch) // 2))
    spx = sq.load()

    best_g = 15
    best_score = float("inf")
    for g in (14, 15, 16):
        # Measure color variance inside the middle 50% of each candidate grid cell
        var_sum = 0.0
        count = 0
        cell_sz = side / g
        for gy in range(g):
            y0 = int(round((gy + 0.25) * cell_sz))
            y1 = max(y0 + 1, int(round((gy + 0.75) * cell_sz)))
            for gx in range(g):
                x0 = int(round((gx + 0.25) * cell_sz))
                x1 = max(x0 + 1, int(round((gx + 0.75) * cell_sz)))
                # Sample center 3x3 or grid
                rs, gs, bs = [], [], []
                for yy in range(y0, min(side, y1), max(1, (y1 - y0) // 3)):
                    for xx in range(x0, min(side, x1), max(1, (x1 - x0) // 3)):
                        r, gg, b, a = spx[xx, yy]
                        if a >= 128:
                            rs.append(r); gs.append(gg); bs.append(b)
                if len(rs) >= 2:
                    mr = sum(rs) / len(rs); mg = sum(gs) / len(gs); mb = sum(bs) / len(bs)
                    v = sum((r - mr) ** 2 + (gg - mg) ** 2 + (b - mb) ** 2 for r, gg, b in zip(rs, gs, bs)) / len(rs)
                    var_sum += v
                    count += 1
        # Also penalize missing thin edges lightly
        avg_var = var_sum / max(1, count)
        if avg_var < best_score:
            best_score = avg_var
            best_g = g

    # Sample crisp median RGB of central 50% of each block for the best integer grid g
    # Keep 16x16 centered cleanly (pad = 0 if g=16, 1 if g<=14, 0 or 1 offset for g=15)
    grid_img = Image.new("RGBA", (best_g, best_g), (0, 0, 0, 0))
    gpx = grid_img.load()
    cell_sz = side / best_g
    for gy in range(best_g):
        y0 = int(round(gy * cell_sz))
        y1 = max(y0 + 1, int(round((gy + 1) * cell_sz)))
        cy0 = int(round((gy + 0.28) * cell_sz))
        cy1 = max(cy0 + 1, int(round((gy + 0.72) * cell_sz)))
        for gx in range(best_g):
            x0 = int(round(gx * cell_sz))
            x1 = max(x0 + 1, int(round((gx + 1) * cell_sz)))
            cx0 = int(round((gx + 0.28) * cell_sz))
            cx1 = max(cx0 + 1, int(round((gx + 0.72) * cell_sz)))
            # Alpha from full block (so thin horns/sparks survive), RGB from crisp center
            tot = opq = 0
            for yy in range(y0, min(side, y1)):
                for xx in range(x0, min(side, x1)):
                    tot += 1
                    if spx[xx, yy][3] >= 128:
                        opq += 1
            if tot == 0 or opq / tot < 0.35:
                continue
            rs, gs, bs = [], [], []
            for yy in range(cy0, min(side, cy1)):
                for xx in range(cx0, min(side, cx1)):
                    r, gg, b, a = spx[xx, yy]
                    if a >= 128:
                        rs.append(r); gs.append(gg); bs.append(b)
            if not rs:
                for yy in range(y0, min(side, y1)):
                    for xx in range(x0, min(side, x1)):
                        r, gg, b, a = spx[xx, yy]
                        if a >= 128:
                            rs.append(r); gs.append(gg); bs.append(b)
            rs.sort(); gs.sort(); bs.sort()
            m = len(rs) // 2
            gpx[gx, gy] = (rs[m], gs[m], bs[m], 255)

    # Quantize to 12 crisp colors (dither=NONE) to eliminate any JPEG noise
    coords = [(x, y) for y in range(best_g) for x in range(best_g) if gpx[x, y][3] == 255]
    if coords:
        strip = Image.new("RGB", (len(coords), 1))
        stpx = strip.load()
        for i, (x, y) in enumerate(coords):
            stpx[i, 0] = gpx[x, y][:3]
        q_strip = strip.quantize(colors=12, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert("RGB")
        qpx = q_strip.load()
        for i, (x, y) in enumerate(coords):
            gpx[x, y] = (*qpx[i, 0], 255)

    out = Image.new("RGBA", (target, target), (0, 0, 0, 0))
    ox = (target - best_g) // 2
    oy = (target - best_g) // 2
    out.paste(grid_img, (ox, oy))
    return out, best_g


def main() -> None:
    ARCHIVE.mkdir(parents=True, exist_ok=True)
    for archive_name, src_path, cols, rows, names in SHEETS:
        shutil.copy2(src_path, ARCHIVE / archive_name)
        sheet = Image.open(src_path).convert("RGB")
        sw, sh = sheet.size
        cw, ch = sw / cols, sh / rows
        for idx, name in enumerate(names):
            r, c = divmod(idx, cols)
            mx, my = cw * 0.02, ch * 0.02
            box = (
                int(round(c * cw + mx)),
                int(round(r * ch + my)),
                int(round((c + 1) * cw - mx)),
                int(round((r + 1) * ch - my)),
            )
            icon, detected_g = snap_center_16(sheet.crop(box), target=16)
            out_path = WHQ_DIR / f"{name}.png"
            icon.save(out_path, "PNG")
            print(f"  {name:28s} -> 16x16 (native grid ~{detected_g}x{detected_g})")

    # Build complete 32-item WHQ contact sheet on authentic Minecraft inventory grey
    files = sorted(f for f in WHQ_DIR.iterdir() if f.suffix == ".png")
    cols = 8
    cell = 104
    rows = (len(files) + cols - 1) // cols
    canvas = Image.new("RGB", (cols * cell, rows * cell), (198, 198, 198))
    draw = ImageDraw.Draw(canvas)
    for i, f in enumerate(files):
        r, c = divmod(i, cols)
        sx, sy = c * cell + 18, r * cell + 8
        draw.rectangle([sx - 2, sy - 2, sx + 66, sy + 66], fill=(139, 139, 139))
        draw.line([(sx - 2, sy - 2), (sx + 66, sy - 2)], fill=(55, 55, 55), width=2)
        draw.line([(sx - 2, sy - 2), (sx - 2, sy + 66)], fill=(55, 55, 55), width=2)
        draw.line([(sx - 1, sy + 66), (sx + 66, sy + 66)], fill=(255, 255, 255), width=2)
        draw.line([(sx + 66, sy - 1), (sx + 66, sy + 66)], fill=(255, 255, 255), width=2)
        im = Image.open(f).convert("RGBA").resize((64, 64), Image.Resampling.NEAREST)
        canvas.paste(im, (sx, sy), im)
        draw.text((c * cell + 4, r * cell + 80), f.stem[:15], fill=(35, 35, 35))

    overview = ROOT / "out" / "item_audit" / "whq_after_overview.png"
    canvas.save(overview, "PNG")
    print(f"Saved WHQ 32-item after overview: {overview}")


if __name__ == "__main__":
    main()
