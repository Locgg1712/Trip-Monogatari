#!/usr/bin/env python3
"""
Trip Monogatari — Flame Sentinel: The Eternal Flame Guardian (V4 Combat Production Kit Builder).

Implements the complete Minecraft Elemental Challenge Creature Asset Production Kit:
  - Direct reference texture projection from `concept/sheet2_uv_atlas.jpg` (256x256 Albedo +
    pixel-aligned Emissive `_e.png` + Labeled UV Map) with crisp alpha-cutout living flames.
  - Softened, tapered, sculpted volcanic anatomy (broad V-tapered living basalt body, angled
    organic volcanic plates, prominent right arm for Flame Cleave, articulated 2-segment back
    flame appendages with independent `*_tip` pivots, separable `core_frame`/`core_inner`/`core_energy`,
    and floating lower fire body).
  - Exact Section 3.1 Blockbench hierarchy (`root -> body / animation_helpers`) with independent
    articulated pivots + helper locators (`attack_orientation`, `projectile_reference`,
    `ground_impact_reference`).
  - Full 28-clip Combat & Core Animation Library (6 Core states + 22 Combat/Movement clips
    covering all 5 signature attacks: Flame Cleave, Blazing Spear, Inferno Slam, Ring of Cinders,
    Eternal Inferno).
  - Deliverable B: 10-panel Orthographic Model Turnaround Sheet (`flame_sentinel_turnaround.png`).
  - Deliverable E: 5-Attack Combat Hitbox & Telegraph Reference Sheet
    (`flame_sentinel_combat_hitbox_sheet.png`).
  - Bedrock / GeckoLib 4+ `.geo.json` & `.animation.json` + Zero-Shader MC 26.3 RP JSON.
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
DELIV = ROOT / "spirit_realm_models" / "trial_guardians" / "flame_sentinel"
CONCEPT = DELIV / "concept"
SHEET1 = CONCEPT / "sheet1_turnaround.jpg"
SHEET2 = CONCEPT / "sheet2_uv_atlas.jpg"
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


# Palette Reference (Section 4.2 + Reference Sheets)
C_OBS      = rgba("#28212B")
C_BASALT   = rgba("#40303A")
C_PLATE    = rgba("#5B3A35")
C_EMBER_D  = rgba("#A83B21")
C_FIRE     = rgba("#F06423")
C_GOLD     = rgba("#FFB52E")
C_CORE     = rgba("#FFF0A0")
C_CRACK    = rgba("#FF7A24")
C_SHADOW   = rgba("#181414")

# Logical 10-Island Map (256x256)
ISLAND_BOXES: dict[str, tuple[int, int, int, int, tuple[int, int, int, int]]] = {
    "HEAD":       (0,   0,   84,  80,  rgba("#3D7FB8", 110)),
    "CROWN":      (84,  0,   160, 80,  rgba("#C29E38", 110)),
    "APPENDAGES": (160, 0,   256, 88,  rgba("#8B52B8", 110)),
    "TORSO":      (0,   80,  104, 152, rgba("#B86230", 110)),
    "SHOULDERS":  (104, 80,  148, 152, rgba("#8E7258", 110)),
    "CORE":       (148, 88,  180, 152, rgba("#A6449E", 110)),
    "ARMS":       (180, 88,  220, 152, rgba("#2E99B0", 110)),
    "HANDS":      (220, 88,  256, 152, rgba("#389C84", 110)),
    "LOWER BODY": (0,   152, 176, 256, rgba("#A63838", 110)),
    "FRAGMENTS":  (176, 152, 256, 256, rgba("#B88C28", 110)),
}

UV_REGIONS: dict[str, tuple[int, int, int, int]] = {
    "transp":            (0,   0,   2,   2),

    # HEAD [0,0..84,80]
    "cavity_shadow":     (4,   2,   18,  16),
    "head_top":          (28,  2,   56,  24),
    "head_front":        (28,  26,  56,  55),
    "head_side":         (2,   28,  26,  55),
    "head_side_r":       (58,  28,  82,  55),
    "head_back":         (28,  57,  56,  79),
    "eye_glow":          (4,   60,  22,  76),

    # CROWN [84,0..160,80]
    "crown_flame_main":  (86,  2,   134, 34),
    "crown_flame_side":  (86,  36,  158, 56),
    "crown_flame_wide":  (86,  58,  158, 79),

    # APPENDAGES [160,0..256,88] — Split base & tip alpha cutouts for 2-segment articulated blades!
    "blade_base_alpha":  (162, 36,  202, 86),
    "blade_tip_alpha":   (162, 2,   202, 42),
    "blade_full_alpha":  (162, 2,   202, 86),
    "blade_armor_core":  (204, 2,   230, 86),
    "blade_core_glow":   (232, 2,   254, 86),

    # TORSO [0,80..104,152]
    "torso_front":       (2,   82,  46,  114),
    "torso_ab":          (2,   116, 46,  150),
    "chest_plate":       (48,  82,  72,  150),
    "torso_back":        (74,  82,  102, 150),

    # SHOULDERS [104,80..148,152]
    "shoulder_main":     (106, 82,  146, 114),
    "shoulder_outer":    (106, 116, 130, 150),
    "shoulder_flame":    (132, 116, 146, 150),

    # CORE [148,88..180,152]
    "core_crystal":      (150, 90,  178, 128),
    "core_frame":        (150, 130, 178, 150),

    # ARMS [180,88..220,152]
    "upper_arm":         (182, 90,  200, 120),
    "elbow_joint":       (202, 90,  218, 120),
    "forearm_gauntlet":  (182, 122, 218, 150),

    # HANDS [220,88..256,152]
    "palm_plate":        (222, 90,  254, 118),
    "finger_seg":        (222, 120, 240, 150),
    "gauntlet_flame":    (242, 120, 255, 150),

    # LOWER BODY [0,152..176,256]
    "waist_armor":       (2,   154, 48,  190),
    "skirt_plate":       (50,  154, 98,  202),
    "skirt_back":        (2,   194, 98,  254),
    "energy_vortex":     (100, 154, 140, 254),
    "flame_ext":         (142, 154, 174, 254),

    # FRAGMENTS [176,152..256,256]
    "frag_shard":        (178, 154, 218, 204),
    "frag_ember":        (220, 154, 254, 204),
    "molten_crack":      (178, 206, 254, 254),
}


# ---------------------------------------------------------------------------
# 1. Reference Artwork Texture Projection Engine (sheet2 -> 256x256)
# ---------------------------------------------------------------------------

def _is_checker_bg(rgb: np.ndarray, emi: np.ndarray) -> np.ndarray:
    r = rgb[:, :, 0].astype(np.int16)
    g = rgb[:, :, 1].astype(np.int16)
    b = rgb[:, :, 2].astype(np.int16)
    sat = np.maximum(np.maximum(r, g), b) - np.minimum(np.minimum(r, g), b)
    lum = np.maximum(np.maximum(r, g), b)
    em_max = emi.max(axis=2)
    return (em_max < 18) & (sat <= 14) & ((r - b) <= 6) & (lum >= 20) & (lum <= 84)


def _inpaint_solid(rgb: np.ndarray, mask_bg: np.ndarray, fallback: tuple[int, int, int] = (43, 37, 36)) -> np.ndarray:
    out = rgb.copy()
    valid = ~mask_bg
    if not np.any(valid):
        out[:, :] = fallback
        return out
    cur_valid = valid.copy()
    for _ in range(max(rgb.shape[0], rgb.shape[1]) // 2 + 2):
        if np.all(cur_valid):
            break
        missing = ~cur_valid
        filled = np.zeros_like(cur_valid)
        for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            sv = np.roll(cur_valid, shift=(dy, dx), axis=(0, 1))
            if dy == -1:
                sv[-1, :] = False
            elif dy == 1:
                sv[0, :] = False
            if dx == -1:
                sv[:, -1] = False
            elif dx == 1:
                sv[:, 0] = False
            take = missing & (~filled) & sv
            if np.any(take):
                srgb = np.roll(out, shift=(dy, dx), axis=(0, 1))
                out[take] = srgb[take]
                filled[take] = True
        if not np.any(filled):
            break
        cur_valid |= filled
    out[~cur_valid] = fallback
    return out


def _extract_region(
    alb_src: Image.Image,
    emi_src: Image.Image,
    src_box: tuple[int, int, int, int],
    dst_size: tuple[int, int],
    *,
    alpha_mode: str = "solid",
    rotate_deg: float = 0.0,
    trim_tight: bool = False,
    flip_x: bool = False,
    boost_sat: float = 1.0,
) -> tuple[Image.Image, Image.Image]:
    ca = alb_src.crop(src_box)
    ce = emi_src.crop(src_box)
    if flip_x:
        ca = ca.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
        ce = ce.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    if abs(rotate_deg) > 1e-3:
        ca = ca.rotate(rotate_deg, resample=Image.Resampling.BICUBIC, expand=True, fillcolor=(42, 43, 48))
        ce = ce.rotate(rotate_deg, resample=Image.Resampling.BICUBIC, expand=True, fillcolor=(0, 0, 0))

    a_arr = np.array(ca.convert("RGB"))
    e_arr = np.array(ce.convert("RGB"))

    if alpha_mode == "flame":
        em_max = e_arr.max(axis=2)
        r_ch = a_arr[:, :, 0].astype(np.int16)
        b_ch = a_arr[:, :, 2].astype(np.int16)
        keep = (em_max > 46) & (r_ch > 78) & ((r_ch - b_ch) > 28)
        alpha = np.where(keep, 255, 0).astype(np.uint8)
        if trim_tight and np.any(keep):
            ys, xs = np.where(keep)
            pad = 1
            y0, y1 = max(0, ys.min() - pad), min(a_arr.shape[0], ys.max() + 1 + pad)
            x0, x1 = max(0, xs.min() - pad), min(a_arr.shape[1], xs.max() + 1 + pad)
            a_arr, e_arr, alpha = a_arr[y0:y1, x0:x1], e_arr[y0:y1, x0:x1], alpha[y0:y1, x0:x1]
    elif alpha_mode == "blade":
        bg = _is_checker_bg(a_arr, e_arr)
        keep = ~bg
        alpha = np.where(keep, 255, 0).astype(np.uint8)
        if trim_tight and np.any(keep):
            ys, xs = np.where(keep)
            pad = 1
            y0, y1 = max(0, ys.min() - pad), min(a_arr.shape[0], ys.max() + 1 + pad)
            x0, x1 = max(0, xs.min() - pad), min(a_arr.shape[1], xs.max() + 1 + pad)
            a_arr, e_arr, alpha = a_arr[y0:y1, x0:x1], e_arr[y0:y1, x0:x1], alpha[y0:y1, x0:x1]
    else:
        bg = _is_checker_bg(a_arr, e_arr)
        a_arr = _inpaint_solid(a_arr, bg)
        e_arr[bg] = 0
        alpha = np.full(a_arr.shape[:2], 255, dtype=np.uint8)

    if boost_sat != 1.0:
        af = a_arr.astype(np.float32)
        mean = af.mean(axis=2, keepdims=True)
        af = np.clip(mean + (af - mean) * boost_sat, 0, 255)
        a_arr = af.astype(np.uint8)

    rgba_a = np.dstack([a_arr, alpha])
    e_alpha = np.where((e_arr.max(axis=2) > 20) & (alpha > 128), 255, 0).astype(np.uint8)
    rgba_e = np.dstack([np.where(e_alpha[:, :, None] > 0, e_arr, 0), e_alpha])

    img_a = Image.fromarray(rgba_a, "RGBA").resize(dst_size, Image.Resampling.NEAREST)
    img_e = Image.fromarray(rgba_e, "RGBA").resize(dst_size, Image.Resampling.NEAREST)
    pa = np.array(img_a)
    pa[:, :, 3] = np.where(pa[:, :, 3] >= 128, 255, 0)
    pe = np.array(img_e)
    pe[:, :, 3] = np.where((pe[:, :, 3] >= 128) & (pa[:, :, 3] == 255), 255, 0)
    pe[pe[:, :, 3] == 0] = 0
    return Image.fromarray(pa, "RGBA"), Image.fromarray(pe, "RGBA")


def build_flame_sentinel_textures() -> tuple[Image.Image, Image.Image, Image.Image]:
    im2 = Image.open(SHEET2).convert("RGB")
    alb_src = im2.crop((42, 147, 324, 429)).resize((256, 256), Image.Resampling.LANCZOS)
    emi_src = im2.crop((371, 147, 653, 429)).resize((256, 256), Image.Resampling.LANCZOS)

    albedo = Image.new("RGBA", (ATLAS_SZ, ATLAS_SZ), (0, 0, 0, 0))
    emissive = Image.new("RGBA", (ATLAS_SZ, ATLAS_SZ), (0, 0, 0, 0))

    def paste_ref(
        region_name: str,
        src_box: tuple[int, int, int, int],
        *,
        alpha_mode: str = "solid",
        rotate_deg: float = 0.0,
        trim_tight: bool = False,
        flip_x: bool = False,
        boost_sat: float = 1.08,
    ) -> None:
        x0, y0, x1, y1 = UV_REGIONS[region_name]
        w, h = x1 - x0, y1 - y0
        pa, pe = _extract_region(
            alb_src, emi_src, src_box, (w, h),
            alpha_mode=alpha_mode, rotate_deg=rotate_deg,
            trim_tight=trim_tight, flip_x=flip_x, boost_sat=boost_sat,
        )
        albedo.paste(pa, (x0, y0))
        emissive.paste(pe, (x0, y0))

    # 1. HEAD
    paste_ref("head_top",    (28, 1,  56, 26), alpha_mode="solid")
    paste_ref("head_front",  (27, 24, 57, 56), alpha_mode="solid", boost_sat=1.12)
    paste_ref("head_side",   (2,  27, 27, 55), alpha_mode="solid")
    paste_ref("head_side_r", (57, 27, 82, 55), alpha_mode="solid")
    paste_ref("head_back",   (28, 56, 56, 81), alpha_mode="solid")

    dr_a = ImageDraw.Draw(albedo)
    dr_e = ImageDraw.Draw(emissive)
    dr_a.rectangle(UV_REGIONS["cavity_shadow"], fill=C_SHADOW)
    x0, y0, x1, y1 = UV_REGIONS["eye_glow"]
    for dr in (dr_a, dr_e):
        dr.rectangle([x0, y0, x1 - 1, y1 - 1], fill=C_GOLD)
        dr.rectangle([x0 + 2, y0 + 2, x1 - 3, y1 - 3], fill=C_CORE)
        dr.rectangle([x0 + 4, y0 + 4, x1 - 5, y1 - 5], fill=rgba("#FFF8D0"))

    # 2. CROWN
    paste_ref("crown_flame_main", (88, 5,  133, 34), alpha_mode="flame", trim_tight=True, boost_sat=1.18)
    paste_ref("crown_flame_side", (86, 36, 158, 54), alpha_mode="flame", trim_tight=True, boost_sat=1.18)
    paste_ref("crown_flame_wide", (86, 56, 158, 80), alpha_mode="flame", trim_tight=True, boost_sat=1.18)

    # 3. APPENDAGES
    paste_ref("blade_full_alpha", (204, 4, 253, 52), alpha_mode="blade", rotate_deg=43.0, trim_tight=True, boost_sat=1.14)
    pa_b, pe_b = _extract_region(alb_src, emi_src, (204, 4, 253, 52), (40, 84), alpha_mode="blade", rotate_deg=43.0, trim_tight=True, boost_sat=1.14)
    x0, y0, x1, y1 = UV_REGIONS["blade_armor_core"]
    pa_core = pa_b.crop((8, 12, 32, 76)).resize((x1 - x0, y1 - y0), Image.Resampling.NEAREST)
    pe_core = pe_b.crop((8, 12, 32, 76)).resize((x1 - x0, y1 - y0), Image.Resampling.NEAREST)
    ca_arr = np.array(pa_core)
    ca_rgb = _inpaint_solid(ca_arr[:, :, :3], ca_arr[:, :, 3] < 128, fallback=(43, 37, 36))
    albedo.paste(Image.fromarray(np.dstack([ca_rgb, np.full(ca_rgb.shape[:2], 255, dtype=np.uint8)]), "RGBA"), (x0, y0))
    emissive.paste(pe_core, (x0, y0))

    x0, y0, x1, y1 = UV_REGIONS["blade_core_glow"]
    pa_glow = pa_b.crop((14, 16, 26, 72)).resize((x1 - x0, y1 - y0), Image.Resampling.NEAREST)
    pe_glow = pe_b.crop((14, 16, 26, 72)).resize((x1 - x0, y1 - y0), Image.Resampling.NEAREST)
    ga_arr = np.array(pa_glow)
    ga_rgb = _inpaint_solid(ga_arr[:, :, :3], ga_arr[:, :, 3] < 128, fallback=(255, 130, 0))
    albedo.paste(Image.fromarray(np.dstack([ga_rgb, np.full(ga_rgb.shape[:2], 255, dtype=np.uint8)]), "RGBA"), (x0, y0))
    emissive.paste(pe_glow, (x0, y0))

    # 4. TORSO (No duplicate gems!)
    paste_ref("torso_front", (8,  88,  58,  108), alpha_mode="solid", boost_sat=1.10)
    paste_ref("torso_ab",    (10, 132, 56,  155), alpha_mode="solid", boost_sat=1.10)
    paste_ref("chest_plate", (8,  96,  24,  144), alpha_mode="solid", boost_sat=1.12)
    paste_ref("torso_back",  (64, 90,  112, 154), alpha_mode="solid", boost_sat=1.10)

    # 5. SHOULDERS
    paste_ref("shoulder_main",  (116, 124, 154, 154), alpha_mode="solid", boost_sat=1.12)
    paste_ref("shoulder_outer", (116, 88,  156, 122), alpha_mode="solid", boost_sat=1.12)
    paste_ref("shoulder_flame", (88,  5,   133, 34),  alpha_mode="flame", trim_tight=True, boost_sat=1.18)

    # 6. CORE
    paste_ref("core_crystal", (158, 108, 184, 148), alpha_mode="flame", trim_tight=True, boost_sat=1.14)
    paste_ref("core_frame",   (118, 126, 152, 146), alpha_mode="solid")

    # 7. ARMS & HANDS
    paste_ref("upper_arm",        (191, 96,  214, 120), alpha_mode="solid", boost_sat=1.10)
    paste_ref("elbow_joint",      (192, 120, 214, 138), alpha_mode="solid", boost_sat=1.14)
    paste_ref("forearm_gauntlet", (191, 122, 215, 162), alpha_mode="solid", boost_sat=1.12)
    paste_ref("palm_plate",       (191, 154, 216, 184), alpha_mode="solid", boost_sat=1.10)
    paste_ref("finger_seg",       (193, 162, 213, 184), alpha_mode="solid", boost_sat=1.10)
    paste_ref("gauntlet_flame",   (236, 106, 255, 142), alpha_mode="flame", trim_tight=True, boost_sat=1.16)

    # 8. LOWER BODY
    paste_ref("waist_armor",   (14, 158, 58,  178), alpha_mode="solid", boost_sat=1.10)
    paste_ref("skirt_plate",   (10, 158, 62,  204), alpha_mode="solid", boost_sat=1.10)
    paste_ref("skirt_back",    (78, 160, 130, 204), alpha_mode="solid", boost_sat=1.10)
    paste_ref("energy_vortex", (90,  196, 132, 255), alpha_mode="flame", trim_tight=True, boost_sat=1.16)
    paste_ref("flame_ext",     (146, 166, 178, 232), alpha_mode="flame", trim_tight=True, boost_sat=1.16)

    # 9. FRAGMENTS
    paste_ref("frag_shard",   (183, 224, 214, 254), alpha_mode="solid", boost_sat=1.12)
    paste_ref("frag_ember",   (216, 192, 236, 212), alpha_mode="solid", boost_sat=1.15)
    paste_ref("molten_crack", (184, 192, 212, 218), alpha_mode="solid", boost_sat=1.12)

    albedo.paste((0, 0, 0, 0), (0, 0, 2, 2))
    emissive.paste((0, 0, 0, 0), (0, 0, 2, 2))

    # Labeled UV Preview
    uv_prev = Image.new("RGBA", (512, 512), (24, 26, 32, 255))
    pdr = ImageDraw.Draw(uv_prev)
    for gy in range(0, 512, 16):
        for gx in range(0, 512, 16):
            if ((gx // 16) + (gy // 16)) % 2 == 0:
                pdr.rectangle([gx, gy, gx + 15, gy + 15], fill=(32, 35, 42, 255))
    uv_prev.alpha_composite(albedo.resize((512, 512), Image.Resampling.NEAREST))
    overlay = Image.new("RGBA", (512, 512), (0, 0, 0, 0))
    odr = ImageDraw.Draw(overlay)
    f_lbl = get_font(15, bold=True)
    for iname, (x0, y0, x1, y1, col) in ISLAND_BOXES.items():
        r = [x0 * 2, y0 * 2, x1 * 2 - 1, y1 * 2 - 1]
        odr.rectangle(r, fill=(col[0], col[1], col[2], 45), outline=(col[0], col[1], col[2], 235), width=2)
        odr.text((x0 * 2 + 6, y0 * 2 + 5), iname, fill=(255, 252, 240, 255), font=f_lbl)
    uv_prev.alpha_composite(overlay)

    return albedo, emissive, uv_prev


# ---------------------------------------------------------------------------
# 2. Exact Section 3.1 Modular Combat Hierarchy + Sculpted Geometry
# ---------------------------------------------------------------------------

@dataclass
class Cube:
    name: str
    path: tuple[str, ...]
    frm: tuple[float, float, float]
    to: tuple[float, float, float]
    region: str
    front_region: str | None = None
    back_region: str | None = None
    top_region: str | None = None
    side_region: str | None = None
    rot: tuple[float, float, float] = (0.0, 0.0, 0.0)
    origin: tuple[float, float, float] | None = None
    is_plane: bool = False
    plane_axis: str = "z"
    flip_v: bool = False
    uid: str = field(default_factory=lambda: str(uuid.uuid4()))


class FlameSentinelV3:
    """Complete Combat-Ready Flame Sentinel Asset Kit (Section 3.1 Hierarchy & 28 Animations)."""

    def __init__(self) -> None:
        self.model_id = "flame_sentinel"
        self.display_name = "Flame Sentinel — The Eternal Flame Guardian"
        self.target_height_blocks = 5.5
        self.cubes: list[Cube] = []
        self.atlas, self.emissive, self.uv_preview = build_flame_sentinel_textures()

        # Exact Section 3.1 Hierarchy with articulated combat pivots & helper locators!
        self.group_pivots: dict[tuple[str, ...], tuple[float, float, float]] = {
            ("root",): (0.0, 0.0, 0.0),
            ("root", "body"): (0.0, 42.0, 0.0),
            # Torso
            ("root", "body", "torso"): (0.0, 42.0, 0.0),
            ("root", "body", "torso", "chest_left"): (5.2, 54.0, -4.5),
            ("root", "body", "torso", "chest_right"): (-5.2, 54.0, -4.5),
            ("root", "body", "torso", "abdomen"): (0.0, 44.0, 0.0),
            ("root", "body", "torso", "back_plates"): (0.0, 52.0, 4.8),
            # Head (neck pivot at Y=66)
            ("root", "body", "head"): (0.0, 66.0, 0.0),
            ("root", "body", "head", "mask"): (0.0, 66.0, 0.0),
            ("root", "body", "head", "left_eye"): (2.3, 72.0, -4.9),
            ("root", "body", "head", "right_eye"): (-2.3, 72.0, -4.9),
            ("root", "body", "head", "forehead_mark"): (0.0, 75.0, -5.0),
            ("root", "body", "head", "flame_crown"): (0.0, 76.5, 0.5),
            # Eternal Flame Core (independently separable frame, inner, energy!)
            ("root", "body", "eternal_flame_core"): (0.0, 53.5, -6.5),
            ("root", "body", "eternal_flame_core", "core_frame"): (0.0, 53.5, -6.4),
            ("root", "body", "eternal_flame_core", "core_inner"): (0.0, 53.5, -6.8),
            ("root", "body", "eternal_flame_core", "core_energy"): (0.0, 53.5, -7.8),
            # Left Arm Chain (Shoulder -> Upper -> Elbow -> Forearm -> Hand -> Fingers)
            ("root", "body", "left_arm"): (12.8, 61.0, 0.0),
            ("root", "body", "left_arm", "left_upper_arm"): (13.5, 59.0, 0.0),
            ("root", "body", "left_arm", "left_upper_arm", "left_elbow"): (15.2, 46.0, 0.0),
            ("root", "body", "left_arm", "left_upper_arm", "left_elbow", "left_forearm"): (15.2, 45.0, 0.0),
            ("root", "body", "left_arm", "left_upper_arm", "left_elbow", "left_forearm", "left_hand"): (16.4, 29.5, 0.0),
            ("root", "body", "left_arm", "left_upper_arm", "left_elbow", "left_forearm", "left_hand", "left_fingers"): (15.8, 25.0, -0.5),
            # Right Arm Chain (Slightly larger & more prominent for Flame Cleave!)
            ("root", "body", "right_arm"): (-12.8, 61.0, 0.0),
            ("root", "body", "right_arm", "right_upper_arm"): (-13.5, 59.0, 0.0),
            ("root", "body", "right_arm", "right_upper_arm", "right_elbow"): (-15.4, 46.0, 0.0),
            ("root", "body", "right_arm", "right_upper_arm", "right_elbow", "right_forearm"): (-15.4, 45.0, 0.0),
            ("root", "body", "right_arm", "right_upper_arm", "right_elbow", "right_forearm", "right_hand"): (-16.6, 29.5, 0.0),
            ("root", "body", "right_arm", "right_upper_arm", "right_elbow", "right_forearm", "right_hand", "right_fingers"): (-16.0, 25.0, -0.5),
            # Back Appendages (2-segment articulated bases + tips!)
            ("root", "body", "back_appendages"): (0.0, 56.0, 6.5),
            ("root", "body", "back_appendages", "upper_left"): (6.0, 57.0, 6.5),
            ("root", "body", "back_appendages", "upper_left", "upper_left_tip"): (14.2, 70.0, 9.6),
            ("root", "body", "back_appendages", "upper_right"): (-6.0, 57.0, 6.5),
            ("root", "body", "back_appendages", "upper_right", "upper_right_tip"): (-14.2, 70.0, 9.6),
            ("root", "body", "back_appendages", "lower_left"): (5.5, 49.0, 6.5),
            ("root", "body", "back_appendages", "lower_left", "lower_left_tip"): (13.8, 41.2, 8.8),
            ("root", "body", "back_appendages", "lower_right"): (-5.5, 49.0, 6.5),
            ("root", "body", "back_appendages", "lower_right", "lower_right_tip"): (-13.8, 41.2, 8.8),
            # Lower Fire Body (independent floating flames & orbiting volcanic fragments)
            ("root", "body", "lower_fire_body"): (0.0, 36.0, 0.0),
            ("root", "body", "lower_fire_body", "flame_base"): (0.0, 26.0, 0.0),
            ("root", "body", "lower_fire_body", "flame_left"): (6.5, 31.0, 0.0),
            ("root", "body", "lower_fire_body", "flame_right"): (-6.5, 31.0, 0.0),
            ("root", "body", "lower_fire_body", "floating_fragments"): (0.0, 22.0, 0.0),
            # Animation & Combat Reference Helpers (empty pivot groups for Blockbench/VFX!)
            ("root", "animation_helpers"): (0.0, 0.0, 0.0),
            ("root", "animation_helpers", "attack_orientation"): (0.0, 48.0, -12.0),
            ("root", "animation_helpers", "projectile_reference"): (16.4, 52.0, -26.0),
            ("root", "animation_helpers", "ground_impact_reference"): (0.0, 1.0, -16.0),
        }
        self.group_uuids: dict[tuple[str, ...], str] = {p: str(uuid.uuid4()) for p in self.group_pivots}
        self._build_geometry()

    def box_center(
        self,
        name: str,
        path: tuple[str, ...],
        cx_yb_cz: tuple[float, float, float],
        whd: tuple[float, float, float],
        region: str,
        *,
        front: str | None = None,
        back: str | None = None,
        top: str | None = None,
        side: str | None = None,
        rot: tuple[float, float, float] = (0.0, 0.0, 0.0),
        origin: tuple[float, float, float] | None = None,
        is_plane: bool = False,
        plane_axis: str = "z",
        flip_v: bool = False,
    ) -> None:
        cx, yb, cz = cx_yb_cz
        w, h, d = whd
        frm = (cx - w * 0.5, yb, cz - d * 0.5)
        to = (cx + w * 0.5, yb + h, cz + d * 0.5)
        orig = origin if origin is not None else (cx, yb + h * 0.5, cz)
        self.cubes.append(
            Cube(name, path, frm, to, region, front, back, top, side, rot, orig, is_plane, plane_axis, flip_v)
        )

    def flame_plane(
        self,
        name: str,
        path: tuple[str, ...],
        cx_yb_cz: tuple[float, float, float],
        width: float,
        height: float,
        region: str,
        *,
        axis: str = "z",
        rot: tuple[float, float, float] = (0.0, 0.0, 0.0),
        origin: tuple[float, float, float] | None = None,
        flip_v: bool = False,
    ) -> None:
        whd = (width, height, 0.25) if axis == "z" else (0.25, height, width)
        self.box_center(
            name, path, cx_yb_cz, whd, region,
            rot=rot, origin=origin, is_plane=True, plane_axis=axis, flip_v=flip_v,
        )

    def _build_geometry(self) -> None:
        B = ("root", "body")
        T = B + ("torso",)
        H = B + ("head",)
        EC = B + ("eternal_flame_core",)
        BA = B + ("back_appendages",)
        LB = B + ("lower_fire_body",)

        # ------------------------------------------------------------------
        # 1. HEAD: ETERNAL FLAME MASK & LIVING FLAME CROWN
        # ------------------------------------------------------------------
        M = H + ("mask",)
        self.box_center("cranium_upper", M, (0.0, 67.0, 0.2), (9.4, 10.6, 9.4), "head_side", front="head_front", back="head_back", top="head_top")
        self.box_center("cranium_brow_bevel", M, (0.0, 76.2, 0.4), (7.6, 2.2, 8.0), "head_top", front="head_top", back="head_back")
        self.box_center("cheek_plate_left", M, (4.2, 66.2, -3.2), (2.4, 8.6, 4.4), "head_side", rot=(0.0, 14.0, -5.0), origin=(4.4, 70.5, -2.6))
        self.box_center("cheek_plate_right", M, (-4.2, 66.2, -3.2), (2.4, 8.6, 4.4), "head_side_r", rot=(0.0, -14.0, 5.0), origin=(-4.4, 70.5, -2.6))
        self.box_center("side_fin_left", M, (5.0, 70.0, 1.2), (1.6, 7.6, 5.2), "head_side", rot=(-14.0, 10.0, -8.0), origin=(5.0, 72.5, 0.8))
        self.box_center("side_fin_right", M, (-5.0, 70.0, 1.2), (1.6, 7.6, 5.2), "head_side_r", rot=(-14.0, -10.0, 8.0), origin=(-5.0, 72.5, 0.8))
        self.box_center("face_cavity", M, (0.0, 67.6, -4.1), (5.6, 6.8, 1.6), "cavity_shadow")

        self.box_center("left_eye_mesh", H + ("left_eye",), (2.0, 71.4, -4.9), (2.2, 1.2, 0.5), "eye_glow", rot=(0.0, 10.0, -10.0), origin=(2.3, 72.0, -4.9))
        self.box_center("right_eye_mesh", H + ("right_eye",), (-2.0, 71.4, -4.9), (2.2, 1.2, 0.5), "eye_glow", rot=(0.0, -10.0, 10.0), origin=(-2.3, 72.0, -4.9))
        self.box_center("forehead_mark_mesh", H + ("forehead_mark",), (0.0, 73.4, -4.95), (1.2, 3.4, 0.5), "eye_glow", origin=(0.0, 75.0, -5.0))

        FC = H + ("flame_crown",)
        self.flame_plane("crown_front_crest", FC, (0.0, 75.8, -2.0), 14.5, 12.2, "crown_flame_main", axis="z", rot=(-20.0, 0.0, 0.0), origin=(0.0, 76.5, -1.5))
        self.flame_plane("crown_back_crest", FC, (0.0, 76.2, 2.2), 16.0, 11.4, "crown_flame_wide", axis="z", rot=(-26.0, 0.0, 0.0), origin=(0.0, 76.5, 1.8))
        self.flame_plane("crown_horn_left", FC, (3.8, 75.4, 0.6), 12.5, 11.6, "crown_flame_main", axis="x", rot=(-22.0, 12.0, -18.0), origin=(3.6, 76.2, 0.5))
        self.flame_plane("crown_horn_right", FC, (-3.8, 75.4, 0.6), 12.5, 11.6, "crown_flame_main", axis="x", rot=(-22.0, -12.0, 18.0), origin=(-3.6, 76.2, 0.5))

        # ------------------------------------------------------------------
        # 2. TORSO: ORGANIC LIVING VOLCANIC BODY & ETERNAL FLAME CORE
        # ------------------------------------------------------------------
        self.box_center("torso_upper_chest", T, (0.0, 54.0, 0.0), (16.4, 9.6, 10.8), "torso_front", front="torso_front", back="torso_back")
        self.box_center("neck_collar", T, (0.0, 62.6, 0.2), (7.0, 5.0, 7.0), "waist_armor")

        self.box_center("chest_plate_left", T + ("chest_left",), (5.2, 51.0, -5.0), (6.4, 11.2, 2.2), "chest_plate", rot=(-4.0, 16.0, -6.0), origin=(5.2, 56.0, -4.6))
        self.box_center("chest_plate_right", T + ("chest_right",), (-5.2, 51.0, -5.0), (6.4, 11.2, 2.2), "chest_plate", rot=(-4.0, -16.0, 6.0), origin=(-5.2, 56.0, -4.6))

        self.box_center("abdomen_mid", T + ("abdomen",), (0.0, 47.2, 0.0), (13.8, 7.6, 9.8), "torso_ab", front="torso_ab", back="torso_back")
        self.box_center("abdomen_lower", T + ("abdomen",), (0.0, 41.8, 0.0), (11.4, 6.4, 8.8), "waist_armor", front="torso_ab", back="torso_back")
        self.box_center("molten_fissure_bed", T + ("abdomen",), (0.0, 49.0, -5.6), (7.4, 8.8, 0.9), "molten_crack")

        BP = T + ("back_plates",)
        self.box_center("back_spine_ridge", BP, (0.0, 46.8, 5.4), (5.4, 15.0, 2.8), "torso_back", rot=(4.0, 0.0, 0.0), origin=(0.0, 54.0, 5.2))
        self.box_center("back_blade_left", BP, (4.8, 50.2, 4.9), (5.6, 11.2, 2.2), "torso_back", rot=(0.0, -14.0, -5.0), origin=(4.8, 55.0, 4.8))
        self.box_center("back_blade_right", BP, (-4.8, 50.2, 4.9), (5.6, 11.2, 2.2), "torso_back", rot=(0.0, 14.0, 5.0), origin=(-4.8, 55.0, 4.8))

        # Eternal Flame Core (Separable Frame + Inner Glow + Faceted Hex Crystal)
        CF = EC + ("core_frame",)
        self.box_center("core_frame_tl", CF, (2.7, 54.2, -6.5), (1.6, 4.4, 1.5), "core_frame", rot=(0.0, 10.0, 28.0), origin=(2.7, 56.4, -6.5))
        self.box_center("core_frame_tr", CF, (-2.7, 54.2, -6.5), (1.6, 4.4, 1.5), "core_frame", rot=(0.0, -10.0, -28.0), origin=(-2.7, 56.4, -6.5))
        self.box_center("core_frame_bl", CF, (2.7, 48.6, -6.5), (1.6, 4.4, 1.5), "core_frame", rot=(0.0, 10.0, -28.0), origin=(2.7, 50.8, -6.5))
        self.box_center("core_frame_br", CF, (-2.7, 48.6, -6.5), (1.6, 4.4, 1.5), "core_frame", rot=(0.0, -10.0, 28.0), origin=(-2.7, 50.8, -6.5))
        self.box_center("core_inner_gem", EC + ("core_inner",), (0.0, 50.5, -6.8), (3.8, 6.2, 1.8), "frag_ember", origin=(0.0, 53.5, -6.8))
        self.flame_plane("core_energy_hex", EC + ("core_energy",), (0.0, 49.0, -7.8), 6.6, 9.2, "core_crystal", axis="z", origin=(0.0, 53.5, -7.8))

        # ------------------------------------------------------------------
        # 3. ARMS & HANDS (Right arm +8% heavier & more prominent for Flame Cleave!)
        # ------------------------------------------------------------------
        for side_tag, sx, bulk, asym in (("left", 1.0, 1.0, 0.0), ("right", -1.0, 1.08, 4.0)):
            sh_p = B + (f"{side_tag}_arm",)
            ua_p = sh_p + (f"{side_tag}_upper_arm",)
            el_p = ua_p + (f"{side_tag}_elbow",)
            fa_p = el_p + (f"{side_tag}_forearm",)
            hd_p = fa_p + (f"{side_tag}_hand",)
            fg_p = hd_p + (f"{side_tag}_fingers",)

            # 3-Tier Curved Volcanic Shoulder Plates + Living Shoulder Flames
            self.box_center(f"{side_tag}_pauldron_inner", sh_p, (sx * 11.4, 59.0, 0.0), (6.6 * bulk, 5.8, 9.6 * bulk), "shoulder_main", rot=(0.0, 0.0, -sx * (12.0 + asym)), origin=(sx * 12.5, 62.0, 0.0))
            self.box_center(f"{side_tag}_pauldron_outer", sh_p, (sx * 15.0, 57.6, 0.0), (6.8 * bulk, 5.4, 10.6 * bulk), "shoulder_outer", front="shoulder_main", back="shoulder_main", rot=(0.0, 0.0, -sx * (24.0 + asym)), origin=(sx * 15.5, 62.5, 0.0))
            self.box_center(f"{side_tag}_pauldron_skirt", sh_p, (sx * 17.6, 55.2, 0.0), (3.8 * bulk, 5.6, 8.8 * bulk), "shoulder_main", rot=(0.0, 0.0, -sx * (34.0 + asym)), origin=(sx * 15.5, 62.5, 0.0))
            self.flame_plane(f"{side_tag}_sh_flame_z", sh_p, (sx * 17.6, 60.4, 0.0), 11.6 * bulk, 10.6 + asym * 0.3, "crown_flame_main", axis="z", rot=(-8.0, sx * 12.0, -sx * (22.0 + asym)), origin=(sx * 17.4, 61.8, 0.0))
            self.flame_plane(f"{side_tag}_sh_flame_x", sh_p, (sx * 18.0, 60.2, 0.2), 10.6 * bulk, 9.8 + asym * 0.25, "crown_flame_main", axis="x", rot=(-12.0, 0.0, -sx * (24.0 + asym)), origin=(sx * 17.6, 61.8, 0.2))

            # Upper Arm
            self.box_center(f"{side_tag}_upper_core", ua_p, (sx * 14.2, 46.8, 0.0), (5.0 * bulk, 12.6, 5.2 * bulk), "upper_arm", rot=(0.0, 0.0, -sx * 8.0), origin=(sx * 13.5, 59.0, 0.0))
            self.box_center(f"{side_tag}_bicep_plate", ua_p, (sx * 15.0, 49.5, 0.0), (5.6 * bulk, 7.6, 5.8 * bulk), "shoulder_outer", rot=(0.0, 0.0, -sx * 10.0), origin=(sx * 13.5, 59.0, 0.0))

            # Glowing Elbow Joint (overlap ensures zero gap at extreme rotations!)
            self.box_center(f"{side_tag}_elbow_core", el_p, (sx * 15.4, 44.0, 0.0), (4.8 * bulk, 4.6, 5.0 * bulk), "elbow_joint", origin=(sx * 15.3, 46.0, 0.0))

            # Sculpted Tapered Forearm Gauntlet + Outer Cleave Flame Fin
            self.box_center(f"{side_tag}_forearm_upper", fa_p, (sx * 16.0, 36.2, -0.2), (6.6 * bulk, 9.6, 6.8 * bulk), "forearm_gauntlet", rot=(-6.0, 0.0, -sx * 4.0), origin=(sx * 15.3, 45.0, 0.0))
            self.box_center(f"{side_tag}_forearm_wrist", fa_p, (sx * 16.3, 29.0, -0.6), (5.4 * bulk, 8.2, 5.6 * bulk), "forearm_gauntlet", rot=(-8.0, 0.0, sx * 3.0), origin=(sx * 15.8, 36.5, -0.2))
            self.box_center(f"{side_tag}_gauntlet_fin", fa_p, (sx * (19.2 if sx > 0 else 19.8), 37.2, 0.4), (2.2 * bulk, 7.6 * bulk, 3.8 * bulk), "shoulder_main", rot=(-10.0, 0.0, -sx * 16.0), origin=(sx * 19.0, 40.0, 0.4))
            self.flame_plane(f"{side_tag}_gauntlet_flame", fa_p, (sx * (20.6 if sx > 0 else 21.4), 36.6, 0.0), 5.8 * bulk, 10.2 * bulk, "gauntlet_flame", axis="z", rot=(-10.0, 0.0, -sx * 18.0), origin=(sx * 19.8, 39.0, 0.0))

            # Hand & Articulated Fingers
            self.box_center(f"{side_tag}_palm", hd_p, (sx * 16.2, 24.4, -0.8), (4.4 * bulk, 5.4, 4.5 * bulk), "palm_plate", rot=(-4.0, 0.0, sx * 10.0), origin=(sx * 16.4, 29.5, 0.0))
            self.box_center(f"{side_tag}_thumb", fg_p, (sx * 14.0, 23.6, -2.5), (1.35 * bulk, 4.2, 1.35 * bulk), "finger_seg", rot=(16.0, 0.0, sx * 24.0), origin=(sx * 14.4, 27.6, -2.0))
            for fidx, fx, fz, flen, curl in (
                ("index",  15.2, -1.8, 4.6, 16.0),
                ("middle", 15.8, -0.6, 5.0, 18.0),
                ("ring",   15.8,  0.6, 4.6, 18.0),
                ("pinky",  15.6,  1.7, 4.0, 16.0),
            ):
                self.box_center(f"{side_tag}_{fidx}", fg_p, (sx * fx, 24.8 - flen, fz), (1.25 * bulk, flen, 1.25 * bulk), "finger_seg", rot=(0.0, 0.0, sx * curl), origin=(sx * fx, 24.8, fz))

        # ------------------------------------------------------------------
        # 4. FOUR ARTICULATED 2-SEGMENT BACK FLAME APPENDAGES (Base + Independent Tip!)
        # ------------------------------------------------------------------
        for side_tag, sx in (("left", 1.0), ("right", -1.0)):
            # Upper Appendage Base + Independent Tip
            up_p = BA + (f"upper_{side_tag}",)
            ut_p = up_p + (f"upper_{side_tag}_tip",)
            up_orig = (sx * 6.0, 57.0, 6.5)
            up_rot = (14.0, -sx * 14.0, -sx * 36.0)
            self.box_center(f"upper_{side_tag}_base_spine", up_p, (sx * 6.0, 55.5, 6.5), (3.4, 15.0, 1.6), "blade_armor_core", rot=up_rot, origin=up_orig)
            self.flame_plane(f"upper_{side_tag}_base_fin", up_p, (sx * 6.0, 54.5, 6.5), 8.2, 18.0, "blade_base_alpha", axis="z", rot=up_rot, origin=up_orig)
            # Tip segment smoothly overlaps base at pivot [±14.2, 70.0, 9.6] so flexing never detaches!
            ut_orig = (sx * 14.2, 70.0, 9.6)
            self.box_center(f"upper_{side_tag}_tip_core", ut_p, (sx * 14.2, 68.5, 9.6), (1.8, 12.0, 1.8), "blade_core_glow", rot=up_rot, origin=ut_orig)
            self.flame_plane(f"upper_{side_tag}_tip_fin", ut_p, (sx * 14.2, 68.0, 9.6), 7.6, 16.0, "blade_tip_alpha", axis="z", rot=up_rot, origin=ut_orig)

            # Lower Appendage Base + Independent Tip (flip_v=True so flame tips point DOWN-OUTWARD!)
            lo_p = BA + (f"lower_{side_tag}",)
            lt_p = lo_p + (f"lower_{side_tag}_tip",)
            lo_orig = (sx * 5.5, 49.0, 6.5)
            lo_rot = (-10.0, -sx * 16.0, sx * 52.0)
            self.box_center(f"lower_{side_tag}_base_spine", lo_p, (sx * 5.5, 38.0, 6.5), (3.0, 11.5, 1.5), "blade_armor_core", rot=lo_rot, origin=lo_orig)
            self.flame_plane(f"lower_{side_tag}_base_fin", lo_p, (sx * 5.5, 36.5, 6.5), 7.0, 13.5, "blade_base_alpha", axis="z", rot=lo_rot, origin=lo_orig, flip_v=True)
            lt_orig = (sx * 13.8, 41.2, 8.8)
            self.box_center(f"lower_{side_tag}_tip_core", lt_p, (sx * 13.8, 32.0, 8.8), (1.6, 10.0, 1.6), "blade_core_glow", rot=lo_rot, origin=lt_orig)
            self.flame_plane(f"lower_{side_tag}_tip_fin", lt_p, (sx * 13.8, 29.0, 8.8), 6.6, 13.5, "blade_tip_alpha", axis="z", rot=lo_rot, origin=lt_orig, flip_v=True)

        # ------------------------------------------------------------------
        # 5. LOWER FIRE BODY: VOLCANIC WAIST/SKIRT, SWIRLING FIRE & FLOATING SHARDS
        # ------------------------------------------------------------------
        FB = LB + ("flame_base",)
        self.box_center("waist_block", FB, (0.0, 35.5, 0.0), (10.4, 7.6, 8.0), "waist_armor")
        self.box_center("skirt_front_upper", FB, (0.0, 29.0, -4.1), (6.4, 8.6, 2.0), "skirt_plate", rot=(-10.0, 0.0, 0.0), origin=(0.0, 36.8, -3.8))
        self.box_center("skirt_front_tip", FB, (0.0, 23.6, -4.4), (4.2, 6.2, 1.6), "skirt_plate", rot=(-14.0, 0.0, 0.0), origin=(0.0, 30.0, -4.2))
        self.box_center("skirt_front_left", FB, (4.6, 27.6, -3.4), (5.0, 9.6, 2.0), "skirt_plate", rot=(-8.0, 18.0, -14.0), origin=(4.2, 36.5, -3.4))
        self.box_center("skirt_front_right", FB, (-4.6, 27.6, -3.4), (5.0, 9.6, 2.0), "skirt_plate", rot=(-8.0, -18.0, 14.0), origin=(-4.2, 36.5, -3.4))
        self.box_center("skirt_back_center", FB, (0.0, 25.8, 4.1), (6.8, 11.4, 2.0), "skirt_back", rot=(12.0, 0.0, 0.0), origin=(0.0, 36.8, 3.8))
        self.box_center("skirt_side_left", FB, (5.6, 28.0, 0.2), (2.2, 9.8, 6.6), "skirt_plate", rot=(0.0, 0.0, -18.0), origin=(5.2, 36.5, 0.2))
        self.box_center("skirt_side_right", FB, (-5.6, 28.0, 0.2), (2.2, 9.8, 6.6), "skirt_plate", rot=(0.0, 0.0, 18.0), origin=(-5.2, 36.5, 0.2))

        self.box_center("energy_core_upper", FB, (0.0, 17.0, 0.0), (3.4, 18.5, 3.4), "frag_ember")
        self.flame_plane("energy_vortex_z", FB, (0.0, 0.0, 0.0), 13.5, 31.0, "energy_vortex", axis="z", origin=(0.0, 26.0, 0.0))
        self.flame_plane("energy_vortex_x", FB, (0.0, 0.0, 0.0), 13.5, 31.0, "energy_vortex", axis="x", origin=(0.0, 26.0, 0.0))
        self.flame_plane("energy_vortex_diag", FB, (0.0, 1.5, 0.0), 12.0, 29.0, "energy_vortex", axis="z", rot=(0.0, 45.0, 0.0), origin=(0.0, 26.0, 0.0))

        for side_tag, sx in (("left", 1.0), ("right", -1.0)):
            fe_p = LB + (f"flame_{side_tag}",)
            fe_orig = (sx * 5.2, 32.0, 0.0)
            self.flame_plane(f"flame_{side_tag}_main", fe_p, (sx * 6.4, 8.5, -0.4), 9.2, 24.5, "flame_ext", axis="z", rot=(4.0, -sx * 12.0, sx * 20.0), origin=fe_orig)
            self.flame_plane(f"flame_{side_tag}_cross", fe_p, (sx * 6.4, 9.5, 0.2), 7.8, 22.5, "flame_ext", axis="x", rot=(6.0, sx * 16.0, sx * 18.0), origin=fe_orig)

        FF = LB + ("floating_fragments",)
        self.box_center("fragment_01", FF, (10.5, 19.8, -5.5), (2.6, 2.6, 2.6), "frag_shard", rot=(30.0, 45.0, 20.0))
        self.box_center("fragment_02", FF, (-11.0, 23.2, 4.5), (2.6, 2.6, 2.6), "frag_shard", rot=(-25.0, 40.0, -20.0))
        self.box_center("fragment_03", FF, (8.5, 10.4, 6.0), (1.9, 2.1, 1.9), "frag_ember", rot=(22.0, -35.0, 24.0))
        self.box_center("fragment_04", FF, (-9.0, 12.0, -6.0), (1.9, 2.1, 1.9), "frag_ember", rot=(-24.0, 32.0, -26.0))

    def _face_region(self, c: Cube, face: str) -> str:
        if c.is_plane:
            if c.plane_axis == "z":
                return c.region if face in ("north", "south") else "transp"
            return c.region if face in ("east", "west") else "transp"
        if face == "north" and c.front_region:
            return c.front_region
        if face == "south" and c.back_region:
            return c.back_region
        if face == "up" and c.top_region:
            return c.top_region
        if face in ("east", "west") and c.side_region:
            return c.side_region
        return c.region

    def _face_uv(self, c: Cube, face: str) -> list[int]:
        reg = self._face_region(c, face)
        x0, y0, x1, y1 = UV_REGIONS[reg]
        if c.flip_v and reg != "transp":
            return [x0, y1, x1, y0]
        return [x0, y0, x1, y1]

    # ------------------------------------------------------------------
    # 3. Complete 28-Clip Combat & Core Animation Library (Sections 2.3, 6 & 7)
    # ------------------------------------------------------------------
    def build_animations(self) -> list[dict[str, Any]]:
        def kf(t: float, x: float, y: float, z: float, ch: str = "rotation") -> dict[str, Any]:
            return {
                "channel": ch,
                "data_points": [{"x": str(round(x, 2)), "y": str(round(y, 2)), "z": str(round(z, 2))}],
                "uuid": str(uuid.uuid4()),
                "time": round(t, 3),
                "color": -1,
                "interpolation": "catmullrom",
            }

        def clip(name: str, length: float, loop: str, tracks: dict[tuple[str, ...], list]) -> dict[str, Any]:
            animators = {}
            for path, kfs in tracks.items():
                gid = self.group_uuids[path]
                animators[gid] = {"name": path[-1], "type": "bone", "keyframes": kfs}
            return {
                "uuid": str(uuid.uuid4()),
                "name": name,
                "loop": loop,
                "override": False,
                "length": length,
                "snapping": 24,
                "animators": animators,
            }

        B = ("root", "body")
        T = B + ("torso",)
        H = B + ("head",)
        EC = B + ("eternal_flame_core",)
        CF = EC + ("core_frame",)
        CI = EC + ("core_inner",)
        CE = EC + ("core_energy",)
        LA = B + ("left_arm",)
        LUA = LA + ("left_upper_arm",)
        LF = LUA + ("left_elbow", "left_forearm")
        LH = LF + ("left_hand",)
        LFG = LH + ("left_fingers",)
        RA = B + ("right_arm",)
        RUA = RA + ("right_upper_arm",)
        RF = RUA + ("right_elbow", "right_forearm")
        RH = RF + ("right_hand",)
        RFG = RH + ("right_fingers",)
        BA = B + ("back_appendages",)
        UL = BA + ("upper_left",)
        ULT = UL + ("upper_left_tip",)
        UR = BA + ("upper_right",)
        URT = UR + ("upper_right_tip",)
        LL = BA + ("lower_left",)
        LLT = LL + ("lower_left_tip",)
        LR = BA + ("lower_right",)
        LRT = LR + ("lower_right_tip",)
        LB = B + ("lower_fire_body",)
        FF = LB + ("floating_fragments",)

        return [
            # === CORE DEDICATED CLIPS (6 clips — Section 2.3) ===
            clip("core_idle", 3.0, "loop", {
                CE: [kf(0.0, 1.0, 1.0, 1.0, "scale"), kf(1.5, 1.07, 1.07, 1.07, "scale"), kf(3.0, 1.0, 1.0, 1.0, "scale")],
                CF: [kf(0.0, 0, 0, 0), kf(1.5, 0, 0, 3), kf(3.0, 0, 0, 0)],
            }),
            clip("core_charge", 1.8, "once", {
                CE: [kf(0.0, 1.0, 1.0, 1.0, "scale"), kf(1.2, 1.24, 1.24, 1.24, "scale"), kf(1.8, 1.15, 1.15, 1.15, "scale")],
                CF: [kf(0.0, 0, 0, 0), kf(1.2, 0, 0, 14), kf(1.8, 0, 0, 10)],
                CI: [kf(0.0, 1.0, 1.0, 1.0, "scale"), kf(1.2, 1.18, 1.18, 1.18, "scale"), kf(1.8, 1.1, 1.1, 1.1, "scale")],
            }),
            clip("core_overload", 2.4, "loop", {
                CF: [kf(0.0, 1.0, 1.0, 1.0, "scale"), kf(0.6, 1.18, 1.18, 1.0, "scale"), kf(1.2, 1.24, 1.24, 1.0, "scale"), kf(2.4, 1.0, 1.0, 1.0, "scale")],
                CE: [kf(0.0, 1.15, 1.15, 1.15, "scale"), kf(0.6, 1.32, 1.32, 1.32, "scale"), kf(1.2, 1.22, 1.22, 1.22, "scale"), kf(1.8, 1.34, 1.34, 1.34, "scale"), kf(2.4, 1.15, 1.15, 1.15, "scale")],
                EC: [kf(0.0, 0, 0, 0, "position"), kf(1.2, 0, 0, -1.6, "position"), kf(2.4, 0, 0, 0, "position")],
            }),
            clip("core_attack_flash", 0.6, "once", {
                CE: [kf(0.0, 1.0, 1.0, 1.0, "scale"), kf(0.18, 1.3, 1.3, 1.3, "scale"), kf(0.6, 1.0, 1.0, 1.0, "scale")],
            }),
            clip("core_stagger", 0.8, "once", {
                CE: [kf(0.0, 1.0, 1.0, 1.0, "scale"), kf(0.25, 0.72, 0.72, 0.72, "scale"), kf(0.8, 1.0, 1.0, 1.0, "scale")],
                CF: [kf(0.0, 0, 0, 0), kf(0.25, 0, 0, -10), kf(0.8, 0, 0, 0)],
            }),
            clip("core_shutdown", 2.5, "hold", {
                CE: [kf(0.0, 1.0, 1.0, 1.0, "scale"), kf(2.5, 0.12, 0.12, 0.12, "scale")],
                CI: [kf(0.0, 1.0, 1.0, 1.0, "scale"), kf(2.5, 0.25, 0.25, 0.25, "scale")],
                CF: [kf(0.0, 1.0, 1.0, 1.0, "scale"), kf(2.5, 0.9, 0.9, 1.0, "scale")],
            }),

            # === IDLE, STANCE, AWAKENING & MOVEMENT CLIPS (8 clips) ===
            clip("idle", 4.0, "loop", {
                B:  [kf(0.0, 0, 0.0, 0, "position"), kf(1.0, 0, 1.8, 0, "position"), kf(2.0, 0, 0.0, 0, "position"), kf(3.0, 0, 0.4, 0, "position"), kf(4.0, 0, 0.0, 0, "position")],
                H:  [kf(0.0, 0, 0, 0), kf(2.0, 2, 3, -2), kf(4.0, 0, 0, 0)],
                CE: [kf(0.0, 1.0, 1.0, 1.0, "scale"), kf(2.0, 1.08, 1.08, 1.08, "scale"), kf(4.0, 1.0, 1.0, 1.0, "scale")],
                UL: [kf(0.0, 0, 0, 0), kf(2.0, 0, 0, -5), kf(4.0, 0, 0, 0)],
                UR: [kf(0.0, 0, 0, 0), kf(2.0, 0, 0, 5), kf(4.0, 0, 0, 0)],
                LL: [kf(0.0, 0, 0, 0), kf(2.0, 0, 0, 4), kf(4.0, 0, 0, 0)],
                LR: [kf(0.0, 0, 0, 0), kf(2.0, 0, 0, -4), kf(4.0, 0, 0, 0)],
                FF: [kf(0.0, 0, 0, 0), kf(2.0, 0, 180, 0), kf(4.0, 0, 360, 0)],
            }),
            clip("guardian_stance", 2.4, "loop", {
                T:   [kf(0.0, 8, 0, 0), kf(1.2, 10, 0, 0), kf(2.4, 8, 0, 0)],
                LUA: [kf(0.0, -32, 0, -14), kf(1.2, -36, 0, -16), kf(2.4, -32, 0, -14)],
                RUA: [kf(0.0, -38, 0, 16), kf(1.2, -42, 0, 18), kf(2.4, -38, 0, 16)],
                LF:  [kf(0.0, -36, 0, 0), kf(2.4, -36, 0, 0)],
                RF:  [kf(0.0, -40, 0, 0), kf(2.4, -40, 0, 0)],
                LFG: [kf(0.0, -32, 0, 0), kf(2.4, -32, 0, 0)],
                RFG: [kf(0.0, -36, 0, 0), kf(2.4, -36, 0, 0)],
                UL:  [kf(0.0, 0, -10, -8), kf(1.2, 0, -12, -10), kf(2.4, 0, -10, -8)],
                UR:  [kf(0.0, 0, 10, 8), kf(1.2, 0, 12, 10), kf(2.4, 0, 10, 8)],
            }),
            clip("awakening", 3.4, "once", {
                B:   [kf(0.0, 0, 0.0, 0, "position"), kf(1.6, 0, 5.5, 0, "position"), kf(3.4, 0, 0.0, 0, "position")],
                H:   [kf(0.0, 20, 0, 0), kf(1.2, 0, 0, 0), kf(2.2, -8, 0, 0), kf(3.4, 0, 0, 0)],
                LA:  [kf(0.0, 0, 0, 6), kf(1.6, 0, 0, -14), kf(3.4, 0, 0, 0)],
                RA:  [kf(0.0, 0, 0, -6), kf(1.6, 0, 0, 14), kf(3.4, 0, 0, 0)],
                UL:  [kf(0.0, 0, 0, 16), kf(1.6, 0, 0, -22), kf(3.4, 0, 0, 0)],
                UR:  [kf(0.0, 0, 0, -16), kf(1.6, 0, 0, 22), kf(3.4, 0, 0, 0)],
                LL:  [kf(0.0, 0, 0, -14), kf(1.6, 0, 0, 20), kf(3.4, 0, 0, 0)],
                LR:  [kf(0.0, 0, 0, 14), kf(1.6, 0, 0, -20), kf(3.4, 0, 0, 0)],
                CE:  [kf(0.0, 0.7, 0.7, 0.7, "scale"), kf(1.8, 1.25, 1.25, 1.25, "scale"), kf(3.4, 1.0, 1.0, 1.0, "scale")],
            }),
            clip("turn_left", 0.8, "once", {
                T:  [kf(0.0, 0, 0, 0), kf(0.4, 0, 18, 0), kf(0.8, 0, 0, 0)],
                H:  [kf(0.0, 0, 0, 0), kf(0.3, 0, 24, 0), kf(0.8, 0, 0, 0)],
                LB: [kf(0.0, 0, 0, 0), kf(0.5, 0, -12, 0), kf(0.8, 0, 0, 0)],
            }),
            clip("turn_right", 0.8, "once", {
                T:  [kf(0.0, 0, 0, 0), kf(0.4, 0, -18, 0), kf(0.8, 0, 0, 0)],
                H:  [kf(0.0, 0, 0, 0), kf(0.3, 0, -24, 0), kf(0.8, 0, 0, 0)],
                LB: [kf(0.0, 0, 0, 0), kf(0.5, 0, 12, 0), kf(0.8, 0, 0, 0)],
            }),
            clip("walk_or_hover", 2.2, "loop", {
                B:  [kf(0.0, 0, 0.5, 0, "position"), kf(1.1, 0, 2.2, 0, "position"), kf(2.2, 0, 0.5, 0, "position")],
                T:  [kf(0.0, 10, 0, 0), kf(1.1, 13, 0, 0), kf(2.2, 10, 0, 0)],
                LB: [kf(0.0, 12, 0, 0), kf(1.1, 16, 0, 0), kf(2.2, 12, 0, 0)],
                UL: [kf(0.0, 8, 0, 0), kf(1.1, 14, 0, -4), kf(2.2, 8, 0, 0)],
                UR: [kf(0.0, 8, 0, 0), kf(1.1, 14, 0, 4), kf(2.2, 8, 0, 0)],
            }),
            clip("approach", 1.8, "loop", {
                B:   [kf(0.0, 0, 1.0, 0, "position"), kf(0.9, 0, 2.8, 0, "position"), kf(1.8, 0, 1.0, 0, "position")],
                T:   [kf(0.0, 18, 0, 0), kf(0.9, 20, 0, 0), kf(1.8, 18, 0, 0)],
                LUA: [kf(0.0, 14, 0, -10), kf(1.8, 14, 0, -10)],
                RUA: [kf(0.0, 14, 0, 10), kf(1.8, 14, 0, 10)],
                LB:  [kf(0.0, 20, 0, 0), kf(1.8, 20, 0, 0)],
            }),
            clip("retreat", 1.8, "loop", {
                B:   [kf(0.0, 0, 1.0, 0, "position"), kf(0.9, 0, 2.4, 0, "position"), kf(1.8, 0, 1.0, 0, "position")],
                T:   [kf(0.0, -10, 0, 0), kf(1.8, -10, 0, 0)],
                LUA: [kf(0.0, -28, 0, -14), kf(1.8, -28, 0, -14)],
                RUA: [kf(0.0, -28, 0, 14), kf(1.8, -28, 0, 14)],
                LB:  [kf(0.0, -14, 0, 0), kf(1.8, -14, 0, 0)],
            }),

            # === ATTACK 01: FLAME CLEAVE (1.5s — Horizontal Right-Arm Sweep) ===
            clip("flame_cleave", 1.5, "once", {
                T:   [kf(0.0, 0, 0, 0), kf(0.45, -8, -28, 0), kf(0.68, -8, -30, 0), kf(0.92, 14, 34, 0), kf(1.5, 0, 0, 0)],
                H:   [kf(0.0, 0, 0, 0), kf(0.5, 4, 18, 0), kf(0.92, 4, -18, 0), kf(1.5, 0, 0, 0)],
                RA:  [kf(0.0, 0, 0, 0), kf(0.45, -20, -24, 30), kf(0.68, -24, -26, 34), kf(0.92, -62, 44, -18), kf(1.5, 0, 0, 0)],
                RUA: [kf(0.0, 0, 0, 0), kf(0.5, -45, -20, 24), kf(0.92, -32, 36, -12), kf(1.5, 0, 0, 0)],
                RF:  [kf(0.0, 0, 0, 0), kf(0.5, -52, 0, 0), kf(0.92, -10, 0, 0), kf(1.5, 0, 0, 0)],
                RH:  [kf(0.0, 0, 0, 0), kf(0.92, 0, 22, -18), kf(1.5, 0, 0, 0)],
                RFG: [kf(0.0, 0, 0, 0), kf(0.45, -48, 0, 0), kf(1.1, -42, 0, 0), kf(1.5, 0, 0, 0)],
                UL:  [kf(0.0, 0, 0, 0), kf(0.55, 12, 0, -10), kf(0.92, 20, 0, 6), kf(1.5, 0, 0, 0)],
                UR:  [kf(0.0, 0, 0, 0), kf(0.55, 12, 0, 10), kf(0.92, 20, 0, -6), kf(1.5, 0, 0, 0)],
                CE:  [kf(0.0, 1.0, 1.0, 1.0, "scale"), kf(0.65, 1.2, 1.2, 1.2, "scale"), kf(1.5, 1.0, 1.0, 1.0, "scale")],
            }),

            # === ATTACK 02: BLAZING SPEAR (Charge 1.4s + Release 0.9s — Left Hand Projectile) ===
            clip("blazing_spear_charge", 1.4, "once", {
                T:   [kf(0.0, 0, 0, 0), kf(0.5, 8, -12, 0), kf(1.4, 6, 8, 0)],
                H:   [kf(0.0, 0, 0, 0), kf(1.4, 2, -6, 0)],
                LUA: [kf(0.0, 0, 0, 0), kf(0.45, -52, -26, 8), kf(1.0, -76, -8, -8), kf(1.4, -84, 0, -6)],
                LF:  [kf(0.0, 0, 0, 0), kf(0.45, -44, 0, 0), kf(1.4, -14, 0, 0)],
                LH:  [kf(0.0, 0, 0, 0), kf(1.0, 18, 0, -10), kf(1.4, 22, 0, -12)],
                LFG: [kf(0.0, 0, 0, 0), kf(1.0, 14, 0, 0), kf(1.4, 16, 0, 0)],
                UL:  [kf(0.0, 0, 0, 0), kf(0.6, 0, 0, 12), kf(1.4, 0, 0, 6)],
                UR:  [kf(0.0, 0, 0, 0), kf(0.6, 0, 0, -12), kf(1.4, 0, 0, -6)],
                CE:  [kf(0.0, 1.0, 1.0, 1.0, "scale"), kf(0.9, 1.24, 1.24, 1.24, "scale"), kf(1.4, 1.2, 1.2, 1.2, "scale")],
            }),
            clip("blazing_spear_release", 0.9, "once", {
                T:   [kf(0.0, 6, 8, 0), kf(0.22, 12, -14, 0), kf(0.9, 0, 0, 0)],
                LA:  [kf(0.0, 0, 0, 0), kf(0.22, -16, 12, -8), kf(0.9, 0, 0, 0)],
                LUA: [kf(0.0, -84, 0, -6), kf(0.22, -96, 6, -4), kf(0.48, -62, 0, -8), kf(0.9, 0, 0, 0)],
                LF:  [kf(0.0, -14, 0, 0), kf(0.22, -4, 0, 0), kf(0.9, 0, 0, 0)],
                LH:  [kf(0.0, 22, 0, -12), kf(0.22, 26, 0, 0), kf(0.9, 0, 0, 0)],
                CE:  [kf(0.0, 1.2, 1.2, 1.2, "scale"), kf(0.25, 1.3, 1.3, 1.3, "scale"), kf(0.9, 1.0, 1.0, 1.0, "scale")],
            }),

            # === ATTACK 03: INFERNO SLAM (Prepare 1.3s + Impact 1.2s — Dual-Arm Ground Smash) ===
            clip("inferno_slam_prepare", 1.3, "once", {
                B:   [kf(0.0, 0, 0.0, 0, "position"), kf(1.0, 0, 5.0, 0, "position"), kf(1.3, 0, 5.5, 0, "position")],
                T:   [kf(0.0, 0, 0, 0), kf(1.0, -18, 0, 0), kf(1.3, -20, 0, 0)],
                LUA: [kf(0.0, 0, 0, 0), kf(1.0, -148, 0, -16), kf(1.3, -152, 0, -18)],
                RUA: [kf(0.0, 0, 0, 0), kf(1.0, -148, 0, 16), kf(1.3, -152, 0, 18)],
                LF:  [kf(0.0, 0, 0, 0), kf(1.0, -28, 0, 0), kf(1.3, -24, 0, 0)],
                RF:  [kf(0.0, 0, 0, 0), kf(1.0, -28, 0, 0), kf(1.3, -24, 0, 0)],
                LFG: [kf(0.0, 0, 0, 0), kf(1.1, 18, 0, 0), kf(1.3, 18, 0, 0)],
                RFG: [kf(0.0, 0, 0, 0), kf(1.1, 18, 0, 0), kf(1.3, 18, 0, 0)],
                UL:  [kf(0.0, 0, 0, 0), kf(1.1, -18, 0, -16), kf(1.3, -20, 0, -18)],
                UR:  [kf(0.0, 0, 0, 0), kf(1.1, -18, 0, 16), kf(1.3, -20, 0, 18)],
                CE:  [kf(0.0, 1.0, 1.0, 1.0, "scale"), kf(1.3, 1.26, 1.26, 1.26, "scale")],
            }),
            clip("inferno_slam_impact", 1.2, "once", {
                B:   [kf(0.0, 0, 5.5, 0, "position"), kf(0.24, 0, 0.0, 0, "position"), kf(1.2, 0, 0.0, 0, "position")],
                T:   [kf(0.0, -20, 0, 0), kf(0.24, 34, 0, 0), kf(0.6, 32, 0, 0), kf(1.2, 0, 0, 0)],
                LUA: [kf(0.0, -152, 0, -18), kf(0.24, -46, 0, -10), kf(0.6, -42, 0, -10), kf(1.2, 0, 0, 0)],
                RUA: [kf(0.0, -152, 0, 18), kf(0.24, -46, 0, 10), kf(0.6, -42, 0, 10), kf(1.2, 0, 0, 0)],
                LF:  [kf(0.0, -24, 0, 0), kf(0.24, -12, 0, 0), kf(1.2, 0, 0, 0)],
                RF:  [kf(0.0, -24, 0, 0), kf(0.24, -12, 0, 0), kf(1.2, 0, 0, 0)],
                UL:  [kf(0.0, -20, 0, -18), kf(0.26, 26, 0, 10), kf(1.2, 0, 0, 0)],
                UR:  [kf(0.0, -20, 0, 18), kf(0.26, 26, 0, -10), kf(1.2, 0, 0, 0)],
                LL:  [kf(0.0, 0, 0, 0), kf(0.26, 22, 0, -12), kf(1.2, 0, 0, 0)],
                LR:  [kf(0.0, 0, 0, 0), kf(0.26, 22, 0, 12), kf(1.2, 0, 0, 0)],
            }),

            # === ATTACK 04: RING OF CINDERS (Charge 1.6s + Release 1.2s — 4-Appendage Radial Ring) ===
            clip("ring_of_cinders_charge", 1.6, "once", {
                T:   [kf(0.0, 0, 0, 0), kf(0.8, -6, 0, 0), kf(1.6, -6, 0, 0)],
                LA:  [kf(0.0, 0, 0, 0), kf(1.2, 0, 0, -34), kf(1.6, 0, 0, -38)],
                RA:  [kf(0.0, 0, 0, 0), kf(1.2, 0, 0, 34), kf(1.6, 0, 0, 38)],
                UL:  [kf(0.0, 0, 0, 0), kf(1.2, 0, -12, -26), kf(1.6, 0, -14, -28)],
                ULT: [kf(0.0, 0, 0, 0), kf(1.2, 0, 0, -14), kf(1.6, 0, 0, -18)],
                UR:  [kf(0.0, 0, 0, 0), kf(1.2, 0, 12, 26), kf(1.6, 0, 14, 28)],
                URT: [kf(0.0, 0, 0, 0), kf(1.2, 0, 0, 14), kf(1.6, 0, 0, 18)],
                LL:  [kf(0.0, 0, 0, 0), kf(1.2, 0, -10, 22), kf(1.6, 0, -12, 26)],
                LLT: [kf(0.0, 0, 0, 0), kf(1.2, 0, 0, 14), kf(1.6, 0, 0, 16)],
                LR:  [kf(0.0, 0, 0, 0), kf(1.2, 0, 10, -22), kf(1.6, 0, 12, -26)],
                LRT: [kf(0.0, 0, 0, 0), kf(1.2, 0, 0, -14), kf(1.6, 0, 0, -16)],
                CE:  [kf(0.0, 1.0, 1.0, 1.0, "scale"), kf(1.6, 1.24, 1.24, 1.24, "scale")],
            }),
            clip("ring_of_cinders_release", 1.2, "once", {
                UL:  [kf(0.0, 0, -14, -28), kf(0.24, 0, 10, -40), kf(1.2, 0, 0, 0)],
                ULT: [kf(0.0, 0, 0, -18), kf(0.24, 0, 0, -26), kf(1.2, 0, 0, 0)],
                UR:  [kf(0.0, 0, 14, 28), kf(0.24, 0, -10, 40), kf(1.2, 0, 0, 0)],
                URT: [kf(0.0, 0, 0, 18), kf(0.24, 0, 0, 26), kf(1.2, 0, 0, 0)],
                LL:  [kf(0.0, 0, -12, 26), kf(0.24, 0, 10, 36), kf(1.2, 0, 0, 0)],
                LLT: [kf(0.0, 0, 0, 16), kf(0.24, 0, 0, 24), kf(1.2, 0, 0, 0)],
                LR:  [kf(0.0, 0, 12, -26), kf(0.24, 0, -10, -36), kf(1.2, 0, 0, 0)],
                LRT: [kf(0.0, 0, 0, -16), kf(0.24, 0, 0, -24), kf(1.2, 0, 0, 0)],
                LA:  [kf(0.0, 0, 0, -38), kf(0.25, 0, 0, -48), kf(1.2, 0, 0, 0)],
                RA:  [kf(0.0, 0, 0, 38), kf(0.25, 0, 0, 48), kf(1.2, 0, 0, 0)],
                CE:  [kf(0.0, 1.24, 1.24, 1.24, "scale"), kf(0.25, 1.32, 1.32, 1.32, "scale"), kf(1.2, 1.0, 1.0, 1.0, "scale")],
            }),

            # === ATTACK 05: ETERNAL INFERNO ULTIMATE (Charge 2.6s + Cast 3.2s) ===
            clip("eternal_inferno_charge", 2.6, "once", {
                H:   [kf(0.0, 0, 0, 0), kf(0.9, 22, 0, 0), kf(1.6, 20, 3, -3), kf(2.1, 18, -3, 3), kf(2.6, 12, 0, 0)],
                LUA: [kf(0.0, 0, 0, 0), kf(1.0, -56, -24, 14), kf(2.6, -62, -28, 16)],
                RUA: [kf(0.0, 0, 0, 0), kf(1.0, -56, 24, -14), kf(2.6, -62, 28, -16)],
                LF:  [kf(0.0, 0, 0, 0), kf(1.0, -48, 0, 0), kf(2.6, -54, 0, 0)],
                RF:  [kf(0.0, 0, 0, 0), kf(1.0, -48, 0, 0), kf(2.6, -54, 0, 0)],
                UL:  [kf(0.0, 0, 0, 0), kf(1.2, 0, 0, 20), kf(2.6, 0, 0, 16)],
                UR:  [kf(0.0, 0, 0, 0), kf(1.2, 0, 0, -20), kf(2.6, 0, 0, -16)],
                CF:  [kf(0.0, 1.0, 1.0, 1.0, "scale"), kf(1.4, 1.12, 1.12, 1.0, "scale"), kf(2.6, 1.26, 1.26, 1.0, "scale")],
                CE:  [kf(0.0, 1.0, 1.0, 1.0, "scale"), kf(2.6, 1.38, 1.38, 1.38, "scale")],
                EC:  [kf(0.0, 0, 0, 0, "position"), kf(2.6, 0, 0, -1.8, "position")],
            }),
            clip("eternal_inferno_cast", 3.2, "once", {
                B:   [kf(0.0, 0, 0.0, 0, "position"), kf(0.7, 0, 7.5, 0, "position"), kf(2.2, 0, 7.5, 0, "position"), kf(3.2, 0, 0.0, 0, "position")],
                H:   [kf(0.0, 12, 0, 0), kf(0.7, -24, 0, 0), kf(2.2, -26, 0, 0), kf(3.2, 8, 0, 0)],
                T:   [kf(0.0, 0, 0, 0), kf(0.7, -14, 0, 0), kf(2.2, -14, 0, 0), kf(3.2, 8, 0, 0)],
                LUA: [kf(0.0, -62, -28, 16), kf(0.7, -124, 0, -34), kf(2.2, -130, 0, -38), kf(3.2, 0, 0, 0)],
                RUA: [kf(0.0, -62, 28, -16), kf(0.7, -124, 0, 34), kf(2.2, -130, 0, 38), kf(3.2, 0, 0, 0)],
                UL:  [kf(0.0, 0, 0, 16), kf(0.7, -10, 0, -38), kf(2.2, -12, 0, -42), kf(3.2, 0, 0, 0)],
                ULT: [kf(0.0, 0, 0, 0), kf(0.8, 0, 0, -24), kf(2.2, 0, 0, -24), kf(3.2, 0, 0, 0)],
                UR:  [kf(0.0, 0, 0, -16), kf(0.7, -10, 0, 38), kf(2.2, -12, 0, 42), kf(3.2, 0, 0, 0)],
                URT: [kf(0.0, 0, 0, 0), kf(0.8, 0, 0, 24), kf(2.2, 0, 0, 24), kf(3.2, 0, 0, 0)],
                LL:  [kf(0.0, 0, 0, 0), kf(0.7, 0, 0, 32), kf(2.2, 0, 0, 36), kf(3.2, 0, 0, 0)],
                LR:  [kf(0.0, 0, 0, 0), kf(0.7, 0, 0, -32), kf(2.2, 0, 0, -36), kf(3.2, 0, 0, 0)],
                CF:  [kf(0.0, 1.26, 1.26, 1.0, "scale"), kf(2.2, 1.26, 1.26, 1.0, "scale"), kf(3.2, 1.0, 1.0, 1.0, "scale")],
                CE:  [kf(0.0, 1.38, 1.38, 1.38, "scale"), kf(1.5, 1.44, 1.44, 1.44, "scale"), kf(3.2, 0.92, 0.92, 0.92, "scale")],
            }),

            # === REACTIONS, BLESSING, DEFEAT & DORMANT (5 clips) ===
            clip("stagger", 0.75, "once", {
                T:  [kf(0.0, 0, 0, 0), kf(0.22, -16, 0, 6), kf(0.75, 0, 0, 0)],
                H:  [kf(0.0, 0, 0, 0), kf(0.22, -18, 0, -8), kf(0.75, 0, 0, 0)],
                CE: [kf(0.0, 1.0, 1.0, 1.0, "scale"), kf(0.25, 0.78, 0.78, 0.78, "scale"), kf(0.75, 1.0, 1.0, 1.0, "scale")],
            }),
            clip("heavy_stagger", 1.1, "once", {
                T:   [kf(0.0, 0, 0, 0), kf(0.3, -26, 10, 8), kf(0.7, -20, 6, 4), kf(1.1, 0, 0, 0)],
                H:   [kf(0.0, 0, 0, 0), kf(0.3, -24, -12, -10), kf(1.1, 0, 0, 0)],
                LUA: [kf(0.0, 0, 0, 0), kf(0.3, -20, 0, -24), kf(1.1, 0, 0, 0)],
                RUA: [kf(0.0, 0, 0, 0), kf(0.3, -20, 0, 24), kf(1.1, 0, 0, 0)],
                UL:  [kf(0.0, 0, 0, 0), kf(0.35, 18, 0, 14), kf(1.1, 0, 0, 0)],
                UR:  [kf(0.0, 0, 0, 0), kf(0.35, 18, 0, -14), kf(1.1, 0, 0, 0)],
            }),
            clip("elemental_blessing", 3.5, "once", {
                LUA: [kf(0.0, 0, 0, 0), kf(1.2, -68, 0, -14), kf(2.4, -68, 0, -16), kf(3.5, 0, 0, 0)],
                RUA: [kf(0.0, 0, 0, 0), kf(1.2, -68, 0, 14), kf(2.4, -68, 0, 16), kf(3.5, 0, 0, 0)],
                LH:  [kf(0.0, 0, 0, 0), kf(1.2, 16, 0, -10), kf(3.5, 0, 0, 0)],
                RH:  [kf(0.0, 0, 0, 0), kf(1.2, 16, 0, 10), kf(3.5, 0, 0, 0)],
                UL:  [kf(0.0, 0, 0, 0), kf(1.5, 0, 0, -24), kf(3.5, 0, 0, 0)],
                UR:  [kf(0.0, 0, 0, 0), kf(1.5, 0, 0, 24), kf(3.5, 0, 0, 0)],
                CE:  [kf(0.0, 1.0, 1.0, 1.0, "scale"), kf(1.75, 1.24, 1.24, 1.24, "scale"), kf(3.5, 1.0, 1.0, 1.0, "scale")],
            }),
            clip("defeat", 3.8, "hold", {
                T:   [kf(0.0, 0, 0, 0), kf(1.6, 22, 0, 0), kf(3.8, 36, 0, 0)],
                H:   [kf(0.0, 0, 0, 0), kf(1.8, 30, 0, 0), kf(3.8, 42, 0, 0)],
                LUA: [kf(0.0, 0, 0, 0), kf(3.8, 20, 0, 6)],
                RUA: [kf(0.0, 0, 0, 0), kf(3.8, 20, 0, -6)],
                UL:  [kf(0.0, 0, 0, 0), kf(3.8, 24, 0, 32)],
                UR:  [kf(0.0, 0, 0, 0), kf(3.8, 24, 0, -32)],
                LL:  [kf(0.0, 0, 0, 0), kf(3.8, 20, 0, -26)],
                LR:  [kf(0.0, 0, 0, 0), kf(3.8, 20, 0, 26)],
                CE:  [kf(0.0, 1.0, 1.0, 1.0, "scale"), kf(3.8, 0.08, 0.08, 0.08, "scale")],
                CI:  [kf(0.0, 1.0, 1.0, 1.0, "scale"), kf(3.8, 0.2, 0.2, 0.2, "scale")],
            }),
            clip("dormant", 5.0, "loop", {
                H:   [kf(0.0, 22, 0, 0), kf(2.5, 24, 0, 0), kf(5.0, 22, 0, 0)],
                LUA: [kf(0.0, 0, 0, 4), kf(5.0, 0, 0, 4)],
                RUA: [kf(0.0, 0, 0, -4), kf(5.0, 0, 0, -4)],
                UL:  [kf(0.0, 0, 0, 24), kf(5.0, 0, 0, 24)],
                UR:  [kf(0.0, 0, 0, -24), kf(5.0, 0, 0, -24)],
                LL:  [kf(0.0, 0, 0, -20), kf(5.0, 0, 0, -20)],
                LR:  [kf(0.0, 0, 0, 20), kf(5.0, 0, 0, 20)],
                CE:  [kf(0.0, 0.72, 0.72, 0.72, "scale"), kf(2.5, 0.78, 0.78, 0.78, "scale"), kf(5.0, 0.72, 0.72, 0.72, "scale")],
                FF:  [kf(0.0, 0, 0, 0), kf(5.0, 0, 90, 0)],
            }),
        ]

    # ------------------------------------------------------------------
    # Exporters (.bbmodel, .geo.json, .animation.json, MC 26.3 RP)
    # ------------------------------------------------------------------
    def _build_outliner_tree(self) -> list[dict[str, Any]]:
        cubes_by_path: dict[tuple[str, ...], list[str]] = {}
        for c in self.cubes:
            cubes_by_path.setdefault(c.path, []).append(c.uid)

        children_map: dict[tuple[str, ...], list[tuple[str, ...]]] = {}
        for p in self.group_pivots:
            if len(p) > 1:
                children_map.setdefault(p[:-1], []).append(p)

        def build_node(path: tuple[str, ...]) -> dict[str, Any]:
            kids: list[Any] = list(cubes_by_path.get(path, []))
            for cp in children_map.get(path, []):
                kids.append(build_node(cp))
            return {
                "name": path[-1],
                "origin": list(self.group_pivots[path]),
                "color": 0,
                "uuid": self.group_uuids[path],
                "export": True,
                "mirror_uv": False,
                "isOpen": True,
                "locked": False,
                "visibility": True,
                "autouv": 0,
                "children": kids,
            }

        return [build_node(("root",))]

    def export_bbmodel(self, out_path: Path) -> None:
        buf_a = io.BytesIO()
        self.atlas.save(buf_a, format="PNG")
        b64_a = base64.b64encode(buf_a.getvalue()).decode("ascii")

        elements = []
        for c in self.cubes:
            faces = {}
            for fn in ("north", "south", "east", "west", "up", "down"):
                faces[fn] = {"uv": self._face_uv(c, fn), "texture": 0}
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

        bb = {
            "meta": {"format_version": "4.10", "model_format": "bedrock", "box_uv": False},
            "name": "flame_sentinel",
            "model_identifier": "geometry.flame_sentinel",
            "visible_box": [4.0, 5.5, 0.0],
            "resolution": {"width": ATLAS_SZ, "height": ATLAS_SZ},
            "elements": elements,
            "outliner": self._build_outliner_tree(),
            "textures": [
                {
                    "path": "flame_sentinel.png",
                    "name": "flame_sentinel.png",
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
                    "source": f"data:image/png;base64,{b64_a}",
                }
            ],
            "animations": self.build_animations(),
        }
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(bb, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    def export_bedrock_geo_and_anim(self, geo_path: Path, anim_path: Path) -> None:
        cubes_by_path: dict[tuple[str, ...], list[Cube]] = {}
        for c in self.cubes:
            cubes_by_path.setdefault(c.path, []).append(c)

        bones = []
        for path, piv in self.group_pivots.items():
            bone: dict[str, Any] = {
                "name": path[-1],
                "pivot": [round(piv[0], 3), round(piv[1], 3), round(piv[2], 3)],
            }
            if len(path) > 1:
                bone["parent"] = path[-2]
            bcubes = []
            for c in cubes_by_path.get(path, []):
                size = [round(c.to[i] - c.frm[i], 3) for i in range(3)]
                uv_map = {}
                for fn in ("north", "south", "east", "west", "up", "down"):
                    x0, y0, x1, y1 = self._face_uv(c, fn)
                    uv_map[fn] = {"uv": [x0, y0], "uv_size": [x1 - x0, y1 - y0]}
                entry: dict[str, Any] = {
                    "origin": [round(c.frm[0], 3), round(c.frm[1], 3), round(c.frm[2], 3)],
                    "size": size,
                    "uv": uv_map,
                }
                if any(abs(r) > 1e-4 for r in c.rot):
                    entry["pivot"] = [round(v, 3) for v in (c.origin or piv)]
                    entry["rotation"] = [round(-c.rot[0], 2), round(-c.rot[1], 2), round(c.rot[2], 2)]
                bcubes.append(entry)
            if bcubes:
                bone["cubes"] = bcubes
            bones.append(bone)

        geo = {
            "format_version": "1.12.0",
            "minecraft:geometry": [
                {
                    "description": {
                        "identifier": "geometry.flame_sentinel",
                        "texture_width": ATLAS_SZ,
                        "texture_height": ATLAS_SZ,
                        "visible_bounds_width": 4.0,
                        "visible_bounds_height": 5.5,
                        "visible_bounds_offset": [0, 2.75, 0],
                    },
                    "bones": bones,
                }
            ],
        }
        geo_path.write_text(json.dumps(geo, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

        anim_out: dict[str, Any] = {}
        for clip_obj in self.build_animations():
            bone_tracks: dict[str, Any] = {}
            for _gid, tr in clip_obj["animators"].items():
                bname = tr["name"]
                bdata: dict[str, dict[str, list[float]]] = {}
                for k in tr["keyframes"]:
                    ch = k["channel"]
                    dp = k["data_points"][0]
                    bdata.setdefault(ch, {})[str(k["time"])] = [float(dp["x"]), float(dp["y"]), float(dp["z"])]
                bone_tracks[bname] = bdata
            anim_out[f"animation.flame_sentinel.{clip_obj['name']}"] = {
                "loop": True if clip_obj["loop"] == "loop" else ("hold_on_last_frame" if clip_obj["loop"] == "hold" else False),
                "animation_length": clip_obj["length"],
                "bones": bone_tracks,
            }
        anim_path.write_text(
            json.dumps({"format_version": "1.8.0", "animations": anim_out}, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )

    def export_mc26_rp(self) -> None:
        tex_p = RP / "textures" / "entity" / "spirit" / "flame_sentinel.png"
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
        y_base = -12.0

        def xf(pt: tuple[float, float, float]) -> list[float]:
            return [
                round(max(-15.5, min(31.5, 8.0 + (pt[0] - cx) * k)), 3),
                round(max(-15.5, min(31.5, y_base + (pt[1] - cy_min) * k)), 3),
                round(max(-15.5, min(31.5, 8.0 + (pt[2] - cz) * k)), 3),
            ]

        uv_s = 16.0 / ATLAS_SZ
        allowed_angles = (-45.0, -22.5, 0.0, 22.5, 45.0)
        elements = []
        for c in self.cubes:
            faces = {}
            for fn in ("north", "south", "east", "west", "up", "down"):
                faces[fn] = {
                    "uv": [round(v * uv_s, 4) for v in self._face_uv(c, fn)],
                    "texture": "#0",
                }
            el: dict[str, Any] = {
                "from": xf(c.frm),
                "to": xf(c.to),
                "faces": faces,
            }
            rx, ry, rz = c.rot
            mags = [abs(rx), abs(ry), abs(rz)]
            if max(mags) > 1e-4:
                dom = mags.index(max(mags))
                axis = ("x", "y", "z")[dom]
                raw_ang = (rx, ry, rz)[dom]
                snapped = min(allowed_angles, key=lambda a: abs(a - raw_ang))
                if abs(snapped) > 1e-4:
                    el["rotation"] = {
                        "angle": snapped,
                        "axis": axis,
                        "origin": xf(c.origin or (0, 0, 0)),
                    }
            elements.append(el)

        model_p = RP / "models" / "spirit" / "flame_sentinel.json"
        model_p.parent.mkdir(parents=True, exist_ok=True)
        model_p.write_text(json.dumps({
            "credit": "Trip Monogatari Flame Sentinel V4 — Combat Production Kit (256x256 Zero-Shader)",
            "texture_size": [ATLAS_SZ, ATLAS_SZ],
            "textures": {
                "0": f"{NS}:entity/spirit/flame_sentinel",
                "particle": f"{NS}:entity/spirit/flame_sentinel",
            },
            "elements": elements,
            "display": {
                "fixed": {"rotation": [0, 180, 0], "translation": [0, 3.0, 0], "scale": [1.05, 1.05, 1.05]},
                "gui": {"rotation": [18, 145, 0], "translation": [0, -1.5, 0], "scale": [0.38, 0.38, 0.38]},
                "head": {"translation": [0, 8, 0], "scale": [1.0, 1.0, 1.0]},
            },
        }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

        item_p = RP / "items" / "spirit" / "flame_sentinel.json"
        item_p.parent.mkdir(parents=True, exist_ok=True)
        item_p.write_text(json.dumps({
            "model": {"type": "minecraft:model", "model": f"{NS}:spirit/flame_sentinel"}
        }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


# ---------------------------------------------------------------------------
# 4. Z-Buffered Renderer + 10-View Turnaround (Deliverable B) + Combat Hitbox Sheet (Deliverable E)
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


def render_flame_sentinel(
    m: FlameSentinelV3,
    width: int,
    height: int,
    yaw_deg: float,
    pitch_deg: float,
    *,
    focus_y_range: tuple[float, float] | None = None,
    focus_x_center: float = 0.0,
    fixed_scale: float | None = None,
    only_group_prefix: str | None = None,
) -> Image.Image:
    tex_arr = np.array(m.atlas.convert("RGBA"))
    emi_arr = np.array(m.emissive.convert("RGBA"))
    tw, th = ATLAS_SZ, ATLAS_SZ
    shades = {"up": 1.0, "north": 0.98, "east": 0.86, "west": 0.90, "south": 0.84, "down": 0.72}

    quads = []
    for c in m.cubes:
        if only_group_prefix and not any(seg.startswith(only_group_prefix) for seg in c.path):
            continue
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
            reg = m._face_region(c, fname)
            if reg == "transp":
                continue
            pts = np.array([_rot_pt(np.array(v, dtype=float), orig, c.rot) for v in verts])
            pts[:, 2] = -pts[:, 2]
            u0, v0, u1, v1 = m._face_uv(c, fname)
            quads.append((pts, (u0 / tw, v0 / th, u1 / tw, v1 / th), 1.0 if c.is_plane else shades[fname]))

    if not quads:
        return Image.new("RGBA", (width, height), (0, 0, 0, 0))

    yaw, pitch = math.radians(yaw_deg), math.radians(pitch_deg)
    cy, sy, cp, sp = math.cos(yaw), math.sin(yaw), math.cos(pitch), math.sin(pitch)
    R = np.array([[1, 0, 0], [0, cp, -sp], [0, sp, cp]], dtype=float) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]], dtype=float)

    all_pts = np.vstack([q[0] for q in quads])
    if focus_y_range is not None:
        center = np.array([focus_x_center, (focus_y_range[0] + focus_y_range[1]) * 0.5, 0.0])
    else:
        center = np.array([focus_x_center, (all_pts[:, 1].min() + all_pts[:, 1].max()) * 0.5, 0.0])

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
        scale = (height * 0.82) / max(focus_y_range[1] - focus_y_range[0], 10.0)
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
        ty = np.clip((vv * th).astype(np.int32), 0, th - 1)
        tx = np.clip((uu * tw).astype(np.int32), 0, tw - 1)
        samp = tex_arr[ty, tx]
        aok = samp[:, 3] > 128
        if not np.any(aok):
            return
        esamp = emi_arr[ty, tx][aok]
        is_em = esamp[:, 3] > 128
        eff_sh = np.where(is_em, 1.0, sh)[:, None]
        yi, xi = np.where(zm)
        yi, xi = yi[aok] + y0, xi[aok] + x0
        zbuf[yi, xi] = zz[zm][aok]
        cbuf[yi, xi, :3] = np.clip(samp[aok, :3].astype(np.float32) * eff_sh, 0, 255).astype(np.uint8)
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


def save_turnaround(m: FlameSentinelV3, out_path: Path) -> None:
    """Deliverable B: Complete 10-View Orthographic Production Turnaround Sheet (Section 5)."""
    W, H = 1860, 1080
    sheet = Image.new("RGBA", (W, H), (18, 15, 19, 255))
    dr = ImageDraw.Draw(sheet)
    f_h1 = get_font(22, bold=True)
    f_sm = get_font(14, bold=True)
    f_xs = get_font(11)

    dr.text(
        (24, 14),
        f"FLAME SENTINEL — 10-VIEW ORTHOGRAPHIC PRODUCTION SHEET (V4 • {len(m.cubes)} PARTS • 5.5b × 4.0b • 28 ANIMATIONS)",
        fill=C_CORE,
        font=f_h1,
    )
    swatches = ["#28212B", "#40303A", "#5B3A35", "#A83B21", "#F06423", "#FFB52E", "#FFF0A0", "#FF7A24"]
    sx = W - 24 - len(swatches) * 66
    for i, hc in enumerate(swatches):
        x = sx + i * 66
        dr.rounded_rectangle([x, 12, x + 58, 32], radius=4, fill=rgba(hc), outline=C_GOLD, width=1)
        dr.text((x + 2, 36), hc, fill=(235, 220, 196, 255), font=f_xs)

    # Row 1: 5 Full Orthographic Views (Front, Back, Left, Right, Front 3/4)
    row1 = [
        ("1. Front View (0°)", 0.0, 0.0),
        ("2. Back View (180°)", 180.0, 0.0),
        ("3. Left Side (90°)", 90.0, 0.0),
        ("4. Right Side (-90°)", -90.0, 0.0),
        ("5. Front Three-Quarter", -28.0, 10.0),
    ]
    cw, ch1, gap = 352, 540, 14
    for i, (label, yaw, pitch) in enumerate(row1):
        x0 = 20 + i * (cw + gap)
        y0 = 66
        dr.rounded_rectangle([x0, y0, x0 + cw, y0 + ch1], radius=12, fill=(28, 23, 28, 255), outline=(185, 92, 34, 255), width=2)
        # Subtle 1-block reference horizontal lines
        for b in range(6):
            gy = int(y0 + ch1 - 48 - b * 82)
            if gy > y0 + 16:
                dr.line([(x0 + 8, gy), (x0 + cw - 8, gy)], fill=(44, 36, 44, 255), width=1)
                if i == 0:
                    dr.text((x0 + 10, gy - 12), f"{b}.0b", fill=(150, 130, 120, 255), font=f_xs)
        ren = render_flame_sentinel(m, cw - 16, ch1 - 48, yaw, pitch)
        sheet.alpha_composite(ren, (x0 + 8, y0 + 6))
        dr.text((x0 + 14, y0 + ch1 - 30), label, fill=C_CORE, font=f_sm)

    # Row 2: 5 Detail Close-ups (Head, Core, Arm/Hand, 4 Appendages, Lower Fire Body)
    row2 = [
        ("6. Head & Mask Close-up", -14.0, 4.0, (64.0, 89.0), 0.0, None),
        ("7. Eternal Flame Core", -10.0, 2.0, (46.0, 62.0), 0.0, None),
        ("8. Right Arm & Hand Detail", -22.0, 4.0, (20.0, 62.0), -14.5, "right_arm"),
        ("9. Four Back Appendages", 180.0, 0.0, (28.0, 86.0), 0.0, "back_appendages"),
        ("10. Lower Fire Body Detail", -18.0, 6.0, (0.0, 40.0), 0.0, "lower_fire_body"),
    ]
    ch2 = 436
    for i, (label, yaw, pitch, fy, fx, pref) in enumerate(row2):
        x0 = 20 + i * (cw + gap)
        y0 = 624
        dr.rounded_rectangle([x0, y0, x0 + cw, y0 + ch2], radius=12, fill=(28, 23, 28, 255), outline=(185, 92, 34, 255), width=2)
        ren = render_flame_sentinel(m, cw - 16, ch2 - 46, yaw, pitch, focus_y_range=fy, focus_x_center=fx, only_group_prefix=pref)
        sheet.alpha_composite(ren, (x0 + 8, y0 + 6))
        dr.text((x0 + 14, y0 + ch2 - 28), label, fill=C_CORE, font=f_sm)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    sheet.convert("RGB").save(out_path)


def save_combat_hitbox_sheet(m: FlameSentinelV3, out_path: Path) -> None:
    """Deliverable E: 5-Attack Combat Hitbox & Telegraph Reference Sheet (Section 10)."""
    W, H = 1900, 820
    img = Image.new("RGBA", (W, H), (16, 14, 18, 255))
    dr = ImageDraw.Draw(img)
    f_h1 = get_font(22, bold=True)
    f_h2 = get_font(16, bold=True)
    f_sm = get_font(13, bold=True)
    f_xs = get_font(12)

    dr.text(
        (24, 14),
        "FLAME SENTINEL — COMBAT HITBOX, TELEGRAPH & MOVESET REFERENCE SHEET (5 SIGNATURE ATTACKS • DATAPACK 26.3)",
        fill=C_CORE,
        font=f_h1,
    )
    # Legend
    dr.rounded_rectangle([W - 560, 12, W - 400, 36], radius=4, fill=(255, 196, 46, 70), outline=C_GOLD, width=2)
    dr.text((W - 550, 17), "Telegraph Warning", fill=C_CORE, font=f_xs)
    dr.rounded_rectangle([W - 386, 12, W - 210, 36], radius=4, fill=(240, 80, 28, 120), outline=C_FIRE, width=2)
    dr.text((W - 376, 17), "Active Hitbox Zone", fill=(255, 235, 220, 255), font=f_xs)
    dr.rounded_rectangle([W - 196, 12, W - 24, 36], radius=4, fill=(80, 200, 130, 80), outline=(90, 230, 145, 255), width=2)
    dr.text((W - 186, 17), "Safe Dodge Window", fill=(200, 255, 220, 255), font=f_xs)

    mini_front = render_flame_sentinel(m, 140, 190, -18.0, 8.0)

    attacks = [
        ("01. FLAME CLEAVE", "Close Horizontal Slash", "Prep 0.8s (16t) | Exec 0.3s | Rec 0.5s", "Arc 130° • Range 4.8b • Origin: Right Hand", "cleave"),
        ("02. BLAZING SPEAR", "Ranged Fire Projectile", "Charge 1.0s (20t) | Launch | Rec 0.5s", "Width 1.6b • Range 16b • Origin: Left Hand", "spear"),
        ("03. INFERNO SLAM", "Heavy Ground Impact", "Prep 1.2s (24t) | Slam | Rec 0.8s", "Circle r=5.2b • Low Height • Jump/Back Dodge", "slam"),
        ("04. RING OF CINDERS", "4-Node Expanding Ring", "Charge 1.1s (22t) | 3 Pulses | Rec 0.7s", "Annulus r=3.0→9.2b • Safe Center (<2.8b)", "ring"),
        ("05. ETERNAL INFERNO", "Ultimate Meteor Barrage", "Overload 1.7s (34t) | 4 Meteors | Collapse", "4x Impact Zones r=2.8b • Telegraphed Arena", "ultimate"),
    ]

    cw, ch, gap = 358, 728, 16
    for idx, (title, sub, timing, specs, kind) in enumerate(attacks):
        x0 = 20 + idx * (cw + gap)
        y0 = 66
        dr.rounded_rectangle([x0, y0, x0 + cw, y0 + ch], radius=12, fill=(26, 22, 28, 255), outline=(196, 98, 36, 255), width=2)
        dr.text((x0 + 14, y0 + 12), title, fill=C_GOLD, font=f_h2)
        dr.text((x0 + 14, y0 + 34), sub, fill=(215, 195, 185, 255), font=f_xs)

        # Top-down Arena Grid (280x280)
        gx0, gy0, gsz = x0 + 39, y0 + 64, 280
        cx, cy = gx0 + gsz // 2, gy0 + gsz // 2
        dr.rounded_rectangle([gx0, gy0, gx0 + gsz, gy0 + gsz], radius=8, fill=(20, 18, 22, 255), outline=(72, 60, 68, 255), width=1)
        for step in range(-4, 5):
            px = cx + step * 28
            py = cy + step * 28
            dr.line([(px, gy0), (px, gy0 + gsz)], fill=(34, 30, 36, 255), width=1)
            dr.line([(gx0, py), (gx0 + gsz, py)], fill=(34, 30, 36, 255), width=1)

        # Draw attack-specific Hitbox & Telegraph geometry on Top-Down overlay
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        odr = ImageDraw.Draw(ov)
        if kind == "cleave":
            r_px = 96
            odr.pieslice([cx - r_px, cy - r_px, cx + r_px, cy + r_px], 205, 335, fill=(240, 96, 32, 130), outline=C_FIRE, width=3)
            odr.arc([cx - r_px - 10, cy - r_px - 10, cx + r_px + 10, cy + r_px + 10], 205, 335, fill=C_GOLD, width=2)
            # Safe zone behind guardian
            odr.pieslice([cx - 64, cy - 64, cx + 64, cy + 64], 45, 135, fill=(70, 210, 130, 70), outline=(90, 230, 145, 220), width=2)
        elif kind == "spear":
            odr.rectangle([cx - 22, gy0 + 14, cx + 22, cy - 10], fill=(255, 186, 46, 75), outline=C_GOLD, width=2)
            odr.polygon([(cx, gy0 + 8), (cx - 14, gy0 + 44), (cx - 7, gy0 + 44), (cx - 7, cy - 14), (cx + 7, cy - 14), (cx + 7, gy0 + 44), (cx + 14, gy0 + 44)], fill=(245, 100, 30, 175), outline=C_CORE)
            odr.text((cx + 30, gy0 + 40), "Dodge\nLeft/Right", fill=(160, 250, 190, 255), font=f_xs)
        elif kind == "slam":
            r_px = 104
            odr.ellipse([cx - r_px, cy - r_px, cx + r_px, cy + r_px], fill=(240, 84, 28, 115), outline=C_FIRE, width=3)
            odr.ellipse([cx - r_px - 10, cy - r_px - 10, cx + r_px + 10, cy + r_px + 10], outline=C_GOLD, width=2)
            odr.text((gx0 + 12, gy0 + 10), "Safe >5.5b or Jump", fill=(160, 250, 190, 255), font=f_xs)
        elif kind == "ring":
            for r_out, r_in, col in ((126, 98, (240, 96, 32, 95)), (92, 66, (255, 138, 36, 130))):
                odr.ellipse([cx - r_out, cy - r_out, cx + r_out, cy + r_out], fill=col, outline=C_FIRE, width=2)
                odr.ellipse([cx - r_in, cy - r_in, cx + r_in, cy + r_in], fill=(20, 18, 22, 235), outline=C_GOLD, width=2)
            # Safe core pocket
            odr.ellipse([cx - 46, cy - 46, cx + 46, cy + 46], fill=(70, 210, 130, 75), outline=(90, 230, 145, 220), width=2)
            for dx, dy in ((-56, -56), (56, -56), (-56, 56), (56, 56)):
                odr.ellipse([cx + dx - 8, cy + dy - 8, cx + dx + 8, cy + dy + 8], fill=C_CORE, outline=C_FIRE, width=2)
        else:
            # 4 Meteor Impact Zones
            for dx, dy in ((-68, -64), (72, -52), (-54, 68), (64, 64)):
                odr.ellipse([cx + dx - 38, cy + dy - 38, cx + dx + 38, cy + dy + 38], fill=(240, 76, 26, 125), outline=C_GOLD, width=2)
                odr.ellipse([cx + dx - 14, cy + dy - 14, cx + dx + 14, cy + dy + 14], fill=C_CORE)
            odr.ellipse([cx - 32, cy - 32, cx + 32, cy + 32], fill=(255, 196, 46, 95), outline=C_CORE, width=2)

        # Guardian center marker + facing arrow (-Z up)
        odr.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=C_OBS, outline=C_CORE, width=2)
        odr.polygon([(cx, cy - 22), (cx - 7, cy - 10), (cx + 7, cy - 10)], fill=C_CORE)
        img.alpha_composite(ov)

        # Guardian 3D silhouette preview + structured specs box
        img.alpha_composite(mini_front, (x0 + 18, y0 + 360))
        tx = x0 + 162
        dr.text((tx, y0 + 368), "ANIMATION CLIPS:", fill=C_GOLD, font=f_xs)
        clip_map = {
            "cleave":   "• flame_cleave\n• core_attack_flash",
            "spear":    "• blazing_spear_charge\n• blazing_spear_release",
            "slam":     "• inferno_slam_prepare\n• inferno_slam_impact",
            "ring":     "• ring_of_cinders_charge\n• ring_of_cinders_release",
            "ultimate": "• eternal_inferno_charge\n• eternal_inferno_cast\n• core_overload",
        }
        dr.text((tx, y0 + 388), clip_map[kind], fill=(235, 224, 210, 255), font=f_xs)
        dr.text((tx, y0 + 448), "KEY PIVOTS:", fill=C_GOLD, font=f_xs)
        piv_map = {
            "cleave":   "right_arm, right_elbow,\ntorso, back_appendages",
            "spear":    "left_arm, left_hand,\nprojectile_reference",
            "slam":     "left/right_arm, torso,\nground_impact_ref",
            "ring":     "4x back_appendages +\n4x appendage tips",
            "ultimate": "core_frame, core_energy,\nlower_fire_body, 4x wings",
        }
        dr.text((tx, y0 + 468), piv_map[kind], fill=(210, 200, 195, 255), font=f_xs)

        dr.rounded_rectangle([x0 + 14, y0 + 572, x0 + cw - 14, y0 + ch - 14], radius=8, fill=(20, 17, 22, 255), outline=(92, 68, 62, 255), width=1)
        dr.text((x0 + 24, y0 + 584), timing, fill=C_CORE, font=f_sm)
        dr.text((x0 + 24, y0 + 610), specs, fill=(232, 218, 204, 255), font=f_xs)
        vfx_map = {
            "cleave":   "VFX: Flame Slash Arc + Ember Trail + Lava Sparks",
            "spear":    "VFX: Core Charge + Golden Spear Marker + Burst",
            "slam":     "VFX: Ground Warning Circle + Shockwave Ring",
            "ring":     "VFX: 4 Corner Nodes + 3-Step Annular Fire Ring",
            "ultimate": "VFX: Core Overload + 4 Sky Pillars + Meteors",
        }
        dr.text((x0 + 24, y0 + 636), vfx_map[kind], fill=(255, 165, 92, 255), font=f_xs)
        dr.text((x0 + 24, y0 + 662), "Datapack: spirit_realm/trials/flame_sentinel/", fill=(155, 185, 210, 255), font=f_xs)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(out_path)


def main() -> FlameSentinelV3:
    m = FlameSentinelV3()
    DELIV.mkdir(parents=True, exist_ok=True)
    m.export_bbmodel(DELIV / "flame_sentinel.bbmodel")
    m.atlas.save(DELIV / "flame_sentinel.png")
    m.emissive.save(DELIV / "flame_sentinel_e.png")
    m.uv_preview.save(DELIV / "flame_sentinel_uv.png")
    save_turnaround(m, DELIV / "flame_sentinel_turnaround.png")
    save_combat_hitbox_sheet(m, DELIV / "flame_sentinel_combat_hitbox_sheet.png")
    m.export_bedrock_geo_and_anim(
        DELIV / "flame_sentinel.geo.json",
        DELIV / "flame_sentinel.animation.json",
    )
    m.export_mc26_rp()
    print(
        f"[OK] Flame Sentinel V4 Combat Production Kit built: {len(m.cubes)} parts | {len(m.group_pivots)} bones | "
        f"{len(m.build_animations())} animations | 10-view turnaround + 5-attack hitbox sheet + MC 26.3 RP!"
    )
    return m


if __name__ == "__main__":
    main()
