"""Part 2: independent, editable cast objects. Coordinates in the encounter table
use Minecraft local left/up/forward. Geometry and keys use Blockbench pixels.
"""

import json
from math import cos, radians, sin
from pathlib import Path

from build_world_props import PALETTES, Prop

# Dark metal, mid metal, bevel, charge, light and highlight vary by faction.
THEMES = {
    "forsaken": "182032 2d4257 7590a2 147881 3aebe0 c7ffff",
    "warped_mosco": "211530 582454 995b90 94163e f03767 ffb4ab",
    "mega_knight": "1a1d32 413960 888abe 993535 ff773b ffe18f",
    "redstone_golem": "271821 583836 977363 a61a19 ff3526 ffc963",
    "master_samurai": "141326 422438 8f555c b61a38 ff4652 ffd9b0",
    "the_immortal": "192329 414741 a09770 246353 5bddab e1fff2",
    "grimgar_bugbear": "211822 573733 98634c a34326 ff9b36 fff7ac",
    "morbex_feared": "170f25 352449 725e83 592087 bd64ff b5ffeb",
    "blighted_marrow": "2b1e27 583b40 b2906e 528034 bbec51 ffffd0",
    "blazing_devil": "210f22 482238 a64a38 b5251e ff7514 fff197",
    "mimic": "211421 5f312e b36a34 b35523 ffb925 fff4a8",
    "royal_guard": "19243a 374775 778cba ae621c ffb53c fff7bc",
    "witch_kaidaia": "211534 4c2c66 936fa9 752396 f179ed fff7d8",
    "fair_challenger": "22152e 532447 9f5664 a24b29 ffd264 fffbdd",
    "farseer": "14132c 2b295e 746bb8 2933a9 66d7ff fffaff",
    "magnetron": "1b1823 4d4954 878599 9e3923 ff773c a3faff",
}
for boss, colors in THEMES.items():
    PALETTES[boss] = colors.split() + ["e6c69c", "fcf0d6", "ab5532", "e8a752", "592442", "fd5973"]


def fan(radius, angles, step=0, z=0):
    return [
        (round(radius * sin(radians(a)), 3), round(z + radius * cos(radians(a)), 3), i * step)
        for i, a in enumerate(angles)
    ]


