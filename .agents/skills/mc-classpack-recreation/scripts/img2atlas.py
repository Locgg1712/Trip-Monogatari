#!/usr/bin/env python3
"""img2atlas.py - Convert Nano Banana 3 / AI concept sheets into pixel-perfect Minecraft UV textures.

Bridges high-res AI orthographic sheets (Turnaround, Detail Close-ups, Material Swatches)
into clean, hard-edged, 4-tone-ramp-quantized pixel-art regions compatible with bbgen.Atlas
and mc_lint.py (<= 40 colors, low noise, 1:1 texel density, automatic _e.png emissive layer).

Python usage inside build_<name>.py:
    from bbgen import Model, Atlas
    from img2atlas import paste_ai_region

    atlas = Atlas(128, 128)
    uv = atlas.paint_box(0, 0, (12, 12, 12), "steel", "steel")
    paste_ai_region(
        atlas,
        "out/shogun/concept/sheet2_details.png",
        crop=(0.05, 0.05, 0.45, 0.45),     # normalized 0..1 or pixel coords
        uv_rect=uv["north"],               # [u1, v1, u2, v2] on atlas
        ramps=["steel", "cloth_r", "gold", "magma"],
        emissive_ramps=["magma"],
        bg_color="auto",                   # flood-fill removes solid sheet bg
        trim_alpha=True,
    )

CLI usage:
    python scripts/img2atlas.py sheet.png --out face.png --size 12x12 ^
        --crop 0.05,0.05,0.45,0.45 --ramps steel,gold,magma --bg auto --trim
"""
import argparse
import collections
import os
import sys
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bbgen import RAMPS, EMISSIVE


def _hex_rgb(c):
    c = c.lstrip("#")
    return (int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16))


def _color_dist_sq(a, b):
    """Perceptual redmean-weighted squared RGB distance."""
    rmean = (a[0] + b[0]) * 0.5
    dr = a[0] - b[0]
    dg = a[1] - b[1]
    db = a[2] - b[2]
    return (2.0 + rmean / 256.0) * dr * dr + 4.0 * dg * dg + (2.0 + (255.0 - rmean) / 256.0) * db * db


def build_palette(ramps, extra_colors=None, emissive_ramps=None):
    """Build (palette_rgbs, emissive_rgbs) from bbgen ramp names and optional hex extras."""
    palette = []
    emissive = set()
    em_set = set(emissive_ramps) if emissive_ramps is not None else set(EMISSIVE)

    for r in ramps:
        if isinstance(r, str):
            if r not in RAMPS:
                raise ValueError(f"Unknown ramp '{r}'. Available: {', '.join(sorted(RAMPS))}")
            cols = [_hex_rgb(h) for h in RAMPS[r]]
            is_em = r in em_set
        else:
            cols = [_hex_rgb(h) if isinstance(h, str) else tuple(h[:3]) for h in r]
            is_em = False
        for c in cols:
            if c not in palette:
                palette.append(c)
            if is_em:
                emissive.add(c)

    for h in extra_colors or []:
        c = _hex_rgb(h) if isinstance(h, str) else tuple(h[:3])
        if c not in palette:
            palette.append(c)

    if not palette:
        raise ValueError("Palette cannot be empty.")
    return palette, emissive


def _resolve_crop(img, crop):
    w, h = img.size
    if crop is None:
        return (0, 0, w, h)
    x1, y1, x2, y2 = crop
    if max(abs(x1), abs(y1), abs(x2), abs(y2)) <= 1.0 + 1e-6:
        box = (int(round(x1 * w)), int(round(y1 * h)), int(round(x2 * w)), int(round(y2 * h)))
    else:
        box = (int(round(x1)), int(round(y1)), int(round(x2)), int(round(y2)))
    box = (max(0, min(w - 1, box[0])), max(0, min(h - 1, box[1])),
           max(1, min(w, box[2])), max(1, min(h, box[3])))
    if box[2] <= box[0] or box[3] <= box[1]:
        raise ValueError(f"Invalid crop box {crop} -> {box} for image size {(w, h)}")
    return box


