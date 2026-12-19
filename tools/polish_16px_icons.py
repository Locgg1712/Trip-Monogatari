#!/usr/bin/env python3
"""Hand-crafted 16x16 Vanilla Minecraft (Jappa 1.14+) pixel-art polish for 16 icons
whose internal runes/gems/cores lost contrast during automatic downsampling.

Also regenerates out/item_audit/new_items_16px_mc_gui.png so we can verify every icon
side-by-side next to genuine repo 16x16 items (whq/ & fish/).
"""
from __future__ import annotations

from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
RP_ITEM = ROOT / "resourcepack" / "trip_monogatari" / "assets" / "trip_monogatari" / "textures" / "item"


def paint(rel: str, grid: list[str], palette: dict[str, str]) -> None:
    assert len(grid) == 16 and all(len(r) == 16 for r in grid), f"Bad grid for {rel}"
    im = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    px = im.load()
    for y, row in enumerate(grid):
        for x, ch in enumerate(row):
            if ch == ".":
                continue
            hx = palette[ch].lstrip("#")
            px[x, y] = (int(hx[0:2], 16), int(hx[2:4], 16), int(hx[4:6], 16), 255)
    out = RP_ITEM / f"{rel}.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    im.save(out, "PNG")


def apply_all() -> int:
    count = 0

    # 1. element_focus — Ornate gold compass medallion with 4 vivid elemental gems (Fire/Water/Air/Earth)
    paint("element_focus", [
        "................",
        "......OOOO......",
        "....OOGGGGOO....",
        "...OGGRRYYGGO...",
        "..OGGGRRRRGGGO..",
        "..OGggGRRggGGO..",
        ".OGGBgYYYYgEMGO.",
        ".OGBBBYWWYEEEMO.",
        ".OGBBBYWWYEEEMO.",
        ".OGGBgYYYYgEMGO.",
        "..OGggGAAggGGO..",
        "..OGGGAAAAGGGO..",
        "...OGGAAAAGGO...",
        "....OOGGGGOO....",
        "......OOOO......",
        "................",
    ], {
        "O": "#4A310B", "g": "#8C6318", "G": "#C99628", "Y": "#F5D04E", "W": "#FFF7C2",
        "R": "#E6392E",  # Fire (top)
        "B": "#2296F3",  # Water (left)
        "E": "#37D65B", "M": "#1B8A3A",  # Earth (right)
        "A": "#8CEFE8",  # Air (bottom)
    }); count += 1

    # 2. amber_curiosity_summon — Glowing golden amber orb with crisp tiny dark prehistoric beetle
    paint("summon/amber_curiosity_summon", [
        "................",
        "......OOOO......",
        "....OOYYYYOO....",
        "...OYWWYLLLYO...",
        "..OYWWLYAAALYO..",
        "..OYLLAYDYaLYO..",
        ".OYLLA.D.D.LRYO.".replace(".", "A"),
        ".OYLLALDDDALRRO.",
        ".OYLLA.DDD.LRRO.".replace(".", "A"),
        ".OYLLALDDDALRRO.",
        "..OYALa.D.aLRO..".replace(".", "A"),
        "..OYALLAAALRRO..",
        "...OYALLLRRRO...",
        "....OORRRROO....",
        "......OOOO......",
        "................",
    ], {
        "O": "#4D2006", "R": "#A6440A", "A": "#D96B11", "L": "#F59C1A",
        "Y": "#FFD447", "W": "#FFF4B0", "D": "#3B1B0B", "a": "#633116",
    }); count += 1

    # 3. trophy/hullbreaker — Deep-sea bronze diving lantern with luminous cyan window
    paint("trophy/hullbreaker", [
        "................",
        "......OOOO......",
        "......O..O......",
        ".....OBBBBO.....",
        "....OBGGGGGO....",
        "...OBBBGGGBBO...",
        "..OBGBCCCCBGBO..",
        "..OBBCWWWWCBBO..",
        "..OBBCWCCWCBBO..",
        "..OBBCWWWWCBBO..",
        "..OBGBCCCCBGBO..",
        "...OBBBGGGBBO...",
        "...OBBGGGGbBO...",
        "....OBBBBBBO....",
        ".....OOOOOO.....",
        "................",
    ], {
        "O": "#24190E", "B": "#5E4326", "b": "#4A331C", "G": "#A87C3E",
        "C": "#2EC4D6", "W": "#C2FAFF",
    }); count += 1

    # 4. focus/blighted_plague_bell — Classic flared bronze bell dripping vivid toxic lime venom
    paint("focus/blighted_plague_bell", [
        "................",
        ".......OO.......",
        "......OggO......",
        ".....OGMMGO.....",
        "....OGMLLMgO....",
        "....OGMLMMgO....",
        "....OGMMMMgO....",
        "...OGMMLLMMgO...",
        "...OGMMMMMMgO...",
        "..OGGMMMMMMgGO..",
        ".OGGGGGMMGGGgGO.",
        ".OOOVTTTTTTVOOO.",
        "...O.VTWV.TV....",
        ".....VO.O.VO....",
        ".....O.....O....",
        "................",
    ], {
        "O": "#1D2414", "G": "#56633B", "g": "#3A4528", "M": "#7C914E", "L": "#A9BD6E",
        "V": "#349E1C", "T": "#73E82E", "W": "#D6FF8F",
    }); count += 1

    # 5. summon/abyssal_pearl_summon — Golden-caged glowing sea-pearl with teal coral
    paint("summon/abyssal_pearl_summon", [
        "................",
        "......OOOO......",
        ".....OGYYGO..C..",
        "....OGY..YGOCC..",
        "...OG.WWWW.GO...",
        "..OG.WPPPPW.GO..",
        "..OGYWPWWPWYGO..",
        "..OG.WPBBPW.GO..",
        "..OGYWPBBPWYGO..",
        "..OG.WBBBBW.GO..",
        "...OG.BBBB.GO...",
        "...OGGYGGYGGO...",
        "..C.OOGYYGOO.c..",
        ".CC...OOOO...c..",
        "................",
        "................",
    ], {
        "O": "#2E2312", "G": "#8C6D32", "Y": "#E0B956",
        "W": "#F0FDFF", "P": "#9CEEFF", "B": "#2CA0C7",
        "C": "#31C4C4", "c": "#1C6E75",
    }); count += 1

    # 6. spirit/spirit_soul_tide — Luminous sapphire-cyan teardrop with crisp orbiting aqua wave ring
    paint("spirit/spirit_soul_tide", [
        "................",
        ".......OO.......",
        "......OCCO......",
        ".....OCWWCO.....",
        "....OCWCCWCO....",
        "....OCBBBBCO....",
        "...OCBCCCCBCO...",
        ".OOOCBCCCCBCOOO.",
        "OCWWBBBBBBBBWWCO",
        ".OOWWCCCCCCWWOO.",
        "..OOBBCCCCBBOO..",
        "...OOBBBBBBOO...",
        "....OOBBBBOO....",
        ".....OOBBOO.....",
        "......OOOO......",
        "................",
    ], {
        "O": "#0A224A", "B": "#1356B8", "C": "#2EC6FF", "W": "#D6FCFF",
    }); count += 1

    # 7. spirit/spirit_soul_gale — Mint-white faceted wind crystal with crisp swirling air ring
    paint("spirit/spirit_soul_gale", [
        "................",
        ".......OO.......",
        "......OWWO......",
        ".....OWMMWO.....",
        "....OWMMMMWO..O.",
        "..O.OTMWWMTWO.O.",
        ".OWWOTMMMMTOWWO.",
        ".OOWOTMMMMTOWOO.",
        "..OOOTTTTTTOOO..",
        "...OOWWMMWWOO...",
        "...OOTTTTTTOO...",
        "....OOTMMTOO....",
        ".....OOTTOO.....",
        "......OOOO......",
        "................",
        "................",
    ], {
        "O": "#1C454A", "T": "#47A8A8", "M": "#8FF0DC", "W": "#F2FFFF",
    }); count += 1

    # 8. bending/water_1 — Sapphire rune tablet with crisp bright cyan wave crest
    paint("bending/water_1", [
        "................",
        "...OOOOOOOOOO...",
        "..OBBBBBBBBBBO..",
        "..OBCCCCCCCCBO..",
        "..OBCBWWWWBCBO..",
        "..OBCWWCCWWCBO..",
        "..OBCWCCCCBCBO..",
        "..OBCWCCWWBCBO..",
        "..OBCWWWWWWCBO..",
        "..OBCCCCCCCCBO..",
        "..OBDDDDDDDDBO..",
        "..OBBDDDDDDBBO..",
        "..OBBBBBBBBBBO..",
        "...OOOOOOOOOO...",
        "................",
        "................",
    ], {
        "O": "#0A2042", "D": "#123C7A", "B": "#1D65BF", "C": "#33A2E6", "W": "#B8F7FF",
    }); count += 1

    # 9. bending/water_2 — Aquamarine silver shield medallion with crisp wave emblem
    paint("bending/water_2", [
        "................",
        ".....OOOOOO.....",
        "...OOSSSSSSOO...",
        "..OSSCCCCCCSSO..",
        "..OSCBWWWWBCSO..",
        ".OSCBWCCCCWBCSO.",
        ".OSCBWCWWCWBCSO.",
        ".OSCBWCCCCWBCSO.",
        ".OSCBWWCCWWBCSO.",
        ".OSCCBWCCWBCCSO.",
        "..OSCCBWWBCCSO..",
        "..OSSCCCCCCSSO..",
        "...OOSSSSSSOO...",
        ".....OOOOOO.....",
        "................",
        "................",
    ], {
        "O": "#0E2D45", "S": "#9DC3D4", "B": "#165C9E", "C": "#38B6E8", "W": "#E0FCFF",
    }); count += 1

    # 10. bending/air_1 — Pale teal sky tablet with crisp white sweeping wind gusts
    paint("bending/air_1", [
        "................",
        "...OOOOOOOOOO...",
        "..OTTTTTTTTTTO..",
        "..OTMMMMMMMMTO..",
        "..OTMTTTTTTWMO..",
        "..OTMWWWWWWMWO..",
        "..OTMTTTTTTTMO..",
        "..OTMWWWWWWWMO..",
        "..OTMMMMMMTWMO..",
        "..OTMWWWWWMMMO..",
        "..OTDDDDDDDDTO..",
        "..OTTDDDDDDTTO..",
        "..OTTTTTTTTTTO..",
        "...OOOOOOOOOO...",
        "................",
        "................",
    ], {
        "O": "#243F42", "D": "#456F75", "T": "#6DA3A8", "M": "#9FD6D4", "W": "#F2FFFF",
    }); count += 1

    # 11. bending/air_2 — Silver-mint tornado medallion with crisp spinning funnel
    paint("bending/air_2", [
        "................",
        ".....OOOOOO.....",
        "...OOSSSSSSOO...",
        "..OSSTTTTTTSSO..",
        "..OSTMWWWWMTSO..",
        ".OSTMMTTTTMMTSO.",
        ".OSTTMWWWWMTTSO.",
        ".OSTTTMMMMTTTSO.",
        ".OSTTTTWWTTTTSO.",
        ".OSTTTMMMMTTTSO.",
        "..OSTTTMMTTTSO..",
        "..OSSTTTTTTSSO..",
        "...OOSSSSSSOO...",
        ".....OOOOOO.....",
        "................",
        "................",
    ], {
        "O": "#233C40", "S": "#B8D6D6", "T": "#5C9C9C", "M": "#9BEEDB", "W": "#FFFFFF",
    }); count += 1

    # 12. bending/earth_1 — Basalt stone tablet with crisp jagged amber-gold stone pillars
    paint("bending/earth_1", [
        "................",
        "...OOOOOOOOOO...",
        "..OBBBBBBBBBBO..",
        "..OBSSSSSSSSBO..",
        "..OBSSSYSSSSBO..",
        "..OBSSYYYSSSBO..",
        "..OBSSYAYYSSBO..",
        "..OBYAYAYYYSBO..",
        "..OBYAYAYAYSBO..",
        "..OBYYYYYYYSBO..",
        "..OBDDDDDDDDBO..",
        "..OBBDDDDDDBBO..",
        "..OBBBBBBBBBBO..",
        "...OOOOOOOOOO...",
        "................",
        "................",
    ], {
        "O": "#211E1A", "D": "#3B342D", "B": "#595047", "S": "#7A7064", "A": "#A67732", "Y": "#E6B84C",
    }); count += 1

    # 13. bending/earth_2 — Mossy granite bronze medallion with crisp stone shield emblem
    paint("bending/earth_2", [
        "................",
        ".....OOOOOO.....",
        "...OOMGGGGGMO...",
        "..OGGBBBBBBGGO..",
        "..OGBYYYYYYBGO..",
        ".OGBYSSSSSSYBGO.",
        ".OGBYSSDDSSYBGO.",
        ".OGBYSSDSSSYBGO.",
        ".OGBYSSSDSSYBGO.",
        ".OGGBYSSSSYBGO..",
        "..OGGBYSSYBGGO..",
        "..OOGGBYYBGGMO..",
        "...OOMGGGGMOO...",
        ".....OOOOOO.....",
        "................",
        "................",
    ], {
        "O": "#1F2417", "M": "#4F7D31", "G": "#8F7641", "B": "#4A433B",
        "S": "#998F82", "D": "#332E28", "Y": "#E0B954",
    }); count += 1

    # 14. relic/farseer_oracle_eye — Crisp violet-gold arcane eye with vivid lavender pupil
    paint("relic/farseer_oracle_eye", [
        "................",
        "......OOOO......",
        "....OOGYYGOO....",
        "...OGVPPPPVGGO..",
        "..OGVPWWWWPVGO..",
        "..OVPWLLLLWPVO..",
        ".OGVPLWDWWLPVGO.",
        ".OYVPLWDDWLPVYO.",
        ".OYVPLWDDWLPVYO.",
        ".OGVPLWWWWLPVGO.",
        "..OVPWLLLLWPVO..",
        "..OGVPWWWWPVGO..",
        "...OGVPPPPVGGO..",
        "....OOGYYGOO....",
        "......OOOO......",
        "................",
    ], {
        "O": "#241433", "G": "#9E7828", "Y": "#F0CA54", "V": "#592A8A",
        "P": "#8F4ED9", "L": "#C78FFF", "W": "#F5E6FF", "D": "#210B33",
    }); count += 1

    # 15. relic/morbex_soul_ring — Dark crimson-amethyst spiked ring with glowing magenta gem
    paint("relic/morbex_soul_ring", [
        "................",
        "......OOOO......",
        ".....OMWWMO.....",
        "...O..MMMM..O...",
        "..OGOOOMMOOOGO..",
        ".OOGV..OO..VGOO.",
        "..OGV......VGO..",
        ".OOGV......VGOO.",
        "..OGV......VGO..",
        "..OGVV....VVGO..",
        "...OGVVVVVVGO...",
        "....OGGGGGGO....",
        ".....OOOOOO.....",
        "................",
        "................",
        "................",
    ], {
        "O": "#260B1E", "G": "#6E234E", "V": "#A82A5E", "M": "#E6388C", "W": "#FFC2EB",
    }); count += 1

    # 16. relic/ironclad_counter_gauntlets — Steel-blue knight gauntlet with clear fingers, cuff & cyan rune
    paint("relic/ironclad_counter_gauntlets", [
        "................",
        "......OOOO......",
        "....OOLLLLOO....",
        "...OLSSSSSSLO...",
        "...OLSCWWCSLO...",
        "...OLSCCCCSLO...",
        "..OOSLSSSSLSOO..",
        ".OODDSDDDDDSDOO.",
        ".OLSDOLSDOLSDO..",
        ".OLSDOLSDOLSDO..",
        ".OODDOODDOODDO..",
        "..OO..OO..OO....",
        "................",
        "................",
        "................",
        "................",
    ], {
        "O": "#1D2430", "D": "#3A475C", "S": "#6B7E99", "L": "#A8BBD4",
        "C": "#38D9E8", "W": "#E0FCFF",
    }); count += 1

    return count


