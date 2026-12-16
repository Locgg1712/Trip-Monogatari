#!/usr/bin/env python3
"""
Trip Monogatari — Cinderheart (Linh The Hoa) V3 Production Model Builder.

Strictly implements:
  - User's 6 Cinderheart Concept Sheets (5-pronged radiant flame crown, glowing amber-gold face
    recessed in obsidian hood, 2-tier gold-trimmed obsidian pauldrons, square glowing furnace core,
    layered crimson+obsidian split monarch robe with gold trim, central fire rune & molten fiery hem,
    sweeping back cloak, molten gauntlets, floating embers)
  - TRIP_MONOGATARI_CINDERHEART_BLOCKBENCH_GUIDE.md (exact 4x4 32x32 128x128 tile atlas layout,
    exact nested group hierarchy, joint pivots, 7 animation clips: idle/talk/summon/cast/reward/hurt/defeat)
  - Uses CINDERHEART_TEXTURE_ATLAS_128.png as the base material texture foundation and refines the
    focal tiles (face, crown, chest core, gold-trimmed crimson robe + fiery hem, fire rune, gold trim)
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
DELIV = ROOT / "spirit_realm_models" / "ancient_spirits" / "cinderheart"
BASE_ATLAS = ROOT / "CINDERHEART_TEXTURE_ATLAS_128.png"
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


# Palette from TRIP_MONOGATARI_CINDERHEART_BLOCKBENCH_GUIDE.md & Concept Sheets
C_OBS = rgba("#1A121B")       # Deep obsidian
C_BAS = rgba("#2E2128")       # Basalt armor
C_VOL = rgba("#5C2524")       # Volcanic red-brown
C_CRIM_D = rgba("#5E1119")    # Dark crimson shadow
C_CRIM = rgba("#8B1E27")      # Monarch crimson robe
C_CRIM_L = rgba("#B82728")    # Bright crimson highlight
C_EMBER = rgba("#EF5C16")     # Ember orange
C_FIRE = rgba("#FF8C1A")      # Bright fire orange
C_GOLD = rgba("#FFD258")      # Monarch gold trim / flame gold
C_GOLD_D = rgba("#B87B24")    # Shaded gold trim
C_CORE = rgba("#FFF3A0")      # Radiant core / eye / crown highlight
C_WHITE = rgba("#FFFCE0")     # Hottest center pixel


# 4x4 Tile Coordinates (each 32x32, 1px inner margin -> 30x30 safe UV box!)
TILES = {
    "obsidian":    (0, 0),    # Tile 01
    "basalt":      (32, 0),   # Tile 02
    "volcanic":    (64, 0),   # Tile 03 (Pauldrons: dark obsidian + crisp gold trim border!)
    "molten":      (96, 0),   # Tile 04 (Molten cracks & gauntlets)
    "crimson":     (0, 32),   # Tile 05 (Crimson robe w/ gold side trim + fiery glowing hem!)
    "robe_shadow": (32, 32),  # Tile 06 (Back cloak: obsidian-crimson + molten flame hem!)
    "gold_trim":   (64, 32),  # Tile 07 (Gold belt / buckle / collar trim)
    "ember_glow":  (96, 32),  # Tile 08 (Glowing ember cuffs / fists)
    "face_mask":   (0, 64),   # Tile 09 (Iconic glowing amber-gold face in obsidian hood!)
    "chest_core":  (32, 64),  # Tile 10 (Layered square furnace core!)
    "dark_metal":  (64, 64),  # Tile 11 (Dark metal armor chest + subtle gold chevron!)
    "flame_crown": (96, 64),  # Tile 12 (Radiant gold-orange crystal flame crown!)
    "ash_cloth":   (0, 96),   # Tile 13 (Inner robe/sleeves dark ash cloth)
    "fire_rune":   (32, 96),  # Tile 14 (Crimson front tabard with golden fire rune + flame hem!)
    "heated_edge": (64, 96),  # Tile 15 (Heated volcanic armor + gold border)
    "highlight":   (96, 96),  # Tile 16 (Bright floating ember crystal!)
}


def build_cinderheart_production_atlas() -> tuple[Image.Image, Image.Image]:
    """Start from user's CINDERHEART_TEXTURE_ATLAS_128.png and refine hero tiles to match the 6 concept sheets."""
    if BASE_ATLAS.exists():
        img = Image.open(BASE_ATLAS).convert("RGBA").resize((128, 128), Image.NEAREST)
    else:
        img = Image.new("RGBA", (128, 128), C_OBS)
    px = img.load()

    def fill_tile(name: str, fn) -> None:
        ox, oy = TILES[name]
        for y in range(32):
            for x in range(32):
                px[ox + x, oy + y] = fn(x, y)

    # Tile 03 (64,0): Gold-Trimmed Obsidian Shoulder Pauldron (matches all 6 concept sheets!)
    def t_volcanic(x: int, y: int):
        if x <= 1 or x >= 30 or y <= 1 or y >= 30:
            return C_OBS
        if x in (2, 3, 28, 29) or y in (2, 3, 28, 29):
            return C_GOLD if (x + y) % 5 != 0 else C_GOLD_D
        if x == 4 or x == 27 or y == 4 or y == 27:
            return C_OBS
        # Center small glowing ember diamond rune on pauldron!
        d = abs(x - 15.5) + abs(y - 15.5)
        if d <= 2.2:
            return C_CORE
        if d <= 4.2:
            return C_EMBER
        if d <= 6.2:
            return C_GOLD_D
        if (x in (9, 22) and 10 <= y <= 21) or (y in (9, 22) and 10 <= x <= 21):
            return C_VOL
        return C_BAS if ((x // 4 + y // 4) % 2 == 0) else C_OBS

    fill_tile("volcanic", t_volcanic)

    # Tile 05 (0,32): Monarch Crimson Robe Panel with Gold Side Borders & Fiery Molten Hem!
    def t_crimson(x: int, y: int):
        if x <= 1 or x >= 30:
            return C_OBS
        if x in (2, 3, 28, 29):
            return C_GOLD if y < 26 else C_CORE
        if x == 4 or x == 27:
            return C_CRIM_D
        # Bottom fiery molten flame hem (y = 22..31) — signature look of all 6 concept sheets!
        wave = int(2.2 * math.sin(x * 0.65) + 1.5 * math.cos(x * 1.15))
        if y >= 29 + (wave // 2):
            return C_CORE
        if y >= 26 + wave:
            return C_GOLD
        if y >= 23 + wave:
            return C_EMBER
        if y >= 20 + wave:
            return C_CRIM_L
        # Subtle vertical monarch pleat shading
        if x in (11, 12, 19, 20):
            return C_CRIM_D
        if x in (14, 15, 16, 17):
            return C_CRIM_L if y % 6 < 2 else C_CRIM
        return C_CRIM

    fill_tile("crimson", t_crimson)

    # Tile 06 (32,32): Flowing Obsidian-Crimson Back Cloak with Gold Edging & Blazing Flame Hem!
    def t_cloak(x: int, y: int):
        if x <= 1 or x >= 30 or y <= 1:
            return C_OBS
        if x in (2, 3, 28, 29) or y == 2:
            return C_GOLD if y < 25 else C_CORE
        wave = int(2.5 * math.sin(x * 0.55) + 1.5 * math.cos(x * 1.3))
        if y >= 28 + (wave // 2):
            return C_CORE
        if y >= 25 + wave:
            return C_GOLD
        if y >= 22 + wave:
            return C_EMBER
        if y >= 19 + wave:
            return C_CRIM_L
        if 10 <= x <= 21 and 8 <= y <= 18:
            # Subtle royal ember diamond back motif
            d = abs(x - 15.5) + abs(y - 13.0)
            if abs(d - 4.5) < 1.0:
                return C_GOLD_D
            if d < 2.2:
                return C_EMBER
        if x in (8, 9, 22, 23):
            return C_OBS
        return C_CRIM_D if (x + y) % 7 != 0 else C_CRIM

    fill_tile("robe_shadow", t_cloak)

    # Tile 07 (64,32): Crisp Monarch Gold Trim & Buckle
    def t_gold(x: int, y: int):
        if x <= 1 or x >= 30 or y <= 1 or y >= 30:
            return C_OBS
        if x in (2, 3, 28, 29) or y in (2, 3, 28, 29):
            return C_GOLD_D
        if 10 <= x <= 21 and 10 <= y <= 21:
            if 13 <= x <= 18 and 13 <= y <= 18:
                return C_CORE
            return C_EMBER
        return C_GOLD if (y < 16) else C_GOLD_D

    fill_tile("gold_trim", t_gold)

    # Tile 08 (96,32): Blazing Ember Gauntlet Cuff / Glowing Fists!
    def t_ember(x: int, y: int):
        if y <= 3:
            return C_OBS if y <= 1 else C_GOLD
        if y <= 8:
            return C_BAS if (x % 4 != 0) else C_EMBER
        if y <= 15:
            return C_VOL if (x % 3 == 0) else C_EMBER
        if y <= 23:
            return C_FIRE if ((x + y) % 3 != 0) else C_GOLD
        return C_CORE if (4 <= x <= 27) else C_GOLD

    fill_tile("ember_glow", t_ember)

    # Tile 09 (0,64): ICONIC CINDERHEART FACE — Glowing Golden-Amber Face Plate inside Dark Obsidian Hood with Fierce White Eyes!
    def t_face(x: int, y: int):
        # Outer dark obsidian helmet border (top brow 0..6, sides 0..4 & 27..31, chin 27..31)
        if y <= 5 or x <= 3 or x >= 28 or y >= 28:
            if (y == 5 and 4 <= x <= 27) or (x in (3, 28) and 5 <= y <= 27):
                return C_GOLD_D  # Crisp gold inner helmet trim!
            return C_OBS
        # Forehead dark obsidian V-notch crown dip (matches concept sheets!)
        if y <= 9 and abs(x - 15.5) <= (9.5 - y) * 1.1:
            return C_OBS if y < 9 else C_GOLD
        # Glowing golden-amber spirit face plate
        col = C_GOLD if y < 19 else C_FIRE
        if y <= 8:
            col = C_EMBER  # subtle brow shadow
        if x in (4, 27) or y == 27:
            col = C_EMBER
        # Fierce slanted bright white-yellow glowing eyes (x=7..12 and 19..24, y=14..18)
        # Left eye angled slightly inward downward
        if 7 <= x <= 12:
            ey_top = 13 + (1 if x >= 11 else 0)
            ey_bot = 17 + (1 if x >= 10 else 0)
            if ey_top <= y <= ey_bot:
                return C_WHITE if (8 <= x <= 11 and ey_top < y < ey_bot) else C_CORE
            if y == ey_top - 1:
                return C_VOL  # intense brow ridge
        # Right eye mirrored
        if 19 <= x <= 24:
            ey_top = 13 + (1 if x <= 20 else 0)
            ey_bot = 17 + (1 if x <= 21 else 0)
            if ey_top <= y <= ey_bot:
                return C_WHITE if (20 <= x <= 23 and ey_top < y < ey_bot) else C_CORE
            if y == ey_top - 1:
                return C_VOL
        return col

    fill_tile("face_mask", t_face)

    # Tile 10 (32,64): Radiant Square Chest Furnace Core (Obsidian -> Gold -> Ember -> Molten Gold -> White-Hot Center!)
    def t_core(x: int, y: int):
        m = max(abs(x - 15.5), abs(y - 15.5))
        if m >= 14.0:
            return C_OBS
        if m >= 12.0:
            return C_GOLD
        if m >= 10.5:
            return C_OBS
        if m >= 8.0:
            return C_EMBER
        if m >= 5.5:
            return C_FIRE
        if m >= 3.2:
            return C_GOLD
        if m >= 1.8:
            return C_CORE
        return C_WHITE

    fill_tile("chest_core", t_core)

    # Tile 11 (64,64): Dark Monarch Chestplate with Crisp Gold Trim V-Lines
    def t_chest(x: int, y: int):
        if x <= 1 or x >= 30 or y <= 1 or y >= 30:
            return C_OBS
        if y in (2, 3) or x in (2, 29):
            return C_GOLD
        # Subtle gold chevron lines framing chest
        if abs((x - 15.5) - (28 - y) * 0.55) < 1.2 or abs((15.5 - x) - (28 - y) * 0.55) < 1.2:
            return C_GOLD_D
        return C_OBS if ((x // 4 + y // 4) % 2 == 0) else C_BAS

    fill_tile("dark_metal", t_chest)

    # Tile 12 (96,64): Radiant Molten Crystal Flame Crown (White-Gold Core -> Bright Gold -> Vibrant Orange Edges!)
    def t_crown(x: int, y: int):
        if x <= 1 or x >= 30:
            return C_EMBER
        if y <= 3:
            return C_EMBER if (x < 6 or x > 25) else C_GOLD
        if y >= 27:
            return C_WHITE if (6 <= x <= 25) else C_CORE
        # Vertical bright crystal core column
        cx = abs(x - 15.5)
        if cx <= 5.5 and y >= 7:
            return C_WHITE if y >= 18 else C_CORE
        if cx <= 10.0 and y >= 4:
            return C_CORE if y >= 20 else C_GOLD
        return C_FIRE if y >= 12 else C_EMBER

    fill_tile("flame_crown", t_crown)

    # Tile 14 (32,96): Crimson Front Tabard with Crisp Golden Fire Rune + Blazing Molten Hem!
    def t_rune(x: int, y: int):
        if x <= 1 or x >= 30:
            return C_OBS
        if x in (2, 3, 28, 29):
            return C_GOLD if y < 25 else C_CORE
        wave = int(2.0 * math.sin(x * 0.7))
        if y >= 28 + (wave // 2):
            return C_CORE
        if y >= 25 + wave:
            return C_GOLD
        if y >= 22 + wave:
            return C_EMBER
        # Crisp golden elemental fire-triangle rune centered at (15.5, 13.5)
        if 7 <= y <= 19:
            half_w = (y - 7) * 0.65
            dx = abs(x - 15.5)
            if abs(dx - half_w) <= 1.15 or (y in (18, 19) and dx <= half_w + 0.8):
                return C_GOLD
            if 12 <= y <= 16 and dx <= 1.6:
                return C_CORE  # Inner flame diamond!
        return C_CRIM if x not in (4, 27) else C_CRIM_D

    fill_tile("fire_rune", t_rune)

    # Tile 15 (64,96): Heated Volcanic Armor Edge (Obsidian + Glowing Ember Crack Seam + Gold Trim)
    def t_heated(x: int, y: int):
        if x <= 1 or x >= 30 or y <= 1 or y >= 30:
            return C_OBS
        if y in (2, 3):
            return C_GOLD
        if y in (27, 28):
            return C_EMBER
        if abs(x - 15.5) <= 1.2 and 6 <= y <= 25:
            return C_GOLD if y % 4 == 0 else C_EMBER
        return C_BAS if (y % 5 != 0) else C_VOL

    fill_tile("heated_edge", t_heated)

    # Tile 16 (96,96): Bright Floating Ember Crystal
    def t_hi(x: int, y: int):
        d = abs(x - 15.5) + abs(y - 15.5)
        if d <= 5.5:
            return C_WHITE
        if d <= 10.5:
            return C_CORE
        if d <= 15.5:
            return C_GOLD
        if d <= 20.5:
            return C_FIRE
        return C_EMBER

    fill_tile("highlight", t_hi)

    # Generate UV reference overlay image showing all 16 tiles clearly labeled
    uv_img = img.resize((512, 512), Image.NEAREST)
    udr = ImageDraw.Draw(uv_img)
    f_xs = get_font(12, bold=True)
    for tname, (tx, ty) in TILES.items():
        rx, ry = tx * 4, ty * 4
        udr.rectangle([rx, ry, rx + 127, ry + 127], outline=(255, 240, 160, 220), width=1)
        udr.rectangle([rx + 2, ry + 2, rx + 116, ry + 20], fill=(12, 14, 22, 190))
        udr.text((rx + 5, ry + 4), tname, fill=(255, 232, 140, 255), font=f_xs)

    return img, uv_img


# ---------------------------------------------------------------------------
# Cinderheart V3 Geometry & Nested Hierarchy Builder
# ---------------------------------------------------------------------------

@dataclass
class Cube:
    name: str
    path: tuple[str, ...]  # e.g. ("head", "flame_crown")
    frm: tuple[float, float, float]
    to: tuple[float, float, float]
    tile: str
    front_tile: str | None = None
    rot: tuple[float, float, float] = (0.0, 0.0, 0.0)
    origin: tuple[float, float, float] | None = None
    uid: str = field(default_factory=lambda: str(uuid.uuid4()))


class CinderheartV3:
    def __init__(self) -> None:
        self.model_id = "cinderheart"
        self.display_name = "Cinderheart — Linh Thể Hỏa (V3 Concept Redesign)"
        self.target_height_blocks = 2.4
        self.cubes: list[Cube] = []
        self.atlas, self.uv_preview = build_cinderheart_production_atlas()
        self.group_pivots: dict[tuple[str, ...], tuple[float, float, float]] = {
            ("body",): (0.0, 14.0, 0.0),
            ("body", "torso"): (0.0, 16.0, 0.0),
            ("body", "chest_core"): (0.0, 21.5, -3.5),
            ("body", "back_armor"): (0.0, 24.5, 3.2),
            ("body", "waist"): (0.0, 13.5, 0.0),
            ("head",): (0.0, 27.0, 0.0),
            ("head", "mask"): (0.0, 27.5, 0.0),
            ("head", "face"): (0.0, 27.5, -3.5),
            ("head", "flame_crown"): (0.0, 34.5, 0.0),
            ("left_arm",): (-9.0, 25.0, 0.0),
            ("left_arm", "shoulder"): (-9.0, 25.5, 0.0),
            ("left_arm", "upper_arm"): (-9.5, 22.0, 0.0),
            ("left_arm", "gauntlet"): (-9.8, 16.0, -0.5),
            ("right_arm",): (9.0, 25.0, 0.0),
            ("right_arm", "shoulder"): (9.0, 25.5, 0.0),
            ("right_arm", "upper_arm"): (9.5, 22.0, 0.0),
            ("right_arm", "gauntlet"): (9.8, 16.0, -0.5),
            ("lower_robe",): (0.0, 13.5, 0.0),
            ("lower_robe", "front_panel"): (0.0, 13.5, -2.5),
            ("lower_robe", "left_panel"): (-4.5, 13.5, 0.0),
            ("lower_robe", "right_panel"): (4.5, 13.5, 0.0),
            ("ornaments",): (0.0, 18.0, 0.0),
            ("ornaments", "back_fins"): (0.0, 22.0, 4.2),
            ("ornaments", "ember_01"): (-14.5, 22.0, -2.0),
            ("ornaments", "ember_02"): (14.5, 25.0, -1.0),
            ("ornaments", "ember_03"): (0.0, 44.0, 2.5),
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
        # 1. LOWER ROBE — Layered Crimson + Obsidian Monarch Skirt with Gold Trim, Central Fire Rune & Molten Hem!
        # Subtle dark stone feet grounding Y=0 under the split robe
        self.box("foot_l", ("lower_robe", "left_panel"), (-2.6, 0.0, 0.4), (3.6, 2.4, 4.6), "obsidian")
        self.box("foot_r", ("lower_robe", "right_panel"), (2.6, 0.0, 0.4), (3.6, 2.4, 4.6), "obsidian")
        self.box("inner_skirt_core", ("lower_robe", "front_panel"), (0.0, 2.0, 0.4), (7.6, 11.4, 4.6), "obsidian")
        # Front center ceremonial tabard with golden Fire Rune & fiery hem!
        self.box("robe_front_tabard", ("lower_robe", "front_panel"), (0.0, 1.4, -2.6), (4.4, 12.2, 1.2), "crimson", front_tile="fire_rune")
        # Flared left split crimson-and-gold monarch skirt panels (bottom flares OUTWARD to -X via -22.5° around top waist!)
        self.box("robe_l_front", ("lower_robe", "left_panel"), (-3.6, 1.2, -1.6), (3.8, 12.4, 2.2), "crimson", rot=(0, 0, -22.5), origin=(-2.6, 13.6, -1.6))
        self.box("robe_l_side", ("lower_robe", "left_panel"), (-4.6, 1.8, 0.8), (2.2, 12.0, 4.8), "robe_shadow", rot=(0, 0, -22.5), origin=(-3.8, 13.6, 0.8))
        # Flared right split crimson-and-gold monarch skirt panels (bottom flares OUTWARD to +X via +22.5° around top waist!)
        self.box("robe_r_front", ("lower_robe", "right_panel"), (3.6, 1.2, -1.6), (3.8, 12.4, 2.2), "crimson", rot=(0, 0, 22.5), origin=(2.6, 13.6, -1.6))
        self.box("robe_r_side", ("lower_robe", "right_panel"), (4.6, 1.8, 0.8), (2.2, 12.0, 4.8), "robe_shadow", rot=(0, 0, 22.5), origin=(3.8, 13.6, 0.8))

        # 2. BODY — Waist Belt, Tapered Monarch Chestplate, Square Furnace Core, Flowing Crimson/Obsidian Back Cloak!
        self.box("waist_belt", ("body", "waist"), (0.0, 12.8, 0.0), (9.6, 2.4, 5.8), "obsidian", front_tile="gold_trim")
        self.box("waist_buckle", ("body", "waist"), (0.0, 12.6, -3.2), (3.0, 2.8, 1.0), "gold_trim", front_tile="gold_trim")

        self.box("torso_waist", ("body", "torso"), (0.0, 14.8, 0.2), (8.8, 4.4, 5.2), "basalt")
        self.box("torso_chest", ("body", "torso"), (0.0, 18.8, 0.0), (11.6, 7.6, 6.6), "dark_metal", front_tile="dark_metal")
        self.box("chest_collar_l", ("body", "torso"), (-4.4, 25.4, 0.2), (3.4, 2.4, 6.2), "volcanic", rot=(0, 0, -22.5))
        self.box("chest_collar_r", ("body", "torso"), (4.4, 25.4, 0.2), (3.4, 2.4, 6.2), "volcanic", rot=(0, 0, 22.5))
        self.box("chest_collar_back", ("body", "torso"), (0.0, 25.6, 2.8), (9.2, 3.0, 1.6), "volcanic")

        # Prominent Layered Square Furnace Core in center of chest!
        self.box("furnace_bezel", ("body", "chest_core"), (0.0, 19.2, -3.55), (5.8, 5.8, 1.0), "obsidian", front_tile="gold_trim")
        self.box("furnace_gem", ("body", "chest_core"), (0.0, 19.8, -3.95), (4.6, 4.6, 1.0), "chest_core", front_tile="chest_core")

        # Sweeping Layered Monarch Back Cloak (dark obsidian mantle top -> blazing crimson+molten flame hem below!)
        self.box("cloak_upper", ("body", "back_armor"), (0.0, 17.6, 3.8), (10.8, 8.6, 1.4), "volcanic")
        self.box("cloak_lower_center", ("body", "back_armor"), (0.0, 2.0, 6.2), (11.4, 16.2, 1.4), "robe_shadow", rot=(22.5, 0, 0), origin=(0.0, 17.8, 3.8))
        self.box("cloak_wing_l", ("body", "back_armor"), (-6.4, 3.6, 5.6), (4.2, 14.4, 1.2), "crimson", rot=(22.5, 0, 0), origin=(-5.8, 17.4, 3.8))
        self.box("cloak_wing_r", ("body", "back_armor"), (6.4, 3.6, 5.6), (4.2, 14.4, 1.2), "crimson", rot=(22.5, 0, 0), origin=(5.8, 17.4, 3.8))

        # 3. SHOULDERS & ARMS — 2-Tier Gold-Trimmed Obsidian Volcanic Pauldrons + Molten Gauntlets!
        # Left Arm (regal flared 2-tier pauldron + broken jagged flame crest — controlled asymmetry!)
        self.box("sh_l_base", ("left_arm", "shoulder"), (-8.8, 22.8, 0.0), (6.4, 4.6, 7.6), "volcanic", front_tile="volcanic")
        self.box("sh_l_tier2", ("left_arm", "shoulder"), (-10.4, 26.0, -0.2), (5.4, 3.2, 6.4), "volcanic", rot=(0, 0, 22.5), origin=(-8.6, 26.0, -0.2))
        self.box("sh_l_broken_crest", ("left_arm", "shoulder"), (-12.2, 28.4, 0.4), (2.2, 2.8, 2.8), "flame_crown", rot=(0, 0, 22.5))
        self.box("arm_l_upper", ("left_arm", "upper_arm"), (-9.2, 17.6, 0.0), (3.8, 5.6, 4.0), "basalt")
        self.box("arm_l_sleeve", ("left_arm", "gauntlet"), (-9.8, 12.6, -0.6), (4.8, 5.4, 4.8), "heated_edge", front_tile="molten")
        self.box("arm_l_gauntlet", ("left_arm", "gauntlet"), (-10.0, 9.2, -1.0), (5.0, 3.8, 5.2), "ember_glow", front_tile="ember_glow")

        # Right Arm (balanced asymmetrical 2-tier flared pauldron)
        self.box("sh_r_base", ("right_arm", "shoulder"), (8.8, 22.8, 0.0), (6.4, 4.6, 7.6), "volcanic", front_tile="volcanic")
        self.box("sh_r_tier2", ("right_arm", "shoulder"), (10.2, 25.8, 0.0), (5.0, 2.8, 6.0), "volcanic", rot=(0, 0, -22.5), origin=(8.6, 25.8, 0.0))
        self.box("arm_r_upper", ("right_arm", "upper_arm"), (9.2, 17.6, 0.0), (3.8, 5.6, 4.0), "basalt")
        self.box("arm_r_sleeve", ("right_arm", "gauntlet"), (9.8, 12.6, -0.6), (4.8, 5.4, 4.8), "heated_edge", front_tile="molten")
        self.box("arm_r_gauntlet", ("right_arm", "gauntlet"), (10.0, 9.2, -1.0), (5.0, 3.8, 5.2), "ember_glow", front_tile="ember_glow")

        # 4. HEAD & ICONIC 5-PRONGED RADIANT SUNBURST FLAME CROWN!
        self.box("head_helm", ("head", "mask"), (0.0, 27.0, 0.0), (7.6, 7.6, 7.6), "obsidian", front_tile="face_mask")
        self.box("head_brow_circlet", ("head", "mask"), (0.0, 33.0, -0.2), (8.4, 1.8, 8.2), "volcanic", front_tile="gold_trim")
        self.box("head_cheek_l", ("head", "mask"), (-4.0, 27.4, -2.0), (1.2, 5.4, 4.0), "obsidian")
        self.box("head_cheek_r", ("head", "mask"), (4.0, 27.4, -2.0), (1.2, 5.4, 4.0), "obsidian")
        self.box("head_chin_guard", ("head", "face"), (0.0, 26.6, -3.4), (5.4, 1.2, 1.4), "gold_trim")

        # 5-Pronged Crystal Flame Crown fanning OUTWARD with clear sky gaps between prongs!
        self.box("crown_base_ring", ("head", "flame_crown"), (0.0, 34.4, -0.2), (8.2, 1.4, 7.4), "gold_trim")
        # Center tall sovereign flame prism
        self.box("crown_center_low", ("head", "flame_crown"), (0.0, 35.6, -0.6), (2.4, 5.8, 2.4), "flame_crown", front_tile="flame_crown")
        self.box("crown_center_tip", ("head", "flame_crown"), (0.0, 41.0, -0.6), (1.5, 2.6, 1.6), "highlight", front_tile="flame_crown")
        # Inner left & right flame prisms (angled slightly OUTWARD with crisp sky gap!)
        self.box("crown_inner_l", ("head", "flame_crown"), (-2.9, 35.2, -0.4), (2.0, 5.4, 2.0), "flame_crown", rot=(0, 0, 22.5), origin=(-2.2, 35.4, -0.4))
        self.box("crown_inner_r", ("head", "flame_crown"), (2.9, 35.2, -0.4), (2.0, 5.4, 2.0), "flame_crown", rot=(0, 0, -22.5), origin=(2.2, 35.4, -0.4))
        # Outer flared side flame prongs (fanned wide at ±45°!)
        self.box("crown_outer_l", ("head", "flame_crown"), (-4.8, 34.6, 0.2), (1.7, 4.2, 1.7), "flame_crown", rot=(0, 0, 45.0), origin=(-3.8, 34.8, 0.2))
        self.box("crown_outer_r", ("head", "flame_crown"), (4.8, 34.6, 0.2), (1.7, 4.2, 1.7), "flame_crown", rot=(0, 0, -45.0), origin=(3.8, 34.8, 0.2))

        # 5. ORNAMENTS — Back Volcanic Fins + 3 Floating Glowing Ember Crystals!
        self.box("back_fin_l", ("ornaments", "back_fins"), (-4.6, 20.4, 4.8), (1.8, 8.8, 3.0), "heated_edge", rot=(22.5, 0, 0), origin=(-4.6, 21.0, 3.6))
        self.box("back_fin_r", ("ornaments", "back_fins"), (4.6, 20.4, 4.8), (1.8, 8.8, 3.0), "heated_edge", rot=(22.5, 0, 0), origin=(4.6, 21.0, 3.6))
        self.box("ember_01", ("ornaments", "ember_01"), (-14.2, 19.5, -2.6), (2.0, 2.8, 2.0), "highlight", rot=(0, 0, -22.5))
        self.box("ember_02", ("ornaments", "ember_02"), (14.2, 23.0, -1.8), (1.8, 2.6, 1.8), "highlight", rot=(0, 0, 22.5))
        self.box("ember_03", ("ornaments", "ember_03"), (-12.0, 29.8, 3.4), (1.6, 2.2, 1.6), "flame_crown")

    def tile_uv_px(self, tile_name: str) -> tuple[int, int, int, int]:
        ox, oy = TILES[tile_name]
        return (ox + 1, oy + 1, ox + 31, oy + 31)

    def build_animations(self) -> list[dict[str, Any]]:
        """All 7 animation clips required by TRIP_MONOGATARI_CINDERHEART_BLOCKBENCH_GUIDE.md §5."""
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
            clip("idle", 2.5, "loop", {
                "body": [kf(0.0, 0, 0, 0, "position"), kf(1.25, 0, 1.4, 0, "position"), kf(2.5, 0, 0, 0, "position")],
                "flame_crown": [kf(0.0, 0, 0, 0, "position"), kf(1.25, 0, 0.7, 0, "position"), kf(2.5, 0, 0, 0, "position")],
                "chest_core": [kf(0.0, 1, 1, 1, "scale"), kf(1.25, 1.08, 1.08, 1.08, "scale"), kf(2.5, 1, 1, 1, "scale")],
                "ornaments": [kf(0.0, 0, 0, 0), kf(1.25, 0, 180, 0), kf(2.5, 0, 360, 0)],
            }),
            clip("talk", 1.8, "once", {
                "head": [kf(0.0, 0, 0, 0), kf(0.5, -6, -8, 3), kf(1.2, -3, 7, -3), kf(1.8, 0, 0, 0)],
                "right_arm": [kf(0.0, 0, 0, 0), kf(0.7, -28, 0, 14), kf(1.8, 0, 0, 0)],
                "chest_core": [kf(0.0, 1, 1, 1, "scale"), kf(0.6, 1.16, 1.16, 1.16, "scale"), kf(1.8, 1, 1, 1, "scale")],
            }),
            clip("summon", 1.5, "once", {
                "left_arm": [kf(0.0, 0, 0, 0), kf(0.6, -45, 0, -35), kf(1.5, 0, 0, 0)],
                "right_arm": [kf(0.0, 0, 0, 0), kf(0.6, -45, 0, 35), kf(1.5, 0, 0, 0)],
                "flame_crown": [kf(0.0, 1, 1, 1, "scale"), kf(0.6, 1.15, 1.25, 1.15, "scale"), kf(1.5, 1, 1, 1, "scale")],
            }),
            clip("cast", 1.2, "once", {
                "body": [kf(0.0, 0, 0, 0), kf(0.35, -10, -14, 0), kf(0.65, 12, 16, 0), kf(1.2, 0, 0, 0)],
                "right_arm": [kf(0.0, 0, 0, 0), kf(0.35, -55, 0, 18), kf(0.65, -88, 0, -6), kf(1.2, 0, 0, 0)],
                "chest_core": [kf(0.0, 1, 1, 1, "scale"), kf(0.65, 1.22, 1.22, 1.22, "scale"), kf(1.2, 1, 1, 1, "scale")],
            }),
            clip("reward", 2.4, "once", {
                "left_arm": [kf(0.0, 0, 0, 0), kf(0.8, -50, 15, -20), kf(1.8, -35, 10, -10), kf(2.4, 0, 0, 0)],
                "right_arm": [kf(0.0, 0, 0, 0), kf(0.8, -50, -15, 20), kf(1.8, -35, -10, 10), kf(2.4, 0, 0, 0)],
                "chest_core": [kf(0.0, 0, 0, 0, "position"), kf(1.2, 0, 2.0, -5.0, "position"), kf(2.4, 0, 0, 0, "position")],
            }),
            clip("hurt", 0.5, "once", {
                "body": [kf(0.0, 0, 0, 0), kf(0.15, -16, 0, 6), kf(0.5, 0, 0, 0)],
                "head": [kf(0.0, 0, 0, 0), kf(0.15, -18, 10, 0), kf(0.5, 0, 0, 0)],
            }),
            clip("defeat", 2.2, "hold", {
                "body": [kf(0.0, 0, 0, 0), kf(1.2, 30, 0, 0), kf(2.2, 75, 0, 0)],
                "flame_crown": [kf(0.0, 1, 1, 1, "scale"), kf(2.2, 0.25, 0.25, 0.25, "scale")],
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

        # Build exact nested hierarchy from TRIP_MONOGATARI_CINDERHEART_BLOCKBENCH_GUIDE.md §4 Step 2!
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
            ("body", ["torso", "chest_core", "back_armor", "waist"]),
            ("head", ["mask", "face", "flame_crown"]),
            ("left_arm", ["shoulder", "upper_arm", "gauntlet"]),
            ("right_arm", ["shoulder", "upper_arm", "gauntlet"]),
            ("lower_robe", ["front_panel", "left_panel", "right_panel"]),
            ("ornaments", ["back_fins", "ember_01", "ember_02", "ember_03"]),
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
            "name": "cinderheart",
            "model_identifier": f"{NS}:cinderheart",
            "visible_box": [2, 3, 0],
            "resolution": {"width": ATLAS_SZ, "height": ATLAS_SZ},
            "elements": elements,
            "outliner": [make_group("root", ("root",), top_groups)],
            "textures": [{
                "path": "cinderheart.png",
                "name": "cinderheart.png",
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
        tex_p = RP / "textures" / "entity" / "spirit" / "cinderheart.png"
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

        model_p = RP / "models" / "spirit" / "cinderheart.json"
        model_p.parent.mkdir(parents=True, exist_ok=True)
        model_p.write_text(json.dumps({
            "credit": "Trip Monogatari Cinderheart V3 — Concept Art & Guide Production Redesign",
            "texture_size": [ATLAS_SZ, ATLAS_SZ],
            "textures": {
                "0": f"{NS}:entity/spirit/cinderheart",
                "particle": f"{NS}:entity/spirit/cinderheart",
            },
            "elements": elements,
            "display": {
                "fixed": {"rotation": [0, 180, 0], "translation": [0, 3.0, 0], "scale": [fixed_s, fixed_s, fixed_s]},
                "gui": {"rotation": [20, 145, 0], "translation": [0, -1.5, 0], "scale": [0.46, 0.46, 0.46]},
                "head": {"translation": [0, 8, 0], "scale": [1.0, 1.0, 1.0]},
            },
        }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

        item_p = RP / "items" / "spirit" / "cinderheart.json"
        item_p.parent.mkdir(parents=True, exist_ok=True)
        item_p.write_text(json.dumps({
            "model": {"type": "minecraft:model", "model": f"{NS}:spirit/cinderheart"}
        }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


# ---------------------------------------------------------------------------
# Z-Buffered Turnaround & Hero Showcase Renderer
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


def render_cinderheart(
    m: CinderheartV3,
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
    shades = {"up": 1.0, "north": 0.98, "east": 0.82, "west": 0.87, "south": 0.78, "down": 0.64}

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
        scale = min((width * 0.85) / max(max_x - min_x, 1.0), (height * 0.85) / max(max_y - min_y, 1.0))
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


def save_turnaround(m: CinderheartV3, out_path: Path) -> None:
    W, H = 1600, 680
    sheet = Image.new("RGBA", (W, H), (18, 12, 18, 255))
    dr = ImageDraw.Draw(sheet)
    f_h1 = get_font(24, bold=True)
    f_sm = get_font(14, bold=True)
    f_xs = get_font(12)

    dr.text((24, 14), f"CINDERHEART — LINH THE HOA (V3 CONCEPT REDESIGN • {len(m.cubes)} CUBES • 128x128 ZERO-SHADER)", fill=C_GOLD, font=f_h1)
    swatches = ["#1A121B", "#2E2128", "#8B1E27", "#EF5C16", "#FFD258", "#FFF3A0"]
    sx = W - 24 - len(swatches) * 76
    for i, hc in enumerate(swatches):
        x = sx + i * 76
        dr.rounded_rectangle([x, 12, x + 68, 34], radius=5, fill=rgba(hc), outline=C_GOLD, width=1)
        dr.text((x + 4, 38), hc, fill=(224, 204, 190, 255), font=f_xs)

    views = [
        ("1. Front (0°)", 0.0, 4.0, None),
        ("2. Back (180°)", 180.0, 4.0, None),
        ("3. Left (90°)", 90.0, 4.0, None),
        ("4. Right (-90°)", -90.0, 4.0, None),
        ("5. Front 3/4", -30.0, 12.0, None),
        ("6. Face, Crown & Core", -16.0, 6.0, (17.5, 43.0)),
    ]
    cw, ch, gap = 250, 580, 12
    for i, (label, yaw, pitch, fy) in enumerate(views):
        x0 = 20 + i * (cw + gap)
        y0 = 72
        dr.rounded_rectangle([x0, y0, x0 + cw, y0 + ch], radius=12, fill=(28, 18, 24, 255), outline=(145, 68, 38, 255), width=2)
        ren = render_cinderheart(m, cw - 12, ch - 46, yaw, pitch, focus_y_range=fy)
        sheet.alpha_composite(ren, (x0 + 6, y0 + 6))
        dr.text((x0 + 12, y0 + ch - 30), label, fill=C_CORE, font=f_sm)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    sheet.convert("RGB").save(out_path)


def main() -> CinderheartV3:
    m = CinderheartV3()
    DELIV.mkdir(parents=True, exist_ok=True)
    m.export_bbmodel(DELIV / "cinderheart.bbmodel")
    m.atlas.save(DELIV / "cinderheart.png")
    m.uv_preview.save(DELIV / "cinderheart_uv.png")
    save_turnaround(m, DELIV / "cinderheart_turnaround.png")
    m.export_mc26_rp()
    print(f"[OK] Cinderheart V3 built: {len(m.cubes)} cubes | 16-tile 128x128 atlas | 7 animations | .bbmodel + turnaround + MC 26.3 RP!")
    return m


if __name__ == "__main__":
    main()
