#!/usr/bin/env python3
"""Slice 6 Nano Banana 3 sprite sheets into authentic 16x16 Vanilla Minecraft (Jappa 1.14+) pixel-art PNGs.

Pipeline designed specifically for native 16x16 Minecraft inventory UI (no mixels, no blurry anti-alias):
1. Flood-fill pure white background from cell borders (+ enclosed ring/loop hole punch).
2. Strip 1-2px JPEG white anti-alias halo along exterior edges.
3. Crop tight bounding box, pad to square with 1px breathing margin inside a 16x16 canvas (14x14 content).
4. Outline-preserving 16x16 downsample:
   - Majority/threshold alpha coverage (no lost thin handles, horns, claws, or drips).
   - Interior pixels take crisp median/vibrant color (prevents muddy gray blur).
   - Exterior silhouette pixels receive Jappa-style hue-shifted dark colored outlines (never flat black).
5. Slight saturation/contrast lift + strict 10-color quantization (dither=NONE) matching Mojang 16x16 icons.
6. Outputs a side-by-side QA contact sheet comparing our 16x16 icons directly next to repo 16x16 references (whq/ + fish/).
"""
from __future__ import annotations

import collections
import colorsys
import shutil
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance

ROOT = Path(__file__).resolve().parent.parent
RP_ITEM = ROOT / "resourcepack" / "trip_monogatari" / "assets" / "trip_monogatari" / "textures" / "item"
ARCHIVE = ROOT / "out" / "item_audit" / "sheets"

# Use archived sheets in workspace so script is 100% reproducible standalone
SHEETS = [
    (
        "sheet1_curios.jpg", 4, 4,
        [
            "artifact/cloud_in_a_bottle", "artifact/crystal_heart", "artifact/digging_claws", "artifact/lucky_scarf",
            "artifact/obsidian_skull", "artifact/power_glove", "artifact/running_shoes", "artifact/scarab_amulet",
            "artifact/steadfast_spikes", "artifact/vampiric_ring", "relic/abyssal_tide_core", "relic/challenger_arena_ring",
            "relic/farseer_oracle_eye", "relic/immortal_soul_core", "relic/ironclad_counter_gauntlets", "relic/morbex_soul_ring",
        ],
    ),
    (
        "sheet2_spirit_focus_summon.jpg", 4, 4,
        [
            "spirit/spirit_soul_flame", "spirit/spirit_soul_tide", "spirit/spirit_soul_gale", "spirit/spirit_soul_stone",
            "spirit/spirit_fragment_1", "spirit/spirit_fragment_2", "spirit/spirit_fragment_3", "spirit/torn_spirit_map",
            "focus/blighted_plague_bell", "focus/holy_protective_seal", "focus/tremor_reactor_core", "focus/void_rift_orb",
            "summon/abyssal_pearl_summon", "summon/amber_curiosity_summon", "summon/coven_chalice_summon", "summon/hemolymph_sac",
        ],
    ),
    (
        "sheet3_bending_core_summon.jpg", 4, 4,
        [
            "bending/fire_1", "bending/fire_2", "bending/fire_3", "summon/mysterious_worm",
            "bending/water_1", "bending/water_2", "bending/water_3", "summon/nuclear_core_summon",
            "bending/air_1", "bending/air_2", "bending/air_3", "element_focus",
            "bending/earth_1", "bending/earth_2", "bending/earth_3", "forge_altar_core",
        ],
    ),
    (
        "sheet4_fishing_pouch.jpg", 4, 4,
        [
            "fishing_abyssal_angler", "fishing_amethyst_carp", "fishing_aurora_char", "fishing_cave_blindfish",
            "fishing_frost_cod", "fishing_glacier_pike", "fishing_lunar_koi", "fishing_midnight_lanternfish",
            "fishing_sculk_eel", "fishing_starlight_manta", "fishing_tempest_marlin", "fishing_thunder_barracuda",
            "fishing_crate_common", "fishing_crate_rare", "fishing_crate_abyssal", "curios_pouch",
        ],
    ),
    (
        "sheet5_trophies_a.jpg", 4, 4,
        [
            "trophy/blazing_devil", "trophy/blighted_marrow", "trophy/fair_challenger", "trophy/farseer",
            "trophy/forsaken", "trophy/grimgar_bugbear", "trophy/hullbreaker", "trophy/luxtructosaurus",
            "trophy/magnetron", "trophy/master_samurai", "trophy/mega_knight", "trophy/mimic",
            "trophy/morbex_feared", "trophy/redstone_golem", "trophy/royal_guard", "trophy/the_immortal",
        ],
    ),
    (
        "sheet6_trophies_b_books.jpg", 4, 3,
        [
            "trophy/tremorzilla", "trophy/void_worm", "trophy/warped_mosco", "trophy/witch_sister",
            "blank_codex_book", "boss_guide_book", "class_codex", "fishing_journal",
            "forge_codex", "whq_codex", None, None,
        ],
    ),
]

