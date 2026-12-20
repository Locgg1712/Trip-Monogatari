"""Build V3 Blockbench sources from the V2 gaze studies. Keep UUIDs of inherited bones."""

import base64
import io
import json
import re
import uuid
from pathlib import Path
import numpy as np
from boss_studio import ART, decode, render
from boss_shapes import Sculpt, SHAPES
from PIL import Image, ImageDraw, ImageFont

STUDIO = Path(__file__).resolve().parents[1] / "boss_studio"
OUT = STUDIO / "remaster_v3"

# Surface for the inlay, seven rows of pixel art, silhouette edits about each
# element's centre, then the armed and contact rotations of the signature clip.
DESIGNS = {
    "royal_guard": (
        "shield_main_plate:west",
        "412a7f3e1c0808",
        [
            ("horn_tip_", 1.3, 1.55, 1.2),
            ("shield_point_tip", 1.4, 1.5, 1),
            ("shield_rim_top", 1.3, 1.4, 1.12),
        ],
        {
            "body_torso": [(8, 28, 0), (20, -22, 0)],
            "arm_L": [(58, -28, -15), (82, 18, -5)],
            "li_royal_shield": [(0, 62, 0), (0, 87, 0)],
            "ri_executioner_sword": [(-15, 0, -10), (-52, 0, -14)],
            "cape_root": [(-8, 0, 0), (-35, 0, 0)],
        },
    ),
    "mimic": (
        "lid_dome_top:up",
        "3e414936080c08",
        [
            ("lid_spike_", 1.5, 1.4, 1),
            ("(lower|upper)_fang_outer", 1.25, 1.4, 1.2),
            ("eye_orb", 1.25, 1.3, 1.15),
        ],
        {
            "lid_upper": [(-24, 0, 0), (14, 0, 0)],
            "tongue_1": [(24, 0, 0), (-45, 0, 0)],
            "tongue_2": [(-15, 0, 0), (-30, 0, 0)],
            "mimic_base": [(-8, 0, 0), (12, 0, 0)],
        },
    ),
    "witch_kaidaia": (
        "torso_hunched",
        "18423c187e211e",
        [
            ("hat_brim", 1.23, 1, 1.12),
            ("hat_tip_crumpled", 1.8, 1.7, 1.25),
            ("chaos_orb_core", 1.25, 1.25, 1.25),
        ],
        {
            "arm_r": [(116, -12, 14), (73, 26, 6)],
            "forearm_r": [(25, 0, 0), (5, 0, 0)],
            "hat": [(0, 0, -10), (8, 0, 4)],
            "torso": [(-9, -20, 0), (14, 16, 0)],
        },
    ),
    "witch_malificaia": (
        "chest_corset",
        "081c3e7f3e1c08",
        [("horn_tip_", 1.45, 2.1, 1.55), ("hat_tip_curved", 1.4, 1.8, 1), ("ribbon_lo_", 1.35, 1.2, 1)],
        {
            "arm_l": [(76, 14, -30), (128, 0, -6)],
            "arm_r": [(45, -30, 20), (80, 18, 4)],
            "ribbon_r_upper": [(-22, 0, 18), (-5, 0, 0)],
            "ribbon_l_upper": [(-22, 0, -18), (-5, 0, 0)],
        },
    ),
    "witch_sylvanaia": (
        "cloak_upper_panel:south",
        "1c2241553e2a2a",
        [("hat_brim", 0.91, 1.35, 0.94), ("hat_tip_bent", 1.2, 2.2, 1.3), ("staff_s4", 1.65, 1, 1.65)],
        {
            "arm_r": [(44, 15, 32), (98, -5, 4)],
            "arm_l": [(44, -15, -32), (98, 5, -4)],
            "cloak_lower": [(-20, 0, 0), (-38, 0, 0)],
            "h_head": [(-18, 0, 0), (12, 0, 0)],
        },
    ),
    "fair_challenger": (
        "chest_vest_main",
        "081c3e773e1c08",
        [
            ("hat_prong_C_mid", 1.6, 1.26, 1.25),
            ("hat_bell_", 1.5, 1.5, 1.5),
            ("coat_tail_back_", 1.15, 1.12, 1),
        ],
        {
            "torso_harlequin": [(0, -42, 8), (10, 54, -9)],
            "arm_R_scepter": [(105, -42, 8), (64, 62, 0)],
            "hat_prong_L": [(5, 0, 25), (-8, 0, -8)],
            "floating_cards_group": [(0, -32, 0), (0, 85, 0)],
        },
    ),
    "farseer": (
        "skirt_tabard_front",
        "081c3649361c08",
        [
            ("eye_mid_", 1.6, 1.65, 1.35),
            ("crown_spire_front", 1.45, 1.8, 1.25),
            ("cloth_banner_", 1.15, 1.12, 1),
        ],
        {
            "floating_eyes_orbit": [(0, 48, 0), (0, -75, 0)],
            "celestial_ring_inner": [(0, 0, 50), (0, 0, 120)],
            "celestial_ring_outer": [(0, 0, -45), (0, 0, -105)],
            "h_head": [(-10, 0, 0), (13, 0, 0)],
        },
    ),
    "magnetron": (
        "chest_chassis",
        "6363414141361c",
        [
            ("claw_.*_pole_out", 1.35, 1.55, 1.2),
            ("claw_prong_out_", 1.3, 1.2, 1),
            ("head_ear_", 1.5, 1.3, 1),
        ],
        {
            "arm_L_north": [(48, 0, -36), (90, 24, -6)],
            "arm_R_south": [(48, 0, 36), (90, -24, 6)],
            "magnetic_ring_outer": [(0, 0, -50), (0, 0, -155)],
            "orbiting_debris_group": [(0, -65, 0), (0, 68, 0)],
        },
    ),
    "mega_knight": (
        "back_banner_cloth_r",
        "222a3e081c3e7f",
        [
            ("back_banner_cloth_", 1.26, 1.27, 1),
            ("crown_center_spire", 1.4, 1.75, 1.3),
            ("shield_body_tip", 1.35, 1.48, 1.25),
        ],
        {
            "arm_R": [(107, -15, 25), (10, 10, -6)],
            "forearm_R": [(17, 0, 0), (-44, 0, 0)],
            "torso": [(-16, 0, 0), (18, 0, 0)],
            "leg_R": [(32, 0, 0), (-15, 0, 0)],
            "cape_upper": [(-54, 0, 0), (-8, 0, 0)],
        },
    ),
    "redstone_golem": (
        "hammer_head",
        "081c082a5d2a08",
        [
            ("hammer_head", 1.23, 1.12, 1.2),
            ("helmet_crest", 1.35, 1.8, 1.15),
            ("fist_L_thumb", 1.3, 1.2, 1),
        ],
        {
            "arm_R_hammer": [(145, -15, 16), (23, 10, 0)],
            "torso_engine": [(-16, -20, 0), (29, 17, 0)],
            "back_generator_wheel": [(0, 0, 58), (0, 0, 162)],
            "jaw_stone": [(8, 0, 0), (24, 0, 0)],
        },
    ),
    "the_immortal": (
        "robe_front_tabard",
        "7f22360836227f",
        [
            ("crown_spire_center", 1.45, 1.62, 1.4),
            ("shoulder_horn_tip_", 1.4, 1.55, 1.15),
            ("scythe_royal_banner", 1.18, 1.23, 1),
        ],
        {
            "royal_halo": [(0, 0, 36), (0, 0, 150)],
            "arm_L": [(106, -15, -28), (32, 40, 0)],
            "arm_R": [(42, 0, 32), (134, 0, 5)],
            "jaw": [(22, 0, 0), (4, 0, 0)],
        },
    ),
    "grimgar_bugbear": (
        "forearm_gauntlet_R",
        "1038081e041c02",
        [
            ("horn_._tip", 1.35, 1.6, 1.35),
            ("claw_R_", 1.3, 1.35, 1.3),
            ("forearm_gauntlet_R", 1.17, 1, 1.2),
        ],
        {
            "arm_R_titan": [(142, 0, 20), (12, 9, 0)],
            "forearm_R": [(25, 0, 0), (8, 0, 0)],
            "torso_abyssal": [(-23, -20, 0), (35, 18, 0)],
            "chain_waist_R": [(-14, 0, 10), (25, 0, -8)],
        },
    ),
    "morbex_feared": (
        "tabard_front",
        "1e21404041211e",
        [
            ("scythe_blade_outer", 1.4, 1.18, 1.35),
            ("horn_tip_", 1.35, 1.65, 1.4),
            ("lantern_cage", 1.12, 1.18, 1.12),
        ],
        {
            "arm_R_scythe": [(72, -48, 29), (60, 62, 3)],
            "torso_plague": [(-6, -35, 0), (12, 42, 0)],
            "lanterns_chains": [(0, 14, 16), (0, -32, -21)],
            "bone_halo_floating": [(0, 0, 32), (0, 0, 110)],
        },
    ),
    "blighted_marrow": (
        "pelvis_rag_front",
        "22413e083e4122",
        [
            ("skull_crest_", 1.28, 1.6, 1.1),
            ("dorsal_spike_[13]", 1.15, 1.34, 1.1),
            ("extra_claw_upper", 1.3, 1.25, 1.2),
        ],
        {
            "torso_colossus": [(-12, 0, 0), (17, 0, 0)],
            "tail_1": [(12, -25, 0), (-5, 22, 0)],
            "tail_2": [(9, -16, 0), (-8, 10, 0)],
            "back_appendages_L": [(0, 10, -32), (0, -32, 10)],
            "back_appendages_R": [(0, -10, 32), (0, 32, -10)],
            "jaw_lower": [(10, 0, 0), (32, 0, 0)],
        },
    ),
    "blazing_devil": (
        "torso_chest",
        "080c2e6b773e1c",
        [
            ("horn_tip_", 1.55, 1.8, 1.6),
            ("spine_spike_[135]", 1.3, 1.5, 1.15),
            ("lower_tusk_", 1.32, 1.5, 1.2),
        ],
        {
            "arm_right": [(136, -26, 10), (80, 14, 0)],
            "forearm_right": [(26, 0, 0), (4, 0, 0)],
            "body": [(-14, -32, 0), (23, 24, 0)],
            "jaw_lower": [(8, 0, 0), (32, 0, 0)],
        },
    ),
    "forsaken": (
        "tabard_front",
        "082a492a081c08",
        [
            ("wing_thumb_spur_", 1.5, 1.75, 1.2),
            ("crown_prong_center", 1.2, 1.9, 1.3),
            ("claw_mid_", 1.3, 1.4, 1),
        ],
        {
            "wing_right_in": [(0, 26, -12), (0, -20, 20)],
            "wing_left_in": [(0, -26, 12), (0, 20, -20)],
            "arm_left": [(22, -15, 26), (76, 12, 5)],
            "h_head": [(-10, 18, 5), (-20, -14, 0)],
            "jaw": [(10, 0, 0), (41, 0, 0)],
            "torso": [(-14, 0, 0), (24, 0, 0)],
        },
    ),
    "warped_mosco": (
        "thorax_chest",
        "08492a1c2a4922",
        [
            ("antenna_.*_fork", 1.5, 1.8, 1.65),
            ("mandible_.*_fang", 1.35, 1.5, 1.3),
            ("blood_sac_core", 1.15, 1.12, 1.15),
        ],
        {
            "wings": [(18, 0, 0), (-22, 0, 0)],
            "thorax": [(-12, 0, 0), (25, 0, 0)],
            "proboscis": [(25, 0, 0), (-32, 0, 0)],
            "abdomen": [(18, 0, 0), (-22, 0, 0)],
        },
    ),
    "hullbreaker": (
        "torso_front_core:west",
        "00251249122500",
        [
            ("upper_fang_[02]", 1.22, 1.6, 1.18),
            ("sensory_horn_", 1.4, 1.3, 1.35),
            ("eye_.*_orb", 1.27, 1.3, 1.2),
        ],
        {
            "lower_jaw": [(34, 0, 0), (2, 0, 0)],
            "head": [(-10, 0, 0), (11, 0, 0)],
            "tail_base": [(0, -16, 0), (0, 21, 0)],
            "caudal_upper": [(0, -16, 0), (0, 8, 0)],
        },
    ),
    "tremorzilla": (
        "pectoral_plate_left",
        "081c362a361c08",
        [
            ("back_plate_0[135]_crystal_peak", 1.4, 1.57, 1.25),
            ("neck_plate_.*crystal_peak", 1.32, 1.4, 1.2),
            ("nuclear_core_heart", 1.16, 1.16, 1.2),
        ],
        {
            "neck": [(-12, -30, 0), (4, 29, 0)],
            "head": [(-5, -17, 0), (12, 17, 0)],
            "lower_jaw": [(15, 0, 0), (37, 0, 0)],
            "tail": [(0, 14, 0), (0, -20, 0)],
        },
    ),
    "void_worm": (
        "cranium_main",
        "3e412e292e013e",
        [
            ("head_dorsal_fin", 1.55, 1.72, 1.23),
            ("segment_0[13579]_dorsal_ridge", 1.25, 1.48, 1),
            ("(upper|lower)_fang_", 1.3, 1.4, 1.2),
        ],
        {
            "head": [(-9, -16, 0), (14, 8, 0)],
            "mandible_right": [(0, -32, 0), (0, 4, 0)],
            "mandible_left": [(0, 32, 0), (0, -4, 0)],
            "tail_tip": [(0, 22, 0), (0, -32, 0)],
        },
    ),
    "luxtructosaurus": (
        "chest_volcanic_core",
        "08081422417f22",
        [
            ("dorsal_spike_.*bulb", 1.45, 1.5, 1.35),
            ("shoulder_spike_main_", 1.3, 1.6, 1.2),
            ("neck_spike_", 1.3, 1.34, 1.1),
        ],
        {
            "neck_base": [(-12, 0, 0), (19, 0, 0)],
            "neck_upper": [(8, 0, 0), (-16, 0, 0)],
            "lower_jaw": [(15, 0, 0), (33, 0, 0)],
            "tail_middle": [(0, 19, 0), (0, -20, 0)],
        },
    ),
}