# Sculpture, motion, one or more (left, forward, delay from first contact) anchors.
# Each anchor is ONE independently animated display, never one display per cube.
SHOTS = {
    "ForsakenShadowPounce": ("talon", "drop", [(0, 6, 0)]),
    "ForsakenAbyssalDarkness": ("mask", "rise", [(-4, 5, 0), (4, 5, 12), (0, -6, 24)]),
    "ForsakenEcho": ("disc", "bolt", [(0, 9, 0), (6, 5, 10)]),
    "ForsakenBell": ("bell", "swing", [(4, 6, 0), (-4, 6, 0)]),
    "ForsakenBurial": ("spire", "rise", [(0, 3, 0), (0, 5.5, 6), (2.5, 7.5, 12), (4.5, 9.5, 18)]),
    "MoscoPounceSlam": ("claw", "drop", fan(3.4, [45, 135, 225, 315], z=5)),
    "MoscoHemolymphSpray": ("drop", "arc", fan(6, [-40, -14, 14, 40], 6)),
    "MoscoBloodFrenzy": ("wing", "sweep", [(-3, 6, 0), (3, 6, 14)]),
    "MoscoLarva": ("cocoon", "hatch", [(-3, 6, 0), (0, 8, 10), (3, 10, 20)]),
    "MoscoRotor": ("rotor", "orbit", fan(4, [0, 90, 180, 270])),
    "MoscoSiphon": ("needle", "bolt", [(0, 7, 0)]),
    "MegaLeapSlam": ("mace", "drop", [(-1.5, 5, 0), (1.5, 5, 0)]),
    "MegaIronCharge": ("ram", "thrust", [(0, 1.2, 0)]),
    "MegaQuakeCombo": ("fault", "rise", [(-3.5, 6, 0), (3.5, 6, 10), (0, 6, 20)]),
    "MegaChain": ("chain", "bolt", [(0, 8, 0), (-2, 5, 12), (2, 5, 12)]),
    "MegaBuckler": ("buckler", "sweep", fan(3, [-110, -45, 45, 110])),
    "RedstoneSlam": ("piston", "drop", [(0, 3, 0), (-2.5, 6, 0), (0, 6, 0), (2.5, 6, 0)]),
    "RedstoneMineField": ("mine", "arm", [(-3, 5, 0), (0, 8, 0), (3, 5, 0)]),
    "RedstoneOverload": ("coil", "pulse", [(-3.5, 5, 0), (3.5, 5, 6), (-3.5, 9, 12)]),
    "RedstonePiston": ("press", "pinch", [(-2.4, 5, 0), (2.4, 5, 0)]),
    "RedstoneFuse": ("fuse", "hatch", [(-3, 4, 0), (3, 7, 8), (-3, 10, 16)]),
    "ShogunIaidoDash": ("katana", "thrust", [(0, 6, 0)]),
    "ShogunParryCounter": ("tsuba", "guard", [(0, 2, 0)]),
    "ShogunCrimsonStorm": ("saber", "drop", [(x, z, 0) for x in (-4, 4) for z in (5, 7, 9)]),
    "ShogunSheath": ("brush", "sweep", [(-2, 4, 8), (2, 8, 8), (2, 4, 8), (-2, 8, 8)]),
    "ShogunMoon": ("doll", "swing", [(4, 6, 0), (-4, 6, 0)]),
    "ImmortalBurrowAmbush": ("fin", "rise", [(0, 6, 0)]),
    "ImmortalSoulBite": ("fang", "pinch", [(-0.6, 2.5, 0), (0.6, 2.5, 0)]),
    "ImmortalUndyingSurge": ("shell", "hatch", [(-3.5, 4, 0), (3.5, 4, 8), (0, 8, 16)]),
    "ImmortalGrasp": ("fingers", "pinch", [(-0.7, 4, 0), (0.7, 4, 0)]),
    "ImmortalHusk": ("husk", "fall", [(0, 4.5, 0)]),
    "GrimgarEarthquakeSmash": ("ridge", "rise", fan(6, [-35, 0, 35])),
    "GrimgarFrenzyCleave": ("axe", "sweep", [(0, 3.5, 0), (0, 3.5, 12)]),
    "GrimgarWarlordRampage": ("horn", "pulse", [(0, 6, 0), (5, 6, 16)]),
    "GrimgarBoulder": ("boulder", "bounce", [(0, 6, 0)]),
    "GrimgarDrum": ("drum", "pulse", fan(6, [-60, 0, 60], 10)),
    "MorbexDreadBarrage": ("skull", "bolt", fan(8, [-30, -15, 15, 30])),
    "MorbexVoidRitual": ("seal", "swing", [(-3, 3, 0), (3, 9, 0), (0, 6, 12)]),
    "MorbexSoulHarvest": ("scythe", "return", [(0, 8, 0)]),
    "MorbexLantern": ("lantern", "swing", [(0, 5, 0)]),
    "MorbexTithe": ("orb", "pinch", [(-0.5, 6, 0), (0.5, 6, 0)]),
    "MarrowPlagueNova": ("spore", "arc", fan(3.5, [-40, 0, 40])),
    "MarrowBlightCleave": ("bone", "sweep", [(0, 3, 0)]),
    "MarrowPestilenceStorm": ("bloom", "hatch", [(-3.8, 6, 0), (3.8, 6, 0)]),
    "MarrowPods": ("pod", "hatch", [(-3, 5, 0), (0, 7.5, 10), (3, 10, 20)]),
    "MarrowGraft": ("ribs", "rise", [(0, 6, 0)]),
    "DevilHellfireTrident": ("trident", "bolt", [(0, 7, 0)]),
    "DevilInfernoDive": ("flame", "drop", [(0, 4, 0), (0, 8, 0)]),
    "DevilBrimstoneNova": (
        "petal",
        "thrust",
        fan(6, [0, 120, 240]) + [(x, z, 16) for x, z, _ in fan(6, [30, 150, 270])],
    ),
    "DevilBrand": ("brand", "drop", [(-2, -4, 0), (0, -4, 0), (2, -4, 0)]),
    "DevilKiln": ("gate", "pinch", [(-2.6, 4, 0), (2.6, 4, 0)]),
    "MimicTongueLash": ("slime", "arc", [(0, 3, 0), (0, 6, 0)]),
    "MimicLeapingChomp": ("teeth", "pinch", [(-0.55, 4, 0), (0.55, 4, 0)]),
    "MimicCoinTrap": ("coin", "spin", [(-2.5, 5, 0), (2.5, 5, 0)]),
    "GuardSpearThrust": ("spear", "thrust", [(0, 5, 0)]),
    "GuardPhalanxWall": ("shield", "wall", [(-1.6, 2, 0), (0, 2, 0), (1.6, 2, 0)]),
    "GuardBannerPin": ("banner", "rise", [(0, 6, 0)]),
    "WitchSummonSisters": ("book", "swing", [(-3, 2.5, 18), (3, 2.5, 32)]),
    "WitchHexPotion": ("bottle", "arc", [(0, 6, 0)]),
    "WitchCovenRitual": ("candle", "rise", fan(3.4, [0, 120, 240], z=6)),
    "WitchMirrorDebt": ("mirror", "swing", [(0, 6, 0), (2, 6, 6)]),
    "ChallengerRoyalCleave": ("crown", "sweep", [(0, 2.5, 0)]),
    "ChallengerJudgmentThrust": ("rapier", "thrust", [(0, 6, 0)]),
    "ChallengerScale": ("pan", "drop", [(-3, 5, 0)]),
    "ChallengerDuel": ("flag", "contract", fan(5, [-90, 90, 180])),
    "FarseerPsychicBeam": ("eye", "bolt", [(0, 4, 0), (0, 8, 0), (0, 12, 0)]),
    "FarseerMindShatter": ("prism", "pinch", [(-1.4, 6, 0), (1.4, 6, 0)]),
    "FarseerAfterimage": ("glass", "hatch", [(-2, 5, 0), (0, 7.5, 6), (2, 10, 12)]),
    "FarseerEclipse": ("moon", "swing", [(0, 9, 0), (-2, 7, 6), (2, 5, 12)]),
    "MagnetronMagneticPull": ("magnet", "return", [(0, 5, 0)]),
    "MagnetronPolarityBeam": ("pole", "rise", [(-4, 5, 0), (4, 5, 0)]),
    "MagnetronScrap": ("plate", "orbit", fan(4, [0, 120, 240])),
    "MagnetronRail": ("ball", "rail", [(-2.2, 6, 0), (2.2, 6, 0)]),
}