def rebuild_preview() -> None:
    # Build complete 90 + 10 reference authentic Minecraft GUI overview
    from slice_nano_banana_items import SHEETS
    items: list[tuple[str, Path]] = []
    for _, _, _, names in SHEETS:
        for rel in names:
            if rel:
                items.append((rel, RP_ITEM / f"{rel}.png"))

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
    all_rows = items + [(k, p) for k, p in refs if p.exists()]

    grid_cols = 10
    cell_px = 104
    grid_rows = (len(all_rows) + grid_cols - 1) // grid_cols
    canvas = Image.new("RGB", (grid_cols * cell_px, grid_rows * cell_px), (198, 198, 198))
    draw = ImageDraw.Draw(canvas)
    for i, (rel, path) in enumerate(all_rows):
        rr, cc = divmod(i, grid_cols)
        sx, sy = cc * cell_px + 18, rr * cell_px + 8
        draw.rectangle([sx - 2, sy - 2, sx + 66, sy + 66], fill=(139, 139, 139))
        draw.line([(sx - 2, sy - 2), (sx + 66, sy - 2)], fill=(55, 55, 55), width=2)
        draw.line([(sx - 2, sy - 2), (sx - 2, sy + 66)], fill=(55, 55, 55), width=2)
        draw.line([(sx - 1, sy + 66), (sx + 66, sy + 66)], fill=(255, 255, 255), width=2)
        draw.line([(sx + 66, sy - 1), (sx + 66, sy + 66)], fill=(255, 255, 255), width=2)
        im = Image.open(path).convert("RGBA").resize((64, 64), Image.Resampling.NEAREST)
        canvas.paste(im, (sx, sy), im)
        short = rel.split("/")[-1][:14]
        draw.text((cc * cell_px + 6, rr * cell_px + 80), short, fill=(140, 20, 20) if rel.startswith("REF:") else (40, 40, 40))

    out = ROOT / "out" / "item_audit" / "new_items_16px_mc_gui.png"
    canvas.save(out, "PNG")
    print(f"Saved polished MC GUI overview: {out}")


if __name__ == "__main__":
    n = apply_all()
    print(f"Polished {n} crisp 16x16 Vanilla Minecraft icons.")
    rebuild_preview()