def _detect_corner_bg(img):
    w, h = img.size
    px = img.load()
    corners = [px[0, 0][:3], px[w - 1, 0][:3], px[0, h - 1][:3], px[w - 1, h - 1][:3]]
    # Pick corner closest to the others (robust if 1 corner touches art)
    best = min(corners, key=lambda c: sum(_color_dist_sq(c, o) for o in corners))
    return best


def _remove_bg_flood(img, bg_rgb, tolerance=28):
    """Flood-fill from all border pixels matching bg_rgb within perceptual tolerance."""
    out = img.convert("RGBA").copy()
    w, h = out.size
    px = out.load()
    # Scale tolerance to perceptual distance (~9 * tol^2 matches RGB euclidean tol)
    thresh_sq = 9.0 * (tolerance * tolerance)

    visited = bytearray(w * h)
    q = collections.deque()

    def try_push(x, y):
        idx = y * w + x
        if visited[idx]:
            return
        r, g, b, a = px[x, y]
        if a < 128 or _color_dist_sq((r, g, b), bg_rgb) <= thresh_sq:
            visited[idx] = 1
            q.append((x, y))

    for x in range(w):
        try_push(x, 0)
        try_push(x, h - 1)
    for y in range(h):
        try_push(0, y)
        try_push(w - 1, y)

    while q:
        x, y = q.popleft()
        px[x, y] = (0, 0, 0, 0)
        if x > 0:
            try_push(x - 1, y)
        if x + 1 < w:
            try_push(x + 1, y)
        if y > 0:
            try_push(x, y - 1)
        if y + 1 < h:
            try_push(x, y + 1)
    return out


def _despeckle_rgba(img, emissive_rgbs):
    """Remove isolated 1px speckles while preserving emissive accents and silhouette edges."""
    w, h = img.size
    if w < 4 or h < 4:
        return img
    src = img.load()
    out = img.copy()
    dst = out.load()
    for y in range(1, h - 1):
        for x in range(1, w - 1):
            c = src[x, y]
            if c[3] == 0 or c[:3] in emissive_rgbs:
                continue
            nbrs = [src[x - 1, y], src[x + 1, y], src[x, y - 1], src[x, y + 1]]
            opaque = [n for n in nbrs if n[3] > 0]
            if len(opaque) < 3 or c in opaque:
                continue
            top, cnt = collections.Counter(opaque).most_common(1)[0]
            if cnt >= 2:
                dst[x, y] = top
    return out


def pixelize_region(
    img_path,
    target_size,
    crop=None,
    ramps=("steel", "stone", "gold"),
    emissive_ramps=None,
    extra_colors=None,
    bg_color=None,
    bg_tolerance=28,
    trim_alpha=False,
    despeckle=True,
    resample="box",
    flip_x=False,
    flip_y=False,
    rotate_cw=0,
):
    """Crop, key background, pixel-snap to target_size (w, h), and quantize to Minecraft ramps.

    resample: 'box' (clean cell average, good for armor/cloth/stone) or
              'nearest' (cell-center sample, best for sharp pixel-art faces/eyes without edge dilution).
    Returns (albedo_img, emissive_img, stats_dict).
    """
    tw, th = int(round(target_size[0])), int(round(target_size[1]))
    if tw <= 0 or th <= 0:
        raise ValueError(f"target_size must be positive, got {target_size}")

    img = Image.open(img_path).convert("RGBA")
    sub = img.crop(_resolve_crop(img, crop))

    if flip_x:
        sub = sub.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    if flip_y:
        sub = sub.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
    if rotate_cw:
        sub = sub.rotate(-rotate_cw, expand=True)

    if bg_color is not None:
        bg_rgb = _detect_corner_bg(sub) if bg_color == "auto" else _hex_rgb(bg_color)
        sub = _remove_bg_flood(sub, bg_rgb, tolerance=bg_tolerance)
        if trim_alpha:
            bbox = sub.getbbox()
            if bbox:
                sub = sub.crop(bbox)

    filt = Image.Resampling.NEAREST if resample == "nearest" else Image.Resampling.BOX
    small = sub.resize((tw, th), filt)

    palette, emissive_rgbs = build_palette(ramps, extra_colors=extra_colors, emissive_ramps=emissive_ramps)

    albedo = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    emit = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    spx = small.load()
    apx = albedo.load()
    epx = emit.load()

    cache = {}
    for y in range(th):
        for x in range(tw):
            r, g, b, a = spx[x, y]
            if a < 128:
                continue
            key = (r, g, b)
            best = cache.get(key)
            if best is None:
                best = min(palette, key=lambda p: _color_dist_sq(key, p))
                cache[key] = best
            apx[x, y] = (best[0], best[1], best[2], 255)

    if despeckle:
        albedo = _despeckle_rgba(albedo, emissive_rgbs)
        apx = albedo.load()

    # Populate emissive layer from final quantized albedo
    em_count = 0
    unique_cols = set()
    for y in range(th):
        for x in range(tw):
            c = apx[x, y]
            if c[3] == 0:
                continue
            unique_cols.add(c[:3])
            if c[:3] in emissive_rgbs:
                epx[x, y] = c
                em_count += 1

    noisy = tot = 0
    for y in range(th - 1):
        for x in range(tw - 1):
            if apx[x, y][3] == 0:
                continue
            tot += 1
            if apx[x, y] != apx[x + 1, y] and apx[x, y] != apx[x, y + 1] and apx[x + 1, y] != apx[x + 1, y + 1]:
                noisy += 1

    stats = {
        "size": (tw, th),
        "unique_colors": len(unique_cols),
        "emissive_pixels": em_count,
        "noise_ratio": (noisy / tot) if tot else 0.0,
    }
    return albedo, emit, stats