def sculpt(p, bone, kind, i):
    """Volume, rim, inlay. The emissive accent stays narrow to preserve dark silhouettes."""

    def box(x, y, z, w, h, d, color):
        p.box(bone, (x, y, z), (w, h, d), color)

    def band(y, w, d, color, h=2):
        box(0, y, 0, w, h, d, color)

    def rim(w, h, d, color):
        for side in (-1, 1):
            box(side * w, 0, 0, 2, 2 * h - 2, d, color)
            box(0, side * h, 0, 2 * w - 2, 2, d, color)
            for s in (-1, 1):
                box(side * (w - 1), s * (h - 1), 0, 2, 2, d + 1, 5)

    if kind in ("mask", "doll", "skull"):
        band(1, 12, 8, 0, 9)
        band(6, 8, 6, 6)
        for side in (-1, 1):
            box(3 * side, 3, -4.5, 5, 2, 2, 7)
            box(3 * side, 0, -4.5, 3, 2, 1, 4 if not (kind == "doll" and i) else 2)
            box(5 * side, -3, -4, 2, 5, 2, 6)
            if kind == "mask":
                box(side * 7, 5, 0, 2, 9, 3, 3)
                box(side * 8, 10, 0, 2, 3, 2, 5)
        if kind == "doll":
            band(-7, 10, 5, 1, 6)
            band(-6, 11, 6, 3)
        elif kind == "skull":
            for x in (-3, 0, 3):
                box(x, -5, -2, 2, 4, 5, 7)
    elif kind in (
        "spire",
        "fault",
        "ridge",
        "fin",
        "talon",
        "claw",
        "fingers",
        "teeth",
        "fang",
        "brand",
        "ribs",
    ):
        n = {"spire": 1, "fingers": 4, "teeth": 5, "ribs": 4}.get(kind, 3)
        base = 6 if kind in ("fang", "teeth", "ribs", "fingers") else 1
        band(-6, n * 4 + 1, 7, base, 5)
        if kind == "brand":
            band(-3, 13, 9, 3)
            band(-9, 5, 4, 9, 6)
        for j in range(n):
            x = 4 * j - 2 * (n - 1)
            h = 13 - abs(x) // 2 if kind != "teeth" else 7 + 3 * (j % 2)
            z = (j % 2) * 2
            box(x, -4 + h / 2, z, 3, h, 4, base)
            box(x, h - 5, z - 2, 3, 3, 2, 4)
            box(x, h - 3, z - 3, 1, 3, 2, 7 if base == 6 else 5)
            if kind in ("ribs", "claw", "talon", "fingers"):
                box(x, h - 2, z - 6, 2, 2, 5, 6 if base == 6 else 2)
        if kind in ("fin", "ridge", "fault", "spire"):
            for j in (-1, 1):
                box(j * 7, -5, 5 * j, 5, 7, 5, 2)
                box(j * 7, -1, 5 * j, 4, 1, 4, 4)
    elif kind in ("disc", "tsuba", "coin", "eye", "mirror", "seal", "moon", "prism", "glass"):
        if kind == "moon":
            for s in (-1, 1):
                box(3 * s, 2 * s, 0, 5, 13, 3, 0)
                box(6 * s, 2 * s, 0, 2, 10, 4, 4)
                box(2 * s, 9 * s, 0, 6, 2, 3, 5)
        else:
            w, h = (5, 8) if kind in ("mirror", "glass", "prism") else (7, 7)
            rim(w, h, 3, 4 if kind == "coin" else 2)
            band(0, w * 2 - 2, 2, 3 if kind == "coin" else 1, h * 2 - 2)
            if kind in ("eye", "seal"):
                box(0, 0, -2, 10, 5, 2, 5)
                box(0, 0, -4, 5, 9, 3, 3)
                box(0, 0, -6, 2, 7, 1, 0)
            elif kind in ("mirror", "prism", "glass"):
                for j in range(i + 1 if kind == "glass" else 3):
                    box(j * 2 - 2, 3 - j * 3, -2, 2, 4, 2, 5)
                if kind == "mirror":
                    band(-10, 3, 3, 9, 4)
            else:
                box(0, 0, -2, 3, 10, 2, 5)
                box(0, 0, -3, 8 if kind == "coin" else 4, 2, 1, 4)
                if kind == "tsuba":
                    for s in (-1, 1):
                        box(10 * s, 0, 0, 4, 2, 2, 9)
    elif kind in ("bell", "lantern", "drum", "coil", "mine", "fuse", "piston", "press", "mace"):
        w = 15 if kind in ("press", "drum", "mine") else 11
        h = 5 if kind == "mine" else 12
        band(0, w, w, 1, h)
        for s in (-1, 1):
            band(s * h / 2, w + 2, w + 2, 8 if kind == "drum" else 2)
            for r in (-1, 1):
                box(s * (w / 2 - 0.5), 0, r * (w / 2 - 0.5), 2, h, 2, 9 if kind == "lantern" else 0)
            box(0, 0, s * (w / 2 + 0.5), w - 4, h - 3, 1, 2 if kind == "bell" and i else 4)
        if kind in ("bell", "lantern"):
            band(8, 5, 5, 9, 3)
            band(-7, 15, 15, 9)
            band(-10, 4, 4, 5 if not i else 2, 4)
        elif kind in ("piston", "press", "mace"):
            band(9, 5, 5, 0, 6)
            band(10, 6, 6, 4)
            if kind == "mace":
                for s in (-1, 1):
                    box(s * 8, 0, 0, 5, 3, 3, 7)
        elif kind == "drum":
            band(7.5, w - 1, w - 1, 6, 1)
            box(3, 11, 0, 3, 4, 3, 4)
        else:
            if kind == "press":
                for sx in (-1, 1):
                    box(sx * 10, 0, 0, 5, 5, 5, 8)
                    box(sx * 13, 0, 0, 2, 13, 12, 0)
            for j in range(3 if kind == "coil" else 1):
                band(4 - j * 4, w + 1, w + 1, 8, 1)
            band(h / 2 + 2, 5, 5, 5, 3)
            if kind == "fuse":
                box(3, 10, 0, 6, 1, 2, 8)
                box(6, 10, 0, 2, 3, 2, 4)
    elif kind in ("katana", "saber", "rapier", "spear", "trident", "brush", "scythe", "needle", "axe", "bone"):
        band(-7, 3, 3, 0, 10)
        for y in (-10, -7, -4):
            band(y, 4, 4, 8, 1)
        band(-2, 10, 4, 9)
        band(5, 3 if kind != "needle" else 1, 2, 7, 12)
        if kind == "trident":
            band(0, 14, 3, 3)
            for s in (-1, 1):
                box(s * 6, 5, 0, 2, 10, 2, 4)
                box(s * 5, 10, 0, 2, 3, 1, 5)
        elif kind in ("axe", "scythe"):
            box(4, 8, 0, 14, 4, 3, 2)
            box(9, 5, 0, 5, 7, 2, 4)
            box(11, 0, 0, 2, 6, 1, 5)
            if kind == "axe":
                box(-5, 6, 0, 6, 8, 4, 2)
        elif kind == "brush":
            band(6, 7, 7, 0, 8)
            band(10, 5, 5, 3)
            band(12, 2, 2, 4)
        else:
            box(2, 6, 0, 1, 12, 2, 4)
            box(1, 12, 0, 2, 3, 2, 5)
            if kind in ("spear", "rapier"):
                band(8, 6, 3, 2, 4)
            if kind in ("bone", "saber"):
                box(-2, 4, 0, 2, 8, 3, 6 if kind == "bone" else 3)
    elif kind in ("wing", "rotor", "flame", "petal", "bloom", "horn"):
        for side in (-1, 1):
            for j in range(3 if kind == "petal" else 4):
                x = side * (2 + j * 3)
                y = (j * j - 5) / 2
                box(x, y, j, 3, 9 - j, 4, 3 if j % 2 else 1)
                box(x, y + 5 - j / 2, j, 3, 2, 3, 5)
                if kind in ("flame", "bloom", "wing"):
                    box(x, y - 6, j, 2, 5, 2, 4)
        band(-3, 5, 6, 4, 10)
        if kind == "rotor":
            band(0, 4, 21, 2)
        if kind == "horn":
            band(-8, 6, 7, 6, 4)
    elif kind in ("buckler", "shield", "plate", "ram", "husk", "shell", "gate"):
        band(0, 14, 4, 1, 15)
        for s in (-1, 1):
            box(s * 7, 0, 0, 2, 16, 6, 2)
            for r in (-1, 1):
                box(s * 5, r * 6, -3, 2, 2, 2, 9)
        if kind == "gate":
            for j in (-4, 0, 4):
                box(j, 0, -3, 2, 12, 2, 4)
        elif kind in ("husk", "shell"):
            band(10, 9, 7, 2, 5)
            for j in (-5, -1, 3):
                box(0, j, -3, 10, 2, 2, 6)
        else:
            box(0, 0, -3, 8, 8, 3, 3)
            box(0, 0, -6, 4, 4, 4, 5)
            if kind == "shield":
                band(-9, 9, 4, 9)
            if kind == "ram":
                box(0, 0, -9, 2, 2, 4, 7)
    elif kind in ("orb", "ball", "boulder", "bottle", "drop", "pod", "spore", "cocoon", "slime"):
        band(0, 11, 11, 3, 8)
        band(0, 9, 9, 4, 12)
        band(0, 7, 13, 2, 6)
        box(2, 2, -7, 3, 2, 1, 5)
        if kind == "bottle":
            band(7, 5, 5, 7, 4)
            band(10, 7, 7, 6)
            band(12, 4, 4, 8)
        elif kind in ("pod", "cocoon", "spore"):
            for j in (-4, 0, 4):
                band(j, 12 - abs(j) / 2, 14, 1, 1)
            for j in (-3, 0, 3):
                box(j, 7, 0, 2, 5 - abs(j), 2, 5)
        elif kind in ("boulder", "ball"):
            band(0, 13, 12, 8, 2)
            band(0, 2, 14, 0, 13)
        elif kind in ("drop", "slime"):
            band(7, 4, 4, 4, 4)
            band(11, 2, 2, 5)
        else:
            rim(8, 8, 2, 2)
    elif kind in ("flag", "banner", "pole", "candle"):
        band(0, 3, 3, 2, 22)
        band(-10, 8, 8, 0, 3)
        band(11, 4, 4, 9, 3)
        if kind in ("flag", "banner"):
            box(6, 5, 0, 9, 10, 2, 3)
            box(6, 5, -1.5, 3, 6, 1, 5)
            box(11, 4, 1, 3, 8, 2, 4)
        elif kind == "candle":
            band(3, 6, 6, 6, 12)
            band(13, 2, 2, 5, 4)
        else:
            box(0, 6, -2, 11, 3, 2, 5)
            if not i:
                box(0, 6, -3, 3, 11, 2, 4)
    elif kind == "chain":
        for j in range(6):
            y = j * 4 - 10
            for s in (-1, 1):
                box(s * 2 if j % 2 else 0, y, 0 if j % 2 else s * 2, 1, 4, 1, 2)
                box(0, y + s * 2, 0, 5 if j % 2 else 1, 1, 1 if j % 2 else 5, 4)
        box(3, 12, 0, 6, 2, 2, 5)
    elif kind in ("magnet", "crown", "pan", "book"):
        band(-5, 16, 6, 9 if kind == "crown" else 2, 4)
        for s in (-1, 1):
            box(s * 7, 1, 0, 3, 12, 5, 3 if kind == "magnet" else 9)
            box(s * 7, 8, 0, 3, 3, 5, 5 if s == 1 else 4)
            if kind == "book":
                box(s * 3, 1, -2, 6, 10, 3, 7)
                for y in (0, 3):
                    box(s * 3, y, -4, 4, 1, 1, 3)
        if kind == "crown":
            band(1, 4, 4, 9, 11)
            band(7, 3, 3, 5)
        if kind == "pan":
            band(8, 15, 2, 8)
            band(-2, 10, 8, 5, 3)
    else:
        raise ValueError(kind)


