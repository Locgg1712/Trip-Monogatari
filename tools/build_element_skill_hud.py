#!/usr/bin/env python3
"""
Trip Monogatari (Paper 26.3 · Zero-Shader · 100% Datapack + RP Font)
Elemental Bending Skill HUD (Hotbar Overlay) & Skill Configuration Panel.

Creates:
  1. Zero-Shader Custom Bitmap Font -> resourcepack/.../font/skill_hud.json
     + 45 crisp 20x20 / 16x16 pixel-art PNG glyphs in textures/font/skill_hud/:
       - Dark empty/inactive slot frame (matching user's reference screenshot)
       - Glowing golden-framed active slot icons for all 12 Bending Skills
       - Dimmed cooldown slot icons for all 12 Bending Skills
       - 4 Element Crest badges + 4 Celestial Event badges
  2. Live Macro-Driven Unified ActionBar HUD (`0:11` MM:SS countdown + 3 visual slots)
     integrated cleanly into `survival/hud/render_actionbar.mcfunction` (no flicker,
     respects trial gauges & alert timers).
  3. Native MC 26.3 Skill Config Panel (`dialog/element_skill_config.json` + `/trigger tm_skill_cfg`)
     allowing players to:
       - Pin Active Skill Slot (1 / 2 / 3 -> moves glowing golden frame!)
       - Switch Casting Mode (0=3 Hotbar Gems+Quick Focus, 1=Avatar Stance Stand/Sneak/Sprint, 2=Sneak-Cycle Focus)
       - Switch HUD Display Mode (0=Full Icon HUD, 1=Compact Text, 2=Hidden)
       - Reclaim 3 Bending Gems / Element Focus & inspect current skills & Celestial Events
  4. Sprint predicate `predicate/ability/is_sprinting.json` + updated `ability/dispatch.mcfunction`.
"""
from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
RP_NS = ROOT / "resourcepack" / "trip_monogatari" / "assets" / "trip_monogatari"
DP = ROOT / "datapack" / "trip_monogatari" / "data" / "trip_monogatari"
DP_FN = DP / "function"
DP_DLG = DP / "dialog"
DP_PRED = DP / "predicate"

FONT_TEX_DIR = RP_NS / "textures" / "font" / "skill_hud"
FONT_JSON = RP_NS / "font" / "skill_hud.json"


def rgba(h: str, a: int = 255) -> tuple[int, int, int, int]:
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