HOLLOW_LOOP_ITEMS = {
    "artifact/vampiric_ring",
    "artifact/scarab_amulet",
    "relic/challenger_arena_ring",
    "relic/morbex_soul_ring",
    "relic/abyssal_tide_core",
    "spirit/spirit_soul_tide",
    "spirit/spirit_soul_gale",
    "focus/void_rift_orb",
    "summon/abyssal_pearl_summon",
    "trophy/magnetron",
}

# Items whose source art already reads wider/taller with fine tips: fill full 16x16 edge-to-edge (pad=0)
FULL_BLEED_ITEMS = {
    "artifact/running_shoes",
    "artifact/digging_claws",
    "fishing_abyssal_angler",
    "fishing_aurora_char",
    "fishing_glacier_pike",
    "fishing_tempest_marlin",
    "fishing_thunder_barracuda",
    "fishing_sculk_eel",
    "fishing_starlight_manta",
    "trophy/farseer",
    "trophy/forsaken",
    "trophy/mega_knight",
    "trophy/master_samurai",
    "bending/fire_3",
    "bending/air_3",
}


def is_bg_white(r: int, g: int, b: int, thresh: int = 232, sat_max: int = 28) -> bool:
    return r >= thresh and g >= thresh and b >= thresh and (max(r, g, b) - min(r, g, b)) <= sat_max


def punch_interior_white_holes(im: Image.Image, min_area: int = 18) -> None:
    w, h = im.size
    px = im.load()
    visited = bytearray(w * h)
    for y in range(h):
        for x in range(w):
            idx = y * w + x
            if visited[idx]:
                continue
            r, g, b, a = px[x, y]
            if a == 0 or not is_bg_white(r, g, b, thresh=236, sat_max=22):
                continue
            comp: list[tuple[int, int]] = []
            q: collections.deque[tuple[int, int]] = collections.deque([(x, y)])
            visited[idx] = 1
            while q:
                cx, cy = q.popleft()
                comp.append((cx, cy))
                for nx, ny in ((cx - 1, cy), (cx + 1, cy), (cx, cy - 1), (cx, cy + 1)):
                    if 0 <= nx < w and 0 <= ny < h:
                        nidx = ny * w + nx
                        if not visited[nidx]:
                            nr, ng, nb, na = px[nx, ny]
                            if na > 0 and is_bg_white(nr, ng, nb, thresh=236, sat_max=22):
                                visited[nidx] = 1
                                q.append((nx, ny))
            if len(comp) >= min_area:
                for cx, cy in comp:
                    px[cx, cy] = (0, 0, 0, 0)


def remove_white_bg(cell: Image.Image, punch_holes: bool = False) -> Image.Image:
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

    if punch_holes:
        punch_interior_white_holes(im)

    for _ in range(2):
        to_clear = []
        for y in range(h):
            for x in range(w):
                r, g, b, a = px[x, y]
                if a == 0:
                    continue
                if r >= 205 and g >= 205 and b >= 205 and (max(r, g, b) - min(r, g, b)) <= 32:
                    for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                        if 0 <= nx < w and 0 <= ny < h and px[nx, ny][3] == 0:
                            to_clear.append((x, y))
                            break
        for x, y in to_clear:
            px[x, y] = (0, 0, 0, 0)
    return im


def jappa_outline_color(r: int, g: int, b: int) -> tuple[int, int, int]:
    """Shift a pixel color into an authentic Mojang/Jappa dark tinted outline hue."""
    h, s, v = colorsys.rgb_to_hsv(r / 255.0, g / 255.0, b / 255.0)
    # Slightly darken value & keep rich saturation (never flat neutral gray/black)
    if v < 0.22:
        new_v = max(0.08, v * 0.85)
    else:
        new_v = max(0.11, min(0.32, v * 0.42))
    new_s = min(0.92, s * 1.15) if s > 0.08 else s * 0.85
    # Cool-shift highlights slightly like vanilla Jappa outlines
    nr, ng, nb = colorsys.hsv_to_rgb(h, new_s, new_v)
    return (int(round(nr * 255)), int(round(ng * 255)), int(round(nb * 255)))


