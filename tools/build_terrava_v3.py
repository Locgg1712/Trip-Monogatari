#!/usr/bin/env python3
"""
Trip Monogatari — Terrava (Linh The Tho) V3 Production Model Builder.

Strictly implements:
  - User's Terrava Concept Poster (`a_detailed_game_design_infographic_poster_in_a_cin.png`):
    massive grounded ancient earth titan (~2.4b, broadest silhouette), recessed weathered stone mask
    with glowing lime-green eyes under a moss-capped stone brow plate, 3-shard outward-fanned glowing
    emerald-lime crystal crown, asymmetrical moss-draped carved boulder shoulders with ancient gold
    spiral runes & levitating mossy crystal fragments, prominent ornate gold-framed emerald mineral
    chest core, dramatic split dark-brown & gold-trimmed ceremonial cloak/root ribbons front & back
    with mossy spine vine, thick segmented carved sandstone arms wrapped with gnarled roots, huge
    blocky stone fists, and solid moss-touched stone pillar legs firmly planted on Y = 0.
  - TRIP_MONOGATARI_TERRAVA_BLOCKBENCH_GUIDE.md (exact 4x4 32x32 128x128 tile atlas layout, exact
    nested group hierarchy root -> body/head/left_arm/right_arm/left_leg/right_leg/roots_and_moss,
    7 weighty animation clips: idle, talk, cast, summon, reward, hurt, defeat).
  - Starts from TERRAVA_TEXTURE_ATLAS_128.png as base material foundation and refines hero focal
    tiles for Zero-Shader Vanilla Client 26.3 readability.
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
DELIV = ROOT / "spirit_realm_models" / "ancient_spirits" / "terrava"
BASE_ATLAS = ROOT / "TERRAVA_TEXTURE_ATLAS_128.png"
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


# Official Palette from Terrava Concept Poster & TRIP_MONOGATARI_TERRAVA_BLOCKBENCH_GUIDE.md §2.3
C_SOIL_D = rgba("#2C2118")   # Deep recessed stone/soil shadow
C_SOIL   = rgba("#4A3B2A")   # Deep earth / dark root bark
C_BARK   = rgba("#664A2C")   # Warm gnarled root bark
C_BARK_L = rgba("#83613C")   # Lit root highlight
C_SLATE_D = rgba("#4F5148")  # Dark carved slate seam
C_SLATE  = rgba("#6B6B61")   # Weathered temple stone
C_SAND   = rgba("#8C8C7A")   # Carved sandstone midtone
C_SAND_W = rgba("#A89574")   # Warm sandstone armor plate
C_SAND_L = rgba("#C5B698")   # Lit sandstone bevel
C_MOSS_D = rgba("#3B5B22")   # Shaded forest moss
C_MOSS   = rgba("#578430")   # Rich temple moss
C_MOSS_L = rgba("#78B14A")   # Sunlit moss highlight
C_CRYS_D = rgba("#5C9E2C")   # Emerald crystal deep edge
C_CRYS   = rgba("#88CE46")   # Vibrant lime-emerald crystal
C_CRYS_L = rgba("#C6F26A")   # Glowing lime crystal face
C_CORE   = rgba("#EEFF9C")   # Blazing white-lime mineral core
C_GOLD_D = rgba("#9E7428")   # Antique temple gold shadow
C_GOLD   = rgba("#E6C36B")   # Ornate mineral gold trim
C_GOLD_L = rgba("#FFF2B2")   # Gold specular highlight

# Exact 4x4 (32x32) 128x128 Tile Layout per TRIP_MONOGATARI_TERRAVA_BLOCKBENCH_GUIDE.md §3
TILES = {
    "deep_soil":        (0, 0),    # Tile 01: Deep soil / dark joint & inner recess
    "sandstone":        (32, 0),   # Tile 02: Carved warm sandstone plates (forearms/fists/legs)
    "slate":            (64, 0),   # Tile 03: Weathered grey-olive temple stone
    "moss":             (96, 0),   # Tile 04: Lush layered forest moss blanket
    "root_bark":        (0, 32),   # Tile 05: Gnarled dark-brown root bark
    "stone_face":       (32, 32),  # Tile 06: Carved boulder stone with ancient cracks & gold trim
    "mineral_gold":     (64, 32),  # Tile 07: Ornate antique mineral gold frame & temple trim
    "green_crystal":    (96, 32),  # Tile 08: Faceted glowing emerald-lime crystal shard
    "face_mask":        (0, 64),   # Tile 09: Recessed dark stone mask with glowing lime-green eyes
    "chest_core":       (32, 64),  # Tile 10: Gold-framed blazing emerald-lime mineral chest core
    "dark_metal":       (64, 64),  # Tile 11: Dark carved basalt/soil inner seam & brow shadow
    "earth_rune":       (96, 64),  # Tile 12: Boulder shoulder plate with carved gold spiral rune!
    "stone_edge":       (0, 96),   # Tile 13: Moss-capped carved sandstone temple block
    "moss_cloth":       (32, 96),  # Tile 14: Dark brown ceremonial cloak with bold gold key-trim!
    "root_fiber":       (64, 96),  # Tile 15: Mossy green spine vine banner with gold edge!
    "bright_highlight": (96, 96),  # Tile 16: Radiant lime-white crystal heart / glowing stone
}


def build_terrava_production_atlas() -> tuple[Image.Image, Image.Image]:
    if BASE_ATLAS.exists():
        img = Image.open(BASE_ATLAS).convert("RGBA").resize((128, 128), Image.NEAREST)
    else:
        img = Image.new("RGBA", (128, 128), C_SLATE)
    px = img.load()

    def fill_tile(name: str, fn) -> None:
        ox, oy = TILES[name]
        for y in range(32):
            for x in range(32):
                px[ox + x, oy + y] = fn(x, y)

    # Tile 01 (0,0): Deep Soil / Dark Recessed Joint
    def t_soil(x: int, y: int):
        if x <= 1 or x >= 30 or y <= 1 or y >= 30:
            return C_SOIL_D
        if (x * 7 + y * 13) % 17 == 0:
            return C_BARK
        return C_SOIL if (x + y) % 5 != 0 else C_SOIL_D

    fill_tile("deep_soil", t_soil)

    # Tile 02 (32,0): Carved Warm Sandstone Plate with Ancient Chiseled Glyph Lines (arms/fists/legs)
    def t_sandstone(x: int, y: int):
        if x <= 1 or x >= 30 or y <= 1 or y >= 30:
            return C_SLATE_D
        if y <= 3 or x <= 3:
            return C_SAND_L
        if y >= 28 or x >= 28:
            return C_SLATE
        # Subtle carved temple square-spiral glyph in center
        if (x in (8, 23) and 8 <= y <= 23) or (y in (8, 23) and 8 <= x <= 23):
            return C_SLATE_D
        if (x in (9, 22) and 9 <= y <= 22) or (y in (9, 22) and 9 <= x <= 22):
            return C_SAND_L
        if 13 <= x <= 18 and 13 <= y <= 18 and (x in (13, 18) or y in (13, 18)):
            return C_SLATE_D
        # Natural stone block grain
        if (x // 4 + y // 4) % 4 == 0:
            return C_SAND
        return C_SAND_W

    fill_tile("sandstone", t_sandstone)

    # Tile 03 (64,0): Weathered Grey-Olive Temple Slate with Cracks
    def t_slate(x: int, y: int):
        if x <= 1 or x >= 30 or y <= 1 or y >= 30:
            return C_SOIL_D
        if y <= 3 or x <= 3:
            return C_SAND
        if y >= 27:
            return C_SLATE_D
        # Vertical brick/slab crack
        if (x == 15 and y < 18) or (y == 17 and 10 <= x <= 24) or (x == 23 and y >= 17):
            return C_SLATE_D
        if (x + y * 2) % 9 == 0:
            return C_SAND
        return C_SLATE

    fill_tile("slate", t_slate)

    # Tile 04 (96,0): Lush Organic Minecraft-Style Forest Moss Blanket
    def t_moss(x: int, y: int):
        if x <= 1 or x >= 30 or y <= 1 or y >= 30:
            return C_MOSS_D
        bx, by = x // 2, y // 2
        h = ((bx * 37 + by * 73 + (bx ^ by) * 19) * 13) % 23
        if y <= 5 and h < 11:
            return C_MOSS_L
        if h in (0, 1, 2):
            return C_CRYS
        if h < 9:
            return C_MOSS_L
        if h < 17:
            return C_MOSS
        return C_MOSS_D

    fill_tile("moss", t_moss)

    # Tile 05 (0,32): Gnarled Dark-Brown Root Bark with Vertical Wood Grain
    def t_bark(x: int, y: int):
        if x <= 1 or x >= 30 or y <= 1 or y >= 30:
            return C_SOIL_D
        stripe = (x + int(1.5 * math.sin(y * 0.32))) % 6
        if stripe in (0, 1):
            return C_SOIL
        if stripe == 3:
            return C_BARK_L
        return C_BARK

    fill_tile("root_bark", t_bark)

    # Tile 06 (32,32): Carved Boulder Stone with Moss Accent & Cracks (Torso / Back Armor)
    def t_stone_face(x: int, y: int):
        if x <= 1 or x >= 30 or y <= 1 or y >= 30:
            return C_SOIL_D
        # Moss creeping along top & upper corners
        moss_depth = 5 + ((x * 5) % 4)
        if y < moss_depth:
            return C_MOSS_L if y < 3 else C_MOSS
        if y == moss_depth:
            return C_MOSS_D
        if x in (2, 3, 28, 29) and y >= 6:
            return C_GOLD if y < 25 else C_GOLD_D
        if y == 16 and 5 <= x <= 26:
            return C_SLATE_D
        return C_SLATE if (x // 4 + y // 4) % 2 == 0 else C_SAND

    fill_tile("stone_face", t_stone_face)

    # Tile 07 (64,32): Ornate Antique Mineral Gold Frame & Temple Trim
    def t_gold(x: int, y: int):
        if x <= 1 or x >= 30 or y <= 1 or y >= 30:
            return C_SOIL_D
        if x in (2, 29) or y in (2, 29):
            return C_GOLD_D
        if y <= 6 or x <= 6:
            return C_GOLD_L
        if 11 <= x <= 20 and 11 <= y <= 20:
            if 13 <= x <= 18 and 13 <= y <= 18:
                return C_GOLD_L
            return C_GOLD_D
        return C_GOLD

    fill_tile("mineral_gold", t_gold)

    # Tile 08 (96,32): Faceted Glowing Emerald-Lime Crystal Shard (Crown & Shoulder Crystals!)
    def t_crystal(x: int, y: int):
        if x <= 1 or x >= 30 or y <= 1 or y >= 30:
            return C_MOSS_D
        if x in (2, 29) or y >= 27:
            return C_CRYS_D
        # Bright vertical crystal facet highlight running top-to-center
        if y <= 9 and 9 <= x <= 22:
            return C_CORE
        if 10 <= x <= 21 and 4 <= y <= 20:
            return C_CORE if (13 <= x <= 18 and y <= 15) else C_CRYS_L
        if y <= 18:
            return C_CRYS_L if x < 16 else C_CRYS
        return C_CRYS if (x % 4 != 0) else C_CRYS_D

    fill_tile("green_crystal", t_crystal)

    # Tile 09 (0,64): RECESSED DARK STONE MASK WITH GLOWING LIME-GREEN EYES (Poster exact match!)
    def t_face(x: int, y: int):
        if x <= 1 or x >= 30 or y <= 1 or y >= 30:
            return C_SOIL_D
        # Top brow shadow & gold temple forehead keystone
        if y <= 5:
            if 13 <= x <= 18 and y >= 2:
                return C_GOLD if y <= 4 else C_GOLD_D
            return C_SLATE_D
        # Recessed dark stone cheek / mask perimeter
        if x <= 4 or x >= 27:
            return C_SLATE if y < 22 else C_SLATE_D
        # Carved dark eye sockets + BRIGHT GLOWING LIME-GREEN EYES (y=11..17)
        if 6 <= x <= 13 and 10 <= y <= 18:
            if y == 10 or y == 18 or x in (6, 13):
                return C_SOIL_D
            if 8 <= x <= 11 and 12 <= y <= 16:
                return C_CORE if (9 <= x <= 10 and 13 <= y <= 15) else C_CRYS_L
            return C_CRYS
        if 18 <= x <= 25 and 10 <= y <= 18:
            if y == 10 or y == 18 or x in (18, 25):
                return C_SOIL_D
            if 20 <= x <= 23 and 12 <= y <= 16:
                return C_CORE if (21 <= x <= 22 and 13 <= y <= 15) else C_CRYS_L
            return C_CRYS
        # Stone nose ridge & weathered cheek plates
        if 14 <= x <= 17 and 9 <= y <= 21:
            return C_SAND if x in (15, 16) else C_SLATE
        # Chiseled solemn mouth / chin line
        if y == 24 and 10 <= x <= 21:
            return C_SOIL_D
        if y >= 26:
            return C_SLATE_D
        return C_SLATE if (x + y) % 7 != 0 else C_SAND

    fill_tile("face_mask", t_face)

    # Tile 10 (32,64): ICONIC GOLD-FRAMED BLAZING EMERALD-LIME CHEST CORE!
    def t_core(x: int, y: int):
        m = max(abs(x - 15.5), abs(y - 15.5))
        d = abs(x - 15.5) + abs(y - 15.5)
        if m >= 14.2:
            return C_SOIL_D
        # Ornate mineral gold outer frame with corner bevels
        if m >= 11.2:
            if (x < 6 or x > 25) and (y < 6 or y > 25):
                return C_GOLD_L if y < 16 else C_GOLD
            return C_GOLD if (y < 16 or x < 16) else C_GOLD_D
        # Deep moss-stone inner recess framing the crystal
        if m >= 9.2:
            return C_MOSS_D
        # Blazing faceted emerald-lime mineral heart!
        if d <= 5.5:
            return C_CORE
        if m <= 6.2:
            return C_CRYS_L
        if m <= 8.2:
            return C_CRYS
        return C_CRYS_D

    fill_tile("chest_core", t_core)

    # Tile 11 (64,64): Dark Basalt / Deep Seam Trim
    def t_dark_metal(x: int, y: int):
        if x <= 2 or x >= 29 or y <= 2 or y >= 29:
            return C_SOIL_D
        return C_SLATE_D if (x // 4 + y // 4) % 2 == 0 else C_SOIL

    fill_tile("dark_metal", t_dark_metal)

    # Tile 12 (96,64): BOULDER SHOULDER FRONT WITH CARVED GOLD SPIRAL RUNE (Poster exact match!)
    def t_earth_rune(x: int, y: int):
        if x <= 1 or x >= 30 or y <= 1 or y >= 30:
            return C_SOIL_D
        # Top lush moss overhang lip
        if y <= 5 + (x % 3):
            return C_MOSS_L if y <= 3 else C_MOSS
        # Warm brown-stone carved boulder face
        col = C_BARK if (x // 4 + y // 4) % 3 != 0 else C_SOIL
        if x <= 3 or x >= 28 or y >= 28:
            col = C_SLATE_D
        # Crisp ancient carved gold temple square-spiral rune in center!
        on_rune = (
            (y in (10, 11) and 8 <= x <= 23)
            or (x in (22, 23) and 10 <= y <= 24)
            or (y in (23, 24) and 9 <= x <= 23)
            or (x in (9, 10) and 14 <= y <= 24)
            or (y in (14, 15) and 9 <= x <= 18)
            or (x in (17, 18) and 14 <= y <= 19)
            or (y in (18, 19) and 14 <= x <= 18)
        )
        if on_rune:
            return C_GOLD_L if y <= 14 else C_GOLD
        return col

    fill_tile("earth_rune", t_earth_rune)

    # Tile 13 (0,96): Moss-Capped Carved Sandstone Temple Block (Shoulders / Legs / Brow!)
    def t_stone_edge(x: int, y: int):
        if x <= 1 or x >= 30 or y <= 1 or y >= 30:
            return C_SOIL_D
        # Irregular hanging moss cap along top
        drip = 7 + int(3.0 * math.sin(x * 0.55))
        if y < drip:
            return C_MOSS_L if y < 4 else C_MOSS
        if y == drip:
            return C_MOSS_D
        if y == 18 and 4 <= x <= 27:
            return C_SLATE_D
        return C_SAND_W if (x // 5 + y // 5) % 2 == 0 else C_SAND

    fill_tile("stone_edge", t_stone_edge)

    # Tile 14 (32,96): DARK BROWN CEREMONIAL CLOAK / ROOT RIBBON WITH BOLD GOLD KEY-BORDER!
    def t_cloak(x: int, y: int):
        if x <= 1 or x >= 30 or y <= 1 or y >= 30:
            return C_SOIL_D
        # Crisp bold gold vertical borders + bottom temple key hook (matches poster Mặt Trước & Mặt Sau!)
        if x in (2, 3, 4, 27, 28, 29):
            return C_GOLD_L if y < 8 else C_GOLD
        if y in (26, 27, 28):
            return C_GOLD if (x <= 12 or x >= 19) else C_GOLD_L
        if y in (22, 23) and (5 <= x <= 10 or 21 <= x <= 26):
            return C_GOLD
        if x in (9, 10, 21, 22) and 22 <= y <= 27:
            return C_GOLD
        # Subtle green moss veining & woven dark bark fiber inside cloak
        if x in (15, 16) and 4 <= y <= 20:
            return C_MOSS if y % 4 != 0 else C_MOSS_L
        return C_SOIL if (x + y) % 5 != 0 else C_BARK

    fill_tile("moss_cloth", t_cloak)

    # Tile 15 (64,96): MOSSY FOREST SPINE VINE BANNER WITH GOLD ACCENT (Poster Mặt Sau center!)
    def t_vine_banner(x: int, y: int):
        if x <= 1 or x >= 30 or y <= 1 or y >= 30:
            return C_MOSS_D
        if x in (2, 3, 28, 29):
            return C_GOLD if y < 24 else C_GOLD_D
        if y >= 26:
            return C_CRYS if (10 <= x <= 21) else C_MOSS_L
        # Interlaced vine diamond pattern
        if abs((x - 15.5) + (y % 10 - 5)) <= 1.2 or abs((x - 15.5) - (y % 10 - 5)) <= 1.2:
            return C_MOSS_L
        return C_MOSS if (x * 3 + y * 5) % 7 != 0 else C_MOSS_D

    fill_tile("root_fiber", t_vine_banner)

    # Tile 16 (96,96): Radiant Lime-White Crystal Highlight
    def t_hi(x: int, y: int):
        d = abs(x - 15.5) + abs(y - 15.5)
        if d <= 7.0:
            return C_CORE
        if d <= 13.0:
            return C_CRYS_L
        if d <= 18.0:
            return C_CRYS
        return C_CRYS_D

    fill_tile("bright_highlight", t_hi)

    uv_img = img.resize((512, 512), Image.NEAREST)
    udr = ImageDraw.Draw(uv_img)
    f_xs = get_font(12, bold=True)
    for tname, (tx, ty) in TILES.items():
        rx, ry = tx * 4, ty * 4
        udr.rectangle([rx, ry, rx + 127, ry + 127], outline=(40, 62, 30, 220), width=1)
        udr.rectangle([rx + 2, ry + 2, rx + 122, ry + 20], fill=(22, 28, 18, 205))
        udr.text((rx + 5, ry + 4), tname, fill=(214, 248, 140, 255), font=f_xs)

    return img, uv_img


# ---------------------------------------------------------------------------
# Terrava V3 Geometry & Nested Hierarchy Builder
# ---------------------------------------------------------------------------

@dataclass
class Cube:
    name: str
    path: tuple[str, ...]
    frm: tuple[float, float, float]
    to: tuple[float, float, float]
    tile: str
    front_tile: str | None = None
    top_tile: str | None = None
    back_tile: str | None = None
    rot: tuple[float, float, float] = (0.0, 0.0, 0.0)
    origin: tuple[float, float, float] | None = None
    uid: str = field(default_factory=lambda: str(uuid.uuid4()))


class TerravaV3:
    def __init__(self) -> None:
        self.model_id = "terrava"
        self.display_name = "Terrava — Linh Thể Thổ (V3 Concept Redesign)"
        self.target_height_blocks = 2.45
        self.cubes: list[Cube] = []
        self.atlas, self.uv_preview = build_terrava_production_atlas()
        self.group_pivots: dict[tuple[str, ...], tuple[float, float, float]] = {
            ("body",): (0.0, 14.0, 0.0),
            ("body", "pelvis"): (0.0, 13.0, 0.0),
            ("body", "torso"): (0.0, 19.0, 0.0),
            ("body", "chest_core"): (0.0, 20.6, -4.0),
            ("body", "back_armor"): (0.0, 20.0, 4.0),
            ("head",): (0.0, 26.2, 0.0),
            ("head", "mask"): (0.0, 29.0, 0.0),
            ("head", "brow_plate"): (0.0, 32.0, 0.0),
            ("head", "crystal_crown"): (0.0, 33.2, 0.0),
            ("left_arm",): (-8.2, 24.4, 0.0),
            ("left_arm", "shoulder_plate"): (-9.4, 24.8, 0.0),
            ("left_arm", "upper_arm"): (-9.8, 21.6, 0.0),
            ("left_arm", "forearm"): (-12.4, 16.0, -0.4),
            ("left_arm", "fist"): (-14.4, 10.6, -0.6),
            ("right_arm",): (8.2, 24.4, 0.0),
            ("right_arm", "shoulder_plate"): (9.4, 24.8, 0.0),
            ("right_arm", "upper_arm"): (9.8, 21.6, 0.0),
            ("right_arm", "forearm"): (12.4, 16.0, -0.4),
            ("right_arm", "fist"): (14.4, 10.6, -0.6),
            ("left_leg",): (-3.8, 12.0, 0.0),
            ("left_leg", "thigh"): (-3.8, 8.0, 0.0),
            ("left_leg", "foot"): (-3.8, 2.0, 0.0),
            ("right_leg",): (3.8, 12.0, 0.0),
            ("right_leg", "thigh"): (3.8, 8.0, 0.0),
            ("right_leg", "foot"): (3.8, 2.0, 0.0),
            ("roots_and_moss",): (0.0, 20.0, 0.0),
            ("roots_and_moss", "root_back_left"): (-4.6, 23.6, 4.4),
            ("roots_and_moss", "root_back_right"): (4.6, 23.6, 4.4),
            ("roots_and_moss", "root_forearm_left"): (-12.2, 16.2, -0.4),
            ("roots_and_moss", "root_forearm_right"): (12.2, 16.2, -0.4),
            ("roots_and_moss", "moss_shoulder"): (0.0, 27.6, 0.0),
            ("roots_and_moss", "floating_stones"): (0.0, 31.0, 0.0),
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
        top_tile: str | None = None,
        back_tile: str | None = None,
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
        self.cubes.append(
            Cube(name, path, frm, to, tile, front_tile, top_tile, back_tile, tuple(srot), orig)
        )

    def _build_geometry(self) -> None:
        # 1. SOLID GROUNDED LEGS & WIDE STONE FEET (firmly planted on Y = 0!)
        self.box("foot_l", ("left_leg", "foot"), (-3.9, 0.0, -0.4), (5.0, 3.0, 6.2), "sandstone", top_tile="moss")
        self.box("ankle_l", ("left_leg", "foot"), (-3.9, 2.9, 0.0), (4.0, 1.4, 4.6), "deep_soil")
        self.box("thigh_l", ("left_leg", "thigh"), (-3.9, 4.2, 0.0), (4.6, 8.2, 5.2), "stone_edge", front_tile="stone_edge", top_tile="moss")

        self.box("foot_r", ("right_leg", "foot"), (3.9, 0.0, -0.4), (5.0, 3.0, 6.2), "sandstone", top_tile="moss")
        self.box("ankle_r", ("right_leg", "foot"), (3.9, 2.9, 0.0), (4.0, 1.4, 4.6), "deep_soil")
        self.box("thigh_r", ("right_leg", "thigh"), (3.9, 4.2, 0.0), (4.6, 8.2, 5.2), "stone_edge", front_tile="stone_edge", top_tile="moss")

        # 2. BODY — Heavy Pelvis, Massive Layered Stone Torso, Gold-Framed Emerald Chest Core & Back Armor
        self.box("pelvis_block", ("body", "pelvis"), (0.0, 11.8, 0.0), (10.6, 4.0, 6.6), "slate", front_tile="stone_face")
        self.box("waist_gold_buckle", ("body", "pelvis"), (0.0, 13.0, -3.55), (4.4, 2.6, 0.9), "mineral_gold")
        self.box("waist_center_tabard", ("body", "pelvis"), (0.0, 5.8, -3.3), (3.4, 7.6, 0.9), "root_fiber", front_tile="root_fiber")

        # Massive Broad Carved Stone Torso
        self.box("torso_core", ("body", "torso"), (0.0, 15.6, 0.0), (11.8, 10.6, 7.2), "stone_face", front_tile="stone_edge", top_tile="moss")
        self.box("torso_collar_l", ("body", "torso"), (-4.6, 25.0, 0.2), (4.0, 2.2, 7.8), "stone_edge", top_tile="moss")
        self.box("torso_collar_r", ("body", "torso"), (4.6, 25.0, 0.2), (4.0, 2.2, 7.8), "stone_edge", top_tile="moss")
        self.box("chest_moss_backing", ("body", "torso"), (0.0, 16.6, -3.95), (8.2, 8.4, 0.7), "moss")

        # Signature Ornate Gold-Framed Blazing Emerald-Lime Mineral Core!
        self.box("chest_core_frame", ("body", "chest_core"), (0.0, 17.4, -4.45), (6.6, 6.8, 0.9), "mineral_gold")
        self.box("chest_core_gem", ("body", "chest_core"), (0.0, 18.4, -4.95), (4.8, 4.8, 0.9), "chest_core", front_tile="chest_core")

        # Back Armor Plate & Gold Temple Bar
        self.box("back_armor_slab", ("body", "back_armor"), (0.0, 16.0, 4.0), (10.2, 9.6, 1.8), "stone_face", back_tile="stone_edge", top_tile="moss")
        self.box("back_gold_crest", ("body", "back_armor"), (0.0, 24.0, 4.8), (8.8, 1.8, 1.2), "mineral_gold")

        # 3. HEAD — Recessed Dark Stone Mask w/ Glowing Lime Eyes, Heavy Moss Brow & 3-Shard Crystal Crown!
        self.box("head_neck", ("head", "mask"), (0.0, 25.8, 0.2), (4.8, 1.8, 4.8), "deep_soil")
        self.box("head_mask", ("head", "mask"), (0.0, 26.8, -0.2), (6.4, 5.6, 6.0), "slate", front_tile="face_mask", top_tile="moss")
        self.box("head_brow_plate", ("head", "brow_plate"), (0.0, 31.6, -0.4), (7.4, 1.8, 6.8), "stone_edge", front_tile="stone_edge", top_tile="moss")
        self.box("head_brow_gold", ("head", "brow_plate"), (0.0, 31.8, -3.7), (2.4, 1.6, 0.8), "mineral_gold")

        # Iconic 3-Shard Glowing Emerald-Lime Crystal Crown (bottom-pivoted -> +Z left, -Z right fans OUTWARD!)
        self.box("crown_c_main", ("head", "crystal_crown"), (0.0, 33.2, -0.2), (2.8, 6.2, 2.6), "green_crystal", front_tile="green_crystal", top_tile="bright_highlight")
        self.box("crown_l_shard", ("head", "crystal_crown"), (-2.9, 32.6, 0.0), (2.4, 4.8, 2.4), "green_crystal", top_tile="bright_highlight", rot=(0, 0, 22.5), origin=(-2.2, 32.8, 0.0))
        self.box("crown_r_shard", ("head", "crystal_crown"), (2.9, 32.6, 0.0), (2.4, 4.8, 2.4), "green_crystal", top_tile="bright_highlight", rot=(0, 0, -22.5), origin=(2.2, 32.8, 0.0))
        self.box("crown_l_nub", ("head", "crystal_crown"), (-4.7, 31.8, 0.4), (1.5, 2.6, 1.6), "green_crystal", rot=(0, 0, 45.0), origin=(-4.2, 32.0, 0.4))
        self.box("crown_r_nub", ("head", "crystal_crown"), (4.7, 31.8, 0.4), (1.5, 2.6, 1.6), "green_crystal", rot=(0, 0, -45.0), origin=(4.2, 32.0, 0.4))

        # 4. MASSIVE ASYMMETRICAL BOULDER SHOULDERS & THICK CARVED SANDSTONE ARMS / HUGE BLOCKY FISTS!
        # Left Shoulder & Arm (top-pivoted arm angles OUTWARD toward -X with -22.5 deg Z!)
        self.box("sh_l_inner", ("left_arm", "shoulder_plate"), (-7.4, 21.8, 0.0), (3.4, 4.4, 5.4), "deep_soil")
        self.box("sh_l_boulder", ("left_arm", "shoulder_plate"), (-9.8, 22.4, 0.0), (6.4, 5.4, 7.6), "stone_edge", front_tile="earth_rune", back_tile="stone_edge", top_tile="moss")
        self.box("sh_l_outer_step", ("left_arm", "shoulder_plate"), (-12.4, 23.6, 0.2), (2.6, 3.6, 5.8), "stone_edge", top_tile="moss")

        self.box("arm_l_upper", ("left_arm", "upper_arm"), (-10.0, 17.6, -0.1), (4.6, 5.4, 5.0), "slate", front_tile="sandstone", rot=(0, 0, -22.5), origin=(-9.2, 22.8, -0.1))
        self.box("arm_l_forearm", ("left_arm", "forearm"), (-12.4, 12.2, -0.3), (5.4, 6.6, 5.6), "sandstone", front_tile="sandstone", top_tile="moss", rot=(0, 0, -22.5), origin=(-11.2, 18.2, -0.3))
        self.box("arm_l_wrist_gold", ("left_arm", "forearm"), (-13.6, 11.4, -0.4), (5.8, 1.4, 6.0), "mineral_gold", rot=(0, 0, -22.5), origin=(-11.2, 18.2, -0.3))
        self.box("fist_l_main", ("left_arm", "fist"), (-14.8, 7.6, -0.5), (5.6, 5.0, 5.8), "sandstone", front_tile="sandstone", rot=(0, 0, -22.5), origin=(-13.8, 12.4, -0.5))
        self.box("fist_l_thumb", ("left_arm", "fist"), (-12.4, 8.2, -2.8), (2.4, 3.0, 2.2), "sandstone", rot=(0, 0, -22.5), origin=(-13.8, 12.4, -0.5))

        # Right Shoulder & Arm (top-pivoted arm angles OUTWARD toward +X with +22.5 deg Z!)
        self.box("sh_r_inner", ("right_arm", "shoulder_plate"), (7.4, 21.8, 0.0), (3.4, 4.4, 5.4), "deep_soil")
        self.box("sh_r_boulder", ("right_arm", "shoulder_plate"), (9.8, 22.4, 0.0), (6.4, 5.4, 7.6), "stone_edge", front_tile="earth_rune", back_tile="stone_edge", top_tile="moss")
        self.box("sh_r_outer_step", ("right_arm", "shoulder_plate"), (12.2, 23.0, 0.2), (2.4, 3.2, 5.4), "stone_edge", top_tile="moss")

        self.box("arm_r_upper", ("right_arm", "upper_arm"), (10.0, 17.6, -0.1), (4.6, 5.4, 5.0), "slate", front_tile="sandstone", rot=(0, 0, 22.5), origin=(9.2, 22.8, -0.1))
        self.box("arm_r_forearm", ("right_arm", "forearm"), (12.4, 12.2, -0.3), (5.4, 6.6, 5.6), "sandstone", front_tile="sandstone", top_tile="moss", rot=(0, 0, 22.5), origin=(11.2, 18.2, -0.3))
        self.box("arm_r_wrist_gold", ("right_arm", "forearm"), (13.6, 11.4, -0.4), (5.8, 1.4, 6.0), "mineral_gold", rot=(0, 0, 22.5), origin=(11.2, 18.2, -0.3))
        self.box("fist_r_main", ("right_arm", "fist"), (14.8, 7.6, -0.5), (5.6, 5.0, 5.8), "sandstone", front_tile="sandstone", rot=(0, 0, 22.5), origin=(13.8, 12.4, -0.5))
        self.box("fist_r_thumb", ("right_arm", "fist"), (12.4, 8.2, -2.8), (2.4, 3.0, 2.2), "sandstone", rot=(0, 0, 22.5), origin=(13.8, 12.4, -0.5))

        # 5. ROOTS, MOSS DRAPES, CEREMONIAL SPLIT CLOAK & FLOATING SHOULDER CRYSTALS!
        # Dramatic Split Dark-Brown & Gold-Trimmed Ceremonial Cloak (Front Sashes + Wide Back Split Cloak!)
        # Top-pivoted skirts flare OUTWARD: -22.5 deg Z on left (-X), +22.5 deg Z on right (+X)!
        self.box("cloak_front_l", ("roots_and_moss", "root_back_left"), (-4.2, 4.2, -3.5), (3.4, 11.4, 1.0), "moss_cloth", front_tile="moss_cloth", rot=(0, 0, -22.5), origin=(-3.2, 15.2, -3.5))
        self.box("cloak_front_r", ("roots_and_moss", "root_back_right"), (4.2, 4.2, -3.5), (3.4, 11.4, 1.0), "moss_cloth", front_tile="moss_cloth", rot=(0, 0, 22.5), origin=(3.2, 15.2, -3.5))

        self.box("cloak_back_l", ("roots_and_moss", "root_back_left"), (-3.9, 4.6, 4.6), (4.6, 19.4, 1.2), "moss_cloth", back_tile="moss_cloth", rot=(0, 0, -22.5), origin=(-2.4, 23.8, 4.6))
        self.box("cloak_back_r", ("roots_and_moss", "root_back_right"), (3.9, 4.6, 4.6), (4.6, 19.4, 1.2), "moss_cloth", back_tile="moss_cloth", rot=(0, 0, 22.5), origin=(2.4, 23.8, 4.6))
        self.box("spine_moss_banner", ("roots_and_moss", "root_back_left"), (0.0, 5.4, 5.0), (3.8, 18.6, 1.1), "root_fiber", back_tile="root_fiber")

        # Gnarled Root Bands Wrapping Both Forearms
        self.box("root_wrap_l", ("roots_and_moss", "root_forearm_left"), (-12.0, 15.6, -0.3), (6.0, 2.2, 6.2), "root_bark", rot=(0, 0, -22.5), origin=(-11.2, 18.2, -0.3))
        self.box("root_wrap_r", ("roots_and_moss", "root_forearm_right"), (12.0, 15.6, -0.3), (6.0, 2.2, 6.2), "root_bark", rot=(0, 0, 22.5), origin=(11.2, 18.2, -0.3))

        # Lush Asymmetrical Moss Shoulder Blankets draping over outer pauldrons!
        self.box("moss_sh_l_top", ("roots_and_moss", "moss_shoulder"), (-10.6, 27.5, 0.1), (7.6, 1.6, 8.2), "moss")
        self.box("moss_sh_l_hang", ("roots_and_moss", "moss_shoulder"), (-13.6, 24.4, -0.6), (1.4, 4.0, 4.8), "moss")
        self.box("moss_sh_r_top", ("roots_and_moss", "moss_shoulder"), (10.4, 27.5, 0.1), (7.2, 1.5, 8.0), "moss")
        self.box("moss_sh_r_hang", ("roots_and_moss", "moss_shoulder"), (13.4, 24.8, 0.4), (1.4, 3.4, 4.2), "moss")

        # Levitating Emerald Shoulder Crystals & Moss-Stone Orbiters (Signature poster focal flair!)
        self.box("float_crys_l", ("roots_and_moss", "floating_stones"), (-11.0, 29.8, 0.2), (2.4, 4.2, 2.4), "green_crystal", top_tile="bright_highlight", rot=(0, 0, 22.5), origin=(-11.0, 30.0, 0.2))
        self.box("float_crys_r", ("roots_and_moss", "floating_stones"), (11.0, 29.8, 0.2), (2.4, 4.2, 2.4), "green_crystal", top_tile="bright_highlight", rot=(0, 0, -22.5), origin=(11.0, 30.0, 0.2))
        self.box("float_rock_l", ("roots_and_moss", "floating_stones"), (-13.6, 32.0, -0.6), (2.2, 2.2, 2.2), "stone_edge", top_tile="moss", rot=(0, 0, 22.5))
        self.box("float_rock_r", ("roots_and_moss", "floating_stones"), (13.6, 31.2, 0.6), (1.8, 1.8, 1.8), "stone_edge", top_tile="moss", rot=(0, 0, -22.5))

    def tile_uv_px(self, tile_name: str) -> tuple[int, int, int, int]:
        ox, oy = TILES[tile_name]
        return (ox + 1, oy + 1, ox + 31, oy + 31)

    def build_animations(self) -> list[dict[str, Any]]:
        """All 7 weighty animation clips required by TRIP_MONOGATARI_TERRAVA_BLOCKBENCH_GUIDE.md §5."""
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
            clip("idle", 3.4, "loop", {
                "body": [kf(0.0, 0, 0, 0, "position"), kf(1.7, 0, 0.8, 0, "position"), kf(3.4, 0, 0, 0, "position")],
                "floating_stones": [kf(0.0, 0, 0, 0, "position"), kf(1.7, 0, 1.8, 0, "position"), kf(3.4, 0, 0, 0, "position")],
                "chest_core": [kf(0.0, 1, 1, 1, "scale"), kf(1.7, 1.08, 1.08, 1.08, "scale"), kf(3.4, 1, 1, 1, "scale")],
            }),
            clip("talk", 2.0, "once", {
                "head": [kf(0.0, 0, 0, 0), kf(0.7, 6, -6, 0), kf(1.4, 4, 6, 0), kf(2.0, 0, 0, 0)],
                "chest_core": [kf(0.0, 1, 1, 1, "scale"), kf(0.9, 1.18, 1.18, 1.18, "scale"), kf(2.0, 1, 1, 1, "scale")],
            }),
            clip("cast", 1.8, "once", {
                "left_arm": [kf(0.0, 0, 0, 0), kf(0.6, -42, 0, -10), kf(1.0, 28, 0, 0), kf(1.8, 0, 0, 0)],
                "right_arm": [kf(0.0, 0, 0, 0), kf(0.6, -42, 0, 10), kf(1.0, 28, 0, 0), kf(1.8, 0, 0, 0)],
                "body": [kf(0.0, 0, 0, 0), kf(0.6, -8, 0, 0), kf(1.0, 14, 0, 0), kf(1.8, 0, 0, 0)],
                "floating_stones": [kf(0.0, 0, 0, 0, "position"), kf(0.8, 0, 5.0, 0, "position"), kf(1.8, 0, 0, 0, "position")],
            }),
            clip("summon", 2.2, "once", {
                "body": [kf(0.0, 0, 0, 0, "position"), kf(0.7, 0, -2.0, 0, "position"), kf(1.3, 0, 1.5, 0, "position"), kf(2.2, 0, 0, 0, "position")],
                "left_arm": [kf(0.0, 0, 0, 0), kf(0.9, -24, 0, -22), kf(2.2, 0, 0, 0)],
                "right_arm": [kf(0.0, 0, 0, 0), kf(0.9, -24, 0, 22), kf(2.2, 0, 0, 0)],
            }),
            clip("reward", 2.6, "once", {
                "left_arm": [kf(0.0, 0, 0, 0), kf(1.1, -34, 14, 0), kf(2.6, 0, 0, 0)],
                "right_arm": [kf(0.0, 0, 0, 0), kf(1.1, -34, -14, 0), kf(2.6, 0, 0, 0)],
                "chest_core": [kf(0.0, 0, 0, 0, "position"), kf(1.3, 0, 1.5, -5.0, "position"), kf(2.6, 0, 0, 0, "position")],
            }),
            clip("hurt", 0.55, "once", {
                "body": [kf(0.0, 0, 0, 0), kf(0.18, -10, 0, 4), kf(0.55, 0, 0, 0)],
                "head": [kf(0.0, 0, 0, 0), kf(0.18, -12, 0, -6), kf(0.55, 0, 0, 0)],
            }),
            clip("defeat", 2.4, "hold", {
                "body": [kf(0.0, 0, 0, 0, "position"), kf(2.4, 0, -10.0, 0, "position")],
                "chest_core": [kf(0.0, 1, 1, 1, "scale"), kf(2.4, 0.15, 0.15, 0.15, "scale")],
                "floating_stones": [kf(0.0, 0, 0, 0, "position"), kf(2.4, 0, -14.0, 0, "position")],
            }),
        ]

    def _face_tile(self, c: Cube, face: str) -> str:
        if face == "north" and c.front_tile:
            return c.front_tile
        if face == "south" and c.back_tile:
            return c.back_tile
        if face == "up" and c.top_tile:
            return c.top_tile
        return c.tile

    def export_bbmodel(self, out_path: Path) -> None:
        buf = io.BytesIO()
        self.atlas.save(buf, format="PNG")
        b64 = base64.b64encode(buf.getvalue()).decode("ascii")

        elements = []
        tree_buckets: dict[tuple[str, ...], list[str]] = {}
        for c in self.cubes:
            tree_buckets.setdefault(c.path, []).append(c.uid)
            faces = {}
            for fn in ("north", "south", "east", "west", "up", "down"):
                faces[fn] = {"uv": list(self.tile_uv_px(self._face_tile(c, fn))), "texture": 0}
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
                "faces": faces,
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
            ("body", ["pelvis", "torso", "chest_core", "back_armor"]),
            ("head", ["mask", "brow_plate", "crystal_crown"]),
            ("left_arm", ["shoulder_plate", "upper_arm", "forearm", "fist"]),
            ("right_arm", ["shoulder_plate", "upper_arm", "forearm", "fist"]),
            ("left_leg", ["thigh", "foot"]),
            ("right_leg", ["thigh", "foot"]),
            ("roots_and_moss", ["root_back_left", "root_back_right", "root_forearm_left", "root_forearm_right", "moss_shoulder", "floating_stones"]),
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
            "name": "terrava",
            "model_identifier": f"{NS}:terrava",
            "visible_box": [2.5, 3, 0],
            "resolution": {"width": ATLAS_SZ, "height": ATLAS_SZ},
            "elements": elements,
            "outliner": [make_group("root", ("root",), top_groups)],
            "textures": [{
                "path": "terrava.png",
                "name": "terrava.png",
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
        tex_p = RP / "textures" / "entity" / "spirit" / "terrava.png"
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
            faces = {}
            for fn in ("north", "south", "east", "west", "up", "down"):
                faces[fn] = {
                    "uv": [round(v * uv_s, 4) for v in self.tile_uv_px(self._face_tile(c, fn))],
                    "texture": "#0",
                }
            el: dict[str, Any] = {
                "from": xf(c.frm),
                "to": xf(c.to),
                "faces": faces,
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

        model_p = RP / "models" / "spirit" / "terrava.json"
        model_p.parent.mkdir(parents=True, exist_ok=True)
        model_p.write_text(json.dumps({
            "credit": "Trip Monogatari Terrava V3 — Concept Poster & Guide Production Redesign",
            "texture_size": [ATLAS_SZ, ATLAS_SZ],
            "textures": {
                "0": f"{NS}:entity/spirit/terrava",
                "particle": f"{NS}:entity/spirit/terrava",
            },
            "elements": elements,
            "display": {
                "fixed": {"rotation": [0, 180, 0], "translation": [0, 3.0, 0], "scale": [fixed_s, fixed_s, fixed_s]},
                "gui": {"rotation": [20, 145, 0], "translation": [0, -1.5, 0], "scale": [0.46, 0.46, 0.46]},
                "head": {"translation": [0, 8, 0], "scale": [1.0, 1.0, 1.0]},
            },
        }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

        item_p = RP / "items" / "spirit" / "terrava.json"
        item_p.parent.mkdir(parents=True, exist_ok=True)
        item_p.write_text(json.dumps({
            "model": {"type": "minecraft:model", "model": f"{NS}:spirit/terrava"}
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


def render_terrava(
    m: TerravaV3,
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
            tname = m._face_tile(c, fname)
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


def save_turnaround(m: TerravaV3, out_path: Path) -> None:
    W, H = 1600, 680
    sheet = Image.new("RGBA", (W, H), (22, 28, 20, 255))
    dr = ImageDraw.Draw(sheet)
    f_h1 = get_font(24, bold=True)
    f_sm = get_font(14, bold=True)
    f_xs = get_font(12)

    dr.text((24, 14), f"TERRAVA — LINH THE THO (V3 CONCEPT REDESIGN • {len(m.cubes)} CUBES • 128x128 ZERO-SHADER)", fill=C_CRYS_L, font=f_h1)
    swatches = ["#4A3B2A", "#6B6B61", "#8C8C7A", "#578430", "#C6F26A", "#E6C36B"]
    sx = W - 24 - len(swatches) * 76
    for i, hc in enumerate(swatches):
        x = sx + i * 76
        dr.rounded_rectangle([x, 12, x + 68, 34], radius=5, fill=rgba(hc), outline=C_GOLD, width=1)
        dr.text((x + 4, 38), hc, fill=(214, 232, 186, 255), font=f_xs)

    views = [
        ("1. Front (0°)", 0.0, 4.0, None),
        ("2. Back (180°)", 180.0, 4.0, None),
        ("3. Left (90°)", 90.0, 4.0, None),
        ("4. Right (-90°)", -90.0, 4.0, None),
        ("5. Front 3/4", -28.0, 12.0, None),
        ("6. Mask, Crown & Core", -16.0, 6.0, (16.0, 40.5)),
    ]
    cw, ch, gap = 250, 580, 12
    for i, (label, yaw, pitch, fy) in enumerate(views):
        x0 = 20 + i * (cw + gap)
        y0 = 72
        dr.rounded_rectangle([x0, y0, x0 + cw, y0 + ch], radius=12, fill=(30, 38, 26, 255), outline=(122, 168, 76, 255), width=2)
        ren = render_terrava(m, cw - 12, ch - 46, yaw, pitch, focus_y_range=fy)
        sheet.alpha_composite(ren, (x0 + 6, y0 + 6))
        dr.text((x0 + 12, y0 + ch - 30), label, fill=C_CORE, font=f_sm)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    sheet.convert("RGB").save(out_path)


def main() -> TerravaV3:
    m = TerravaV3()
    DELIV.mkdir(parents=True, exist_ok=True)
    m.export_bbmodel(DELIV / "terrava.bbmodel")
    m.atlas.save(DELIV / "terrava.png")
    m.uv_preview.save(DELIV / "terrava_uv.png")
    save_turnaround(m, DELIV / "terrava_turnaround.png")
    m.export_mc26_rp()
    print(f"[OK] Terrava V3 built: {len(m.cubes)} cubes | 16-tile 128x128 atlas | 7 animations | .bbmodel + turnaround + MC 26.3 RP!")
    return m


if __name__ == "__main__":
    main()
