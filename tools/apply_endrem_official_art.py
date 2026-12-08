#!/usr/bin/env python3
"""
Upgrade all 16 Step 3 Ender Eyes to use the official End Remastered pixel-art
textures (item icons + .mcmeta animations + 3D socketed eye block textures)
and exact End Remastered 3D UV mapping from mod-source/mods-content/endrem_forge-5.2.3-R-1.20.X.jar!
"""
from __future__ import annotations

import json
import zipfile
from io import BytesIO
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(r"c:\Users\Admin\Downloads\Trip Monogatari")
ENDREM_JAR = ROOT / "mod-source" / "mods-content" / "endrem_forge-5.2.3-R-1.20.X.jar"
RP = ROOT / "resourcepack" / "trip_monogatari"
PREV_DIR = ROOT / "models" / "previews"
ART_DIR = Path(r"C:\Users\Admin\.gemini\antigravity\brain\00015c38-979f-4260-ad66-ad903c299ca5")
NS = "trip_monogatari"

# Import EYES list from build_step3_12_eyes.py
import sys
sys.path.insert(0, str(ROOT / "tools"))
from build_step3_12_eyes import EYES, hex_rgba, write_json


def main() -> int:
    eye_previews = []
    with zipfile.ZipFile(ENDREM_JAR) as z:
        znames = set(z.namelist())
        for eye in EYES:
            eid = eye["id"]            # e.g. "old_eye"
            short = eid.removesuffix("_eye")  # e.g. "old"

            # 1. Official 16x16 item texture (+ .mcmeta animation if present!)
            item_src = f"assets/endrem/textures/item/{eid}.png"
            item_bytes = z.read(item_src)
            dst_item = RP / f"assets/{NS}/textures/item/eye/{eid}.png"
            dst_item.parent.mkdir(parents=True, exist_ok=True)
            dst_item.write_bytes(item_bytes)

            mcmeta_src = item_src + ".mcmeta"
            dst_mcmeta = dst_item.with_suffix(".png.mcmeta")
            if mcmeta_src in znames:
                dst_mcmeta.write_bytes(z.read(mcmeta_src))
            elif dst_mcmeta.exists():
                dst_mcmeta.unlink()

            # 2. Official 3D socketed eye block texture
            blk_src = f"assets/endrem/textures/block/eyes/{short}.png"
            blk_bytes = z.read(blk_src)
            dst_blk = RP / f"assets/{NS}/textures/item/eye_block/{eid}.png"
            dst_blk.parent.mkdir(parents=True, exist_ok=True)
            dst_blk.write_bytes(blk_bytes)

            # 3. Exact official End Remastered 3D socketed eye block model (from [4,13,4] to [12,16,12] + exact UVs!)
            write_json(
                RP / f"assets/{NS}/models/item/eye_block/{eid}.json",
                {
                    "textures": {"eye": f"{NS}:item/eye_block/{eid}"},
                    "elements": [
                        {
                            "from": [4, 13, 4],
                            "to": [12, 16, 12],
                            "shade": False,
                            "faces": {
                                "up": {"uv": [4, 4, 12, 12], "texture": "#eye"},
                                "down": {"uv": [4, 4, 12, 12], "texture": "#eye"},
                                "north": {"uv": [4, 0, 12, 3], "texture": "#eye"},
                                "south": {"uv": [4, 0, 12, 3], "texture": "#eye"},
                                "west": {"uv": [4, 0, 12, 3], "texture": "#eye"},
                                "east": {"uv": [4, 0, 12, 3], "texture": "#eye"},
                            },
                        }
                    ],
                },
            )

            # 4. Crisp 3D Eye Orb model (for holding in hand & Stellarity's 12 orbiting portal eyes!)
            write_json(
                RP / f"assets/{NS}/models/item/eye_orb/{eid}.json",
                {
                    "textures": {"eye": f"{NS}:item/eye_block/{eid}"},
                    "elements": [
                        {
                            "from": [4, 4, 4],
                            "to": [12, 12, 12],
                            "shade": False,
                            "faces": {
                                "north": {"uv": [4, 4, 12, 12], "texture": "#eye"},
                                "south": {"uv": [4, 4, 12, 12], "texture": "#eye"},
                                "east": {"uv": [4, 4, 12, 12], "texture": "#eye"},
                                "west": {"uv": [4, 4, 12, 12], "texture": "#eye"},
                                "up": {"uv": [4, 4, 12, 12], "texture": "#eye"},
                                "down": {"uv": [4, 4, 12, 12], "texture": "#eye"},
                            },
                        },
                        {
                            "from": [3.5, 6.5, 3.5],
                            "to": [12.5, 9.5, 12.5],
                            "shade": False,
                            "faces": {
                                "north": {"uv": [4, 0, 12, 3], "texture": "#eye"},
                                "south": {"uv": [4, 0, 12, 3], "texture": "#eye"},
                                "east": {"uv": [4, 0, 12, 3], "texture": "#eye"},
                                "west": {"uv": [4, 0, 12, 3], "texture": "#eye"},
                                "up": {"uv": [4, 0, 12, 3], "texture": "#eye"},
                                "down": {"uv": [4, 0, 12, 3], "texture": "#eye"},
                            },
                        },
                    ],
                    "display": {
                        "thirdperson_righthand": {"rotation": [15, 35, 0], "translation": [0, 1.5, 0.5], "scale": [0.58, 0.58, 0.58]},
                        "thirdperson_lefthand": {"rotation": [15, 35, 0], "translation": [0, 1.5, 0.5], "scale": [0.58, 0.58, 0.58]},
                        "firstperson_righthand": {"rotation": [10, 45, 0], "translation": [0.5, 2.5, 0], "scale": [0.60, 0.60, 0.60]},
                        "firstperson_lefthand": {"rotation": [10, 45, 0], "translation": [0.5, 2.5, 0], "scale": [0.60, 0.60, 0.60]},
                        "ground": {"translation": [0, 2, 0], "scale": [0.58, 0.58, 0.58]},
                        "head": {"translation": [0, 0, 0], "scale": [0.95, 0.95, 0.95]},
                        "fixed": {"scale": [0.78, 0.78, 0.78]},
                    },
                },
            )

            # First 16x16 frame for preview (handles animated strips cleanly!)
            im_item_full = Image.open(BytesIO(item_bytes)).convert("RGBA")
            im_item = im_item_full.crop((0, 0, im_item_full.width, im_item_full.width))
            im_blk_full = Image.open(BytesIO(blk_bytes)).convert("RGBA")
            # Crop the exact [4, 4, 12, 12] eye face from the 16x16 block texture!
            im_blk = im_blk_full.crop((4, 4, 12, 12))
            eye_previews.append((eye, im_item, im_blk))

    # Build crisp 4x4 preview board with official End Remastered art!
    cols, rows = 4, 4
    cw, ch = 260, 175
    pad, header = 14, 72
    W = cols * cw + (cols + 1) * pad
    H = header + rows * ch + (rows + 1) * pad

    def font(sz: int, bold: bool = False):
        for p in [
            r"C:\Windows\Fonts\segoeui" + ("b.ttf" if bold else ".ttf"),
            r"C:\Windows\Fonts\arial" + ("bd.ttf" if bold else ".ttf"),
        ]:
            if Path(p).exists():
                return ImageFont.truetype(p, sz)
        return ImageFont.load_default()

    canvas = Image.new("RGB", (W, H), (17, 19, 27))
    draw = ImageDraw.Draw(canvas)
    draw.rectangle([0, 0, W, header], fill=(25, 29, 43))
    draw.line([0, header, W, header], fill=(120, 210, 255), width=3)
    draw.text((pad, 10), "BUOC 3 — 16 MAT ENDER 3D (ART GOC END REMASTERED x STELLARITY 26.3)", font=font(18, True), fill=(250, 220, 118))
    draw.text((pad, 40), "Trai: Icon goc End Remastered (+ anim .mcmeta) | Phai: Khoi Mat 3D goc [4..12] lap khung + bay xoay Stellarity", font=font(12), fill=(176, 188, 212))

    f_name = font(14, True)
    f_sub = font(12, False)

    for i, (eye, im_item, im_blk) in enumerate(eye_previews):
        r, c = divmod(i, cols)
        x0 = pad + c * (cw + pad)
        y0 = header + pad + r * (ch + pad)
        col = hex_rgba(eye["color"])[:3]
        draw.rounded_rectangle([x0, y0, x0 + cw, y0 + ch], radius=10, fill=(26, 30, 44), outline=col, width=2)
        icon1 = im_item.resize((84, 84), Image.Resampling.NEAREST)
        icon2 = im_blk.resize((68, 68), Image.Resampling.NEAREST)
        canvas.paste(icon1, (x0 + 22, y0 + 16), icon1)
        draw.rectangle([x0 + 146, y0 + 14, x0 + 234, y0 + 102], fill=(42, 72, 66), outline=(196, 196, 148), width=3)
        canvas.paste(icon2, (x0 + 156, y0 + 24), icon2)
        draw.text((x0 + 12, y0 + 112), f"#{i+1} {eye['en']}", font=f_name, fill=col)
        draw.text((x0 + 12, y0 + 132), f"{eye['id']} (Official ER Art)", font=f_sub, fill=(210, 220, 238))
        draw.text((x0 + 12, y0 + 150), eye["boss_hint"][:35], font=f_sub, fill=(148, 162, 186))

    for out in [PREV_DIR / "preview_12_ender_eyes.png", ART_DIR / "preview_12_ender_eyes.png"]:
        canvas.save(out, optimize=True)
        print(f"[OK] Saved {out}")
    print("[OK] Upgraded all 16 Eyes to official End Remastered textures (+ animated .mcmeta) & exact 3D UVs!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
