#!/usr/bin/env python3
"""
Trip Monogatari — Cinderheart: The Primordial Flame Spirit (V4.2 Organic Sheet-Extracted Builder).

Directly extracts the 256x256 Albedo (`cinderheart.png`) and Emissive (`cinderheart_e.png`)
atlases from the user's design sheet (`concept/sheet2_uv_atlas.jpg`) with zero procedurally
invented textures, and maps every extracted part onto soft, organic Blockbench 4.0+/5.0
geometry combining:
  - Sculpted slender cuboids for solid anatomy (Head 6-face cross-net, Torso chest/waist/pelvis,
    Shoulders, Upper/Lower Arms, Energy Column, Floating Embers)
  - Alpha-cutout multi-angled planes for organic flames (Flame Crown fans & spires, Heart Core
    relief emblem, delicate 4-finger Hands, 6 wavy curved Back Tendrils, 4 flowing Hip Flame
    Fragments, and horizontal flame rings + spiral Vortex ribbons)
  - Full nested Blockbench hierarchy + 4 keyframed animations (idle, awakening, blessing, dormant)
  - Zero-Shader MC 26.3 Vanilla Resource Pack item_display export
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
CONCEPT_SHEET2 = DELIV / "concept" / "sheet2_uv_atlas.jpg"
NS = "trip_monogatari"
ATLAS_SZ = 256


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


C_CORE = rgba("#FFD100")
C_HIGH = rgba("#FFF8C4")


# ---------------------------------------------------------------------------
# 1. Exact Extraction of 256x256 Albedo & Emissive from User's Sheet 2
# ---------------------------------------------------------------------------
def extract_atlases_from_sheet2() -> tuple[Image.Image, Image.Image, Image.Image]:
    """Extract clean 256x256 Albedo, Emissive, and Labeled UV Map directly from sheet2_uv_atlas.jpg."""
    if not CONCEPT_SHEET2.exists():
        raise FileNotFoundError(f"Missing source concept sheet: {CONCEPT_SHEET2}")

    sheet = Image.open(CONCEPT_SHEET2).convert("RGB")
    # Exact 286x286 interior of the 3 square panels on the 1024x576 sheet
    alb_rgb = sheet.crop((40, 145, 326, 431)).resize((ATLAS_SZ, ATLAS_SZ), Image.Resampling.LANCZOS)
    emi_rgb = sheet.crop((368, 145, 654, 431)).resize((ATLAS_SZ, ATLAS_SZ), Image.Resampling.LANCZOS)
    uv_ref  = sheet.crop((697, 145, 983, 431)).resize((512, 512), Image.Resampling.LANCZOS)

    a = np.array(alb_rgb, dtype=np.int16)
    e = np.array(emi_rgb, dtype=np.int16)

    # Cleanly remove the 9 white text headers inside the cropped grids
    label_boxes = [
        (0, 0, 26, 15),        # HEAD
        (126, 0, 166, 13),     # CROWN
        (0, 76, 33, 90),       # TORSO
        (110, 76, 138, 90),    # CORE
        (171, 69, 202, 83),    # ARMS
        (221, 76, 256, 90),    # HANDS
        (0, 128, 46, 142),     # TENDRILS
        (0, 188, 39, 203),     # VORTEX
        (190, 188, 236, 203),  # EMBERS
    ]
    for x0, y0, x1, y1 in label_boxes:
        a[y0:y1, x0:x1] = [38, 40, 44]
        e[y0:y1, x0:x1] = [0, 0, 0]

    r, g, b = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    sat = np.maximum(np.maximum(r, g), b) - np.minimum(np.minimum(r, g), b)
    lum = (r + g + b) / 3.0
    em_max = e.max(axis=2)

    # Background checkerboard is cool blue-gray (B >= R - 3, low saturation, dark in emissive)
    is_cool_gray = (sat < 18) & (lum < 98) & ((b - r) >= -3)
    alpha = np.where(is_cool_gray & (em_max < 24), 0, 255).astype(np.uint8)

    # Pure flame / cutout islands (no dark charcoal armor): remove dark low-saturation fringes cleanly
    flame_only = np.zeros((ATLAS_SZ, ATLAS_SZ), dtype=bool)
    flame_only[0:76, 124:256] = True       # CROWN
    flame_only[133:192, 0:256] = True      # TENDRILS & HIP FLAMES
    flame_only[192:256, 0:256] = True      # VORTEX & EMBERS
    alpha[flame_only & (lum < 56) & (sat < 38)] = 0

    # Keep solid boxes completely opaque inside HEAD cross-net faces & ARMS/TORSO cores (no pinholes)
    solid_rects = [
        (28, 2, 51, 25),     # HEAD_TOP
        (2, 27, 102, 51),    # HEAD_MID_BAR
        (28, 52, 51, 75),    # HEAD_BOTTOM
        (28, 92, 53, 121),   # TORSO_CHEST interior
        (78, 95, 104, 123),  # TORSO_BACK interior
        (177, 89, 217, 122), # ARMS interior
    ]
    for x0, y0, x1, y1 in solid_rects:
        alpha[y0:y1, x0:x1] = 255

    # Ensure corner (0, 0, 2, 2) is guaranteed transparent for zero-thickness edge faces
    alpha[0:3, 0:3] = 0

    # Zero out RGB on transparent pixels so mipmaps/bilinear filters never bleed dark fringes
    rgb_clean = np.where(alpha[:, :, None] > 0, a, 0).astype(np.uint8)
    albedo = Image.fromarray(np.dstack([rgb_clean, alpha]), "RGBA")

    # Emissive pass: pure black RGB=(0,0,0) on non-glowing regions, extracted glow elsewhere
    em_clean = np.where((alpha[:, :, None] > 0) & (e > 18), e, 0).astype(np.uint8)
    emissive = Image.fromarray(np.dstack([em_clean, np.full((ATLAS_SZ, ATLAS_SZ, 1), 255, dtype=np.uint8)]), "RGBA")

    return albedo, emissive, uv_ref


# ---------------------------------------------------------------------------
# 2. Exact UV Regions Mapped Directly to Extracted Sprites on 256x256 Sheet
# ---------------------------------------------------------------------------
UV: dict[str, tuple[int, int, int, int]] = {
    "transparent":      (0, 0, 2, 2),
    # HEAD 6-face cross-net (exact artist-painted faces!)
    "head_top":         (27, 2, 52, 25),
    "head_left":        (2, 26, 26, 52),
    "head_front":       (27, 26, 52, 52),
    "head_right":       (53, 26, 77, 52),
    "head_back":        (78, 26, 102, 52),
    "head_neck":        (28, 54, 51, 76),
    "eye_glow_l":       (30, 36, 37, 42),
    "eye_glow_r":       (43, 36, 50, 42),
    # CROWN (exact alpha-cutout wavy flames!)
    "crown_fan":        (131, 11, 191, 46),
    "crown_wisps_l":    (131, 46, 160, 69),
    "crown_wisps_r":    (161, 46, 190, 69),
    "crown_spire_1":    (194, 11, 205, 41),
    "crown_spire_2":    (206, 11, 217, 41),
    "crown_spire_3":    (218, 11, 232, 41),
    "crown_spire_4":    (232, 11, 242, 41),
    "crown_spire_5":    (242, 11, 254, 41),
    "crown_spire_b1":   (196, 43, 215, 70),
    "crown_spire_b2":   (215, 43, 234, 70),
    "crown_spire_b3":   (234, 43, 248, 70),
    # TORSO & CORE (exact volcanic armor + luminous heart!)
    "torso_chest":      (23, 88, 56, 126),
    "torso_side_l":     (2, 91, 23, 124),
    "torso_side_r":     (57, 91, 75, 124),
    "torso_back":       (76, 92, 107, 129),
    "core_emblem":      (116, 86, 166, 132),
    "core_heart":       (128, 99, 153, 125),
    "volc_dark":        (5, 95, 20, 116),
    "volc_belt":        (4, 111, 23, 124),
    # ARMS & HANDS (exact upper guards, living-flame forearms, 4-finger hands!)
    "arm_guard_l":      (175, 86, 196, 102),
    "arm_guard_r":      (197, 86, 219, 102),
    "arm_flame_l":      (175, 96, 196, 123),
    "arm_flame_r":      (197, 96, 219, 123),
    "arm_cuff":         (185, 123, 209, 135),
    "wrist_flame":      (223, 91, 238, 107),
    "wrist_dark":       (240, 91, 253, 108),
    "hand_l":           (223, 112, 239, 132),
    "hand_r":           (239, 112, 255, 132),
    # TENDRILS & HIP FLAMES (exact organic wavy alpha-cutouts!)
    "tendril_wing_l":   (3, 141, 42, 189),
    "tendril_wing_r":   (49, 140, 89, 191),
    "tendril_l1":       (95, 147, 140, 158),
    "tendril_l2":       (95, 159, 140, 173),
    "tendril_l3":       (95, 173, 140, 186),
    "tendril_r1":       (143, 147, 189, 158),
    "tendril_r2":       (144, 159, 189, 173),
    "tendril_r3":       (144, 173, 189, 188),
    "hip_flame_1":      (192, 145, 207, 186),
    "hip_flame_2":      (207, 146, 223, 186),
    "hip_flame_3":      (223, 145, 238, 186),
    "hip_flame_4":      (239, 145, 254, 186),
    # VORTEX & EMBERS (exact spiral ribbons, glowing rings, crescent arcs, embers!)
    "vortex_spiral_l":  (5, 198, 47, 253),
    "vortex_spiral_r":  (146, 195, 188, 253),
    "vortex_ring_1":    (52, 195, 95, 235),
    "vortex_ring_2":    (102, 196, 141, 235),
    "vortex_arc_1":     (52, 230, 95, 255),
    "vortex_arc_2":     (98, 230, 142, 255),
    "ember_1":          (195, 243, 204, 252),
    "ember_2":          (209, 243, 218, 252),
    "ember_3":          (195, 227, 204, 236),
    "ember_4":          (209, 228, 217, 236),
}


# ---------------------------------------------------------------------------
# 3D Rotation Helper (Blockbench XYZ Euler)
# ---------------------------------------------------------------------------
def rot_pt(pt: tuple[float, float, float], origin: tuple[float, float, float], rot: tuple[float, float, float]) -> tuple[float, float, float]:
    vx, vy, vz = pt[0] - origin[0], pt[1] - origin[1], pt[2] - origin[2]
    rx, ry, rz = [math.radians(a) for a in rot]
    if abs(rx) > 1e-6:
        c, s = math.cos(rx), math.sin(rx)
        vy, vz = vy * c - vz * s, vy * s + vz * c
    if abs(ry) > 1e-6:
        c, s = math.cos(ry), math.sin(ry)
        vx, vz = vx * c + vz * s, -vx * s + vz * c
    if abs(rz) > 1e-6:
        c, s = math.cos(rz), math.sin(rz)
        vx, vy = vx * c - vy * s, vx * s + vy * c
    return (vx + origin[0], vy + origin[1], vz + origin[2])


# ---------------------------------------------------------------------------
# Organic Geometry & Hierarchy Builder
# ---------------------------------------------------------------------------
@dataclass
class Cube:
    name: str
    group: str
    frm: tuple[float, float, float]
    to: tuple[float, float, float]
    uv_patch: str
    face_patches: dict[str, str] = field(default_factory=dict)
    face_flip_u: set[str] = field(default_factory=set)
    rot: tuple[float, float, float] = (0.0, 0.0, 0.0)
    origin: tuple[float, float, float] | None = None
    uid: str = field(default_factory=lambda: str(uuid.uuid4()))


class CinderheartV4:
    """Organic Sheet-Extracted Cinderheart — The Primordial Flame Spirit."""

    def __init__(self) -> None:
        self.model_id = "cinderheart"
        self.entity_id = "cinderheart_spirit"
        self.display_name = "Cinderheart — The Primordial Flame Spirit (V4.2 Organic)"
        self.target_height_blocks = 4.5
        self.cubes: list[Cube] = []
        self.atlas, self.emissive, self.uv_preview = extract_atlases_from_sheet2()

        self.pivots: dict[str, tuple[float, float, float]] = {
            "Root": (0.0, 0.0, 0.0),
            "Body": (0.0, 32.0, 0.0),
            "Torso_Main": (0.0, 32.0, 0.0),
            "Shoulder_Left": (7.2, 45.8, 0.0),
            "Shoulder_Right": (-7.2, 45.8, 0.0),
            "Cinderheart_Core": (0.0, 41.2, -3.2),
            "Core_Outer_Ring": (0.0, 41.2, -3.2),
            "Head": (0.0, 49.0, 0.0),
            "Head_Main": (0.0, 49.0, 0.0),
            "Eye_Left": (1.9, 53.3, -3.85),
            "Eye_Right": (-1.9, 53.3, -3.85),
            "Flame_Crown": (0.0, 57.5, 0.0),
            "Left_Arm": (8.2, 44.8, 0.0),
            "Left_Upper_Arm": (8.2, 44.8, 0.0),
            "Left_Lower_Arm": (10.7, 35.6, 0.0),
            "Left_Hand": (12.6, 26.8, -0.8),
            "Left_Fingers": (12.8, 24.4, -0.9),
            "Right_Arm": (-8.2, 44.8, 0.0),
            "Right_Upper_Arm": (-8.2, 44.8, 0.0),
            "Right_Lower_Arm": (-10.7, 35.6, 0.0),
            "Right_Hand": (-12.6, 26.8, -0.8),
            "Right_Fingers": (-12.8, 24.4, -0.9),
            "Back_Appendages": (0.0, 41.5, 3.2),
            "Tendril_01": (3.2, 44.5, 3.3),
            "Tendril_02": (-3.2, 44.5, 3.3),
            "Tendril_03": (3.6, 41.0, 3.6),
            "Tendril_04": (-3.6, 41.0, 3.6),
            "Tendril_05": (3.2, 37.6, 3.3),
            "Tendril_06": (-3.2, 37.6, 3.3),
            "Lower_Body": (0.0, 26.0, 0.0),
            "Energy_Column": (0.0, 26.0, 0.0),
            "Flame_Vortex": (0.0, 15.0, 0.0),
            "Flame_Fragment_01": (5.0, 25.0, 0.3),
            "Flame_Fragment_02": (-5.0, 25.0, 0.3),
            "Floating_Embers": (0.0, 13.0, 0.0),
            "Ember_01": (8.8, 13.5, -3.5),
            "Ember_02": (-9.5, 17.5, 2.5),
            "Ember_03": (6.8, 7.8, 4.2),
            "Ember_04": (-7.4, 9.8, -4.4),
        }
        self.bone_uuids: dict[str, str] = {k: str(uuid.uuid4()) for k in self.pivots}
        self._build_geometry()

    def add(
        self,
        name: str,
        group: str,
        frm: tuple[float, float, float],
        to: tuple[float, float, float],
        uv_patch: str,
        *,
        faces: dict[str, str] | None = None,
        flip_u: set[str] | None = None,
        rot: tuple[float, float, float] = (0.0, 0.0, 0.0),
        origin: tuple[float, float, float] | None = None,
    ) -> None:
        self.cubes.append(
            Cube(
                name=name,
                group=group,
                frm=frm,
                to=to,
                uv_patch=uv_patch,
                face_patches=faces or {},
                face_flip_u=flip_u or set(),
                rot=rot,
                origin=origin or (
                    (frm[0] + to[0]) * 0.5,
                    (frm[1] + to[1]) * 0.5,
                    (frm[2] + to[2]) * 0.5,
                ),
            )
        )

    def plane_z(
        self,
        name: str,
        group: str,
        x0: float,
        y0: float,
        x1: float,
        y1: float,
        z: float,
        uv_patch: str,
        *,
        rot: tuple[float, float, float] = (0.0, 0.0, 0.0),
        origin: tuple[float, float, float] | None = None,
        flip_u_both: bool = False,
    ) -> None:
        """Double-sided zero-thickness alpha-cutout plane facing North/South (-Z/+Z)."""
        flip = {"north", "south"} if flip_u_both else {"south"}
        self.add(
            name, group,
            (x0, y0, z), (x1, y1, z),
            "transparent",
            faces={"north": uv_patch, "south": uv_patch},
            flip_u=flip,
            rot=rot,
            origin=origin or ((x0 + x1) * 0.5, (y0 + y1) * 0.5, z),
        )

    def plane_y(
        self,
        name: str,
        group: str,
        x0: float,
        z0: float,
        x1: float,
        z1: float,
        y: float,
        uv_patch: str,
        *,
        rot: tuple[float, float, float] = (0.0, 0.0, 0.0),
        origin: tuple[float, float, float] | None = None,
    ) -> None:
        """Double-sided zero-thickness horizontal alpha-cutout plane (Up/Down)."""
        self.add(
            name, group,
            (x0, y, z0), (x1, y, z1),
            "transparent",
            faces={"up": uv_patch, "down": uv_patch},
            rot=rot,
            origin=origin or ((x0 + x1) * 0.5, y, (z0 + z1) * 0.5),
        )

    def plane_x(
        self,
        name: str,
        group: str,
        y0: float,
        z0: float,
        y1: float,
        z1: float,
        x: float,
        uv_patch: str,
        *,
        rot: tuple[float, float, float] = (0.0, 0.0, 0.0),
        origin: tuple[float, float, float] | None = None,
    ) -> None:
        """Double-sided zero-thickness alpha-cutout plane facing East/West (+X/-X)."""
        self.add(
            name, group,
            (x, y0, z0), (x, y1, z1),
            "transparent",
            faces={"east": uv_patch, "west": uv_patch},
            flip_u={"west"},
            rot=rot,
            origin=origin or (x, (y0 + y1) * 0.5, (z0 + z1) * 0.5),
        )

    def _build_geometry(self) -> None:
        # ------------------------------------------------------------------
        # 1. HEAD (exact 6-face extracted cross-net) + ORGANIC FLAME CROWN PLANES
        # ------------------------------------------------------------------
        # Slender sculpted head matching Image 1 HEAD callout
        self.add(
            "head_core", "Head_Main",
            (-3.8, 49.4, -3.7), (3.8, 57.6, 3.7),
            "head_left",
            faces={
                "north": "head_front",
                "south": "head_back",
                "east":  "head_left",
                "west":  "head_right",
                "up":    "head_top",
                "down":  "head_neck",
            },
            origin=(0.0, 49.0, 0.0),
        )
        # Graceful tapered flame neck seamlessly joining head to chest
        self.add(
            "head_neck", "Head_Main",
            (-2.1, 46.8, -2.0), (2.1, 49.8, 2.0),
            "head_neck",
            origin=(0.0, 48.5, 0.0),
        )
        # Subtle flush emissive eye planes (matches extracted eyes cleanly without chunky boxes!)
        self.plane_z("eye_left", "Eye_Left", 0.9, 52.8, 2.9, 54.0, -3.76, "eye_glow_r", origin=(1.9, 53.4, -3.76))
        self.plane_z("eye_right", "Eye_Right", -2.9, 52.8, -0.9, 54.0, -3.76, "eye_glow_l", origin=(-1.9, 53.4, -3.76))

        # ORGANIC ALPHA-CUTOUT FLAME CROWN (blends seamlessly from scalp & temples, zero boxy edges!)
        # 1) Main front-swept 5-spire crown fan (sweeping up & backward +22° X)
        self.plane_z(
            "crown_fan_front", "Flame_Crown",
            -4.7, 55.8, 4.7, 70.6, -1.0,
            "crown_fan",
            rot=(22.0, 0.0, 0.0),
            origin=(0.0, 56.4, -1.0),
        )
        # 2) Secondary deeper flame crown fan behind it (+36° X, reaches Y=72!)
        self.plane_z(
            "crown_fan_back", "Flame_Crown",
            -4.3, 55.4, 4.3, 71.8, 1.3,
            "crown_fan",
            rot=(36.0, 0.0, 0.0),
            origin=(0.0, 56.2, 1.3),
            flip_u_both=True,
        )
        # 3) Side-profile swept flame fins (full 3D volume from Left/Right views!)
        for sign, tag in ((1, "left"), (-1, "right")):
            self.plane_x(
                f"crown_side_fin_{tag}", "Flame_Crown",
                55.6, -2.4, 69.6, 5.0, sign * 2.1,
                "crown_fan",
                rot=(34.0, 0.0, sign * -10.0),
                origin=(sign * 2.1, 56.4, 0.8),
            )
            # Outer licking flame wisps curling back from temples
            wx0, wx1 = (2.1, 5.6) if sign > 0 else (-5.6, -2.1)
            self.plane_z(
                f"crown_temple_{tag}", "Flame_Crown",
                wx0, 54.8, wx1, 66.2, 0.4,
                "crown_spire_3" if sign > 0 else "crown_spire_2",
                rot=(30.0, sign * -22.0, sign * -24.0),
                origin=(sign * 3.1, 55.8, 0.4),
            )
        # 4) Center sagittal crest plane
        self.plane_x(
            "crown_center_crest", "Flame_Crown",
            56.0, -2.6, 72.0, 4.4, 0.0,
            "crown_spire_3",
            rot=(26.0, 0.0, 0.0),
            origin=(0.0, 56.8, 0.5),
        )

        # ------------------------------------------------------------------
        # 2. TORSO_MAIN + SHOULDERS + EXTRACTED HEART CORE RELIEF
        # ------------------------------------------------------------------
        # Athletic sculpted flame chest using the exact extracted TORSO front & back!
        self.add(
            "torso_chest", "Torso_Main",
            (-5.4, 37.6, -3.0), (5.4, 47.2, 3.0),
            "torso_side_l",
            faces={
                "north": "torso_chest",
                "south": "torso_back",
                "east":  "torso_side_l",
                "west":  "torso_side_r",
                "up":    "volc_dark",
                "down":  "head_neck",
            },
            origin=(0.0, 32.0, 0.0),
        )
        # Slender glowing living-flame hourglass waist
        self.add(
            "torso_waist", "Torso_Main",
            (-3.2, 29.2, -2.1), (3.2, 38.0, 2.1),
            "head_neck",
            faces={"north": "arm_flame_l", "south": "arm_flame_r"},
            origin=(0.0, 32.0, 0.0),
        )
        # Sleek dark volcanic pelvis frame
        self.add(
            "torso_pelvis", "Torso_Main",
            (-4.4, 24.8, -2.6), (4.4, 29.6, 2.6),
            "volc_belt",
            faces={"up": "volc_dark", "down": "head_neck"},
            origin=(0.0, 27.2, 0.0),
        )
        # Subtle angled volcanic hip tassets framing the waist (matching Front/Back turnaround!)
        for sign, tag in ((1, "left"), (-1, "right")):
            hx0, hx1 = (3.4, 5.4) if sign > 0 else (-5.4, -3.4)
            self.add(
                f"torso_hip_tasset_{tag}", "Torso_Main",
                (hx0, 23.6, -2.3), (hx1, 29.4, 2.3),
                "torso_side_l" if sign > 0 else "torso_side_r",
                rot=(0.0, 0.0, sign * 14.0),
                origin=(sign * 4.4, 29.0, 0.0),
            )

        # Shoulders (sleek volcanic obsidian pauldrons with glowing bottom ember trim!)
        for sign, grp, tag in ((1, "Shoulder_Left", "left"), (-1, "Shoulder_Right", "right")):
            px0, px1 = (4.8, 9.2) if sign > 0 else (-9.2, -4.8)
            self.add(
                f"shoulder_pauldron_{tag}", grp,
                (px0, 43.8, -2.7), (px1, 47.4, 2.7),
                "torso_side_l" if sign > 0 else "torso_side_r",
                rot=(0.0, 0.0, sign * -12.0),
                origin=(sign * 7.2, 45.8, 0.0),
            )

        # Cinderheart Core: Exact artist-painted radiant Heart Crystal & Volcanic Bezel!
        # Back subtle luminous crystal depth + front crisp alpha-cutout CORE emblem!
        self.add(
            "core_crystal_depth", "Cinderheart_Core",
            (-1.9, 39.4, -3.45), (1.9, 43.0, -2.6),
            "core_heart",
            origin=(0.0, 41.2, -3.0),
        )
        self.plane_z(
            "core_heart_face", "Cinderheart_Core",
            -3.0, 38.4, 3.0, 44.0, -3.55,
            "core_heart",
            origin=(0.0, 41.2, -3.55),
        )
        # Outer volcanic bezel relief directly from extracted CORE_WHOLE!
        self.plane_z(
            "core_outer_bezel", "Core_Outer_Ring",
            -4.6, 37.4, 4.6, 45.2, -3.32,
            "core_emblem",
            origin=(0.0, 41.2, -3.32),
        )

        # ------------------------------------------------------------------
        # 3. LEFT_ARM & RIGHT_ARM (slender articulated flame arms + extracted 4-finger hands!)
        # ------------------------------------------------------------------
        for sign, side in ((1, "Left"), (-1, "Right")):
            pfx = side.lower()[0]
            sh_orig = (sign * 8.2, 44.8, 0.0)
            ux0, ux1 = (6.7, 9.7) if sign > 0 else (-9.7, -6.7)
            # Upper arm with volcanic charcoal guard texture directly from ARMS!
            self.add(
                f"{pfx}_upper_arm", f"{side}_Upper_Arm",
                (ux0, 35.4, -1.5), (ux1, 45.0, 1.5),
                "arm_flame_l" if sign > 0 else "arm_flame_r",
                rot=(0.0, 0.0, sign * 16.0),
                origin=sh_orig,
            )
            gx0, gx1 = (6.5, 9.9) if sign > 0 else (-9.9, -6.5)
            self.add(
                f"{pfx}_arm_guard", f"{side}_Upper_Arm",
                (gx0, 39.8, -1.7), (gx1, 44.6, 1.7),
                "arm_guard_l" if sign > 0 else "arm_guard_r",
                rot=(0.0, 0.0, sign * 16.0),
                origin=sh_orig,
            )

            elbow = rot_pt((sign * 8.2, 35.6, 0.0), sh_orig, (0.0, 0.0, sign * 16.0))
            self.pivots[f"{side}_Lower_Arm"] = tuple(round(v, 2) for v in elbow)

            # Slender tapered living-flame forearm
            self.add(
                f"{pfx}_forearm", f"{side}_Lower_Arm",
                (elbow[0] - 1.25, elbow[1] - 9.2, elbow[2] - 1.25),
                (elbow[0] + 1.25, elbow[1] + 0.6, elbow[2] + 1.25),
                "arm_flame_l" if sign > 0 else "arm_flame_r",
                faces={"down": "arm_cuff", "up": "wrist_dark"},
                rot=(-6.0, 0.0, sign * 10.0),
                origin=elbow,
            )

            wrist = rot_pt((elbow[0], elbow[1] - 9.0, elbow[2]), elbow, (-6.0, 0.0, sign * 10.0))
            self.pivots[f"{side}_Hand"] = tuple(round(v, 2) for v in wrist)

            # Sleek wrist cuff
            self.add(
                f"{pfx}_wrist", f"{side}_Hand",
                (wrist[0] - 1.1, wrist[1] - 2.2, wrist[2] - 0.9),
                (wrist[0] + 1.1, wrist[1] + 0.5, wrist[2] + 0.9),
                "wrist_flame",
                rot=(-4.0, 0.0, sign * 6.0),
                origin=wrist,
            )

            knuckle = rot_pt((wrist[0], wrist[1] - 2.0, wrist[2]), wrist, (-4.0, 0.0, sign * 6.0))
            self.pivots[f"{side}_Fingers"] = tuple(round(v, 2) for v in knuckle)

            # Organic alpha-cutout 4-finger Hand directly from extracted HAND_L / HAND_R!
            # Double crossed planes give crisp expressive fingers from Front, Back, AND Side views!
            h_uv = "hand_l" if sign > 0 else "hand_r"
            self.plane_z(
                f"{pfx}_hand_front", f"{side}_Fingers",
                knuckle[0] - 1.9, knuckle[1] - 4.4, knuckle[0] + 1.9, knuckle[1] + 0.4, knuckle[2],
                h_uv,
                rot=(-6.0, sign * -18.0, sign * 4.0),
                origin=knuckle,
            )
            self.plane_x(
                f"{pfx}_hand_profile", f"{side}_Fingers",
                knuckle[1] - 4.4, knuckle[2] - 1.7, knuckle[1] + 0.4, knuckle[2] + 1.7, knuckle[0],
                h_uv,
                rot=(-6.0, sign * -18.0, sign * 4.0),
                origin=knuckle,
            )

        # ------------------------------------------------------------------
        # 4. BACK_APPENDAGES: 6 ORGANIC WAVY CURVED FLAME TENDRILS (Alpha-Cutout Planes!)
        # ------------------------------------------------------------------
        # Uses the EXACT 6 individual wavy flame tendrils extracted from TENDRILS [95..189]!
        # Two crossed angled planes per tendril -> soft, pointed, wavy flame silhouettes from ALL angles!
        tendril_defs = [
            ("Tendril_01",  1, (3.2, 44.5, 3.3), 15.8, 4.4, (10.0, -24.0,  38.0), "tendril_r1"),
            ("Tendril_02", -1, (-3.2, 44.5, 3.3), 15.8, 4.4, (10.0,  24.0, -38.0), "tendril_l1"),
            ("Tendril_03",  1, (3.6, 41.0, 3.6), 16.6, 4.5, (6.0,  -20.0,   6.0), "tendril_r2"),
            ("Tendril_04", -1, (-3.6, 41.0, 3.6), 16.6, 4.5, (6.0,   20.0,  -6.0), "tendril_l2"),
            ("Tendril_05",  1, (3.2, 37.6, 3.3), 13.8, 4.2, (6.0,  -24.0, -24.0), "tendril_r3"),
            ("Tendril_06", -1, (-3.2, 37.6, 3.3), 13.8, 4.2, (6.0,   24.0,  24.0), "tendril_l3"),
        ]
        for tname, sign, piv, tlen, th, trot, tuv in tendril_defs:
            self.pivots[tname] = piv
            x0, x1 = (piv[0] - 1.0, piv[0] + tlen) if sign > 0 else (piv[0] - tlen, piv[0] + 1.0)
            # Vertical wavy flame plane (visible from Front/Back/3-4)
            self.plane_z(
                f"{tname.lower()}_v", tname,
                x0, piv[1] - th * 0.5, x1, piv[1] + th * 0.5, piv[2],
                tuv,
                rot=trot,
                origin=piv,
            )
            # Crossed horizontal flame plane (visible from Side/Top/3-4 so tendrils feel 3D!)
            self.plane_y(
                f"{tname.lower()}_h", tname,
                x0, piv[2] - th * 0.34, x1, piv[2] + th * 0.34, piv[1],
                tuv,
                rot=trot,
                origin=piv,
            )

        # ------------------------------------------------------------------
        # 5. LOWER_BODY: Slender Luminous Energy Column + Organic Spiral Vortex + Hip Flame Ribbons
        # ------------------------------------------------------------------
        # Slim tapered luminous core inside the swirling vortex
        self.add(
            "energy_col_upper", "Energy_Column",
            (-3.2, 18.0, -2.2), (3.2, 25.4, 2.2),
            "arm_flame_l",
            origin=(0.0, 22.0, 0.0),
        )
        self.add(
            "energy_col_mid", "Energy_Column",
            (-2.0, 10.0, -1.8), (2.0, 18.6, 1.8),
            "head_neck",
            origin=(0.0, 14.0, 0.0),
        )
        self.add(
            "energy_col_tip", "Energy_Column",
            (-0.9, 1.5, -0.9), (0.9, 10.6, 0.9),
            "arm_cuff",
            origin=(0.0, 6.0, 0.0),
        )

        # ORGANIC SPIRAL VORTEX: Uses the EXACT extracted spiral banner & glowing rings from VORTEX!
        # All 3 crossed spiral planes taper cleanly wide-top -> narrow flame point at Y=0 from all 360° angles!
        self.plane_z(
            "vortex_spiral_front", "Flame_Vortex",
            -7.4, 0.0, 7.4, 25.2, 0.0,
            "vortex_spiral_l",
            rot=(0.0, 0.0, 0.0),
            origin=(0.0, 12.6, 0.0),
        )
        self.plane_z(
            "vortex_spiral_diag1", "Flame_Vortex",
            -7.2, 0.2, 7.2, 24.8, 0.0,
            "vortex_spiral_l",
            rot=(0.0, 60.0, 0.0),
            origin=(0.0, 12.5, 0.0),
            flip_u_both=True,
        )
        self.plane_z(
            "vortex_spiral_diag2", "Flame_Vortex",
            -7.2, 0.2, 7.2, 24.8, 0.0,
            "vortex_spiral_l",
            rot=(0.0, -60.0, 0.0),
            origin=(0.0, 12.5, 0.0),
        )
        # 4 Tilted Glowing Horizontal Flame Rings (extracted VORTEX_RING_1/2 & VORTEX_ARC_1/2!)
        ring_layers = [
            ("vortex_ring_upper", 20.6, 6.4, (14.0, 0.0, -12.0), "vortex_ring_1"),
            ("vortex_ring_mid",   15.2, 5.4, (-15.0, 45.0, 14.0), "vortex_ring_2"),
            ("vortex_ring_low",   10.2, 4.2, (16.0, 90.0, -14.0), "vortex_ring_1"),
            ("vortex_ring_tip",    5.6, 2.8, (-14.0, 135.0, 12.0), "vortex_ring_2"),
        ]
        for rname, ry, rad, rrot, ruv in ring_layers:
            self.plane_y(
                rname, "Flame_Vortex",
                -rad, -rad, rad, rad, ry,
                ruv,
                rot=rrot,
                origin=(0.0, ry, 0.0),
            )

        # Hip Flame Fragments (exact extracted HIP_FLAME_1..4 organic alpha-cutout flame tails!)
        for sign, grp, tag, uv1, uv2 in (
            (1, "Flame_Fragment_01", "01", "hip_flame_1", "hip_flame_2"),
            (-1, "Flame_Fragment_02", "02", "hip_flame_3", "hip_flame_4"),
        ):
            fx0, fx1 = (3.4, 7.8) if sign > 0 else (-7.8, -3.4)
            piv = (sign * 4.8, 25.2, 0.2)
            self.pivots[grp] = piv
            self.plane_z(
                f"flame_fragment_{tag}_f", grp,
                fx0, 12.2, fx1, 25.8, 0.2,
                uv1,
                rot=(8.0, sign * -14.0, sign * 14.0),
                origin=piv,
            )
            self.plane_x(
                f"flame_fragment_{tag}_s", grp,
                12.4, -2.0, 25.6, 2.4, sign * 5.2,
                uv2,
                rot=(8.0, sign * -14.0, sign * 14.0),
                origin=piv,
            )

        # ------------------------------------------------------------------
        # 6. FLOATING_EMBERS (4 crisp glowing embers extracted from EMBERS!)
        # ------------------------------------------------------------------
        embers = [
            ("Ember_01", (8.8, 13.5, -3.5),  1.8, (25.0, 45.0, 15.0), "ember_1"),
            ("Ember_02", (-9.5, 17.5, 2.5),  1.8, (-22.0, -40.0, 18.0), "ember_2"),
            ("Ember_03", (6.8, 7.8, 4.2),    1.4, (30.0, 35.0, -15.0), "ember_3"),
            ("Ember_04", (-7.4, 9.8, -4.4),  1.4, (-25.0, 50.0, -20.0), "ember_4"),
        ]
        for ename, (cx, cy, cz), sz, erot, euv in embers:
            r = sz * 0.5
            self.add(
                ename.lower(), ename,
                (cx - r, cy - r, cz - r), (cx + r, cy + r, cz + r),
                euv,
                rot=erot,
                origin=(cx, cy, cz),
            )

    def face_uv_px(self, c: Cube, face: str) -> list[int]:
        patch = c.face_patches.get(face, c.uv_patch)
        u0, v0, u1, v1 = UV[patch]
        if face in c.face_flip_u:
            return [u1, v0, u0, v1]
        return [u0, v0, u1, v1]

    # ----------------------------------------------------------------------
    # Section 4: 4 Blockbench Keyframe Animations
    # ----------------------------------------------------------------------
    def build_animations(self) -> list[dict[str, Any]]:
        def kf(t: float, x: float, y: float, z: float, ch: str = "rotation", interp: str = "catmullrom"):
            return {
                "channel": ch,
                "data_points": [{"x": str(round(x, 3)), "y": str(round(y, 3)), "z": str(round(z, 3))}],
                "uuid": str(uuid.uuid4()),
                "time": round(t, 3),
                "color": -1,
                "interpolation": interp,
            }

        def clip(name: str, length: float, loop: str, tracks: dict[str, list]):
            animators = {}
            for bname, kfs in tracks.items():
                buid = self.bone_uuids[bname]
                animators[buid] = {"name": bname, "type": "bone", "keyframes": kfs}
            return {
                "uuid": str(uuid.uuid4()),
                "name": name,
                "loop": loop,
                "override": False,
                "length": length,
                "snapping": 24,
                "animators": animators,
            }

        # 1. Idle / Floating (4.0s loop)
        idle_tracks: dict[str, list] = {
            "Root": [
                kf(0.0, 0, 0.0, 0, "position"),
                kf(1.0, 0, 1.8, 0, "position"),
                kf(2.0, 0, 0.0, 0, "position"),
                kf(3.0, 0, 1.8, 0, "position"),
                kf(4.0, 0, 0.0, 0, "position"),
            ],
            "Body": [
                kf(0.0, 0, 0.0, 0, "position"),
                kf(1.0, 0, 0.6, 0, "position"),
                kf(2.0, 0, 0.0, 0, "position"),
                kf(3.0, 0, 0.6, 0, "position"),
                kf(4.0, 0, 0.0, 0, "position"),
            ],
            "Flame_Vortex": [
                kf(0.0, 0, -15, 0),
                kf(2.0, 0, 15, 0),
                kf(4.0, 0, -15, 0),
            ],
            "Cinderheart_Core": [
                kf(0.0, 1.0, 1.0, 1.0, "scale"),
                kf(1.0, 1.08, 1.08, 1.08, "scale"),
                kf(2.0, 1.0, 1.0, 1.0, "scale"),
                kf(3.0, 1.08, 1.08, 1.08, "scale"),
                kf(4.0, 1.0, 1.0, 1.0, "scale"),
            ],
            "Floating_Embers": [
                kf(0.0, 0, 0, 0),
                kf(2.0, 0, 180, 0, "rotation", "linear"),
                kf(4.0, 0, 360, 0, "rotation", "linear"),
            ],
            "Left_Arm": [
                kf(0.0, 0, 0, 0),
                kf(2.0, -4, 0, 4),
                kf(4.0, 0, 0, 0),
            ],
            "Right_Arm": [
                kf(0.0, 0, 0, 0),
                kf(2.0, -4, 0, -4),
                kf(4.0, 0, 0, 0),
            ],
        }
        for idx, (tl, tr) in enumerate([("Tendril_01", "Tendril_02"), ("Tendril_03", "Tendril_04"), ("Tendril_05", "Tendril_06")]):
            ph = idx * 0.3
            idle_tracks[tl] = [kf(0.0, 0, 0, 0), kf(1.0 + ph, 0, -6, 5), kf(2.6 + ph, 0, 5, -4), kf(4.0, 0, 0, 0)]
            idle_tracks[tr] = [kf(0.0, 0, 0, 0), kf(1.0 + ph, 0, 6, -5), kf(2.6 + ph, 0, -5, 4), kf(4.0, 0, 0, 0)]

        # 2. Awakening (2.5s once)
        awakening_tracks: dict[str, list] = {
            "Root": [
                kf(0.0, 0, 0, 0, "position"),
                kf(1.2, 0, 4.0, 0, "position"),
                kf(2.5, 0, 1.0, 0, "position"),
            ],
            "Head": [
                kf(0.0, 0, 0, 0),
                kf(1.1, 12, 0, 0),
                kf(2.5, 0, 0, 0),
            ],
            "Flame_Crown": [
                kf(0.0, 1.0, 1.0, 1.0, "scale"),
                kf(1.1, 1.15, 1.18, 1.15, "scale"),
                kf(2.5, 1.0, 1.0, 1.0, "scale"),
            ],
            "Cinderheart_Core": [
                kf(0.0, 0.9, 0.9, 0.9, "scale"),
                kf(1.2, 1.22, 1.22, 1.22, "scale"),
                kf(2.5, 1.04, 1.04, 1.04, "scale"),
            ],
            "Floating_Embers": [
                kf(0.0, 0, 0, 0),
                kf(1.25, 0, 220, 0, "rotation", "linear"),
                kf(2.5, 0, 450, 0, "rotation", "linear"),
                kf(0.0, 1.0, 1.0, 1.0, "scale"),
                kf(1.2, 0.65, 0.65, 0.65, "scale"),
                kf(2.5, 1.0, 1.0, 1.0, "scale"),
            ],
        }
        for tl, tr in (("Tendril_01", "Tendril_02"), ("Tendril_03", "Tendril_04"), ("Tendril_05", "Tendril_06")):
            awakening_tracks[tl] = [kf(0.0, 0, 0, 0), kf(1.1, 0, 14, 22), kf(2.5, 0, 0, 0)]
            awakening_tracks[tr] = [kf(0.0, 0, 0, 0), kf(1.1, 0, -14, -22), kf(2.5, 0, 0, 0)]

        # 3. Blessing / Power Bestowal (3.5s once)
        blessing_tracks: dict[str, list] = {
            "Root": [
                kf(0.0, 0, 0, 0, "position"),
                kf(1.5, 0, 2.2, 0, "position"),
                kf(3.5, 0, 0, 0, "position"),
            ],
            "Left_Upper_Arm": [
                kf(0.0, 0, 0, 0),
                kf(1.0, -65, 10, 8),
                kf(2.4, -62, 8, 6),
                kf(3.5, 0, 0, 0),
            ],
            "Right_Upper_Arm": [
                kf(0.0, 0, 0, 0),
                kf(1.0, -65, -10, -8),
                kf(2.4, -62, -8, -6),
                kf(3.5, 0, 0, 0),
            ],
            "Left_Lower_Arm": [
                kf(0.0, 0, 0, 0),
                kf(1.1, -20, 0, -6),
                kf(2.4, -18, 0, -5),
                kf(3.5, 0, 0, 0),
            ],
            "Right_Lower_Arm": [
                kf(0.0, 0, 0, 0),
                kf(1.1, -20, 0, 6),
                kf(2.4, -18, 0, 5),
                kf(3.5, 0, 0, 0),
            ],
            "Cinderheart_Core": [
                kf(0.0, 1.0, 1.0, 1.0, "scale"),
                kf(1.6, 1.25, 1.25, 1.25, "scale"),
                kf(3.5, 1.0, 1.0, 1.0, "scale"),
            ],
            "Core_Outer_Ring": [
                kf(0.0, 0, 0, 0),
                kf(1.75, 0, 0, 180, "rotation", "linear"),
                kf(3.5, 0, 0, 360, "rotation", "linear"),
            ],
            "Back_Appendages": [
                kf(0.0, 0, 0, 0),
                kf(1.3, -10, 0, 0),
                kf(2.4, -8, 0, 0),
                kf(3.5, 0, 0, 0),
            ],
        }
        for tl, tr in (("Tendril_01", "Tendril_02"), ("Tendril_03", "Tendril_04"), ("Tendril_05", "Tendril_06")):
            blessing_tracks[tl] = [kf(0.0, 0, 0, 0), kf(1.3, 0, 32, 10), kf(2.5, 0, 28, 8), kf(3.5, 0, 0, 0)]
            blessing_tracks[tr] = [kf(0.0, 0, 0, 0), kf(1.3, 0, -32, -10), kf(2.5, 0, -28, -8), kf(3.5, 0, 0, 0)]

        # 4. Dormant (6.0s loop)
        dormant_tracks: dict[str, list] = {
            "Body": [
                kf(0.0, 0, -1.0, 0, "position"),
                kf(3.0, 0, -1.8, 0, "position"),
                kf(6.0, 0, -1.0, 0, "position"),
            ],
            "Head": [
                kf(0.0, -15, 0, 0),
                kf(3.0, -18, 0, 0),
                kf(6.0, -15, 0, 0),
            ],
            "Left_Arm": [
                kf(0.0, 5, 0, -5),
                kf(3.0, 7, 0, -7),
                kf(6.0, 5, 0, -5),
            ],
            "Right_Arm": [
                kf(0.0, 5, 0, 5),
                kf(3.0, 7, 0, 7),
                kf(6.0, 5, 0, 5),
            ],
            "Cinderheart_Core": [
                kf(0.0, 0.88, 0.88, 0.88, "scale"),
                kf(3.0, 0.94, 0.94, 0.94, "scale"),
                kf(6.0, 0.88, 0.88, 0.88, "scale"),
            ],
            "Floating_Embers": [
                kf(0.0, 0, 0, 0),
                kf(3.0, 0, 60, 0, "rotation", "linear"),
                kf(6.0, 0, 120, 0, "rotation", "linear"),
                kf(0.0, 0.78, 0.78, 0.78, "scale"),
                kf(3.0, 0.74, 0.74, 0.74, "scale"),
                kf(6.0, 0.78, 0.78, 0.78, "scale"),
            ],
        }
        for tl, tr in (("Tendril_01", "Tendril_02"), ("Tendril_03", "Tendril_04"), ("Tendril_05", "Tendril_06")):
            dormant_tracks[tl] = [kf(0.0, 0, -6, -14), kf(3.0, 0, -8, -17), kf(6.0, 0, -6, -14)]
            dormant_tracks[tr] = [kf(0.0, 0, 6, 14), kf(3.0, 0, 8, 17), kf(6.0, 0, 6, 14)]

        return [
            clip("idle", 4.0, "loop", idle_tracks),
            clip("awakening", 2.5, "once", awakening_tracks),
            clip("blessing", 3.5, "once", blessing_tracks),
            clip("dormant", 6.0, "loop", dormant_tracks),
        ]

    # ----------------------------------------------------------------------
    # Blockbench 4.10+ / 5.0 `.bbmodel` Export
    # ----------------------------------------------------------------------
    def export_bbmodel(self, out_path: Path) -> None:
        buf = io.BytesIO()
        self.atlas.save(buf, format="PNG")
        b64 = base64.b64encode(buf.getvalue()).decode("ascii")

        ebuf = io.BytesIO()
        self.emissive.save(ebuf, format="PNG")
        eb64 = base64.b64encode(ebuf.getvalue()).decode("ascii")

        elements = []
        buckets: dict[str, list[str]] = {}
        for c in self.cubes:
            buckets.setdefault(c.group, []).append(c.uid)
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
                    f: {"uv": self.face_uv_px(c, f), "texture": 0}
                    for f in ("north", "east", "south", "west", "up", "down")
                },
                "type": "cube",
                "uuid": c.uid,
            }
            if any(abs(r) > 1e-4 for r in c.rot):
                el["rotation"] = [round(r, 2) for r in c.rot]
            elements.append(el)

        def grp(name: str, children: list[Any]) -> dict[str, Any]:
            return {
                "name": name,
                "origin": [round(v, 3) for v in self.pivots.get(name, (0.0, 0.0, 0.0))],
                "color": 0,
                "uuid": self.bone_uuids[name],
                "export": True,
                "mirror_uv": False,
                "isOpen": True,
                "locked": False,
                "visibility": True,
                "autouv": 0,
                "children": children,
            }

        def leaf(name: str) -> dict[str, Any]:
            return grp(name, buckets.get(name, []))

        outliner = [
            grp("Root", [
                grp("Body", [
                    leaf("Torso_Main"),
                    leaf("Shoulder_Left"),
                    leaf("Shoulder_Right"),
                    leaf("Cinderheart_Core"),
                    leaf("Core_Outer_Ring"),
                    grp("Head", [
                        leaf("Head_Main"),
                        leaf("Eye_Left"),
                        leaf("Eye_Right"),
                        leaf("Flame_Crown"),
                    ]),
                    grp("Left_Arm", [
                        grp("Left_Upper_Arm", buckets.get("Left_Upper_Arm", []) + [
                            grp("Left_Lower_Arm", buckets.get("Left_Lower_Arm", []) + [
                                grp("Left_Hand", buckets.get("Left_Hand", []) + [
                                    leaf("Left_Fingers"),
                                ]),
                            ]),
                        ]),
                    ]),
                    grp("Right_Arm", [
                        grp("Right_Upper_Arm", buckets.get("Right_Upper_Arm", []) + [
                            grp("Right_Lower_Arm", buckets.get("Right_Lower_Arm", []) + [
                                grp("Right_Hand", buckets.get("Right_Hand", []) + [
                                    leaf("Right_Fingers"),
                                ]),
                            ]),
                        ]),
                    ]),
                    grp("Back_Appendages", [
                        leaf("Tendril_01"),
                        leaf("Tendril_02"),
                        leaf("Tendril_03"),
                        leaf("Tendril_04"),
                        leaf("Tendril_05"),
                        leaf("Tendril_06"),
                    ]),
                ]),
                grp("Lower_Body", [
                    leaf("Energy_Column"),
                    leaf("Flame_Vortex"),
                    leaf("Flame_Fragment_01"),
                    leaf("Flame_Fragment_02"),
                ]),
                grp("Floating_Embers", [
                    leaf("Ember_01"),
                    leaf("Ember_02"),
                    leaf("Ember_03"),
                    leaf("Ember_04"),
                ]),
            ]),
        ]

        bb = {
            "meta": {"format_version": "4.10", "model_format": "bedrock", "box_uv": False},
            "name": "cinderheart_spirit",
            "model_identifier": f"geometry.{self.entity_id}",
            "visible_box": [2.5, 4.5, 0],
            "resolution": {"width": ATLAS_SZ, "height": ATLAS_SZ},
            "elements": elements,
            "outliner": outliner,
            "textures": [
                {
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
                },
                {
                    "path": "cinderheart_e.png",
                    "name": "cinderheart_e.png",
                    "folder": "",
                    "namespace": NS,
                    "id": "1",
                    "width": ATLAS_SZ,
                    "height": ATLAS_SZ,
                    "uv_width": ATLAS_SZ,
                    "uv_height": ATLAS_SZ,
                    "visible": False,
                    "mode": "bitmap",
                    "saved": True,
                    "uuid": str(uuid.uuid4()),
                    "source": f"data:image/png;base64,{eb64}",
                },
            ],
            "animations": self.build_animations(),
        }
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(bb, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # ----------------------------------------------------------------------
    # Zero-Shader MC 26.3 Vanilla Resource Pack Export
    # ----------------------------------------------------------------------
    def export_mc26_rp(self) -> None:
        tex_p = RP / "textures" / "entity" / "spirit" / "cinderheart.png"
        tex_p.parent.mkdir(parents=True, exist_ok=True)
        self.atlas.save(tex_p)

        all_min = [min(c.frm[i] for c in self.cubes) for i in range(3)]
        all_max = [max(c.to[i] for c in self.cubes) for i in range(3)]
        span_y = max(all_max[1] - all_min[1], 1.0)
        max_span = max(all_max[0] - all_min[0], span_y, all_max[2] - all_min[2], 1.0)
        k = min(1.0, 44.0 / max_span)
        cx = (all_min[0] + all_max[0]) * 0.5
        cy_min = all_min[1]
        cz = (all_min[2] + all_max[2]) * 0.5
        y_base = -14.0

        def xf(pt: tuple[float, float, float]) -> list[float]:
            return [
                round(max(-15.5, min(31.5, 8.0 + (pt[0] - cx) * k)), 3),
                round(max(-15.5, min(31.5, y_base + (pt[1] - cy_min) * k)), 3),
                round(max(-15.5, min(31.5, 8.0 + (pt[2] - cz) * k)), 3),
            ]

        uv_s = 16.0 / ATLAS_SZ
        elements = []
        for c in self.cubes:
            faces_out = {}
            for fname in ("north", "south", "east", "west", "up", "down"):
                uv = [round(v * uv_s, 4) for v in self.face_uv_px(c, fname)]
                faces_out[fname] = {"uv": uv, "texture": "#0"}
            el: dict[str, Any] = {
                "from": xf(c.frm),
                "to": xf(c.to),
                "faces": faces_out,
            }
            rx, ry, rz = c.rot
            if abs(rx) > 1e-4 or abs(ry) > 1e-4 or abs(rz) > 1e-4:
                if abs(rz) >= abs(rx) and abs(rz) >= abs(ry):
                    axis, ang = "z", rz
                elif abs(rx) >= abs(ry):
                    axis, ang = "x", rx
                else:
                    axis, ang = "y", ry
                ang = max(-45.0, min(45.0, round(ang, 2)))
                el["rotation"] = {"angle": ang, "axis": axis, "origin": xf(c.origin or (0.0, 0.0, 0.0))}
            elements.append(el)

        raw_blocks = (span_y * k) / 16.0
        fixed_s = round(max(0.85, min(1.55, self.target_height_blocks / (raw_blocks * 1.65))), 3)

        model_p = RP / "models" / "spirit" / "cinderheart.json"
        model_p.parent.mkdir(parents=True, exist_ok=True)
        model_p.write_text(json.dumps({
            "credit": "Trip Monogatari Cinderheart V4.2 — Extracted 256x256 Organic Sheet Redesign",
            "texture_size": [ATLAS_SZ, ATLAS_SZ],
            "textures": {
                "0": f"{NS}:entity/spirit/cinderheart",
                "particle": f"{NS}:entity/spirit/cinderheart",
            },
            "elements": elements,
            "display": {
                "fixed": {"rotation": [0, 180, 0], "translation": [0, 6.0, 0], "scale": [fixed_s, fixed_s, fixed_s]},
                "gui": {"rotation": [20, 145, 0], "translation": [0, -1.5, 0], "scale": [0.38, 0.38, 0.38]},
                "head": {"translation": [0, 8, 0], "scale": [1.0, 1.0, 1.0]},
            },
        }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

        item_p = RP / "items" / "spirit" / "cinderheart.json"
        item_p.parent.mkdir(parents=True, exist_ok=True)
        item_p.write_text(json.dumps({
            "model": {"type": "minecraft:model", "model": f"{NS}:spirit/cinderheart"}
        }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


# ---------------------------------------------------------------------------
# Z-Buffered Turnaround Renderer (alpha-cutout plane aware!)
# ---------------------------------------------------------------------------
def _rot_np(p: np.ndarray, origin: np.ndarray, rot: tuple[float, float, float]) -> np.ndarray:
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
    m: CinderheartV4,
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
    shades = {"up": 1.0, "north": 0.99, "east": 0.88, "west": 0.92, "south": 0.86, "down": 0.78}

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
            # Skip zero-area edge faces on alpha-cutout planes
            if c.face_patches.get(fname, c.uv_patch) == "transparent":
                continue
            pts = np.array([_rot_np(np.array(v, dtype=float), orig, c.rot) for v in verts])
            pts[:, 2] = -pts[:, 2]
            u0, v0, u1, v1 = m.face_uv_px(c, fname)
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
        scale = min((width * 0.86) / max(max_x - min_x, 1.0), (height * 0.88) / max(max_y - min_y, 1.0))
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


def save_turnaround(m: CinderheartV4, out_path: Path) -> None:
    W, H = 1600, 700
    sheet = Image.new("RGBA", (W, H), (22, 19, 19, 255))
    dr = ImageDraw.Draw(sheet)
    f_h1 = get_font(22, bold=True)
    f_sm = get_font(14, bold=True)
    f_xs = get_font(12)

    dr.text(
        (24, 14),
        f"CINDERHEART — PRIMORDIAL FLAME SPIRIT (V4.2 • {len(m.cubes)} PARTS • SHEET-EXTRACTED)",
        fill=C_CORE,
        font=f_h1,
    )
    swatches = ["#FF9900", "#D33F00", "#FFD100", "#FFF8C4", "#2C2524", "#161313", "#FF4500"]
    sx = W - 24 - len(swatches) * 76
    for i, hc in enumerate(swatches):
        x = sx + i * 76
        dr.rounded_rectangle([x, 12, x + 68, 34], radius=5, fill=rgba(hc), outline=C_CORE, width=1)
        dr.text((x + 4, 38), hc, fill=(230, 214, 196, 255), font=f_xs)

    views = [
        ("1. Front (0°)", 0.0, 2.0, None),
        ("2. Back (180°)", 180.0, 2.0, None),
        ("3. Left (90°)", 90.0, 2.0, None),
        ("4. Right (-90°)", -90.0, 2.0, None),
        ("5. Front 3/4", -28.0, 10.0, None),
        ("6. Head & Heart Core", -14.0, 4.0, (34.0, 71.0)),
    ]
    cw, ch, gap = 250, 600, 12
    for i, (label, yaw, pitch, fy) in enumerate(views):
        x0 = 20 + i * (cw + gap)
        y0 = 74
        dr.rounded_rectangle([x0, y0, x0 + cw, y0 + ch], radius=12, fill=(32, 26, 25, 255), outline=(156, 74, 30, 255), width=2)
        ren = render_cinderheart(m, cw - 12, ch - 46, yaw, pitch, focus_y_range=fy)
        sheet.alpha_composite(ren, (x0 + 6, y0 + 6))
        dr.text((x0 + 12, y0 + ch - 30), label, fill=C_HIGH, font=f_sm)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    sheet.convert("RGB").save(out_path)


def main() -> CinderheartV4:
    m = CinderheartV4()
    DELIV.mkdir(parents=True, exist_ok=True)
    m.export_bbmodel(DELIV / "cinderheart.bbmodel")
    m.atlas.save(DELIV / "cinderheart.png")
    m.emissive.save(DELIV / "cinderheart_e.png")
    m.uv_preview.save(DELIV / "cinderheart_uv.png")
    save_turnaround(m, DELIV / "cinderheart_turnaround.png")
    m.export_mc26_rp()
    print(f"[OK] Cinderheart V4.2 Organic built: {len(m.cubes)} parts | 256x256 extracted sheet2 albedo+emissive | 4 animations!")
    return m


if __name__ == "__main__":
    main()