def paste_ai_region(
    atlas,
    img_path,
    crop,
    uv_rect,
    ramps,
    emissive_ramps=None,
    extra_colors=None,
    bg_color=None,
    bg_tolerance=28,
    trim_alpha=False,
    despeckle=True,
    resample="box",
    flip_x=False,
    flip_y=False,
    rotate_cw=0,
    clear_target=False,
    pointed_wingtip=False,
    wingtip_taper_start=0.52,
):
    """Project a cropped AI sheet region directly into a bbgen.Atlas at uv_rect=[u1, v1, u2, v2]."""
    u1, v1, u2, v2 = uv_rect
    fx = flip_x ^ (u2 < u1)
    fy = flip_y ^ (v2 < v1)
    x0, y0 = int(round(min(u1, u2))), int(round(min(v1, v2)))
    tw, th = int(round(abs(u2 - u1))), int(round(abs(v2 - v1)))

    albedo, emit, stats = pixelize_region(
        img_path,
        target_size=(tw, th),
        crop=crop,
        ramps=ramps,
        emissive_ramps=emissive_ramps,
        extra_colors=extra_colors,
        bg_color=bg_color,
        bg_tolerance=bg_tolerance,
        trim_alpha=trim_alpha,
        despeckle=despeckle,
        resample=resample,
        flip_x=fx,
        flip_y=fy,
        rotate_cw=rotate_cw,
    )
    if pointed_wingtip:
        enforce_pointed_wingtip(albedo, emit, tip_on_right=(u2 >= u1), taper_start=wingtip_taper_start)

    apx = atlas.img.load()
    epx = atlas.emit.load()
    spx = albedo.load()
    sepx = emit.load()

    for j in range(th):
        for i in range(tw):
            dx, dy = x0 + i, y0 + j
            if not (0 <= dx < atlas.w and 0 <= dy < atlas.h):
                continue
            c = spx[i, j]
            if c[3] > 0:
                apx[dx, dy] = c
                if sepx[i, j][3] > 0:
                    epx[dx, dy] = sepx[i, j]
                elif clear_target:
                    epx[dx, dy] = (0, 0, 0, 0)
            elif clear_target:
                apx[dx, dy] = (0, 0, 0, 0)
                epx[dx, dy] = (0, 0, 0, 0)

    return stats