def uid(key):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, "trip-monogatari/remaster/" + key))


def clip(name, bones, poses):
    tracks = {}
    for i, (bone, (ready, hit)) in enumerate(poses.items()):
        key = bones[bone]
        frames = []
        # Brace, hold through the cue, snap at 0.8s, then settle.
        for t, v in [
            (0, [0] * 3),
            (0.5 + 0.04 * i, ready),
            (0.71, ready),
            (0.8, hit),
            (1.04, np.array(hit) * 0.72),
            (1.6, [0] * 3),
        ]:
            frames.append(
                dict(
                    channel="rotation",
                    time=round(t, 3),
                    uuid=uid(f"{name}/{bone}/{t}"),
                    interpolation="linear",
                    color=-1,
                    data_points=[dict(zip("xyz", map(str, v)))],
                )
            )
        tracks[key] = dict(name=bone, type="bone", keyframes=frames)
    return dict(
        name="v4_signature",
        uuid=uid(name),
        loop="once",
        override=False,
        length=1.6,
        snapping=20,
        animators=tracks,
    )


def make(name):
    key, sigil, edits, poses = DESIGNS[name]
    model = json.loads((STUDIO / "gaze" / f"{name}.bbmodel").read_bytes())
    model["name"] = name + "_v3"
    for pattern, *scale in edits:
        targets = [e for e in model["elements"] if re.match(pattern, e["name"]) and "faces" in e]
        assert targets, (name, pattern)
        for el in targets:
            lo, hi = map(np.array, (el["from"], el["to"]))
            change = (hi - lo) * (np.array(scale) - 1) / 2
            el["from"] = (lo - change).round(4).tolist()
            el["to"] = (hi + change).round(4).tolist()
    panel, side = (key + ":north").split(":")[:2]
    e = next(e for e in model["elements"] if e["name"] == panel)
    x, y, r, b = map(int, e["faces"][side]["uv"])
    size = min(abs(x - r), abs(b - y)) // 8
    assert size
    dx = (x + r - 7 * size) // 2
    dy = (y + b - 7 * size) // 2
    ink, gold = ART[name][:2]
    if name in SHAPES:
        rig = Sculpt(model, uid)
        SHAPES[name](rig)
    for idx, texture in enumerate(model["textures"]):
        im = decode(texture)
        pen = ImageDraw.Draw(im)
        for j, bits in enumerate(bytes.fromhex(sigil)):
            for i in range(7):
                a = dx + i * size
                c = dy + j * size
                lit = bits & (64 >> i)
                color = "#" + gold if lit else ("#" + ink if idx == 0 else (0, 0, 0, 0))
                pen.rectangle((a, c, a + size - 1, c + size - 1), fill=color)
        if name=="royal_guard":
            # Dye the existing crimson cloth and banner pixels in house blue.
            for u in range(im.width):
                for v in range(im.height):
                    red,green,blue,alpha=im.getpixel((u,v))
                    if red>green*1.6 and blue>green*.85 and red>blue*1.35:
                        im.putpixel((u,v),(green//2,int(red*.59),min(255,red+46),alpha))
        if name in SHAPES:
            rig.surface(im, idx>0)
        stream = io.BytesIO()
        im.save(stream, "PNG")
        texture["source"] = "data:image/png;base64," + base64.b64encode(stream.getvalue()).decode()
    bones = {g["name"]: g["uuid"] for g in model["groups"]}
    model["animations"].append(clip(name, bones, poses))
    return model


def sheet():
    OUT.mkdir(exist_ok=True)
    grid = Image.new("RGB", (7 * 256, 3 * 290), "#151a27")
    pen = ImageDraw.Draw(grid)
    for i, name in enumerate(DESIGNS):
        model = make(name)
        (OUT / f"{name}.bbmodel").write_text(
            json.dumps(model, ensure_ascii=False, separators=(",", ":")) + "\n"
        )
        x, y = i % 7 * 256, i // 7 * 290
        grid.paste(
            render(
                model,
                decode(model["textures"][0]),
                256,
                -34 if name in ("hullbreaker", "void_worm") else -24,
            ),
            (x, y),
        )
        pen.text(
            (x + 128, y + 267),
            name.replace("_", " ").title(),
            fill="#f1cf8b",
            anchor="mm",
            font=ImageFont.load_default(size=17),
        )
    grid.save(OUT / "lineup.png")


if __name__ == "__main__":
    sheet()