def animate(p, bone, motion, anchor, hit, i):
    x, z, delay = anchor
    t = hit + delay
    side = 1 if x > 0 or (x == 0 and i % 2) else -1
    # Independent accents arrive at their own strike ticks. Display interpolation
    # uses two-tick targets, so keep every change of direction on an even tick.
    height = 1.2 if p.name == "shoguncrimsonstorm" else 1.1
    target = (x, height, z)
    turn = []
    path = []
    hold = 2
    if motion == "drop":
        path = [(t - 14, (x, 3, z)), (t - 6, (x, 5, z)), (t - 2, (x, 3, z))]
        pitch = 180 if p.name == "shoguncrimsonstorm" else 0
        turn = [(t - 14, (pitch, 0, side * 35)), (t, (pitch, 0, 0))]
    elif motion in ("bolt", "thrust", "arc"):
        path = [(t - 12, (x * 0.1, 1.8, 1)), (t - 6, (x * 0.42, 3.5 if motion == "arc" else 1.5, z * 0.42))]
        angle = -90 if bone.split("_")[0] in {"katana", "trident", "spear", "rapier", "chain", "needle"} else 0
        turn = [(t - 12, (angle, 0, 0)), (t, (angle, 0, side * (260 if motion == "arc" else 20)))]
    elif motion in ("swing", "spin"):
        path = [(t - 16, (x, 1.3, z)), (t - 6, (x, 2.2, z))]
        if motion == "spin":
            turn = [(t - 16, (0, 0, 0)), (t, (0, 720, 0))]
        elif p.name in ("forsakenbell", "shogunmoon") and i == 1:
            path = [(t - 16, target)]
        else:
            turn = [(t - 16, (0, 0, 0)), (t - 10, (0, 0, 30)), (t - 4, (0, 0, -36)), (t, (0, 0, 0))]
    elif motion in ("pulse", "hatch", "rise", "arm", "guard"):
        if motion == "arm":
            target = (x, 0.25, z)
            hold = 56
        elif motion == "guard":
            hold = 22
        elif p.name == "marrowpestilencestorm":
            hold = 34
        path = [(t - 14, (x, 0.16, z)), (t - 6, (x, 0.48, z))]
        if motion in ("pulse", "hatch"):
            turn = [(t - 14, (0, 0, 0)), (t - 6, (0, -26, 0)), (t, (0, 40, 0))]
    elif motion == "pinch":
        path = [(t - 16, (x + side * 2.5, height, z)), (t - 6, (x + side * 2.9, height, z))]
        turn = [(t - 16, (0, 0, side * 25)), (t, (0, 0, 0))]
    elif motion == "sweep":
        path = [
            (t - 12, (x + side * 2.3, 1.9, z - 1)),
            (t - 4, (x + side * 1.8, 1.65, z)),
            (t + 4, (x - side * 1.6, 1, z - 1)),
        ]
        turn = [(t - 12, (0, 0, side * 72)), (t, (0, 0, -side * 30)), (t + 4, (0, 0, -side * 80))]
        hold = 4
    elif motion == "bounce":
        path = [(t - 12, (0, 2, 1)), (t - 6, (0, 3, 4)), (t + 6, (0, 2.6, 8)), (t + 12, (0, 0.67, 10))]
        target = (x, 0.67, z)
        turn = [(t - 12, (0, 0, 0)), (t + 12, (-540, 0, 0))]
        hold = 12
    elif motion == "orbit":
        hold = 28 if p.name == "magnetronscrap" else 20
        for dt in range(2, hold + 1, 2):
            a = radians(360 * dt / hold)
            path.append((t + dt, (x * cos(a) - z * sin(a), 1, z * cos(a) + x * sin(a))))
        turn = [(t, (0, 0, 0)), (t + hold, (0, 360, 0))]
    elif motion == "return":
        path = [(t - 14, (x, 1.6, z)), (t - 6, (x, 1.4, z * 0.65))]
        target = (x, 1, 1.5)
        turn = [(t - 14, (0, 0, -65)), (t, (0, 0, 25))]
    elif motion == "fall":
        path = [(t - 12, (0, 2, 1)), (t - 6, (0, 2.5, 2))]
        turn = [(t - 12, (0, 0, 0)), (t, (-90, 0, 0))]
    elif motion == "wall":
        path = [(t - 14, (x, 0.3, 1)), (t + 6, (x, 1, 3.5)), (t + 12, (x, 1, 5))]
        hold = 12
    elif motion == "rail":
        path = [(t - 10, (x, 1, 1)), (t + 6, (x, 1, 10)), (t + 12, (x, 1, 4))]
        turn = [(t - 10, (0, 0, 0)), (t + 6, (-360, 0, 0)), (t + 12, (-90, 0, 0))]
        hold = 12
    elif motion == "contract":
        path = [(t + 8, (x * 0.74, height, z * 0.74)), (t + 16, (x * 0.54, height, z * 0.54))]
        hold = 16
    else:
        raise ValueError(motion)

    path.append((t, target))
    p.track(
        bone,
        "position",
        [(k, tuple(round(-16 * a, 4) for a in (dx, -dy, dz))) for k, (dx, dy, dz) in sorted(path)],
    )
    if turn:
        p.track(bone, "rotation", turn)
    size = 1.4 if motion in ("wall", "drop", "rise", "pulse") else 1
    if p.name in ("moscohemolymphspray", "mimictonguelash"):
        size = 0.66
    if p.name == "witchsummonsisters":
        hold = 0
    end = t + hold + 4
    scales = {
        0: 0.015,
        max(0, t - 16): 0.015,
        t - 10: 0.42,
        t - 4: 0.78,
        t: size,
        t + hold: size * 0.92,
        end: 0.015,
    }
    if motion in ("arm", "guard"):
        for k in range(t + 4, t + hold, 4):
            scales[k] = 0.85 if (k - t) % 8 else 1
    p.track(bone, "scale", [(k, (s, s, s)) for k, s in sorted(scales.items())])
    return end


def main():
    moves = json.loads(Path(__file__).with_name("skills.json").read_bytes())
    from build_screech import build as screech

    dedicated = {"ForsakenSonicScreech": screech}
    assert set(SHOTS) | set(dedicated) == {m["id"] for m in moves if m["boss"] in THEMES}
    for m in moves:
        if m["boss"] not in THEMES:
            continue
        if m["id"] in dedicated:
            dedicated[m["id"]]()
            continue
        name = m["id"].lower()
        p = Prop(m["boss"], name)
        kind, motion, anchors = SHOTS[m["id"]]
        ends = []
        for i, anchor in enumerate(anchors):
            bone = f"{kind}_{i}"
            sculpt(p, bone, kind, i)
            ends.append(animate(p, bone, motion, anchor, m["contact_tick"], i))
        p.save(max(ends))
    print(f"Built {len(SHOTS)+len(dedicated)} editable attack props for {len(THEMES)} bosses")


if __name__ == "__main__":
    main()
