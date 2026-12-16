#!/usr/bin/env python3
"""
Trip Monogatari — Zephyra (Linh The Phong) V3 Production Model Builder.

Strictly implements:
  - User's Zephyra Concept Sheet (celestial gold segmented halo arch with 3 glowing sky-cyan wind lanterns,
    serene cloud-white mask with glowing cyan eyes & stepped ear-wing crests & gold monastery crown,
    white+gold+turquoise ceremonial robe with central diamond cyan core & gold sash, wide flared white
    monk sleeves with sweeping billowing sky-cyan wind ribbons, floating tapered multi-panel lower robe
    with glowing cyan energy tip — NO heavy boots, NO bird wings!)
  - TRIP_MONOGATARI_ZEPHYRA_BLOCKBENCH_GUIDE.md (exact 4x4 32x32 128x128 tile atlas layout, exact nested
    group hierarchy root -> body/head/halo/left_arm/right_arm/lower_ribbons/ornaments, 7 animation clips:
    idle, talk, cast, summon, reward, hurt, defeat)
  - Starts from ZEPHYRA_TEXTURE_ATLAS_128.png as base material foundation and refines hero focal tiles
    for Zero-Shader Vanilla Client 26.3 readability.
"""
from __future__ import annotations

import base64
import io
import json
import math
import uuid
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
RP = ROOT / "resourcepack" / "trip_monogatari" / "assets" / "trip_monogatari"
DELIV = ROOT / "spirit_realm_models" / "ancient_spirits" / "zephyra"
BASE_ATLAS = ROOT / "ZEPHYRA_TEXTURE_ATLAS_128.png"
NS = "trip_monogatari"
ATLAS_SZ = 128


def rgba(h: str, a: int = 255) -> tuple[int, int, int, int]:
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


def get_font(size: int, bold: bool = False):
    cands = (
        ["C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/arialbd.ttf"]
        if bold
        else ["C:/Windows/Fonts/segoeui.ttf", "C:/Windows/Fonts/arial.ttf"]
    )
    for c in cands:
        if Path(c).exists():
            return ImageFont.truetype(c, size)
    return ImageFont.load_default()


# Palette from Concept Sheet & TRIP_MONOGATARI_ZEPHYRA_BLOCKBENCH_GUIDE.md §2.3
C_WHITE = rgba("#F5F7FA")     # Pure cloud white
C_CLOUD = rgba("#E2F2F2")     # Soft cloud silk
C_SHAD = rgba("#B4CDD4")      # Cloud shadow
C_SLATE = rgba("#688F9D")     # Muted slate shadow
C_TEAL_D = rgba("#193A4A")    # Deep temple teal
C_TEAL = rgba("#2C7D96")      # Sky teal
C_CYAN = rgba("#4CC6DC")      # Bright wind cyan
C_PALE = rgba("#AEEAF0")      # Pale wind ribbon cyan
C_GLOW = rgba("#7CF2F8")      # Spirit energy glow
C_CORE = rgba("#E6FFFF")      # Bright cyan-white highlight
C_GOLD_D = rgba("#9A7434")    # Shaded gold trim
C_GOLD = rgba("#D9B86C")      # Monastery gold
C_GOLD_L = rgba("#FFF3C6")    # Gold specular highlight

TILES = {
    "cloud_white":  (0, 0),    # Tile 01
    "cloud_shadow": (32, 0),   # Tile 02
    "sky_cyan":     (64, 0),   # Tile 03
    "deep_teal":    (96, 0),   # Tile 04
    "wind_ribbon":  (0, 32),   # Tile 05 (White & sky-cyan flowing ribbon)
    "ice_crystal":  (32, 32),  # Tile 06 (Glowing sky-cyan crystal / energy tip)
    "gold_trim":    (64, 32),  # Tile 07 (Monastery gold crown / waist buckle)
    "spirit_glow":  (96, 32),  # Tile 08 (Gold-framed glowing sky wind lantern!)
    "face_mask":    (0, 64),   # Tile 09 (Serene cloud-white monk mask + glowing cyan eyes!)
    "chest_core":   (32, 64),  # Tile 10 (Gold-framed diamond/square cyan chest core!)
    "dark_metal":   (64, 64),  # Tile 11 (Deep teal temple trim / cuffs)
    "halo":         (96, 64),  # Tile 12 (Ornate monastery gold halo segments!)
    "robe":         (0, 96),   # Tile 13 (Crisp cloud-white ceremonial robe + gold/cyan trim!)
    "wind_rune":    (32, 96),  # Tile 14 (White/cyan center sash + gold wind spiral rune!)
    "cyan_edge":    (64, 96),  # Tile 15 (Cloud-white sleeve with turquoise/gold cuff trim!)
    "highlight":    (96, 96),  # Tile 16 (Radiant cyan-white floating crystal!)
}