def project_emissive_guide(atlas, img_path, crop, uv_rect, color_hex="#ffd25a", luma_threshold=70, paint_albedo=True):
    """Project a dark-background emissive guide (Sheet 3) onto atlas.emit (and optionally atlas.img)."""
    u1, v1, u2, v2 = uv_rect
    x0, y0 = int(round(min(u1, u2))), int(round(min(v1, v2)))
    tw, th = int(round(abs(u2 - u1))), int(round(abs(v2 - v1)))

    img = Image.open(img_path).convert("RGBA")
    sub = img.crop(_resolve_crop(img, crop)).resize((tw, th), Image.Resampling.BOX)
    if u2 < u1:
        sub = sub.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    if v2 < v1:
        sub = sub.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
    spx = sub.load()
    apx = atlas.img.load()
    epx = atlas.emit.load()
    rgba = _hex_rgb(color_hex) + (255,)

    count = 0
    for j in range(th):
        for i in range(tw):
            r, g, b, a = spx[i, j]
            luma = 0.299 * r + 0.587 * g + 0.114 * b
            if a >= 128 and luma >= luma_threshold:
                dx, dy = x0 + i, y0 + j
                if 0 <= dx < atlas.w and 0 <= dy < atlas.h:
                    epx[dx, dy] = rgba
                    if paint_albedo:
                        apx[dx, dy] = rgba
                    count += 1
    return count


def paste_cross_net(
    atlas,
    img_path,
    cross_crop,
    uv_dict,
    ramps,
    emissive_ramps=None,
    extra_colors=None,
    layout="4x3",
    resample="box",
    despeckle=True,
):
    """Slice an unfolded 6-face cross-net from Sheet 2 directly into all 6 faces of a cube uv_dict.

    Expected standard Blockbench/Minecraft cross-net grid inside `cross_crop`:
      layout="4x3" (default: 4 columns x 3 rows):
        Row 0, Col 1 -> up
        Row 1, Col 0 -> west, Col 1 -> north (front), Col 2 -> east, Col 3 -> south (back)
        Row 2, Col 1 -> down
      layout="3x3" (3 columns x 3 rows, without separate back column):
        Row 0, Col 1 -> up
        Row 1, Col 0 -> west, Col 1 -> north, Col 2 -> east
        Row 2, Col 1 -> down

    Returns dict of per-face stats from paste_ai_region.
    """
    with Image.open(img_path) as img:
        rx1, ry1, rx2, ry2 = _resolve_crop(img, cross_crop)
        w, h = img.size
    x1, y1, x2, y2 = rx1 / w, ry1 / h, rx2 / w, ry2 / h
    cw, ch = x2 - x1, y2 - y1

    cols = 4 if layout == "4x3" else 3
    rows = 3
    dx, dy = cw / cols, ch / rows

    cells = {
        "up":    (1, 0),
        "west":  (0, 1),
        "north": (1, 1),
        "east":  (2, 1),
        "down":  (1, 2),
    }
    if cols == 4:
        cells["south"] = (3, 1)

    results = {}
    for face, (ci, ri) in cells.items():
        if face not in uv_dict:
            continue
        # Slight 3% inner inset avoids gridlines drawn around unfolded cross-net panels
        pad_x, pad_y = dx * 0.03, dy * 0.03
        sub_crop = (
            x1 + ci * dx + pad_x,
            y1 + ri * dy + pad_y,
            x1 + (ci + 1) * dx - pad_x,
            y1 + (ri + 1) * dy - pad_y,
        )
        face_rs = "nearest" if face == "north" else resample
        results[face] = paste_ai_region(
            atlas,
            img_path,
            crop=sub_crop,
            uv_rect=uv_dict[face],
            ramps=ramps,
            emissive_ramps=emissive_ramps,
            extra_colors=extra_colors,
            bg_color=None,
            resample=face_rs,
            despeckle=despeckle if face != "north" else False,
        )
    return results