def to_minecraft_16px(
    cell: Image.Image,
    target: int = 16,
    pad: int = 1,
    max_colors: int = 11,
    punch_holes: bool = False,
) -> Image.Image:
    clean = remove_white_bg(cell, punch_holes=punch_holes)
    bbox = clean.getbbox()
    if not bbox:
        return Image.new("RGBA", (target, target), (0, 0, 0, 0))

    cropped = clean.crop(bbox)
    cw, ch = cropped.size
    side = max(cw, ch)
    sq = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    sq.paste(cropped, ((side - cw) // 2, (side - ch) // 2))

    # Boost saturation & contrast slightly so 16x16 icons pop like vanilla Minecraft items
    rgb_part = sq.convert("RGB")
    rgb_part = ImageEnhance.Color(rgb_part).enhance(1.18)
    rgb_part = ImageEnhance.Contrast(rgb_part).enhance(1.12)
    alpha_part = sq.getchannel("A")
    sq_vivid = Image.merge("RGBA", (*rgb_part.split(), alpha_part))

    inner = target - 2 * pad
    # Custom block-aware downsample to inner x inner grid:
    # - Opaque if >= 34% alpha coverage (preserves thin tips/blades/claws)
    # - Interior samples vibrant central color (median of top-brightest 75% to avoid dark outline bleed)
    small = Image.new("RGBA", (inner, inner), (0, 0, 0, 0))
    spx = sq_vivid.load()
    opx = small.load()

    for gy in range(inner):
        y0 = int(round(gy * side / inner))
        y1 = max(y0 + 1, int(round((gy + 1) * side / inner)))
        for gx in range(inner):
            x0 = int(round(gx * side / inner))
            x1 = max(x0 + 1, int(round((gx + 1) * side / inner)))
            opaque_rgb = []
            total = 0
            for yy in range(y0, min(side, y1)):
                for xx in range(x0, min(side, x1)):
                    r, g, b, a = spx[xx, yy]
                    total += 1
                    if a >= 128:
                        opaque_rgb.append((r, g, b))
            if not total or len(opaque_rgb) / total < 0.34:
                opx[gx, gy] = (0, 0, 0, 0)
                continue
            # Sort by luminance; sample middle-upper brightness so outlines don't turn interior muddy
            opaque_rgb.sort(key=lambda c: c[0] * 0.299 + c[1] * 0.587 + c[2] * 0.114)
            n = len(opaque_rgb)
            # If the cell is mostly dark outline (>55% dark pixels), keep dark!
            dark_count = sum(1 for r, g, b in opaque_rgb if (r * 0.299 + g * 0.587 + b * 0.114) < 58)
            if dark_count / n > 0.52:
                pick_idx = min(n - 1, n // 3)
            else:
                # Filter out dark outline bleed for interior pixel clarity
                bright = [c for c in opaque_rgb if (c[0] * 0.299 + c[1] * 0.587 + c[2] * 0.114) >= 58]
                pool = bright if bright else opaque_rgb
                pick_idx = len(pool) // 2
                opaque_rgb = pool
            r, g, b = opaque_rgb[pick_idx]
            opx[gx, gy] = (r, g, b, 255)

    # Quantize ONLY opaque pixels to crisp Minecraft-style palette (zero dithering!)
    opaque_coords = [(x, y) for y in range(inner) for x in range(inner) if opx[x, y][3] == 255]
    if opaque_coords:
        strip = Image.new("RGB", (len(opaque_coords), 1))
        stpx = strip.load()
        for i, (x, y) in enumerate(opaque_coords):
            stpx[i, 0] = opx[x, y][:3]
        q_strip = strip.quantize(colors=max_colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert("RGB")
        qpx = q_strip.load()
        for i, (x, y) in enumerate(opaque_coords):
            r, g, b = qpx[i, 0]
            opx[x, y] = (r, g, b, 255)

    # Apply subtle Jappa-style crisp outline on exterior boundary pixels (darkens washed edge pixels)
    edge_fixes: list[tuple[int, int, tuple[int, int, int]]] = []
    for y in range(inner):
        for x in range(inner):
            r, g, b, a = opx[x, y]
            if a == 0:
                continue
            is_edge = (x == 0 or y == 0 or x == inner - 1 or y == inner - 1)
            if not is_edge:
                for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                    if opx[nx, ny][3] == 0:
                        is_edge = True
                        break
            if is_edge:
                luma = r * 0.299 + g * 0.587 + b * 0.114
                # Only darken edge pixels that look too bright/flat against dark UI slots
                if luma > 92:
                    # Find darkest opaque neighbor; if already bordered by dark pixel, leave light highlight alone
                    has_dark_nbr = False
                    for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                        if 0 <= nx < inner and 0 <= ny < inner and opx[nx, ny][3] == 255:
                            nr, ng, nb, _ = opx[nx, ny]
                            if (nr * 0.299 + ng * 0.587 + nb * 0.114) < 78:
                                has_dark_nbr = True
                                break
                    if not has_dark_nbr:
                        edge_fixes.append((x, y, jappa_outline_color(r, g, b)))
    for x, y, (nr, ng, nb) in edge_fixes:
        opx[x, y] = (nr, ng, nb, 255)

    out = Image.new("RGBA", (target, target), (0, 0, 0, 0))
    out.paste(small, (pad, pad))
    return out


def main() -> None:
    generated: list[tuple[str, Path]] = []

    for archive_name, cols, rows, names in SHEETS:
        src_path = ARCHIVE / archive_name
        sheet = Image.open(src_path).convert("RGB")
        sw, sh = sheet.size
        cw = sw / cols
        ch = sh / rows

        for idx, rel in enumerate(names):
            if rel is None:
                continue
            r, c = divmod(idx, cols)
            mx, my = cw * 0.015, ch * 0.015
            box = (
                int(round(c * cw + mx)),
                int(round(r * ch + my)),
                int(round((c + 1) * cw - mx)),
                int(round((r + 1) * ch - my)),
            )
            cell = sheet.crop(box)
            # Sheet 6 books look awesome crisp at 16x16 with 1px pad; wide fish/claws use pad=0
            pad = 0 if rel in FULL_BLEED_ITEMS else 1
            # Slightly higher color budget (12) for multi-gem / rainbow items
            max_c = 12 if rel in ("element_focus", "fishing_aurora_char", "whq_codex") else 10
            icon = to_minecraft_16px(
                cell,
                target=16,
                pad=pad,
                max_colors=max_c,
                punch_holes=(rel in HOLLOW_LOOP_ITEMS),
            )
            out_path = RP_ITEM / f"{rel}.png"
            out_path.parent.mkdir(parents=True, exist_ok=True)
            icon.save(out_path, "PNG")
            generated.append((rel, out_path))

    # Build authentic Minecraft inventory GUI-style contact sheet (+ 10 repo 16x16 reference icons at bottom row!)
    refs = [
        ("REF:whq/echo", RP_ITEM / "whq" / "echo_core.png"),
        ("REF:whq/wither", RP_ITEM / "whq" / "wither_core.png"),
        ("REF:whq/prism", RP_ITEM / "whq" / "prismatic_core.png"),
        ("REF:whq/h_pick", RP_ITEM / "whq" / "hell_pickaxe.png"),
        ("REF:whq/w_swd", RP_ITEM / "whq" / "echo_greatsword.png"),
        ("REF:fish/tuna", RP_ITEM / "fish" / "tuna.png"),
        ("REF:fish/blaze", RP_ITEM / "fish" / "blazefish.png"),
        ("REF:fish/glow", RP_ITEM / "fish" / "glowdine.png"),
        ("REF:fish/piran", RP_ITEM / "fish" / "piranha.png"),
        ("REF:fish/soul", RP_ITEM / "fish" / "soulsucker.png"),
    ]
    all_rows = generated + [(k, p) for k, p in refs if p.exists()]

    grid_cols = 10
    cell_px = 104
    grid_rows = (len(all_rows) + grid_cols - 1) // grid_cols
    canvas = Image.new("RGB", (grid_cols * cell_px, grid_rows * cell_px), (198, 198, 198))  # authentic MC GUI grey!
    draw = ImageDraw.Draw(canvas)
    for i, (rel, path) in enumerate(all_rows):
        rr, cc = divmod(i, grid_cols)
        # Draw classic beveled Minecraft inventory slot (#8B8B8B inner, #373737 top/left, #FFFFFF bottom/right)
        sx, sy = cc * cell_px + 18, rr * cell_px + 8
        draw.rectangle([sx - 2, sy - 2, sx + 66, sy + 66], fill=(139, 139, 139))
        draw.line([(sx - 2, sy - 2), (sx + 66, sy - 2)], fill=(55, 55, 55), width=2)
        draw.line([(sx - 2, sy - 2), (sx - 2, sy + 66)], fill=(55, 55, 55), width=2)
        draw.line([(sx - 1, sy + 66), (sx + 66, sy + 66)], fill=(255, 255, 255), width=2)
        draw.line([(sx + 66, sy - 1), (sx + 66, sy + 66)], fill=(255, 255, 255), width=2)

        im = Image.open(path).convert("RGBA").resize((64, 64), Image.Resampling.NEAREST)
        canvas.paste(im, (sx, sy), im)
        short = rel.split("/")[-1][:14]
        color = (140, 20, 20) if rel.startswith("REF:") else (40, 40, 40)
        draw.text((cc * cell_px + 6, rr * cell_px + 80), short, fill=color)

    overview = ROOT / "out" / "item_audit" / "new_items_16px_mc_gui.png"
    canvas.save(overview, "PNG")
    print(f"Converted & wrote {len(generated)} true 16x16 Vanilla Minecraft pixel-art PNGs.")
    print(f"Saved authentic MC GUI preview: {overview}")

    # Apply hand-crafted 16x16 polish for the 16 low-contrast runes/cores/rings
    from polish_16px_icons import apply_all, rebuild_preview
    polished = apply_all()
    print(f"Applied hand-crafted Jappa 16x16 polish to {polished} icons.")
    rebuild_preview()


if __name__ == "__main__":
    main()