def build_zephyra_production_atlas() -> tuple[Image.Image, Image.Image]:
    if BASE_ATLAS.exists():
        img = Image.open(BASE_ATLAS).convert("RGBA").resize((128, 128), Image.NEAREST)
    else:
        img = Image.new("RGBA", (128, 128), C_CLOUD)
    px = img.load()

    def fill_tile(name: str, fn) -> None:
        ox, oy = TILES[name]
        for y in range(32):
            for x in range(32):
                px[ox + x, oy + y] = fn(x, y)

    # Tile 01 (0,0): Crisp Cloud-White Silk with soft sky shading
    def t_cloud(x: int, y: int):
        if x <= 1 or x >= 30 or y <= 1 or y >= 30:
            return C_SHAD
        if y <= 3 or x <= 3:
            return C_WHITE
        if y >= 27:
            return C_PALE
        return C_WHITE if ((x // 5 + y // 5) % 3 != 0) else C_CLOUD

    fill_tile("cloud_white", t_cloud)

    # Tile 05 (0,32): Flowing White & Sky-Cyan Wind Ribbon (signature billowing silk of concept sheet!)
    def t_ribbon(x: int, y: int):
        if y <= 1 or y >= 30:
            return C_TEAL
        if y in (2, 3, 28, 29):
            return C_CYAN
        # Flowing diagonal/wave cyan wind stream across white silk
        wave = int(3.0 * math.sin(x * 0.35))
        if abs((y - 15.5) - wave) <= 3.2:
            return C_GLOW if abs((y - 15.5) - wave) <= 1.2 else C_PALE
        if x <= 2 or x >= 29:
            return C_GOLD if (6 <= y <= 25) else C_CYAN
        return C_WHITE if y < 16 else C_CLOUD

    fill_tile("wind_ribbon", t_ribbon)

    # Tile 06 (32,32): Sky-Cyan Flowing Mantle & Energy Tail
    def t_crystal(x: int, y: int):
        if x <= 1 or x >= 30 or y <= 1 or y >= 30:
            return C_TEAL
        if x in (2, 29):
            return C_GOLD if y < 22 else C_CORE
        if y >= 24:
            return C_CORE if (8 <= x <= 23) else C_GLOW
        if y >= 18:
            return C_GLOW if (5 <= x <= 26) else C_CYAN
        return C_PALE if (x + y) % 5 != 0 else C_CYAN

    fill_tile("ice_crystal", t_crystal)

    # Tile 07 (64,32): Monastery Gold Trim & Crown Crest with Cyan Gem
    def t_gold(x: int, y: int):
        if x <= 1 or x >= 30 or y <= 1 or y >= 30:
            return C_GOLD_D
        if 11 <= x <= 20 and 11 <= y <= 20:
            if 13 <= x <= 18 and 13 <= y <= 18:
                return C_CORE
            return C_CYAN
        if y <= 5 or x <= 5:
            return C_GOLD_L
        return C_GOLD

    fill_tile("gold_trim", t_gold)

    # Tile 08 (96,32): Glowing Sky Wind Lantern (gold lantern frame + glowing cyan crystal inside!)
    def t_lantern(x: int, y: int):
        if x <= 1 or x >= 30 or y <= 1 or y >= 30:
            return C_GOLD_D
        if x in (2, 3, 28, 29) or y in (2, 3, 28, 29):
            return C_GOLD if (y < 16) else C_GOLD_D
        if x == 4 or x == 27 or y == 4 or y == 27:
            return C_TEAL_D
        d = max(abs(x - 15.5), abs(y - 15.5))
        if d <= 4.5:
            return C_CORE
        if d <= 8.0:
            return C_GLOW
        return C_CYAN

    fill_tile("spirit_glow", t_lantern)

    # Tile 09 (0,64): SERENE ZEPHYRA MASK — Cloud-White Porcelain Face, Gold Forehead Crest & Glowing Turquoise Eyes!
    def t_face(x: int, y: int):
        if x <= 1 or x >= 30 or y <= 1 or y >= 30:
            return C_SHAD
        # Subtle turquoise forehead wind mark
        if 4 <= y <= 7 and 13 <= x <= 18:
            return C_CYAN if (5 <= y <= 6 and 14 <= x <= 17) else C_GOLD
        # Calm glowing rectangular turquoise-cyan eyes with crisp deep-teal brow/liner (y=13..18)
        if 6 <= x <= 12:
            if y == 12:
                return C_TEAL_D
            if 13 <= y <= 17:
                return C_CORE if (8 <= x <= 10 and 14 <= y <= 16) else C_CYAN
            if y == 18:
                return C_SLATE
        if 19 <= x <= 25:
            if y == 12:
                return C_TEAL_D
            if 13 <= y <= 17:
                return C_CORE if (21 <= x <= 23 and 14 <= y <= 16) else C_CYAN
            if y == 18:
                return C_SLATE
        # Cheek soft pale-cyan blush / porcelain contour
        if y >= 24 and (x <= 5 or x >= 26):
            return C_PALE
        if y >= 27:
            return C_SHAD
        return C_WHITE if y < 20 else C_CLOUD

    fill_tile("face_mask", t_face)

    # Tile 10 (32,64): Gold-Framed Diamond/Square Wind Chest Core on White Robe!
    def t_core(x: int, y: int):
        m = max(abs(x - 15.5), abs(y - 15.5))
        if m >= 14.0:
            return C_TEAL_D
        if m >= 11.5:
            return C_GOLD if y < 16 else C_GOLD_D
        if m >= 9.8:
            return C_TEAL_D
        if m >= 6.8:
            return C_CYAN
        if m >= 4.0:
            return C_GLOW
        return C_CORE

    fill_tile("chest_core", t_core)

    # Tile 12 (96,64): Ornate Monastery Gold Halo Arc Segment
    def t_halo(x: int, y: int):
        if x <= 1 or x >= 30 or y <= 1 or y >= 30:
            return C_GOLD_D
        if y <= 5 or x <= 5:
            return C_GOLD_L
        if 12 <= x <= 19 and 12 <= y <= 19:
            return C_GLOW if (14 <= x <= 17 and 14 <= y <= 17) else C_CYAN
        return C_GOLD

    fill_tile("halo", t_halo)

    # Tile 13 (0,96): Crisp Cloud-White Ceremonial Robe with Gold & Sky-Cyan Vertical Trim!
    def t_robe(x: int, y: int):
        if x <= 1 or x >= 30:
            return C_SLATE
        if x in (2, 3, 28, 29):
            return C_GOLD if y < 26 else C_GOLD_L
        if x in (4, 5, 26, 27):
            return C_CYAN if y < 27 else C_GLOW
        if y >= 27:
            return C_GLOW if y >= 29 else C_PALE
        if y <= 2:
            return C_GOLD
        if x in (14, 15, 16, 17):
            return C_PALE if (y % 5 == 0) else C_WHITE
        return C_WHITE if (x % 6 != 0) else C_CLOUD

    fill_tile("robe", t_robe)

    # Tile 14 (32,96): Center White/Cyan Ceremonial Sash with Gold Wind Spiral Emblem!
    def t_rune(x: int, y: int):
        if x <= 1 or x >= 30:
            return C_TEAL_D
        if x in (2, 3, 28, 29):
            return C_GOLD
        if y >= 26:
            return C_CORE if y >= 29 else C_GLOW
        # Ornate gold diamond & cyan core motif in center
        d = abs(x - 15.5) + abs(y - 13.5)
        if abs(d - 7.5) <= 1.1:
            return C_GOLD
        if d <= 3.5:
            return C_CORE if d <= 1.8 else C_GLOW
        if d <= 6.2:
            return C_CYAN
        return C_PALE if (6 <= x <= 25) else C_TEAL

    fill_tile("wind_rune", t_rune)

    # Tile 15 (64,96): Wide White Monk Sleeve with Gold & Turquoise Cuff Trim!
    def t_sleeve(x: int, y: int):
        if x <= 1 or x >= 30 or y <= 1:
            return C_SHAD
        if y >= 26:
            return C_GOLD if y <= 28 else C_GOLD_D
        if y >= 22:
            return C_CYAN if (x % 4 != 0) else C_GLOW
        if y == 21:
            return C_TEAL
        return C_WHITE if y < 14 else C_CLOUD

    fill_tile("cyan_edge", t_sleeve)

    # Tile 16 (96,96): Radiant Cyan-White Wind Crystal Highlight
    def t_hi(x: int, y: int):
        d = abs(x - 15.5) + abs(y - 15.5)
        if d <= 6.0:
            return C_WHITE
        if d <= 11.0:
            return C_CORE
        if d <= 16.0:
            return C_GLOW
        return C_CYAN

    fill_tile("highlight", t_hi)

    uv_img = img.resize((512, 512), Image.NEAREST)
    udr = ImageDraw.Draw(uv_img)
    f_xs = get_font(12, bold=True)
    for tname, (tx, ty) in TILES.items():
        rx, ry = tx * 4, ty * 4
        udr.rectangle([rx, ry, rx + 127, ry + 127], outline=(25, 58, 74, 220), width=1)
        udr.rectangle([rx + 2, ry + 2, rx + 116, ry + 20], fill=(16, 30, 42, 200))
        udr.text((rx + 5, ry + 4), tname, fill=(190, 245, 250, 255), font=f_xs)

    return img, uv_img


# ---------------------------------------------------------------------------
# Zephyra V3 Geometry & Nested Hierarchy Builder
# ---------------------------------------------------------------------------

@dataclass
class Cube:
    name: str
    path: tuple[str, ...]
    frm: tuple[float, float, float]
    to: tuple[float, float, float]
    tile: str
    front_tile: str | None = None
    rot: tuple[float, float, float] = (0.0, 0.0, 0.0)
    origin: tuple[float, float, float] | None = None
    uid: str = field(default_factory=lambda: str(uuid.uuid4()))


class ZephyraV3:
    def __init__(self) -> None:
        self.model_id = "zephyra"
        self.display_name = "Zephyra — Linh Thể Phong (V3 Concept Redesign)"
        self.target_height_blocks = 2.2
        self.cubes: list[Cube] = []
        self.atlas, self.uv_preview = build_zephyra_production_atlas()
        self.group_pivots: dict[tuple[str, ...], tuple[float, float, float]] = {
            ("body",): (0.0, 17.0, 0.0),
            ("body", "torso"): (0.0, 19.0, 0.0),
            ("body", "chest_core"): (0.0, 21.5, -3.0),
            ("body", "back_plate"): (0.0, 20.0, 3.0),
            ("head",): (0.0, 26.5, 0.0),
            ("head", "mask"): (0.0, 29.5, 0.0),
            ("head", "crown_crystals"): (0.0, 33.5, 0.0),
            ("halo",): (0.0, 31.5, 4.2),
            ("halo", "halo_left"): (-9.0, 31.5, 4.2),
            ("halo", "halo_top"): (0.0, 40.5, 4.2),
            ("halo", "halo_right"): (9.0, 31.5, 4.2),
            ("halo", "halo_bottom"): (0.0, 25.0, 4.2),
            ("left_arm",): (-6.8, 24.5, 0.0),
            ("left_arm", "shoulder"): (-7.5, 24.5, 0.0),
            ("left_arm", "wind_sleeve"): (-10.0, 21.0, 0.0),
            ("right_arm",): (6.8, 24.5, 0.0),
            ("right_arm", "shoulder"): (7.5, 24.5, 0.0),
            ("right_arm", "wind_sleeve"): (10.0, 21.0, 0.0),
            ("lower_ribbons",): (0.0, 15.5, 0.0),
            ("lower_ribbons", "ribbon_left"): (-3.8, 15.5, 0.0),
            ("lower_ribbons", "ribbon_center"): (0.0, 15.5, 0.0),
            ("lower_ribbons", "ribbon_right"): (3.8, 15.5, 0.0),
            ("ornaments",): (0.0, 31.5, 4.2),
            ("ornaments", "crystal_left"): (-10.6, 39.2, 4.2),
            ("ornaments", "crystal_right"): (10.6, 39.2, 4.2),
            ("ornaments", "crystal_top"): (0.0, 42.5, 4.2),
        }
        self._build_geometry()

    def box(
        self,
        name: str,
        path: tuple[str, ...],
        c_xz_yb: tuple[float, float, float],
        whd: tuple[float, float, float],
        tile: str,
        *,
        front_tile: str | None = None,
        rot: tuple[float, float, float] = (0.0, 0.0, 0.0),
        origin: tuple[float, float, float] | None = None,
    ) -> None:
        cx, yb, cz = c_xz_yb
        w, h, d = whd
        frm = (cx - w * 0.5, yb, cz - d * 0.5)
        to = (cx + w * 0.5, yb + h, cz + d * 0.5)
        allowed = (-45.0, -22.5, 0.0, 22.5, 45.0)
        mags = [abs(rot[0]), abs(rot[1]), abs(rot[2])]
        dom = mags.index(max(mags))
        srot = [0.0, 0.0, 0.0]
        if mags[dom] > 1e-3:
            srot[dom] = min(allowed, key=lambda a: abs(a - rot[dom]))
        orig = origin if origin is not None else (cx, yb + h * 0.5, cz)
        self.cubes.append(Cube(name, path, frm, to, tile, front_tile, tuple(srot), orig))

    def _build_geometry(self) -> None:
        # 1. FLOATING LOWER RIBBONS (NO heavy boots — tapers gracefully above Y=0 with glowing cyan tip!)
        # Center longest tapered panel + radiant floating energy tail
        self.box("energy_tail_tip", ("lower_ribbons", "ribbon_center"), (0.0, 2.0, 0.2), (2.2, 3.8, 2.2), "highlight")
        self.box("robe_inner_core", ("lower_ribbons", "ribbon_center"), (0.0, 5.6, 0.2), (5.2, 10.2, 4.0), "ice_crystal")
        self.box("ribbon_center_front", ("lower_ribbons", "ribbon_center"), (0.0, 4.8, -2.3), (3.6, 11.4, 1.0), "robe", front_tile="wind_rune")
        self.box("ribbon_center_back", ("lower_ribbons", "ribbon_center"), (0.0, 4.4, 2.6), (4.4, 11.8, 1.0), "ice_crystal", rot=(22.5, 0, 0), origin=(0.0, 15.8, 2.2))

        # Flared left & right split floating robe panels (bottom flares OUTWARD: -22.5 left, +22.5 right!)
        self.box("ribbon_left_front", ("lower_ribbons", "ribbon_left"), (-3.2, 6.2, -1.2), (3.0, 9.8, 1.6), "robe", rot=(0, 0, -22.5), origin=(-2.4, 15.6, -1.2))
        self.box("ribbon_left_outer", ("lower_ribbons", "ribbon_left"), (-5.4, 7.6, 0.6), (2.4, 8.6, 2.6), "wind_ribbon", rot=(0, 0, -45.0), origin=(-3.4, 15.4, 0.6))
        self.box("ribbon_right_front", ("lower_ribbons", "ribbon_right"), (3.2, 6.2, -1.2), (3.0, 9.8, 1.6), "robe", rot=(0, 0, 22.5), origin=(2.4, 15.6, -1.2))
        self.box("ribbon_right_outer", ("lower_ribbons", "ribbon_right"), (5.4, 7.6, 0.6), (2.4, 8.6, 2.6), "wind_ribbon", rot=(0, 0, 45.0), origin=(3.4, 15.4, 0.6))

        # 2. BODY — Narrow Ceremonial White Monastery Torso, Gold Waist Belt, Turquoise Chest Core, Sky Back Mantle!
        self.box("waist_belt", ("body", "torso"), (0.0, 15.4, 0.0), (8.2, 2.2, 5.2), "gold_trim", front_tile="gold_trim")
        self.box("waist_clasp", ("body", "torso"), (0.0, 15.0, -2.8), (2.8, 2.8, 1.0), "chest_core", front_tile="chest_core")
        self.box("torso_main", ("body", "torso"), (0.0, 17.4, 0.0), (8.4, 8.6, 5.0), "robe", front_tile="robe")
        self.box("collar_gold", ("body", "torso"), (0.0, 25.4, 0.0), (7.6, 1.4, 5.4), "gold_trim")

        # Prominent Gold-Framed Turquoise Wind Chest Core
        self.box("chest_core_frame", ("body", "chest_core"), (0.0, 19.6, -2.75), (4.8, 4.8, 0.9), "gold_trim")
        self.box("chest_core_gem", ("body", "chest_core"), (0.0, 20.2, -3.15), (3.6, 3.6, 0.9), "chest_core", front_tile="chest_core")

        # Sky-Cyan & Gold Back Ceremonial Mantle (matches Mặt Sau in concept sheet!)
        self.box("back_mantle_top", ("body", "back_plate"), (0.0, 17.6, 3.0), (7.8, 8.0, 1.4), "ice_crystal")
        self.box("back_ribbon_l", ("body", "back_plate"), (-4.6, 12.0, 3.6), (3.0, 12.0, 1.2), "wind_ribbon", rot=(0, 0, -22.5), origin=(-3.2, 23.8, 3.6))
        self.box("back_ribbon_r", ("body", "back_plate"), (4.6, 12.0, 3.6), (3.0, 12.0, 1.2), "wind_ribbon", rot=(0, 0, 22.5), origin=(3.2, 23.8, 3.6))

        # 3. LEFT & RIGHT ARMS — Wide White Monastery Sleeves + Sweeping Billowing Sky-Cyan Wind Ribbons!
        # Left Shoulder & Outstretched Open Sleeve
        self.box("sh_l_mantle", ("left_arm", "shoulder"), (-6.6, 23.4, 0.0), (5.0, 3.2, 5.6), "cyan_edge", rot=(0, 0, 22.5), origin=(-4.4, 24.6, 0.0))
        self.box("arm_l_sleeve", ("left_arm", "wind_sleeve"), (-10.2, 21.0, -0.4), (5.6, 3.8, 4.4), "cyan_edge", rot=(0, 0, 22.5), origin=(-7.6, 23.2, -0.4))
        self.box("hand_l", ("left_arm", "wind_sleeve"), (-13.2, 20.2, -0.6), (2.4, 2.4, 2.6), "cloud_white")
        # Flowing Multi-Segment Billowing Wind Ribbons streaming gracefully from left sleeve
        self.box("wrib_l_top", ("left_arm", "wind_sleeve"), (-14.8, 22.8, 1.4), (6.0, 2.2, 1.4), "wind_ribbon", rot=(0, 0, -22.5), origin=(-11.8, 23.6, 1.4))
        self.box("wrib_l_mid", ("left_arm", "wind_sleeve"), (-13.0, 17.6, -0.2), (6.6, 2.4, 1.6), "wind_ribbon", rot=(0, 0, 22.5), origin=(-10.2, 19.6, -0.2))
        self.box("wrib_l_low", ("left_arm", "wind_sleeve"), (-17.4, 15.2, 0.8), (5.4, 2.0, 1.4), "ice_crystal", rot=(0, 0, 22.5), origin=(-15.0, 16.6, 0.8))

        # Right Shoulder & Outstretched Open Sleeve
        self.box("sh_r_mantle", ("right_arm", "shoulder"), (6.6, 23.4, 0.0), (5.0, 3.2, 5.6), "cyan_edge", rot=(0, 0, -22.5), origin=(4.4, 24.6, 0.0))
        self.box("arm_r_sleeve", ("right_arm", "wind_sleeve"), (10.2, 21.0, -0.4), (5.6, 3.8, 4.4), "cyan_edge", rot=(0, 0, -22.5), origin=(7.6, 23.2, -0.4))
        self.box("hand_r", ("right_arm", "wind_sleeve"), (13.2, 20.2, -0.6), (2.4, 2.4, 2.6), "cloud_white")
        # Flowing Multi-Segment Billowing Wind Ribbons streaming gracefully from right sleeve
        self.box("wrib_r_top", ("right_arm", "wind_sleeve"), (14.8, 22.8, 1.4), (6.0, 2.2, 1.4), "wind_ribbon", rot=(0, 0, 22.5), origin=(11.8, 23.6, 1.4))
        self.box("wrib_r_mid", ("right_arm", "wind_sleeve"), (13.0, 17.6, -0.2), (6.6, 2.4, 1.6), "wind_ribbon", rot=(0, 0, -22.5), origin=(10.2, 19.6, -0.2))
        self.box("wrib_r_low", ("right_arm", "wind_sleeve"), (17.4, 15.2, 0.8), (5.4, 2.0, 1.4), "ice_crystal", rot=(0, 0, -22.5), origin=(15.0, 16.6, 0.8))

        # 4. HEAD — Serene Cloud-White Mask, Stepped Ear-Wing Crests & Golden Monastery Crown!
        self.box("head_mask", ("head", "mask"), (0.0, 26.8, 0.0), (6.4, 6.4, 6.2), "cloud_white", front_tile="face_mask")
        self.box("head_ear_l", ("head", "mask"), (-4.6, 28.6, 0.2), (3.0, 2.6, 2.0), "cloud_white")
        self.box("head_ear_r", ("head", "mask"), (4.6, 28.6, 0.2), (3.0, 2.6, 2.0), "cloud_white")
        self.box("head_back_hair", ("head", "mask"), (0.0, 27.0, 2.8), (5.8, 5.8, 1.4), "sky_cyan")

        # Golden Monastery Crown Crest with Turquoise Gem + 2 Side Golden Horns!
        self.box("crown_band", ("head", "crown_crystals"), (0.0, 32.8, -0.2), (7.0, 1.4, 6.6), "gold_trim")
        self.box("crown_center_gem", ("head", "crown_crystals"), (0.0, 34.0, -0.8), (2.4, 2.8, 2.0), "chest_core", front_tile="chest_core")
        self.box("crown_horn_l", ("head", "crown_crystals"), (-3.0, 33.8, -0.6), (1.4, 2.6, 1.6), "gold_trim", rot=(0, 0, 22.5))
        self.box("crown_horn_r", ("head", "crown_crystals"), (3.0, 33.8, -0.6), (1.4, 2.6, 1.6), "gold_trim", rot=(0, 0, -22.5))

        # 5. ICONIC GOLDEN SEGMENTED CIRCULAR WIND HALO ARCH BEHIND HEAD & SHOULDERS (7 Golden Segments!)
        hz = 4.2
        self.box("halo_top_c", ("halo", "halo_top"), (0.0, 39.0, hz), (5.8, 1.8, 1.6), "halo")
        self.box("halo_ul", ("halo", "halo_left"), (-5.0, 37.6, hz), (5.4, 1.8, 1.6), "halo", rot=(0, 0, 22.5))
        self.box("halo_ur", ("halo", "halo_right"), (5.0, 37.6, hz), (5.4, 1.8, 1.6), "halo", rot=(0, 0, -22.5))
        self.box("halo_ml", ("halo", "halo_left"), (-8.1, 32.8, hz), (1.8, 5.6, 1.6), "halo", rot=(0, 0, -22.5))
        self.box("halo_mr", ("halo", "halo_right"), (8.1, 32.8, hz), (1.8, 5.6, 1.6), "halo", rot=(0, 0, 22.5))
        self.box("halo_bl", ("halo", "halo_bottom"), (-8.3, 27.6, hz), (1.8, 4.6, 1.6), "halo", rot=(0, 0, 22.5))
        self.box("halo_br", ("halo", "halo_bottom"), (8.3, 27.6, hz), (1.8, 4.6, 1.6), "halo", rot=(0, 0, -22.5))

        # 6. ORNAMENTS — 3 Iconic Glowing Sky-Cyan Wind Lanterns perched around the Halo Arch!
        self.box("lantern_top", ("ornaments", "crystal_top"), (0.0, 41.0, hz - 0.2), (2.6, 3.6, 2.6), "spirit_glow", front_tile="spirit_glow")
        self.box("lantern_left", ("ornaments", "crystal_left"), (-9.6, 36.8, hz - 0.2), (2.6, 3.8, 2.6), "spirit_glow", front_tile="spirit_glow")
        self.box("lantern_right", ("ornaments", "crystal_right"), (9.6, 36.8, hz - 0.2), (2.6, 3.8, 2.6), "spirit_glow", front_tile="spirit_glow")

    def tile_uv_px(self, tile_name: str) -> tuple[int, int, int, int]:
        ox, oy = TILES[tile_name]
        return (ox + 1, oy + 1, ox + 31, oy + 31)

    def build_animations(self) -> list[dict[str, Any]]:
        """All 7 animation clips required by TRIP_MONOGATARI_ZEPHYRA_BLOCKBENCH_GUIDE.md §5."""
        def kf(t: float, x: float, y: float, z: float, ch: str = "rotation"):
            return {
                "channel": ch,
                "data_points": [{"x": str(round(x, 2)), "y": str(round(y, 2)), "z": str(round(z, 2))}],
                "uuid": str(uuid.uuid4()),
                "time": t,
                "color": -1,
                "interpolation": "catmullrom",
            }

        def clip(name: str, length: float, loop: str, tracks: dict[str, list]):
            return {
                "uuid": str(uuid.uuid4()),
                "name": name,
                "loop": loop,
                "override": False,
                "length": length,
                "snapping": 24,
                "animators": {g: {"name": g, "type": "bone", "keyframes": kfs} for g, kfs in tracks.items()},
            }

        return [
            clip("idle", 2.6, "loop", {
                "body": [kf(0.0, 0, 0, 0, "position"), kf(1.3, 0, 2.0, 0, "position"), kf(2.6, 0, 0, 0, "position")],
                "halo": [kf(0.0, 0, 0, 0), kf(1.3, 0, 0, 12), kf(2.6, 0, 0, 0)],
                "lower_ribbons": [kf(0.0, 0, 0, -4), kf(1.3, 0, 0, 4), kf(2.6, 0, 0, -4)],
            }),
            clip("talk", 1.8, "once", {
                "head": [kf(0.0, 0, 0, 0), kf(0.6, -5, -8, 4), kf(1.2, -3, 8, -4), kf(1.8, 0, 0, 0)],
                "chest_core": [kf(0.0, 1, 1, 1, "scale"), kf(0.7, 1.18, 1.18, 1.18, "scale"), kf(1.8, 1, 1, 1, "scale")],
            }),
            clip("cast", 1.4, "once", {
                "left_arm": [kf(0.0, 0, 0, 0), kf(0.5, -24, 0, -28), kf(1.4, 0, 0, 0)],
                "right_arm": [kf(0.0, 0, 0, 0), kf(0.5, -24, 0, 28), kf(1.4, 0, 0, 0)],
                "halo": [kf(0.0, 0, 0, 0), kf(0.7, 0, 0, 180), kf(1.4, 0, 0, 360)],
            }),
            clip("summon", 2.0, "once", {
                "body": [kf(0.0, 0, 0, 0, "position"), kf(1.0, 0, 4.0, 0, "position"), kf(2.0, 0, 0, 0, "position")],
                "ornaments": [kf(0.0, 1, 1, 1, "scale"), kf(1.0, 1.25, 1.25, 1.25, "scale"), kf(2.0, 1, 1, 1, "scale")],
            }),
            clip("reward", 2.4, "once", {
                "halo": [kf(0.0, 1, 1, 1, "scale"), kf(1.2, 0.45, 0.45, 0.45, "scale"), kf(2.4, 1, 1, 1, "scale")],
                "chest_core": [kf(0.0, 0, 0, 0, "position"), kf(1.2, 0, 2.0, -5.0, "position"), kf(2.4, 0, 0, 0, "position")],
            }),
            clip("hurt", 0.5, "once", {
                "body": [kf(0.0, 0, 0, 0), kf(0.15, -14, 0, 6), kf(0.5, 0, 0, 0)],
                "halo": [kf(0.0, 0, 0, 0), kf(0.2, 16, 0, -14), kf(0.5, 0, 0, 0)],
            }),
            clip("defeat", 2.2, "hold", {
                "body": [kf(0.0, 0, 0, 0, "position"), kf(2.2, 0, 6.0, 0, "position")],
                "lower_ribbons": [kf(0.0, 1, 1, 1, "scale"), kf(2.2, 0.2, 0.2, 0.2, "scale")],
            }),
        ]

    def export_bbmodel(self, out_path: Path) -> None:
        buf = io.BytesIO()
        self.atlas.save(buf, format="PNG")
        b64 = base64.b64encode(buf.getvalue()).decode("ascii")

        elements = []
        tree_buckets: dict[tuple[str, ...], list[str]] = {}
        for c in self.cubes:
            tree_buckets.setdefault(c.path, []).append(c.uid)
            u0, v0, u1, v1 = self.tile_uv_px(c.tile)
            fu = self.tile_uv_px(c.front_tile or c.tile)
            el: dict[str, Any] = {
                "name": c.name,
                "box_uv": False,
                "rescale": False,
                "locked": False,
                "from": [round(v, 3) for v in c.frm],
                "to": [round(v, 3) for v in c.to],
                "autouv": 0,
                "color": 0,
                "origin": [round(v, 3) for v in (c.origin or (0, 0, 0))],
                "faces": {
                    "north": {"uv": list(fu), "texture": 0},
                    "south": {"uv": [u0, v0, u1, v1], "texture": 0},
                    "east":  {"uv": [u0, v0, u1, v1], "texture": 0},
                    "west":  {"uv": [u0, v0, u1, v1], "texture": 0},
                    "up":    {"uv": [u0, v0, u1, v1], "texture": 0},
                    "down":  {"uv": [u0, v0, u1, v1], "texture": 0},
                },
                "type": "cube",
                "uuid": c.uid,
            }
            if any(abs(r) > 1e-4 for r in c.rot):
                el["rotation"] = [round(r, 2) for r in c.rot]
            elements.append(el)

        def make_group(name: str, path: tuple[str, ...], children: list) -> dict[str, Any]:
            return {
                "name": name,
                "origin": list(self.group_pivots.get(path, (0.0, 0.0, 0.0))),
                "color": 0,
                "uuid": str(uuid.uuid4()),
                "export": True,
                "mirror_uv": False,
                "isOpen": True,
                "locked": False,
                "visibility": True,
                "autouv": 0,
                "children": children,
            }

        hierarchy_spec = [
            ("body", ["torso", "chest_core", "back_plate"]),
            ("head", ["mask", "crown_crystals"]),
            ("halo", ["halo_left", "halo_top", "halo_right", "halo_bottom"]),
            ("left_arm", ["shoulder", "wind_sleeve"]),
            ("right_arm", ["shoulder", "wind_sleeve"]),
            ("lower_ribbons", ["ribbon_left", "ribbon_center", "ribbon_right"]),
            ("ornaments", ["crystal_left", "crystal_right", "crystal_top"]),
        ]
        top_groups = []
        for parent, subs in hierarchy_spec:
            sub_nodes = []
            for s in subs:
                kids = tree_buckets.get((parent, s), [])
                if kids:
                    sub_nodes.append(make_group(s, (parent, s), kids))
            if sub_nodes:
                top_groups.append(make_group(parent, (parent,), sub_nodes))

        bb = {
            "meta": {"format_version": "4.10", "model_format": "free", "box_uv": False},
            "name": "zephyra",
            "model_identifier": f"{NS}:zephyra",
            "visible_box": [2, 3, 0],
            "resolution": {"width": ATLAS_SZ, "height": ATLAS_SZ},
            "elements": elements,
            "outliner": [make_group("root", ("root",), top_groups)],
            "textures": [{
                "path": "zephyra.png",
                "name": "zephyra.png",
                "folder": "",
                "namespace": NS,
                "id": "0",
                "width": ATLAS_SZ,
                "height": ATLAS_SZ,
                "uv_width": ATLAS_SZ,
                "uv_height": ATLAS_SZ,
                "visible": True,
                "mode": "bitmap",
                "saved": True,
                "uuid": str(uuid.uuid4()),
                "source": f"data:image/png;base64,{b64}",
            }],
            "animations": self.build_animations(),
        }
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(bb, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    def export_mc26_rp(self) -> None:
        tex_p = RP / "textures" / "entity" / "spirit" / "zephyra.png"
        tex_p.parent.mkdir(parents=True, exist_ok=True)
        self.atlas.save(tex_p)

        all_min = [min(c.frm[i] for c in self.cubes) for i in range(3)]
        all_max = [max(c.to[i] for c in self.cubes) for i in range(3)]
        span_y = max(all_max[1] - all_min[1], 1.0)
        max_span = max(all_max[0] - all_min[0], span_y, all_max[2] - all_min[2], 1.0)
        k = min(1.0, 42.0 / max_span)
        cx = (all_min[0] + all_max[0]) * 0.5
        cy_min = all_min[1]
        cz = (all_min[2] + all_max[2]) * 0.5
        y_base = -12.0 if (span_y * k) > 36.0 else -6.0

        def xf(pt: tuple[float, float, float]) -> list[float]:
            return [
                round(max(-15.5, min(31.5, 8.0 + (pt[0] - cx) * k)), 3),
                round(max(-15.5, min(31.5, y_base + (pt[1] - cy_min) * k)), 3),
                round(max(-15.5, min(31.5, 8.0 + (pt[2] - cz) * k)), 3),
            ]

        uv_s = 16.0 / ATLAS_SZ
        elements = []
        for c in self.cubes:
            u0, v0, u1, v1 = [round(v * uv_s, 4) for v in self.tile_uv_px(c.tile)]
            fu = [round(v * uv_s, 4) for v in self.tile_uv_px(c.front_tile or c.tile)]
            el: dict[str, Any] = {
                "from": xf(c.frm),
                "to": xf(c.to),
                "faces": {
                    "north": {"uv": fu, "texture": "#0"},
                    "south": {"uv": [u0, v0, u1, v1], "texture": "#0"},
                    "east":  {"uv": [u0, v0, u1, v1], "texture": "#0"},
                    "west":  {"uv": [u0, v0, u1, v1], "texture": "#0"},
                    "up":    {"uv": [u0, v0, u1, v1], "texture": "#0"},
                    "down":  {"uv": [u0, v0, u1, v1], "texture": "#0"},
                },
            }
            rx, ry, rz = c.rot
            if abs(rx) > 1e-4 or abs(ry) > 1e-4 or abs(rz) > 1e-4:
                if abs(rx) >= abs(ry) and abs(rx) >= abs(rz):
                    axis, ang = "x", rx
                elif abs(ry) >= abs(rz):
                    axis, ang = "y", ry
                else:
                    axis, ang = "z", rz
                el["rotation"] = {"angle": ang, "axis": axis, "origin": xf(c.origin or (0, 0, 0))}
            elements.append(el)

        raw_blocks = (span_y * k) / 16.0
        fixed_s = round(max(0.65, min(1.35, self.target_height_blocks / (raw_blocks * 1.62))), 3)

        model_p = RP / "models" / "spirit" / "zephyra.json"
        model_p.parent.mkdir(parents=True, exist_ok=True)
        model_p.write_text(json.dumps({
            "credit": "Trip Monogatari Zephyra V3 — Concept Art & Guide Production Redesign",
            "texture_size": [ATLAS_SZ, ATLAS_SZ],
            "textures": {
                "0": f"{NS}:entity/spirit/zephyra",
                "particle": f"{NS}:entity/spirit/zephyra",
            },
            "elements": elements,
            "display": {
                "fixed": {"rotation": [0, 180, 0], "translation": [0, 3.0, 0], "scale": [fixed_s, fixed_s, fixed_s]},
                "gui": {"rotation": [20, 145, 0], "translation": [0, -1.5, 0], "scale": [0.46, 0.46, 0.46]},
                "head": {"translation": [0, 8, 0], "scale": [1.0, 1.0, 1.0]},
            },
        }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

        item_p = RP / "items" / "spirit" / "zephyra.json"
        item_p.parent.mkdir(parents=True, exist_ok=True)
        item_p.write_text(json.dumps({
            "model": {"type": "minecraft:model", "model": f"{NS}:spirit/zephyra"}
        }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


# ---------------------------------------------------------------------------
# Z-Buffered Turnaround Renderer
# ---------------------------------------------------------------------------

def _rot_pt(p: np.ndarray, origin: np.ndarray, rot: tuple[float, float, float]) -> np.ndarray:
    v = p - origin
    for axis, deg in zip(("x", "y", "z"), rot):
        if abs(deg) < 1e-5:
            continue
        a = math.radians(deg)
        ca, sa = math.cos(a), math.sin(a)
        if axis == "x":
            v = np.array([v[0], v[1] * ca - v[2] * sa, v[1] * sa + v[2] * ca])
        elif axis == "y":
            v = np.array([v[0] * ca + v[2] * sa, v[1], -v[0] * sa + v[2] * ca])
        else:
            v = np.array([v[0] * ca - v[1] * sa, v[0] * sa + v[1] * ca, v[2]])
    return v + origin


def render_zephyra(
    m: ZephyraV3,
    width: int,
    height: int,
    yaw_deg: float,
    pitch_deg: float,
    *,
    focus_y_range: tuple[float, float] | None = None,
    fixed_scale: float | None = None,
) -> Image.Image:
    tex_arr = np.array(m.atlas.convert("RGBA"))
    tw, th = ATLAS_SZ, ATLAS_SZ
    shades = {"up": 1.0, "north": 0.98, "east": 0.84, "west": 0.88, "south": 0.80, "down": 0.68}

    quads = []
    for c in m.cubes:
        x0, y0, z0 = c.frm
        x1, y1, z1 = c.to
        orig = np.array(c.origin or ((x0 + x1) * 0.5, (y0 + y1) * 0.5, (z0 + z1) * 0.5), dtype=float)
        fverts = {
            "north": [(x0, y1, z0), (x1, y1, z0), (x1, y0, z0), (x0, y0, z0)],
            "south": [(x1, y1, z1), (x0, y1, z1), (x0, y0, z1), (x1, y0, z1)],
            "west":  [(x0, y1, z1), (x0, y1, z0), (x0, y0, z0), (x0, y0, z1)],
            "east":  [(x1, y1, z0), (x1, y1, z1), (x1, y0, z1), (x1, y0, z0)],
            "up":    [(x0, y1, z1), (x1, y1, z1), (x1, y1, z0), (x0, y1, z0)],
            "down":  [(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)],
        }
        for fname, verts in fverts.items():
            pts = np.array([_rot_pt(np.array(v, dtype=float), orig, c.rot) for v in verts])
            pts[:, 2] = -pts[:, 2]
            tname = (c.front_tile or c.tile) if fname == "north" else c.tile
            u0, v0, u1, v1 = m.tile_uv_px(tname)
            quads.append((pts, (u0 / tw, v0 / th, u1 / tw, v1 / th), shades[fname]))

    yaw, pitch = math.radians(yaw_deg), math.radians(pitch_deg)
    cy, sy, cp, sp = math.cos(yaw), math.sin(yaw), math.cos(pitch), math.sin(pitch)
    R = np.array([[1, 0, 0], [0, cp, -sp], [0, sp, cp]], dtype=float) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]], dtype=float)

    all_pts = np.vstack([q[0] for q in quads])
    if focus_y_range is not None:
        center = np.array([0.0, (focus_y_range[0] + focus_y_range[1]) * 0.5, 0.0])
    else:
        center = np.array([0.0, (all_pts[:, 1].min() + all_pts[:, 1].max()) * 0.5, 0.0])

    proj, min_x, max_x, min_y, max_y = [], 1e9, -1e9, 1e9, -1e9
    for pts, uv, sh in quads:
        tp = (pts - center) @ R.T
        min_x = min(min_x, float(tp[:, 0].min()))
        max_x = max(max_x, float(tp[:, 0].max()))
        min_y = min(min_y, float(tp[:, 1].min()))
        max_y = max(max_y, float(tp[:, 1].max()))
        proj.append((tp, uv, sh))

    if fixed_scale is not None:
        scale = fixed_scale
        cx = width * 0.5
        g_pt = (np.array([0.0, 0.0, 0.0]) - center) @ R.T
        cy_off = height * 0.88 + g_pt[1] * scale
    elif focus_y_range is not None:
        scale = (height * 0.84) / max(focus_y_range[1] - focus_y_range[0], 10.0)
        cx, cy_off = width * 0.5, height * 0.5
    else:
        scale = min((width * 0.86) / max(max_x - min_x, 1.0), (height * 0.86) / max(max_y - min_y, 1.0))
        cx = width * 0.5 - (min_x + max_x) * 0.5 * scale
        cy_off = height * 0.5 + (min_y + max_y) * 0.5 * scale

    cbuf = np.zeros((height, width, 4), dtype=np.uint8)
    zbuf = np.full((height, width), -1e9, dtype=np.float32)

    def rtri(p0, p1, p2, t0, t1, t2, sh: float) -> None:
        x0 = max(0, int(math.floor(min(p0[0], p1[0], p2[0]))))
        x1 = min(width - 1, int(math.ceil(max(p0[0], p1[0], p2[0]))))
        y0 = max(0, int(math.floor(min(p0[1], p1[1], p2[1]))))
        y1 = min(height - 1, int(math.ceil(max(p0[1], p1[1], p2[1]))))
        if x0 > x1 or y0 > y1:
            return
        area = (p1[0] - p0[0]) * (p2[1] - p0[1]) - (p2[0] - p0[0]) * (p1[1] - p0[1])
        if abs(area) < 1e-4:
            return
        ia = 1.0 / area
        XX, YY = np.meshgrid(np.arange(x0, x1 + 1, dtype=np.float32) + 0.5, np.arange(y0, y1 + 1, dtype=np.float32) + 0.5)
        w0 = ((p1[0] - XX) * (p2[1] - YY) - (p2[0] - XX) * (p1[1] - YY)) * ia
        w1 = ((p2[0] - XX) * (p0[1] - YY) - (p0[0] - XX) * (p2[1] - YY)) * ia
        w2 = 1.0 - w0 - w1
        mask = (w0 >= -1e-4) & (w1 >= -1e-4) & (w2 >= -1e-4)
        if not np.any(mask):
            return
        zz = w0 * p0[2] + w1 * p1[2] + w2 * p2[2]
        zm = mask & (zz > zbuf[y0 : y1 + 1, x0 : x1 + 1])
        if not np.any(zm):
            return
        uu = w0[zm] * t0[0] + w1[zm] * t1[0] + w2[zm] * t2[0]
        vv = w0[zm] * t0[1] + w1[zm] * t1[1] + w2[zm] * t2[1]
        samp = tex_arr[np.clip((vv * th).astype(np.int32), 0, th - 1), np.clip((uu * tw).astype(np.int32), 0, tw - 1)]
        aok = samp[:, 3] > 20
        if not np.any(aok):
            return
        yi, xi = np.where(zm)
        yi, xi = yi[aok] + y0, xi[aok] + x0
        zbuf[yi, xi] = zz[zm][aok]
        cbuf[yi, xi, :3] = np.clip(samp[aok, :3].astype(np.float32) * sh, 0, 255).astype(np.uint8)
        cbuf[yi, xi, 3] = 255

    for tp, (u0, v0, u1, v1), sh in proj:
        sp = np.zeros((4, 3), dtype=np.float32)
        sp[:, 0] = tp[:, 0] * scale + cx
        sp[:, 1] = -tp[:, 1] * scale + cy_off
        sp[:, 2] = tp[:, 2]
        uvs = [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]
        rtri(sp[0], sp[1], sp[2], uvs[0], uvs[1], uvs[2], sh)
        rtri(sp[0], sp[2], sp[3], uvs[0], uvs[2], uvs[3], sh)
    return Image.fromarray(cbuf, "RGBA")


def save_turnaround(m: ZephyraV3, out_path: Path) -> None:
    W, H = 1600, 680
    sheet = Image.new("RGBA", (W, H), (14, 24, 34, 255))
    dr = ImageDraw.Draw(sheet)
    f_h1 = get_font(24, bold=True)
    f_sm = get_font(14, bold=True)
    f_xs = get_font(12)

    dr.text((24, 14), f"ZEPHYRA — LINH THE PHONG (V3 CONCEPT REDESIGN • {len(m.cubes)} CUBES • 128x128 ZERO-SHADER)", fill=C_PALE, font=f_h1)
    swatches = ["#F5F7FA", "#AEEAF0", "#4CC6DC", "#2C7D96", "#D9B86C", "#FFF3C6"]
    sx = W - 24 - len(swatches) * 76
    for i, hc in enumerate(swatches):
        x = sx + i * 76
        dr.rounded_rectangle([x, 12, x + 68, 34], radius=5, fill=rgba(hc), outline=C_GOLD, width=1)
        dr.text((x + 4, 38), hc, fill=(195, 224, 236, 255), font=f_xs)

    views = [
        ("1. Front (0°)", 0.0, 4.0, None),
        ("2. Back (180°)", 180.0, 4.0, None),
        ("3. Left (90°)", 90.0, 4.0, None),
        ("4. Right (-90°)", -90.0, 4.0, None),
        ("5. Front 3/4", -28.0, 12.0, None),
        ("6. Mask, Halo & Core", -16.0, 6.0, (18.0, 45.0)),
    ]
    cw, ch, gap = 250, 580, 12
    for i, (label, yaw, pitch, fy) in enumerate(views):
        x0 = 20 + i * (cw + gap)
        y0 = 72
        dr.rounded_rectangle([x0, y0, x0 + cw, y0 + ch], radius=12, fill=(20, 34, 46, 255), outline=(88, 178, 198, 255), width=2)
        ren = render_zephyra(m, cw - 12, ch - 46, yaw, pitch, focus_y_range=fy)
        sheet.alpha_composite(ren, (x0 + 6, y0 + 6))
        dr.text((x0 + 12, y0 + ch - 30), label, fill=C_CORE, font=f_sm)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    sheet.convert("RGB").save(out_path)


def main() -> ZephyraV3:
    m = ZephyraV3()
    DELIV.mkdir(parents=True, exist_ok=True)
    m.export_bbmodel(DELIV / "zephyra.bbmodel")
    m.atlas.save(DELIV / "zephyra.png")
    m.uv_preview.save(DELIV / "zephyra_uv.png")
    save_turnaround(m, DELIV / "zephyra_turnaround.png")
    m.export_mc26_rp()
    print(f"[OK] Zephyra V3 built: {len(m.cubes)} cubes | 16-tile 128x128 atlas | 7 animations | .bbmodel + turnaround + MC 26.3 RP!")
    return m


if __name__ == "__main__":
    main()