def enforce_pointed_wingtip(albedo, emit=None, tip_on_right=True, taper_start=0.55):
    """Guarantee an outer wing membrane tapers to a razor-sharp pointed tip (ZERO blunt vertical edge!).

    Masks pixels outside the diagonal wedge from (taper_start*w, bottom) -> (w-1, top-tip)
    so wingtips ALWAYS end in a menacing pointed bat/dragon talon instead of a chopped rectangle.
    """
    w, h = albedo.size
    apx = albedo.load()
    epx = emit.load() if emit is not None else None
    x_start = int(round(w * taper_start))
    # Find topmost opaque row near the outer tip so taper aims cleanly at the leading spar tip!
    tip_y = 0
    for y in range(h):
        xs = range(max(0, w - 4), w) if tip_on_right else range(0, min(4, w))
        if any(apx[x, y][3] > 0 for x in xs):
            tip_y = y
            break
    tip_y = min(tip_y, max(1, h // 4))

    for x in range(w):
        dist = x if tip_on_right else (w - 1 - x)
        if dist < x_start:
            continue
        t = (dist - x_start) / max(1, (w - 1 - x_start))
        # Curved aggressive concave bat-wing underside sweep tapering to 2px razor tip at t=1
        max_y = int(round(h - 1 - (h - 2 - tip_y) * (t ** 0.85)))
        for y in range(max_y + 1, h):
            apx[x, y] = (0, 0, 0, 0)
            if epx is not None:
                epx[x, y] = (0, 0, 0, 0)
    return albedo, emit


def _parse_size(s):
    parts = s.lower().replace("x", ",").split(",")
    return int(parts[0]), int(parts[1])


def _parse_crop(s):
    if not s:
        return None
    vals = [float(v.strip()) for v in s.split(",")]
    if len(vals) != 4:
        raise argparse.ArgumentTypeError("--crop must have 4 comma-separated numbers: x1,y1,x2,y2")
    return tuple(vals)


def main():
    ap = argparse.ArgumentParser(description="Convert AI concept region into pixel-perfect Minecraft texture tile.")
    ap.add_argument("input", help="Source PNG/JPG from Nano Banana 3 or image-generator")
    ap.add_argument("--out", required=True, help="Output albedo PNG path (emissive writes to *_e.png if present)")
    ap.add_argument("--size", required=True, type=_parse_size, help="Target pixel dimensions WxH (e.g. 16x16)")
    ap.add_argument("--crop", type=_parse_crop, default=None, help="Crop box x1,y1,x2,y2 (0..1 normalized or pixels)")
    ap.add_argument("--ramps", default="steel,stone,gold", help="Comma-separated bbgen ramp names")
    ap.add_argument("--emissive", default=None, help="Comma-separated ramp names treated as emissive")
    ap.add_argument("--extra-colors", default=None, help="Comma-separated extra hex colors (e.g. #111111,#ffffff)")
    ap.add_argument("--bg", default=None, help="Background color to key out: 'auto' or #RRGGBB")
    ap.add_argument("--bg-tol", type=int, default=28, help="Background flood-fill tolerance (default 28)")
    ap.add_argument("--trim", action="store_true", help="Tight-crop alpha silhouette after removing background")
    ap.add_argument("--resample", default="box", choices=["box", "nearest"], help="box (default) or nearest (sharp eyes/faces)")
    ap.add_argument("--no-despeckle", action="store_true", help="Disable 1px despeckle pass")
    a = ap.parse_args()

    ramps = [r.strip() for r in a.ramps.split(",") if r.strip()]
    em = [r.strip() for r in a.emissive.split(",") if r.strip()] if a.emissive else None
    extra = [c.strip() for c in a.extra_colors.split(",") if c.strip()] if a.extra_colors else None

    albedo, emit, stats = pixelize_region(
        a.input,
        target_size=a.size,
        crop=a.crop,
        ramps=ramps,
        emissive_ramps=em,
        extra_colors=extra,
        bg_color=a.bg,
        bg_tolerance=a.bg_tol,
        trim_alpha=a.trim,
        despeckle=not a.no_despeckle,
        resample=a.resample,
    )
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    albedo.save(a.out)
    if stats["emissive_pixels"] > 0:
        emit_path = a.out[:-4] + "_e.png" if a.out.lower().endswith(".png") else a.out + "_e.png"
        emit.save(emit_path)
    print(f"Saved {a.out}: {stats['size'][0]}x{stats['size'][1]}px | "
          f"{stats['unique_colors']} colors | noise {stats['noise_ratio']:.1%} | "
          f"{stats['emissive_pixels']} emissive px")


if __name__ == "__main__":
    main()