def write_fn(path: Path, lines: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def write_json(path: Path, obj: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


# ---------------------------------------------------------------------------
# 1. Pixel-Art RPG Slot Frame & 12 Skill Icon Generator (20x20 RGBA)
# ---------------------------------------------------------------------------
SKILLS: list[tuple[str, str, str, tuple[str, str, str]]] = [
    # (id, element, vi_name, (dark, mid, bright))
    ("fire_1",  "fire",  "Fire Blast (Cầu Lửa)",          ("#991B1B", "#F97316", "#FEF08A")),
    ("fire_2",  "fire",  "Flame Wave (Sóng Hỏa)",         ("#7F1D1D", "#EA580C", "#FDE047")),
    ("fire_3",  "fire",  "Dragon's Breath (Hơi Rồng)",    ("#881337", "#EF4444", "#FEF9C3")),
    ("water_1", "water", "Water Whip (Roi Thủy)",         ("#0C4A6E", "#0EA5E9", "#CFFAFE")),
    ("water_2", "water", "Water Shield (Khiên Nước)",     ("#164E63", "#06B6D4", "#ECFEFF")),
    ("water_3", "water", "Tidal Push (Triều Dâng)",       ("#1E3A8A", "#38BDF8", "#E0F2FE")),
    ("air_1",   "air",   "Air Shield (Màn Gió)",          ("#115E59", "#5EEAD4", "#F0FDFA")),
    ("air_2",   "air",   "Gale Dash (Lướt Phong)",        ("#334155", "#7DD3FC", "#FFFFFF")),
    ("air_3",   "air",   "Repelling Gust (Lốc Đẩy)",      ("#0F766E", "#99F6E4", "#F8FAFC")),
    ("earth_1", "earth", "Stone Wall (Tường Đá)",         ("#3F3F46", "#84CC16", "#D9F99D")),
    ("earth_2", "earth", "Seismic Stomp (Địa Chấn)",      ("#422006", "#A16207", "#BEF264")),
    ("earth_3", "earth", "Boulder Shot (Thiên Thạch)",    ("#292524", "#78716C", "#86EFAC")),
]


def draw_slot_base(state: str) -> Image.Image:
    """
    20x20 RPG skill slot frame modeled directly after the user's screenshot:
      - 'empty' / 'ready': sleek rounded dark charcoal box (#1F2229 interior, #393E4A inner lip)
      - 'active': glowing golden RPG frame (#FFF3B0 top bevel, #E6C36B border, #524222 dark-gold interior)
      - 'cd': dimmed slate-blue frame (#171B26 interior, #3B4254 border)
    """
    im = Image.new("RGBA", (20, 20), (0, 0, 0, 0))
    px = im.load()

    if state == "active":
        outer = rgba("#6B4A14")
        border_hi = rgba("#FFF3B0")
        border_mid = rgba("#E6C36B")
        border_lo = rgba("#B08228")
        bg_top = rgba("#382B14")
        bg_bot = rgba("#221A0D")
    elif state == "cd":
        outer = rgba("#0D1017")
        border_hi = rgba("#3B4254")
        border_mid = rgba("#2A303E")
        border_lo = rgba("#1E222D")
        bg_top = rgba("#161A24")
        bg_bot = rgba("#11141C")
    else:  # ready / empty
        outer = rgba("#101218")
        border_hi = rgba("#474D5C")
        border_mid = rgba("#313540")
        border_lo = rgba("#21242C")
        bg_top = rgba("#232730")
        bg_bot = rgba("#181B22")

    for y in range(20):
        for x in range(20):
            # Rounded corners (skip 4 outer corner pixels)
            if (x in (0, 19) and y in (0, 19)):
                continue
            if x in (0, 19) or y in (0, 19) or (x in (1, 18) and y in (1, 18)):
                px[x, y] = outer
            elif x in (1, 18) or y in (1, 18):
                if y == 1 or x == 1:
                    px[x, y] = border_hi
                elif y == 18 or x == 18:
                    px[x, y] = border_lo
                else:
                    px[x, y] = border_mid
            elif state == "active" and (x in (2, 17) or y in (2, 17)):
                px[x, y] = border_mid if (y <= 10) else border_lo
            else:
                px[x, y] = bg_top if y < 10 else bg_bot
    return im


def draw_skill_motif(im: Image.Image, skill_id: str, colors: tuple[str, str, str], dimmed: bool = False) -> None:
    dr = ImageDraw.Draw(im)
    c0, c1, c2 = [rgba(c) for c in colors]
    if dimmed:
        def dim(col):
            g = int((col[0] * 0.35 + col[1] * 0.35 + col[2] * 0.35))
            return (int(col[0] * 0.38 + g * 0.25), int(col[1] * 0.38 + g * 0.25), int(col[2] * 0.45 + g * 0.30), 235)
        c0, c1, c2 = dim(c0), dim(c1), dim(c2)

    if skill_id == "fire_1":  # Fireball + ember tail
        dr.ellipse([5, 5, 14, 14], fill=c0)
        dr.ellipse([6, 6, 13, 13], fill=c1)
        dr.ellipse([8, 8, 12, 12], fill=c2)
        dr.line([(4, 15), (7, 12)], fill=c1, width=2)
        dr.point([(4, 13), (6, 15)], fill=c2)
    elif skill_id == "fire_2":  # Sweeping Flame Wave crescent
        dr.arc([4, 5, 16, 16], 190, 355, fill=c0, width=4)
        dr.arc([5, 6, 15, 15], 195, 350, fill=c1, width=3)
        dr.arc([6, 7, 14, 14], 210, 335, fill=c2, width=1)
        dr.rectangle([4, 13, 15, 15], fill=c1)
    elif skill_id == "fire_3":  # Dragon's Breath intense jet
        dr.polygon([(4, 14), (15, 4), (16, 8), (7, 16)], fill=c0)
        dr.polygon([(5, 13), (14, 5), (15, 7), (7, 14)], fill=c1)
        dr.line([(6, 13), (14, 6)], fill=c2, width=2)
    elif skill_id == "water_1":  # Curving Water Whip
        dr.arc([4, 4, 15, 15], 20, 230, fill=c0, width=3)
        dr.arc([5, 5, 14, 14], 25, 225, fill=c1, width=2)
        dr.line([(12, 12), (15, 6)], fill=c2, width=2)
    elif skill_id == "water_2":  # Orbiting Water Shield
        dr.ellipse([4, 4, 15, 15], outline=c0, width=3)
        dr.ellipse([5, 5, 14, 14], outline=c1, width=2)
        dr.ellipse([8, 8, 11, 11], fill=c2)
    elif skill_id == "water_3":  # Surging Tidal Wave
        dr.polygon([(4, 15), (6, 7), (11, 5), (15, 8), (13, 10), (15, 15)], fill=c0)
        dr.polygon([(5, 14), (7, 8), (11, 6), (14, 8), (11, 11), (14, 14)], fill=c1)
        dr.line([(7, 7), (11, 5), (14, 7)], fill=c2, width=1)
    elif skill_id == "air_1":  # Swirling Air Shield
        dr.ellipse([4, 4, 15, 15], outline=c0, width=2)
        dr.arc([6, 6, 13, 13], 0, 270, fill=c1, width=2)
        dr.ellipse([8, 8, 11, 11], fill=c2)
    elif skill_id == "air_2":  # Winged Gale Dash Boot (homage to user's screenshot!)
        dr.rectangle([8, 5, 13, 14], fill=rgba("#7C4724") if not dimmed else c0)
        dr.rectangle([7, 12, 15, 15], fill=rgba("#9A5B2C") if not dimmed else c0)
        dr.rectangle([8, 5, 13, 6], fill=c2)
        # Luminous wind wings beside boot!
        dr.polygon([(4, 8), (8, 7), (8, 11), (5, 11)], fill=c1)
        dr.line([(4, 8), (7, 8)], fill=c2, width=1)
        dr.line([(5, 10), (7, 10)], fill=c2, width=1)
    elif skill_id == "air_3":  # Repelling Gust wind spiral
        dr.line([(4, 7), (13, 7)], fill=c1, width=2)
        dr.line([(6, 10), (15, 10)], fill=c2, width=2)
        dr.line([(4, 13), (12, 13)], fill=c1, width=2)
        dr.point([(14, 6), (16, 9), (13, 12)], fill=c2)
    elif skill_id == "earth_1":  # Rising Stone Wall
        dr.rectangle([4, 6, 15, 15], fill=c0)
        dr.rectangle([5, 7, 9, 10], fill=rgba("#78716C") if not dimmed else c0)
        dr.rectangle([10, 7, 14, 10], fill=rgba("#A8A29E") if not dimmed else c0)
        dr.rectangle([5, 11, 11, 14], fill=rgba("#A8A29E") if not dimmed else c0)
        dr.rectangle([12, 11, 14, 14], fill=rgba("#78716C") if not dimmed else c0)
        dr.rectangle([4, 5, 15, 6], fill=c1)
        dr.line([(6, 5), (13, 5)], fill=c2, width=1)
    elif skill_id == "earth_2":  # Seismic Stomp stone spikes
        dr.polygon([(4, 15), (7, 7), (10, 15)], fill=c0)
        dr.polygon([(8, 15), (11, 5), (15, 15)], fill=c1)
        dr.line([(11, 5), (11, 13)], fill=c2, width=1)
        dr.rectangle([4, 14, 15, 15], fill=c0)
    elif skill_id == "earth_3":  # Levitating Emerald Boulder
        dr.polygon([(6, 5), (13, 5), (15, 9), (13, 14), (6, 14), (4, 9)], fill=c0)
        dr.polygon([(7, 6), (12, 6), (14, 9), (12, 13), (7, 13), (5, 9)], fill=c1)
        dr.rectangle([8, 8, 11, 11], fill=c2)


def draw_badge(kind: str) -> Image.Image:
    im = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    if kind == "elem_fire":
        dr.polygon([(8, 1), (13, 8), (11, 14), (5, 14), (3, 8)], fill=rgba("#EA580C"))
        dr.polygon([(8, 4), (11, 9), (9, 13), (7, 13), (5, 9)], fill=rgba("#FDE047"))
    elif kind == "elem_water":
        dr.polygon([(8, 1), (13, 9), (11, 14), (5, 14), (3, 9)], fill=rgba("#0284C7"))
        dr.ellipse([6, 8, 10, 12], fill=rgba("#CFFAFE"))
    elif kind == "elem_air":
        dr.ellipse([2, 2, 13, 13], outline=rgba("#5EEAD4"), width=2)
        dr.arc([4, 4, 11, 11], 0, 260, fill=rgba("#F0FDFA"), width=2)
    elif kind == "elem_earth":
        dr.polygon([(8, 1), (14, 6), (12, 14), (4, 14), (2, 6)], fill=rgba("#578430"))
        dr.polygon([(8, 4), (11, 8), (8, 12), (5, 8)], fill=rgba("#BEF264"))
    elif kind == "cel_solar_eclipse":
        dr.ellipse([2, 2, 13, 13], fill=rgba("#EF4444"))
        dr.ellipse([3, 3, 12, 12], fill=rgba("#18181B"))
    elif kind == "cel_full_moon":
        dr.ellipse([2, 2, 13, 13], fill=rgba("#E0F2FE"))
        dr.ellipse([4, 4, 11, 11], fill=rgba("#FFFFFF"))
    elif kind == "cel_lunar_eclipse":
        dr.ellipse([2, 2, 13, 13], fill=rgba("#991B1B"))
        dr.ellipse([4, 4, 11, 11], fill=rgba("#450A0A"))
    elif kind == "cel_sozin_comet":
        dr.polygon([(2, 13), (12, 2), (14, 5), (5, 14)], fill=rgba("#F97316"))
        dr.ellipse([9, 3, 14, 8], fill=rgba("#FEF08A"))
    return im


def generate_font_and_textures() -> dict[str, str]:
    FONT_TEX_DIR.mkdir(parents=True, exist_ok=True)
    providers: list[dict[str, Any]] = [
        {
            "type": "space",
            "advances": {
                "\uE440": 2,
                "\uE441": 4,
                "\uE442": 6,
                "\uE443": -2,
            },
        }
    ]
    glyphs: dict[str, str] = {}

    def add_glyph(key: str, codepoint: int, img: Image.Image, height: int = 16, ascent: int = 11) -> None:
        ch = chr(codepoint)
        fname = f"{key}.png"
        img.save(FONT_TEX_DIR / fname, format="PNG")
        providers.append({
            "type": "bitmap",
            "file": f"trip_monogatari:font/skill_hud/{fname}",
            "ascent": ascent,
            "height": height,
            "chars": [ch],
        })
        glyphs[key] = ch

    # Empty slot
    add_glyph("slot_empty", 0xE400, draw_slot_base("empty"), height=18, ascent=12)

    # 4 Element badges + 4 Celestial badges
    for i, k in enumerate(("elem_fire", "elem_water", "elem_air", "elem_earth")):
        add_glyph(k, 0xE401 + i, draw_badge(k), height=12, ascent=9)
    for i, k in enumerate(("cel_solar_eclipse", "cel_full_moon", "cel_lunar_eclipse", "cel_sozin_comet")):
        add_glyph(k, 0xE405 + i, draw_badge(k), height=12, ascent=9)

    # 12 Skills x 3 states (ready=0xE410.., active_gold=0xE420.., cooldown_dim=0xE430..)
    for i, (sid, _el, _name, cols) in enumerate(SKILLS):
        im_r = draw_slot_base("ready")
        draw_skill_motif(im_r, sid, cols, dimmed=False)
        add_glyph(f"{sid}_ready", 0xE410 + i, im_r, height=18, ascent=12)

        im_a = draw_slot_base("active")
        draw_skill_motif(im_a, sid, cols, dimmed=False)
        add_glyph(f"{sid}_active", 0xE420 + i, im_a, height=18, ascent=12)

        im_c = draw_slot_base("cd")
        draw_skill_motif(im_c, sid, cols, dimmed=True)
        add_glyph(f"{sid}_cd", 0xE430 + i, im_c, height=18, ascent=12)

    write_json(FONT_JSON, {"providers": providers})
    print(f"[OK] Built Zero-Shader Font {FONT_JSON.relative_to(ROOT)} ({len(glyphs)} crisp bitmap glyphs)")
    return glyphs


# ---------------------------------------------------------------------------
# 2. Datapack Skill Config Panel + Live ActionBar Skill HUD + Stance Casting
# ---------------------------------------------------------------------------
def build_datapack_skill_hud(glyphs: dict[str, str]) -> None:
    # A. Add is_sprinting predicate for Avatar Stance Casting Mode
    write_json(DP_PRED / "ability" / "is_sprinting.json", {
        "condition": "minecraft:entity_properties",
        "entity": "this",
        "predicate": {"flags": {"is_sprinting": True}},
    })
    # Note: MC 26.3 schema check requires `type` instead of `condition` in predicates!
    write_json(DP_PRED / "ability" / "is_sprinting.json", {
        "type": "minecraft:entity_properties",
        "entity": "this",
        "predicate": {"flags": {"is_sprinting": True}},
    })

    # B. Extend ability/init.mcfunction with skill config scoreboards
    write_fn(DP_FN / "ability" / "init.mcfunction", [
        "scoreboard objectives add tm.used_bending minecraft.used:minecraft.carrot_on_a_stick",
        "scoreboard objectives add tm_skill_cfg trigger",
        "scoreboard objectives add tm.cd_b1 dummy",
        "scoreboard objectives add tm.cd_b2 dummy",
        "scoreboard objectives add tm.cd_b3 dummy",
        "scoreboard objectives add tm.b_ok dummy",
        "scoreboard objectives add tm.b_mod dummy",
        "scoreboard objectives add tm.b_charge dummy",
        "scoreboard objectives add tm.b_shield_t dummy",
        "scoreboard objectives add tm.b_wshield_t dummy",
        "scoreboard objectives add tm.b_step dummy",
        "scoreboard objectives add tm.b_x dummy",
        "scoreboard objectives add tm.b_y dummy",
        "scoreboard objectives add tm.b_z dummy",
        "scoreboard objectives add tm.temp_ttl dummy",
        "scoreboard objectives add tm.proj_ttl dummy",
        "scoreboard objectives add tm.proj_el dummy",
        "scoreboard objectives add tm.b_fired_t dummy",
        # Skill Loadout & HUD Config scoreboards:
        #   tm.skill_slot : 1..3 (active/pinned skill slot highlighted with golden frame on HUD)
        #   tm.skill_mode : 0 = 3 Hotbar Gems + Focus Quick-Cast | 1 = Avatar Stance (Stand/Sneak/Sprint) | 2 = Sneak-Cycle Focus
        #   tm.hud_mode   : 0 = Full Icon HUD (gold frame + 0:XX timer) | 1 = Compact Text | 2 = Hidden
        "scoreboard objectives add tm.skill_slot dummy",
        "scoreboard objectives add tm.skill_mode dummy",
        "scoreboard objectives add tm.hud_mode dummy",
        "scoreboard objectives add tm.cd_s1 dummy",
        "scoreboard objectives add tm.cd_s2 dummy",
        "scoreboard objectives add tm.cd_s3 dummy",
        "scoreboard objectives add tm.cd_act dummy",
        "scoreboard objectives add tm.cd_min dummy",
        "scoreboard objectives add tm.cd_sec dummy",
        "scoreboard players enable @a tm_skill_cfg",
    ])

    # C. Update ability/tick_1t.mcfunction to handle tm_skill_cfg + 2Hz smooth HUD countdown!
    write_fn(DP_FN / "ability" / "tick_1t.mcfunction", [
        "# Decrement per-skill cooldowns & double-fire guard",
        "execute as @a[scores={tm.cd_b1=1..}] run scoreboard players remove @s tm.cd_b1 1",
        "execute as @a[scores={tm.cd_b2=1..}] run scoreboard players remove @s tm.cd_b2 1",
        "execute as @a[scores={tm.cd_b3=1..}] run scoreboard players remove @s tm.cd_b3 1",
        "execute as @a[scores={tm.b_fired_t=1..}] run scoreboard players remove @s tm.b_fired_t 1",
        "# Skill Config Panel trigger",
        "execute as @a[scores={tm_skill_cfg=1..}] at @s run function trip_monogatari:ability/skill_cfg_trigger",
        "# Right-click dispatch for Torn Spirit Map + 12 Bending Gems + Element Focus",
        "execute as @a[scores={tm.used_bending=1..}] at @s run function trip_monogatari:ability/dispatch",
        "# Smooth 10-tick (2 Hz) Skill HUD refresh for players with an Element (skips if alert/trial active!)",
        "execute if score #tick tm.clock matches 10 as @a[tag=!tm.hud_off,scores={tm.elem_id=1..4}] at @s unless score @s tm.hud_alert_cd matches 1.. unless score @s tm.sr_trial_id matches 1..4 run function trip_monogatari:survival/hud/render_actionbar",
        "# Tick active channeled / stance abilities",
        "execute as @a[scores={tm.b_charge=1..}] at @s run function trip_monogatari:ability/fire/dragons_breath_tick",
        "execute as @a[scores={tm.b_shield_t=1..}] at @s run function trip_monogatari:ability/air/air_shield_tick",
        "execute as @a[scores={tm.b_wshield_t=1..}] at @s run function trip_monogatari:ability/water/water_shield_tick",
        "# Tick virtual projectiles & temporary Earth blocks/visuals",
        "execute as @e[type=minecraft:marker,tag=tm.bending_proj] at @s run function trip_monogatari:ability/projectile/tick",
        "execute as @e[type=minecraft:marker,tag=tm.temp_block] at @s run function trip_monogatari:ability/temporary/block_restore",
        "execute as @e[type=minecraft:block_display,tag=tm.temp_vfx] at @s run function trip_monogatari:ability/temporary/entity_cleanup",
    ])

    # D. Element Focus smart casting (supports all 3 user-configurable Casting Modes!)
    write_fn(DP_FN / "ability" / "cast_slot.mcfunction", [
        "# Cast the skill in #cast_s tm.misc (1..3) for player's bound element tm.elem_id (1..4)",
        "scoreboard players operation @s tm.skill_slot = #cast_s tm.misc",
        "execute if score @s tm.elem_id matches 1 if score #cast_s tm.misc matches 1 run return run function trip_monogatari:ability/fire/fire_blast",
        "execute if score @s tm.elem_id matches 1 if score #cast_s tm.misc matches 2 run return run function trip_monogatari:ability/fire/flame_wave",
        "execute if score @s tm.elem_id matches 1 if score #cast_s tm.misc matches 3 run return run function trip_monogatari:ability/fire/dragons_breath_start",
        "execute if score @s tm.elem_id matches 2 if score #cast_s tm.misc matches 1 run return run function trip_monogatari:ability/water/water_whip",
        "execute if score @s tm.elem_id matches 2 if score #cast_s tm.misc matches 2 run return run function trip_monogatari:ability/water/water_shield",
        "execute if score @s tm.elem_id matches 2 if score #cast_s tm.misc matches 3 run return run function trip_monogatari:ability/water/tidal_push",
        "execute if score @s tm.elem_id matches 3 if score #cast_s tm.misc matches 1 run return run function trip_monogatari:ability/air/air_shield_start",
        "execute if score @s tm.elem_id matches 3 if score #cast_s tm.misc matches 2 run return run function trip_monogatari:ability/air/gale_dash",
        "execute if score @s tm.elem_id matches 3 if score #cast_s tm.misc matches 3 run return run function trip_monogatari:ability/air/repelling_gust",
        "execute if score @s tm.elem_id matches 4 if score #cast_s tm.misc matches 1 run return run function trip_monogatari:ability/earth/stone_wall",
        "execute if score @s tm.elem_id matches 4 if score #cast_s tm.misc matches 2 run return run function trip_monogatari:ability/earth/seismic_stomp",
        "execute if score @s tm.elem_id matches 4 if score #cast_s tm.misc matches 3 run return run function trip_monogatari:ability/earth/boulder_shot",
    ])

    write_fn(DP_FN / "ability" / "focus_cast.mcfunction", [
        "# Smart Element Focus Dispatch (respects user-configured tm.skill_mode: 0=Pinned Slot, 1=Avatar Stance, 2=Sneak-Cycle)",
        "execute unless score @s tm.elem_id matches 1..4 run return run dialog show @s trip_monogatari:element_skill_config",
        "execute unless score @s tm.skill_slot matches 1..3 run scoreboard players set @s tm.skill_slot 1",
        # Mode 2: Sneak + Right-Click cycles active slot 1->2->3 (and lights up the gold frame!)
        "execute if score @s tm.skill_mode matches 2 if predicate trip_monogatari:ability/is_sneaking run scoreboard players add @s tm.skill_slot 1",
        "execute if score @s tm.skill_mode matches 2 if predicate trip_monogatari:ability/is_sneaking if score @s tm.skill_slot matches 4.. run scoreboard players set @s tm.skill_slot 1",
        "execute if score @s tm.skill_mode matches 2 if predicate trip_monogatari:ability/is_sneaking run playsound minecraft:ui.button.click player @s ~ ~ ~ 0.6 1.4",
        "execute if score @s tm.skill_mode matches 2 if predicate trip_monogatari:ability/is_sneaking run return run function trip_monogatari:survival/hud/render_actionbar",
        # Mode 1: Avatar Stance Grammar (Stand=1, Sneak=2, Sprint=3)
        "execute if score @s tm.skill_mode matches 1 run scoreboard players set #cast_s tm.misc 1",
        "execute if score @s tm.skill_mode matches 1 if predicate trip_monogatari:ability/is_sneaking run scoreboard players set #cast_s tm.misc 2",
        "execute if score @s tm.skill_mode matches 1 if predicate trip_monogatari:ability/is_sprinting run scoreboard players set #cast_s tm.misc 3",
        "execute if score @s tm.skill_mode matches 1 run return run function trip_monogatari:ability/cast_slot",
        # Mode 0 (default): Sneak + Right-Click opens Skill Config Panel; Normal Right-Click casts Pinned Active Slot!
        "execute unless score @s tm.skill_mode matches 1..2 if predicate trip_monogatari:ability/is_sneaking run return run dialog show @s trip_monogatari:element_skill_config",
        "scoreboard players operation #cast_s tm.misc = @s tm.skill_slot",
        "function trip_monogatari:ability/cast_slot",
    ])

    # E. Update ability/dispatch.mcfunction so clicking any Bending Gem also highlights that slot on the HUD!
    write_fn(DP_FN / "ability" / "dispatch.mcfunction", [
        "scoreboard players set @s tm.used_bending 0",
        "execute if score @s tm.b_fired_t matches 1.. run return 0",
        "scoreboard players set @s tm.b_fired_t 2",
        # Torn Spirit Map -> Spirit Journal (Sneak opens Skill Config directly!)
        'execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:item":"torn_spirit_map"}] if predicate trip_monogatari:ability/is_sneaking run return run dialog show @s trip_monogatari:element_skill_config',
        'execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:item":"torn_spirit_map"}] run return run dialog show @s trip_monogatari:spirit_journal',
        # Element Focus -> Configurable Smart Cast / Skill Config
        'execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:item":"element_focus"}] run return run function trip_monogatari:ability/focus_cast',
        # 12 Hotbar Bending Skill Gems (auto-pin clicked slot as gold-framed active slot on HUD!)
        'execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"fire_1"}] run scoreboard players set @s tm.skill_slot 1',
        'execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"fire_1"}] run return run function trip_monogatari:ability/fire/fire_blast',
        'execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"fire_2"}] run scoreboard players set @s tm.skill_slot 2',
        'execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"fire_2"}] run return run function trip_monogatari:ability/fire/flame_wave',
        'execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"fire_3"}] run scoreboard players set @s tm.skill_slot 3',
        'execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"fire_3"}] run return run function trip_monogatari:ability/fire/dragons_breath_start',
        'execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"water_1"}] run scoreboard players set @s tm.skill_slot 1',
        'execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"water_1"}] run return run function trip_monogatari:ability/water/water_whip',
        'execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"water_2"}] run scoreboard players set @s tm.skill_slot 2',
        'execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"water_2"}] run return run function trip_monogatari:ability/water/water_shield',
        'execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"water_3"}] run scoreboard players set @s tm.skill_slot 3',
        'execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"water_3"}] run return run function trip_monogatari:ability/water/tidal_push',
        'execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"air_1"}] run scoreboard players set @s tm.skill_slot 1',
        'execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"air_1"}] run return run function trip_monogatari:ability/air/air_shield_start',
        'execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"air_2"}] run scoreboard players set @s tm.skill_slot 2',
        'execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"air_2"}] run return run function trip_monogatari:ability/air/gale_dash',
        'execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"air_3"}] run scoreboard players set @s tm.skill_slot 3',
        'execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"air_3"}] run return run function trip_monogatari:ability/air/repelling_gust',
        'execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"earth_1"}] run scoreboard players set @s tm.skill_slot 1',
        'execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"earth_1"}] run return run function trip_monogatari:ability/earth/stone_wall',
        'execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"earth_2"}] run scoreboard players set @s tm.skill_slot 2',
        'execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"earth_2"}] run return run function trip_monogatari:ability/earth/seismic_stomp',
        'execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"earth_3"}] run scoreboard players set @s tm.skill_slot 3',
        'execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"earth_3"}] run return run function trip_monogatari:ability/earth/boulder_shot',
    ])

    # F. Macro-Driven Zero-Shader ActionBar Skill HUD Renderer (matches user's screenshot!)
    sp_gap = "\uE440"  # 2px gap in skill_hud font
    write_fn(DP_FN / "ability" / "hud_draw_cd.mcfunction", [
        # Displays: [Element Badge] [Slot1] [Slot2] [Slot3]  0:XX  |  ☀ Temp°C  💧 Thirst/20
        '$title @s actionbar [{"text":""},{"text":"$(eb)' + sp_gap + '$(s1)' + sp_gap + '$(s2)' + sp_gap + '$(s3)' + sp_gap + '$(cel)","font":"trip_monogatari:skill_hud","color":"white"},{"text":" $(m):$(s_pad)","color":"white","bold":true},{"text":"  |  ☀ ","color":"dark_gray"},{"score":{"name":"@s","objective":"tm.temp"},"color":"yellow"},{"text":"°C 💧 ","color":"gray"},{"score":{"name":"@s","objective":"tm.thirst"},"color":"aqua"}]',
    ])
    write_fn(DP_FN / "ability" / "hud_draw_ready.mcfunction", [
        '$title @s actionbar [{"text":""},{"text":"$(eb)' + sp_gap + '$(s1)' + sp_gap + '$(s2)' + sp_gap + '$(s3)' + sp_gap + '$(cel)","font":"trip_monogatari:skill_hud","color":"white"},{"text":" ✦","color":"green","bold":true},{"text":"  |  ☀ ","color":"dark_gray"},{"score":{"name":"@s","objective":"tm.temp"},"color":"yellow"},{"text":"°C 💧 ","color":"gray"},{"score":{"name":"@s","objective":"tm.thirst"},"color":"aqua"}]',
    ])

    # Build storage-population script for all 4 elements x 3 slots (ready / active / cd!)
    hud_lines = [
        "# Populate storage trip_monogatari:skill_hud with exact Zero-Shader bitmap glyphs & 0:XX countdown!",
        "execute unless score @s tm.skill_slot matches 1..3 run scoreboard players set @s tm.skill_slot 1",
        "scoreboard players set #c20 tm.misc 20",
        "scoreboard players set #c60 tm.misc 60",
        # Compute ceiling seconds for each of the 3 skill slots
        "scoreboard players operation @s tm.cd_s1 = @s tm.cd_b1",
        "execute if score @s tm.cd_s1 matches 1.. run scoreboard players add @s tm.cd_s1 19",
        "scoreboard players operation @s tm.cd_s1 /= #c20 tm.misc",
        "scoreboard players operation @s tm.cd_s2 = @s tm.cd_b2",
        "execute if score @s tm.cd_s2 matches 1.. run scoreboard players add @s tm.cd_s2 19",
        "scoreboard players operation @s tm.cd_s2 /= #c20 tm.misc",
        "scoreboard players operation @s tm.cd_s3 = @s tm.cd_b3",
        "execute if score @s tm.cd_s3 matches 1.. run scoreboard players add @s tm.cd_s3 19",
        "scoreboard players operation @s tm.cd_s3 /= #c20 tm.misc",
        # Pick active slot's remaining seconds (or fallback to any cooling slot so player always sees live 0:XX!)
        "scoreboard players set @s tm.cd_act 0",
        "execute if score @s tm.skill_slot matches 1 run scoreboard players operation @s tm.cd_act = @s tm.cd_s1",
        "execute if score @s tm.skill_slot matches 2 run scoreboard players operation @s tm.cd_act = @s tm.cd_s2",
        "execute if score @s tm.skill_slot matches 3 run scoreboard players operation @s tm.cd_act = @s tm.cd_s3",
        "execute if score @s tm.cd_act matches 0 if score @s tm.cd_s1 matches 1.. run scoreboard players operation @s tm.cd_act = @s tm.cd_s1",
        "execute if score @s tm.cd_act matches 0 if score @s tm.cd_s2 matches 1.. run scoreboard players operation @s tm.cd_act = @s tm.cd_s2",
        "execute if score @s tm.cd_act matches 0 if score @s tm.cd_s3 matches 1.. run scoreboard players operation @s tm.cd_act = @s tm.cd_s3",
        # Format MM:SS (with leading zero 0:09..0:01!)
        "scoreboard players operation @s tm.cd_min = @s tm.cd_act",
        "scoreboard players operation @s tm.cd_min /= #c60 tm.misc",
        "scoreboard players operation @s tm.cd_sec = @s tm.cd_act",
        "scoreboard players operation @s tm.cd_sec %= #c60 tm.misc",
        "execute store result storage trip_monogatari:skill_hud m int 1 run scoreboard players get @s tm.cd_min",
        'data modify storage trip_monogatari:skill_hud s_pad set value "00"',
        *[
            f'execute if score @s tm.cd_sec matches {sec} run data modify storage trip_monogatari:skill_hud s_pad set value "{sec:02d}"'
            for sec in range(0, 60)
        ],
        # Element badge & Celestial Event badge
        f'data modify storage trip_monogatari:skill_hud eb set value "{glyphs["slot_empty"]}"',
        f'execute if score @s tm.elem_id matches 1 run data modify storage trip_monogatari:skill_hud eb set value "{glyphs["elem_fire"]}"',
        f'execute if score @s tm.elem_id matches 2 run data modify storage trip_monogatari:skill_hud eb set value "{glyphs["elem_water"]}"',
        f'execute if score @s tm.elem_id matches 3 run data modify storage trip_monogatari:skill_hud eb set value "{glyphs["elem_air"]}"',
        f'execute if score @s tm.elem_id matches 4 run data modify storage trip_monogatari:skill_hud eb set value "{glyphs["elem_earth"]}"',
        'data modify storage trip_monogatari:skill_hud cel set value ""',
        f'execute if score #cel_active tm.cel matches 1 run data modify storage trip_monogatari:skill_hud cel set value "{glyphs["cel_solar_eclipse"]}"',
        f'execute if score #cel_active tm.cel matches 2 run data modify storage trip_monogatari:skill_hud cel set value "{glyphs["cel_full_moon"]}"',
        f'execute if score #cel_active tm.cel matches 3 run data modify storage trip_monogatari:skill_hud cel set value "{glyphs["cel_lunar_eclipse"]}"',
        f'execute if score #cel_active tm.cel matches 4 run data modify storage trip_monogatari:skill_hud cel set value "{glyphs["cel_sozin_comet"]}"',
    ]

    # Set s1, s2, s3 glyphs based on element (1..4), active pinned slot (1..3), and cooldown state!
    el_map = {1: "fire", 2: "water", 3: "air", 4: "earth"}
    for eid, el in el_map.items():
        for slot in (1, 2, 3):
            sid = f"{el}_{slot}"
            g_r = glyphs[f"{sid}_ready"]
            g_a = glyphs[f"{sid}_active"]
            g_c = glyphs[f"{sid}_cd"]
            hud_lines.append(f'execute if score @s tm.elem_id matches {eid} run data modify storage trip_monogatari:skill_hud s{slot} set value "{g_r}"')
            hud_lines.append(f'execute if score @s tm.elem_id matches {eid} if score @s tm.skill_slot matches {slot} run data modify storage trip_monogatari:skill_hud s{slot} set value "{g_a}"')
            hud_lines.append(f'execute if score @s tm.elem_id matches {eid} if score @s tm.cd_s{slot} matches 1.. run data modify storage trip_monogatari:skill_hud s{slot} set value "{g_c}"')

    hud_lines.extend([
        "execute if score @s tm.cd_act matches 1.. run return run function trip_monogatari:ability/hud_draw_cd with storage trip_monogatari:skill_hud",
        "function trip_monogatari:ability/hud_draw_ready with storage trip_monogatari:skill_hud",
    ])
    write_fn(DP_FN / "ability" / "hud_render.mcfunction", hud_lines)

    # Preview the locked slots without granting skills before soul binding.
    locked = sp_gap.join([glyphs["slot_empty"]] * 3)
    pending = []
    show_locked = (
        "execute unless score @s tm.elem_id matches 1..4 unless score @s tm.hud_mode matches 1..2 "
        "unless score @s tm.sr_trial_id matches 1..4"
    )
    for state, hint in (("5..6", "5/5 · Gặp linh thể nhận hồn"), ("7", "Liên kết tại Tâm Linh Giới")):
        message = json.dumps([
            {"text": ""},  # Siblings must not inherit the icon font.
            {"text": locked, "font": "trip_monogatari:skill_hud", "color": "white"},
            {"text": " " + hint, "color": "gold"},
            {"text": " | ☀ ", "color": "gray"},
            {"score": {"name": "@s", "objective": "tm.temp"}, "color": "yellow"},
            {"text": "°C 💧 ", "color": "gray"},
            {"score": {"name": "@s", "objective": "tm.thirst"}, "color": "aqua"},
        ], ensure_ascii=False, separators=(",", ":"))
        for element in ("air", "fire", "water", "earth"):
            pending.append(f"{show_locked} if score @s tm.elem_{element}_state matches {state} run return run title @s actionbar {message}")
    # G. Update Unified ActionBar Bus (`survival/hud/render_actionbar.mcfunction`) — single owner, zero conflict!
    write_fn(DP_FN / "survival" / "hud" / "render_actionbar.mcfunction", [
        "# Unified ActionBar HUD Bus (Temperature, Thirst + Zero-Shader Elemental Skill Slot HUD!)",
        "scoreboard players enable @s tm_skill_cfg",
        # If player is bound to 1 of 4 Elements AND HUD Mode == 0 (Full Icon HUD, default) -> render RPG Slot HUD!
        "execute if score @s tm.elem_id matches 1..4 unless score @s tm.hud_mode matches 1..2 run return run function trip_monogatari:ability/hud_render",
        # HUD Mode 1 (Compact text) for Element players
        "execute if score @s tm.elem_id matches 1..4 if score @s tm.hud_mode matches 1 run function trip_monogatari:survival/hud/calc_elem_cd",
        'execute if score @s tm.elem_id matches 1..4 if score @s tm.hud_mode matches 1 if score @s tm.elem_cd_sec matches 1.. run return run title @s actionbar [{"text":"☀ ","color":"gold"},{"score":{"name":"@s","objective":"tm.temp"},"color":"yellow"},{"text":"°C | 💧 ","color":"gray"},{"score":{"name":"@s","objective":"tm.thirst"},"color":"aqua"},{"text":"/20 | Ô ","color":"gray"},{"score":{"name":"@s","objective":"tm.skill_slot"},"color":"gold"},{"text":" CD: ","color":"red"},{"score":{"name":"@s","objective":"tm.elem_cd_sec"},"color":"red"},{"text":"s","color":"red"}]',
        'execute if score @s tm.elem_id matches 1..4 if score @s tm.hud_mode matches 1 run return run title @s actionbar [{"text":"☀ ","color":"gold"},{"score":{"name":"@s","objective":"tm.temp"},"color":"yellow"},{"text":"°C | 💧 ","color":"gray"},{"score":{"name":"@s","objective":"tm.thirst"},"color":"aqua"},{"text":"/20 | ","color":"gray"},{"text":"✦ Kỹ Năng Sẵn Sàng","color":"green"}]',
        *pending,
        # Default / Unbound / HUD Mode 2 (Hidden Skill Bar): clean Temp + Thirst
        'title @s actionbar [{"text":"☀ ","color":"gold"},{"score":{"name":"@s","objective":"tm.temp"},"color":"yellow"},{"text":"°C  |  💧 ","color":"gray"},{"score":{"name":"@s","objective":"tm.thirst"},"color":"aqua"},{"text":"/20","color":"dark_aqua"}]',
    ])

    # H. Bảng Chỉnh Kỹ Năng Nguyên Tố (Native MC 26.3 Dialog + Trigger Handler!)
    write_json(DP_DLG / "element_skill_config.json", {
        "type": "minecraft:multi_action",
        "title": {"text": "⚙ Bảng Chỉnh Kỹ Năng Nguyên Tố & HUD", "color": "gold", "bold": True},
        "body": [{
            "type": "minecraft:plain_message",
            "contents": {
                "text": "Tùy chỉnh Ô Kỹ Năng Chủ Lực (khung viền vàng phát sáng trên thanh Hotbar), Chế Độ Thi Triển và Giao Diện HUD 0-Shader:\n\n• Hỏa: [1] Fire Blast · [2] Flame Wave · [3] Dragon's Breath\n• Thủy: [1] Water Whip · [2] Water Shield · [3] Tidal Push\n• Phong: [1] Air Shield · [2] Gale Dash · [3] Repelling Gust\n• Thổ: [1] Stone Wall · [2] Seismic Stomp · [3] Boulder Shot\n\nMở nhanh mọi lúc bằng: /trigger tm_skill_cfg  (hoặc Shift + Chuột Phải Ấn Focus)",
                "color": "white",
            },
        }],
        "columns": 2,
        "actions": [
            {"label": {"text": "✦ Ghim Ô 1 (Viền Vàng)", "color": "gold"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_skill_cfg set 11"}},
            {"label": {"text": "✦ Ghim Ô 2 (Viền Vàng)", "color": "gold"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_skill_cfg set 12"}},
            {"label": {"text": "✦ Ghim Ô 3 (Viền Vàng)", "color": "gold"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_skill_cfg set 13"}},
            {"label": {"text": "📋 Xem Cấu Hình & Thiên Văn", "color": "aqua"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_skill_cfg set 2"}},
            {"label": {"text": "🎯 Kiểu Cast: 3 Ấn + Ô Nhanh", "color": "green"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_skill_cfg set 20"}},
            {"label": {"text": "🥋 Kiểu Cast: Tư Thế (Đứng/Shift/Chạy)", "color": "green"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_skill_cfg set 21"}},
            {"label": {"text": "🔄 Kiểu Cast: Shift Xoay Ô 1→2→3", "color": "green"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_skill_cfg set 22"}},
            {"label": {"text": "🖼 HUD: Icon Viền Vàng (Mặc Định)", "color": "yellow"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_skill_cfg set 30"}},
            {"label": {"text": "📝 HUD: Chữ Gọn", "color": "gray"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_skill_cfg set 31"}},
            {"label": {"text": "🚫 HUD: Ẩn Thanh Kỹ Năng", "color": "red"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_skill_cfg set 32"}},
            {"label": {"text": "⚡ Nhận 3 Ấn Bending + Ấn Focus", "color": "light_purple"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_skill_cfg set 40"}},
            {"label": {"text": "⬅ Về Nhật Ký Linh Giới", "color": "gray"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_skill_cfg set 50"}},
        ],
    })

    write_fn(DP_FN / "ability" / "skill_cfg_trigger.mcfunction", [
        "scoreboard players operation #sc tm.misc = @s tm_skill_cfg",
        "scoreboard players set @s tm_skill_cfg 0",
        "scoreboard players enable @s tm_skill_cfg",
        # 1: Open Skill Config Panel
        "execute if score #sc tm.misc matches 1 run return run dialog show @s trip_monogatari:element_skill_config",
        # 2: Print current config & celestial status
        'execute if score #sc tm.misc matches 2 run tellraw @s [{"text":"━━━ Cấu Hình Kỹ Năng Nguyên Tố ━━━\\n","color":"gold","bold":true},{"text":"• Ô đang ghim (Viền Vàng): Ô #","color":"gray"},{"score":{"name":"@s","objective":"tm.skill_slot"},"color":"yellow","bold":true},{"text":" | Chế độ Cast (0=3 Ấn, 1=Tư Thế, 2=Xoay): ","color":"gray"},{"score":{"name":"@s","objective":"tm.skill_mode"},"color":"green"},{"text":"\\n• Kiểu HUD (0=Icon, 1=Gọn, 2=Ẩn): ","color":"gray"},{"score":{"name":"@s","objective":"tm.hud_mode"},"color":"aqua"},{"text":" | Sự kiện Thiên Văn (0=Không, 1=Nhật Thực, 2=Trăng Tròn, 3=Nguyệt Thực, 4=Sao Chổi): ","color":"gray"},{"score":{"name":"#cel_active","objective":"tm.cel"},"color":"light_purple"}]',
        # 11..13: Pin Active Slot 1..3
        "execute if score #sc tm.misc matches 11 run scoreboard players set @s tm.skill_slot 1",
        "execute if score #sc tm.misc matches 12 run scoreboard players set @s tm.skill_slot 2",
        "execute if score #sc tm.misc matches 13 run scoreboard players set @s tm.skill_slot 3",
        'execute if score #sc tm.misc matches 11..13 run tellraw @s [{"text":"[⚙ Kỹ Năng] ","color":"gold","bold":true},{"text":"Đã ghim Ô #","color":"white"},{"score":{"name":"@s","objective":"tm.skill_slot"},"color":"yellow","bold":true},{"text":" làm kỹ năng chủ lực!","color":"green"}]',
        "execute if score #sc tm.misc matches 11..13 run playsound minecraft:ui.button.click player @s ~ ~ ~ 0.7 1.3",
        "execute if score #sc tm.misc matches 11..13 run function trip_monogatari:survival/hud/render_actionbar",
        # 20..22: Casting Mode
        "execute if score #sc tm.misc matches 20 run scoreboard players set @s tm.skill_mode 0",
        "execute if score #sc tm.misc matches 21 run scoreboard players set @s tm.skill_mode 1",
        "execute if score #sc tm.misc matches 22 run scoreboard players set @s tm.skill_mode 2",
        'execute if score #sc tm.misc matches 20 run tellraw @s [{"text":"[⚙ Kiểu Cast] ","color":"green","bold":true},{"text":"Chế Độ 3 Ấn Hotbar + Ô Nhanh (Shift+Focus mở bảng chỉnh).","color":"white"}]',
        'execute if score #sc tm.misc matches 21 run tellraw @s [{"text":"[⚙ Kiểu Cast] ","color":"green","bold":true},{"text":"Chế Độ Tư Thế Avatar (Cầm Focus: Đứng=Ô1 · Ngồi Shift=Ô2 · Chạy=Ô3)!","color":"white"}]',
        'execute if score #sc tm.misc matches 22 run tellraw @s [{"text":"[⚙ Kiểu Cast] ","color":"green","bold":true},{"text":"Chế Độ Xoay Vòng Nhanh (Shift+Focus xoay Ô 1→2→3, Chuột Phải tung chiêu!).","color":"white"}]',
        "execute if score #sc tm.misc matches 20..22 run playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.7 1.2",
        # 30..32: HUD Display Mode
        "execute if score #sc tm.misc matches 30 run scoreboard players set @s tm.hud_mode 0",
        "execute if score #sc tm.misc matches 31 run scoreboard players set @s tm.hud_mode 1",
        "execute if score #sc tm.misc matches 32 run scoreboard players set @s tm.hud_mode 2",
        'execute if score #sc tm.misc matches 30 run tellraw @s [{"text":"[🖼 HUD] ","color":"yellow","bold":true},{"text":"Đã bật HUD Icon Viền Vàng Đầy Đủ trên Hotbar!","color":"green"}]',
        'execute if score #sc tm.misc matches 31 run tellraw @s [{"text":"[🖼 HUD] ","color":"yellow","bold":true},{"text":"Đã chuyển sang HUD Chữ Gọn.","color":"white"}]',
        'execute if score #sc tm.misc matches 32 run tellraw @s [{"text":"[🖼 HUD] ","color":"gray","bold":true},{"text":"Đã ẩn thanh kỹ năng (chỉ hiện Nhiệt Độ & Khát Nước).","color":"white"}]',
        "execute if score #sc tm.misc matches 30..32 run function trip_monogatari:survival/hud/render_actionbar",
        # 40: Reissue 3 Bending Gems + Element Focus
        "execute if score #sc tm.misc matches 40 run function trip_monogatari:spirit_realm/ritual/reissue_bending_gems",
        "execute if score #sc tm.misc matches 40 if score @s tm.elem_id matches 1..4 run loot give @s loot trip_monogatari:item/element_focus",
        # 50: Back to Spirit Journal
        "execute if score #sc tm.misc matches 50 run dialog show @s trip_monogatari:spirit_journal",
    ])

    # I. Add direct button to main.json (/menu) and character.json (/char)!
    for dlg_name in ("main.json", "character.json"):
        dp = DP_DLG / dlg_name
        if not dp.exists():
            continue
        data = json.loads(dp.read_text(encoding="utf-8"))
        acts = data.get("actions", [])
        if not any("tm_skill_cfg" in json.dumps(a) for a in acts):
            acts.append({
                "label": {"text": "⚙ Bảng Chỉnh Kỹ Năng & HUD", "color": "gold"},
                "action": {"type": "minecraft:run_command", "command": "trigger tm_skill_cfg set 1"},
            })
            data["actions"] = acts
            write_json(dp, data)

    print("[OK] Built Skill HUD macro renderer, Avatar Stance casting, and Native MC 26.3 Skill Config Panel!")


def render_preview_board() -> None:
    """Render a crisp showcase PNG of the Zero-Shader Skill HUD mockup + all 12x3 icons for user review."""
    art_dir = Path(r"C:\Users\Admin\.gemini\antigravity\brain\d0221cff-8a0c-4bf8-b6fd-936409068225")
    if not art_dir.exists():
        return
    W, H = 1280, 620
    bg = Image.new("RGBA", (W, H), (14, 18, 28, 255))
    dr = ImageDraw.Draw(bg)
    try:
        f_h1 = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 24)
        f_md = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 16)
        f_sm = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 13)
        f_tm = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 28)
    except Exception:
        f_h1 = f_md = f_sm = f_tm = ImageFont.load_default()

    dr.text((28, 18), "ZERO-SHADER ELEMENTAL SKILL HUD (MC 26.3 BITMAP FONT) — 100% VANILLA CLIENT", fill=(250, 224, 120, 255), font=f_h1)
    dr.text((28, 50), "Tich hop thang vao ActionBar (/trigger tm_skill_cfg) · Khung vien vang o dang chon + Bo dem 0:11 + 3 che do thi trien", fill=(180, 196, 220, 255), font=f_sm)

    # Live ActionBar HUD Mockup bar (exact layout like user's screenshot!)
    dr.rounded_rectangle([28, 84, W - 28, 198], radius=14, fill=(24, 30, 46, 255), outline=(230, 195, 107, 255), width=2)
    dr.text((46, 94), "MO PHONG TRUC TIEP TREN THANH HOTBAR (ActionBar Font trip_monogatari:skill_hud):", fill=(158, 232, 245, 255), font=f_md)
    x = 120
    y = 124
    for fname, sz in [("elem_air.png", 44), ("air_1_ready.png", 56), ("air_2_active.png", 56), ("air_3_cd.png", 56)]:
        im = Image.open(FONT_TEX_DIR / fname).convert("RGBA").resize((sz, sz), Image.NEAREST)
        bg.alpha_composite(im, (x, y + (56 - sz) // 2))
        x += sz + 12
    dr.text((x + 8, y + 12), "0:11", fill=(255, 255, 255, 255), font=f_tm)
    dr.text((x + 96, y + 18), "|  ☀ 24°C   💧 18/20", fill=(230, 236, 245, 255), font=f_md)

    # 12 Skill Icons grid (Ready | Active Gold | Cooldown Dim)
    for idx, (sid, _el, vname, _cols) in enumerate(SKILLS):
        col = idx // 3
        row = idx % 3
        cx = 28 + col * 310
        cy = 222 + row * 124
        dr.rounded_rectangle([cx, cy, cx + 296, cy + 112], radius=10, fill=(20, 25, 38, 255), outline=(64, 76, 102, 255), width=1)
        dr.text((cx + 12, cy + 8), vname, fill=(238, 244, 255, 255), font=f_md)
        for j, st in enumerate(("ready", "active", "cd")):
            im = Image.open(FONT_TEX_DIR / f"{sid}_{st}.png").convert("RGBA").resize((56, 56), Image.NEAREST)
            bg.alpha_composite(im, (cx + 18 + j * 90, cy + 36))
            lbl = ("San sang", "Vien Vang", "Hoi chieu")[j]
            dr.text((cx + 16 + j * 90, cy + 94), lbl, fill=(160, 174, 198, 255), font=f_sm)

    bg.convert("RGB").save(art_dir / "16_element_skill_hud_preview.png")
    print("[OK] Saved HUD preview board -> 16_element_skill_hud_preview.png")


def main() -> None:
    glyphs = generate_font_and_textures()
    build_datapack_skill_hud(glyphs)
    render_preview_board()


if __name__ == "__main__":
    main()
