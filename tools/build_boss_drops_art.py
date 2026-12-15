#!/usr/bin/env python3
"""
Reproducible generator for Issue #2 (Boss Trophies, Summon Relics & Farseer Oracle Eye):
1. Generates 26 custom 16x16 Minecraft RPG pixel-art PNG textures via Pillow:
   - 20 Boss Trophies: resourcepack/trip_monogatari/assets/trip_monogatari/textures/item/trophy/<id>.png
   -  6 Summon Relics: resourcepack/trip_monogatari/assets/trip_monogatari/textures/item/summon/<id>.png
2. Generates matching MC 26.3 Resource Pack item models & item definitions:
   - models/item/{trophy,summon}/<id>.json
   - items/{trophy,summon}/<id>.json
3. Patches the strictly-scoped Datapack loot tables so players can NEVER eat, throw,
   drink, blow, or place Boss Trophies, Summon Relics, or the Farseer Oracle Eye:
   - loot_table/item/boss_trophy/*.json (20 files) -> base minecraft:flint + item_model trip_monogatari:trophy/<id>
   - loot_table/item/summon/*.json (6 files)       -> base minecraft:flint + item_model trip_monogatari:summon/<id>
   - loot_table/item/weapon/farseer_watcher_claymore.json -> base minecraft:flint (keeps item_model relic/farseer_oracle_eye)
"""
from __future__ import annotations

import json
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
NS = "trip_monogatari"
DP_LT = ROOT / "datapack" / NS / "data" / NS / "loot_table" / "item"
RP_NS = ROOT / "resourcepack" / NS / "assets" / NS

# ==============================================================================
# 20 BOSS TROPHIES — 16x16 Shaded Pixel Art (grid + palette)
# ==============================================================================
TROPHY_SPRITES: dict[str, tuple[dict[str, tuple[int, int, int, int]], list[str]]] = {
    # 1. Blazing Devil — Sừng Ác Quỷ Rực Cháy (Curved obsidian horn cracked with glowing magma)
    "blazing_devil": (
        {
            ".": (0, 0, 0, 0),
            "k": (26, 12, 14, 255),      # dark obsidian outline
            "d": (54, 24, 28, 255),      # dark horn shadow
            "m": (92, 38, 36, 255),      # charcoal horn mid
            "h": (132, 62, 52, 255),     # horn highlight
            "r": (204, 46, 20, 255),     # magma red
            "o": (245, 118, 22, 255),    # blazing orange
            "y": (255, 214, 72, 255),    # molten gold
            "w": (255, 248, 196, 255),   # white-hot spark
        },
        [
            "..........yw....",
            ".........oyk....",
            "........krok....",
            ".......kdrok....",
            ".......kmdk.....",
            "......khmrk.....",
            "......kdork.....",
            ".....khmyrk.....",
            ".....kdmdk......",
            "....khmoork.....",
            "...khmrork......",
            "..khmddmdk......",
            "..kdroymdmk.....",
            ".kdhmyrdkk......",
            ".kddmmdkk.......",
            "..kkkkkk........",
        ],
    ),
    # 2. Blighted Marrow — Tủy Xương Dịch Bệnh (Cracked plague skull oozing neon toxic marrow)
    "blighted_marrow": (
        {
            ".": (0, 0, 0, 0),
            "k": (28, 36, 20, 255),      # dark toxic-bone outline
            "s": (138, 144, 118, 255),   # bone shadow
            "b": (204, 206, 184, 255),   # bone midtone
            "h": (242, 244, 226, 255),   # bone highlight
            "p": (68, 124, 24, 255),     # dark plague green
            "g": (132, 214, 34, 255),    # toxic lime glow
            "l": (208, 255, 112, 255),   # bright acid core
        },
        [
            "....kkkkkkkk....",
            "...khhbbbbssk...",
            "..khhbggbbbbkk..",
            "..khbglgbbsssk..",
            ".khbbppbbbbsssk.",
            ".khbbbbbbbbsssk.",
            ".kbkkpgbbgpkkbk.",
            ".kbkglkbbklgkbk.",
            ".ksbkkbsbbkkbsk.",
            "..kssbbkkbbssk..",
            "..kpsbbssbbspk..",
            "...kgkbsbskgk...",
            "...klkbkbkblk...",
            "....kpkgpkpk....",
            ".....kglgpk.....",
            "......kkkk......",
        ],
    ),
    # 3. Fair Challenger — Vương Miện Vị Vua Sa Ngã (Fallen gilded crown with crimson/amber gem)
    "fair_challenger": (
        {
            ".": (0, 0, 0, 0),
            "k": (42, 26, 12, 255),      # dark bronze outline
            "d": (146, 98, 18, 255),     # deep gold shadow
            "g": (222, 168, 32, 255),    # royal gold mid
            "h": (255, 224, 96, 255),    # bright gold highlight
            "w": (255, 250, 204, 255),   # specular shine
            "r": (176, 24, 42, 255),     # dark ruby
            "c": (238, 62, 74, 255),     # bright crimson gem
            "s": (118, 134, 152, 255),   # frost steel trim
        },
        [
            ".......kk.......",
            "..kk..kwhk..kk..",
            ".kwhk.kghk.khgk.",
            ".kghkkkgdkkkdgk.",
            ".kghgkggdgkgdgk.",
            ".kghggggggggdgk.",
            ".kgggkrcrkggdgk.",
            ".kggkrcwcrkggdk.",
            ".kgggkrcrkggdgk.",
            ".kdhggggggggddk.",
            ".kssssssssssssk.",
            ".kdhgdhggdhgddk.",
            ".kddggggggggddk.",
            "..kddddddddddk..",
            "...kkkkkkkkkk...",
            "................",
        ],
    ),
    # 4. Farseer — Nhãn Cầu Tiên Tri (Violet void-eye sigil with golden vertical pupil)
    "farseer": (
        {
            ".": (0, 0, 0, 0),
            "k": (26, 12, 42, 255),      # deep void outline
            "u": (78, 36, 132, 255),     # dark purple aura
            "v": (148, 78, 224, 255),    # vibrant violet
            "l": (208, 152, 255, 255),   # bright lavender
            "e": (44, 22, 74, 255),      # sclera dark
            "y": (250, 198, 52, 255),    # golden iris
            "w": (255, 248, 190, 255),   # bright core gleam
        },
        [
            ".......kk.......",
            "......kuvk......",
            "....kkuvvlkk....",
            "...kuvllllvuk...",
            "..kvlkeeeeekvk..",
            ".kvlkeeyyeeklv..",
            "kvlkeeywyeeklvk.",
            "kvlkeeykyeeklvk.",
            "kvlkeeykyeeklvk.",
            ".kvlkeeyyeeklvk.",
            "..kvlkeeeeekvk..",
            "...kuvvllvvuk...",
            "....kkkvvkkk....",
            "......kuuk......",
            ".......kk.......",
            "................",
        ],
    ),
    # 5. Forsaken — Tinh Chất Hắc Ám Thuần Khiết (Deep-dark sculk crystalline heart)
    "forsaken": (
        {
            ".": (0, 0, 0, 0),
            "k": (10, 16, 28, 255),      # abyssal outline
            "d": (22, 34, 56, 255),      # deep sculk stone
            "i": (52, 58, 126, 255),     # indigo shadow
            "b": (98, 102, 242, 255),    # forsaken indigo glow
            "c": (46, 212, 216, 255),    # sculk cyan veins
            "w": (196, 252, 255, 255),   # bright core pulse
        },
        [
            ".......kk.......",
            "......kddk......",
            "....kkdiidkk....",
            "...kdibccbidk...",
            "..kdibcwwcbidk..",
            "..kdicwbbwcidk..",
            ".kdibcwbbwcbidk.",
            ".kdibbcwwcbbidk.",
            ".kddiibccbiiddk.",
            "..kddiibbiiddk..",
            "..kddicbbicddk..",
            "...kddiccidkk...",
            "....kddiiddk....",
            ".....kddddk.....",
            "......kddk......",
            ".......kk.......",
        ],
    ),
    # 6. Grimgar — Nanh Chiến Tướng Grimgar (Curved ivory warlord tusk with bronze battle bands)
    "grimgar_bugbear": (
        {
            ".": (0, 0, 0, 0),
            "k": (38, 24, 14, 255),      # dark outline
            "s": (158, 142, 114, 255),   # ivory shadow
            "i": (218, 204, 174, 255),   # ivory mid
            "h": (250, 244, 224, 255),   # ivory highlight
            "b": (146, 82, 22, 255),     # bronze band dark
            "a": (216, 134, 34, 255),    # amber bronze bright
            "r": (176, 36, 28, 255),     # crimson war paint
        },
        [
            "...........kk...",
            "..........khk...",
            ".........khik...",
            "........khisk...",
            ".......khisk....",
            "......kbaak.....",
            ".....khbask.....",
            "....khiisk......",
            "...khrisk.......",
            "..khirsk........",
            "..kbaak.........",
            ".khbask.........",
            ".khiisk.........",
            ".khhisk.........",
            "..ksskk.........",
            "...kkk..........",
        ],
    ),
    # 7. Hullbreaker — Ngọc Trai Vực Thẳm (Glowing abyssal ocean pearl held in iron-anchor prongs)
    "hullbreaker": (
        {
            ".": (0, 0, 0, 0),
            "k": (12, 24, 34, 255),      # deep abyss outline
            "m": (52, 74, 88, 255),      # barnacle iron dark
            "s": (96, 128, 146, 255),    # iron anchor highlight
            "d": (14, 118, 146, 255),    # deep teal pearl shadow
            "c": (24, 194, 218, 255),    # bright ocean cyan
            "l": (124, 240, 252, 255),   # luminous aqua
            "w": (232, 255, 255, 255),   # pearl specular
        },
        [
            "......kkkk......",
            ".....ksmmsk.....",
            "......kmmk......",
            "..kk.kddddk.kk..",
            ".kskkdcclcdkks..",
            ".kmkdclwwlcdkmk.",
            ".kmkdclwllcdkmk.",
            ".kmkdcllllcdkmk.",
            ".kskkdcccccdksk.",
            "..kk.kddddk.kk..",
            "..ksmkddddkmsk..",
            "...ksmkmmkmsk...",
            "....ksmmmmsk....",
            ".....kkmmkk.....",
            ".......kk.......",
            "................",
        ],
    ),
    # 8. Luxtructosaurus — Mảnh Kiến Tạo Địa Chấn (Volcanic obsidian plate split by solar magma veins)
    "luxtructosaurus": (
        {
            ".": (0, 0, 0, 0),
            "k": (24, 14, 14, 255),      # obsidian outline
            "d": (48, 36, 44, 255),      # basalt plate shadow
            "m": (82, 64, 72, 255),      # volcanic stone mid
            "r": (206, 56, 18, 255),     # deep magma red
            "o": (249, 124, 22, 255),    # solar orange
            "y": (255, 212, 62, 255),    # blazing solar gold
            "w": (255, 250, 198, 255),   # incandescent core
        },
        [
            "......kkkk......",
            "....kkdmmdkk....",
            "...kdmyrymdkk...",
            "..kdmoywrymdk...",
            ".kdmroywyormdk..",
            ".kdmorwywromdk..",
            "kdmorywywyromdk.",
            "kddmorywyromddk.",
            ".kddmrryyrmddk..",
            ".kddmroyormddk..",
            "..kddmryrmddk...",
            "...kddmrmddk....",
            "....kddmddk.....",
            ".....kdddk......",
            "......kkk.......",
            "................",
        ],
    ),
    # 9. Magnetron — Lõi Nam Châm Lưỡng Cực (Blue N-pole & Red S-pole core with electric spark)
    "magnetron": (
        {
            ".": (0, 0, 0, 0),
            "k": (18, 22, 32, 255),      # steel outline
            "g": (92, 104, 122, 255),    # iron casing
            "s": (166, 180, 198, 255),   # bright steel
            "b": (36, 98, 214, 255),     # north pole blue
            "a": (96, 168, 255, 255),    # bright blue
            "r": (198, 36, 44, 255),     # south pole red
            "p": (248, 96, 96, 255),     # bright red
            "w": (224, 252, 255, 255),   # electric arc
        },
        [
            "....kkkkkkkk....",
            "...kssggggssk...",
            "..ksaaagppprsk..",
            ".ksaabbgrrrprsk.",
            ".ksabbbwrrpprsk.",
            ".ksabwwgwwrrssk.",
            ".kgbbwgwwgrrggk.",
            ".kgbbwwgwwrrggk.",
            ".kgbbbwggrrrggk.",
            ".ksabbbwrrrprsk.",
            ".ksabbbgrrrprsk.",
            "..ksaaagppprsk..",
            "...kssggggssk...",
            "....kkkkkkkk....",
            "................",
            "................",
        ],
    ),
    # 10. Master Samurai / Shogun — Ấn Tín Tướng Quân Shogun (Crimson-gold mon medallion with katana crest)
    "master_samurai": (
        {
            ".": (0, 0, 0, 0),
            "k": (34, 10, 12, 255),      # dark lacquer outline
            "d": (122, 18, 24, 255),     # crimson lacquer dark
            "r": (198, 32, 38, 255),     # shogun crimson
            "b": (236, 68, 68, 255),     # crimson highlight
            "g": (196, 146, 28, 255),    # antique gold
            "y": (250, 212, 82, 255),    # bright gold trim
            "w": (236, 242, 248, 255),   # katana steel glint
        },
        [
            "....kkkkkkkk....",
            "...kyyggggyyk...",
            "..kygbbddbbgyk..",
            ".kygbdrwwrdggyk.",
            ".kgbrdrwwrdrbgk.",
            ".kgbrddwwddrbgk.",
            ".kgbrrgyygrrbgk.",
            ".kgbrgywwygrbgk.",
            ".kgbrrgyygrrbgk.",
            ".kgbrddwwddrbgk.",
            ".kgbrdrwwrdrbgk.",
            ".kygbdrwwrdggyk.",
            "..kygddrrddgyk..",
            "...kyyggggyyk...",
            "....kkkkkkkk....",
            "................",
        ],
    ),
    # 11. Mega Knight — Huy Hiệu Hắc Kỵ Sĩ (Heavy dark-iron spiked mace-crest emblem with gold trim)
    "mega_knight": (
        {
            ".": (0, 0, 0, 0),
            "k": (18, 18, 24, 255),      # obsidian iron outline
            "d": (46, 50, 62, 255),      # dark iron plate
            "m": (84, 92, 108, 255),     # steel midtone
            "s": (146, 156, 174, 255),   # iron highlight
            "g": (188, 126, 18, 255),    # dark gold trim
            "y": (248, 190, 44, 255),    # bright amber gold
        },
        [
            ".......kk.......",
            "......kssk......",
            "..kk..kmmk..kk..",
            ".kssk.kddk.kssk.",
            "..kmkkgyygkkmk..",
            "...kgsmmmsgdk...",
            "kk.kysmddmsyk.kk",
            "kskkymddddmykksk",
            "kk.kysmddmsyk.kk",
            "...kgsmmmsgdk...",
            "..kmkkgyygkkmk..",
            ".kssk.kddk.kssk.",
            "..kk..kmmk..kk..",
            "......kddk......",
            ".......kk.......",
            "................",
        ],
    ),
    # 12. Mimic — Chiếc Răng Vàng Của Mimic (Gleaming golden fanged tooth crest with bronze clasp)
    "mimic": (
        {
            ".": (0, 0, 0, 0),
            "k": (44, 24, 10, 255),      # dark wood-bronze outline
            "b": (118, 66, 24, 255),     # mimic chest wood
            "d": (166, 108, 16, 255),    # gold shadow
            "g": (232, 168, 28, 255),    # rich gold mid
            "h": (255, 224, 88, 255),    # bright gold
            "w": (255, 252, 214, 255),   # tooth gleam
            "r": (176, 32, 42, 255),     # mimic gum crimson
        },
        [
            "................",
            "................",
            "...kkkkkkkkkk...",
            "..kbbggggggbbk..",
            ".kbggbbbbbbggbk.",
            ".kbbkrrrrrrkbbk.",
            ".kkrkhwkkwhkrkk.",
            ".kkkhwgkkhgdkkk.",
            "..kkhggkkggdkk..",
            "..kkhgk..kgdkk..",
            "...kggk..kggk...",
            "...kdk....kdk...",
            "....k......k....",
            "................",
            "................",
            "................",
        ],
    ),
    # 13. Morbex — Cổ Thư Hắc Ám Morbex (Dread violet spellbook with glowing purple eye & silver clasps)
    "morbex_feared": (
        {
            ".": (0, 0, 0, 0),
            "k": (24, 10, 34, 255),      # dark tome outline
            "d": (62, 22, 94, 255),      # dark cover leather
            "p": (112, 42, 168, 255),    # purple cover mid
            "l": (174, 92, 242, 255),    # arcane glow
            "m": (236, 118, 255, 255),   # bright magenta pupil
            "w": (255, 232, 255, 255),   # eye glint
            "s": (182, 192, 212, 255),   # silver corner clasp
            "e": (222, 212, 186, 255),   # parchment pages
        },
        [
            "................",
            "...kkkkkkkkkk...",
            "..ksddddddddsk..",
            "..kddppppppddk..",
            "..kdppkllkppdk..",
            "..kdpklmmlkpdk..",
            "..kdpklwmkppdk..",
            "..kdppkllkppdk..",
            "..kddppppppddk..",
            "..kdpplpplppdk..",
            "..kddppppppddk..",
            "..ksddddddddsk..",
            "..keeeeeeeeeek..",
            "...kkkkkkkkkk...",
            "................",
            "................",
        ],
    ),
    # 14. Redstone Golem — Lõi Redstone Cổ Đại (Dark basalt forge cube housing blazing redstone core)
    "redstone_golem": (
        {
            ".": (0, 0, 0, 0),
            "k": (22, 16, 18, 255),      # dark outline
            "b": (56, 52, 58, 255),      # dark basalt
            "s": (98, 94, 104, 255),     # stone trim
            "d": (146, 18, 22, 255),     # deep redstone
            "r": (228, 38, 38, 255),     # bright redstone
            "o": (255, 128, 72, 255),    # forge orange
            "w": (255, 236, 196, 255),   # incandescent center
        },
        [
            "................",
            "..kkkkkkkkkkkk..",
            ".kssbbbbbbbbssk.",
            ".ksbddddddddbsk.",
            ".kbddrrrrrrddbk.",
            ".kbdrroooorddbk.",
            ".kbdrowwwwrodbk.",
            ".kbdrowwwwrodbk.",
            ".kbdrroooorddbk.",
            ".kbddrrrrrrddbk.",
            ".ksbddddddddbsk.",
            ".kssbbbbbbbbssk.",
            "..kbbbbbbbbbbk..",
            "...kkkkkkkkkk...",
            "................",
            "................",
        ],
    ),
    # 15. Royal Guard — Mảnh Khiên Cận Vệ Hoàng Gia (Gilded royal heater shield crest with sunburst)
    "royal_guard": (
        {
            ".": (0, 0, 0, 0),
            "k": (36, 26, 14, 255),      # outline
            "d": (162, 118, 20, 255),    # gold shadow
            "g": (236, 190, 38, 255),    # gilded gold
            "h": (255, 236, 118, 255),   # gold highlight
            "b": (32, 68, 148, 255),     # royal navy blue
            "c": (68, 122, 218, 255),    # royal azure
            "w": (255, 252, 220, 255),   # crest sparkle
        },
        [
            "..kkkkkkkkkkkk..",
            ".khhggggggggddk.",
            ".khgccbbbbccgdk.",
            ".kgcbhbbbbhbcgk.",
            ".kgcbbhwwhbbcgk.",
            ".kgcbbwwwwbbcgk.",
            ".kgcbbhwwhbbcgk.",
            ".kgcbhbbbbhbcgk.",
            "..kgcbbbbbbcgk..",
            "..kgcbbhhbbcgk..",
            "...kgcbbbbcgk...",
            "....kgcbbcgk....",
            ".....kgccgk.....",
            "......kggk......",
            ".......kk.......",
            "................",
        ],
    ),
    # 16. The Immortal — Trái Tim Bất Tử (Spectral emerald heart caged in pale bone ribs)
    "the_immortal": (
        {
            ".": (0, 0, 0, 0),
            "k": (14, 34, 22, 255),      # dark necrotic outline
            "d": (24, 118, 62, 255),     # deep emerald
            "g": (64, 214, 118, 255),    # spectral green heart
            "l": (152, 252, 178, 255),   # bright soul glow
            "w": (232, 255, 236, 255),   # core gleam
            "b": (212, 208, 190, 255),   # pale rib bone
            "s": (148, 146, 132, 255),   # bone shadow
        },
        [
            "................",
            "..kkkk....kkkk..",
            ".kdgllk..kllgdk.",
            "kdglwwgkkglgggdk",
            "kbgllggggggllgbk",
            "kbsggggggggggsbk",
            ".kbsggggggggsbk.",
            ".kdbsggllggsbdk.",
            "..kdbggggggbdk..",
            "...kbddggddbk...",
            "....ksddddsk....",
            ".....kddddk.....",
            "......kddk......",
            ".......kk.......",
            "................",
            "................",
        ],
    ),
    # 17. Tremorzilla — Lõi Phản Ứng Hạt Nhân (Armored containment orb with neon-green radioactive core)
    "tremorzilla": (
        {
            ".": (0, 0, 0, 0),
            "k": (14, 26, 16, 255),      # dark outline
            "m": (58, 68, 66, 255),      # gunmetal steel
            "s": (112, 128, 124, 255),   # steel highlight
            "d": (22, 134, 48, 255),     # deep rad green
            "g": (46, 226, 86, 255),     # neon nuclear green
            "l": (162, 255, 118, 255),   # bright radioactive
            "w": (236, 255, 212, 255),   # fission white-green
        },
        [
            ".....kkkkkk.....",
            "...kksmmmmskk...",
            "..ksmdggggdmsk..",
            ".ksmgglwwlggmsk.",
            ".kmdglwwwwlgdmk.",
            "ksmggwkkkwwggmsk",
            "kmdglwkwwkwlgdmk",
            "kmdglwkwkwlgddmk",
            "ksmggwwkkwwggmsk",
            ".kmdglwwwwlgdmk.",
            ".ksmggllllggmsk.",
            "..ksmdggggdmsk..",
            "...kksmmmmskk...",
            ".....kkkkkk.....",
            "................",
            "................",
        ],
    ),
    # 18. Void Worm — Hàm Răng Cự Xà Hư Vô (Curved cosmic purple-magenta dimensional fang)
    "void_worm": (
        {
            ".": (0, 0, 0, 0),
            "k": (22, 8, 36, 255),       # void outline
            "d": (74, 24, 128, 255),     # deep cosmic purple
            "p": (146, 56, 228, 255),    # void violet
            "m": (218, 78, 246, 255),    # neon magenta edge
            "l": (244, 172, 255, 255),   # astral highlight
            "w": (255, 240, 255, 255),   # starlight glint
        },
        [
            "............kk..",
            "..........kkwk..",
            ".........klmwk..",
            "........klmpk...",
            ".......klmpdk...",
            "......klmppdk...",
            ".....klmmppdk...",
            "....klmmppdk....",
            "...klmmppddk....",
            "..klmmppddk.....",
            "..klmppdddk.....",
            "..kmppdddk......",
            "..kppddkk.......",
            "...kddk.........",
            "....kk..........",
            "................",
        ],
    ),
    # 19. Warped Mosco — Túi Huyết Thanh Warped (Teal & crimson pulsing hemolymph crest)
    "warped_mosco": (
        {
            ".": (0, 0, 0, 0),
            "k": (14, 30, 32, 255),      # dark warped outline
            "t": (16, 118, 112, 255),    # dark warped teal
            "c": (28, 194, 178, 255),    # bright warped teal
            "l": (118, 242, 224, 255),   # bioluminescent aqua
            "d": (142, 22, 46, 255),     # dark blood crimson
            "r": (224, 46, 78, 255),     # vibrant hemolymph
            "p": (255, 134, 152, 255),   # crimson highlight
        },
        [
            "......kkkk......",
            ".....kcllck.....",
            "....kctttcck....",
            "...kctdrrdtck...",
            "..kctdrpprdtck..",
            "..kcdrprrprdck..",
            ".kctdrprrprdtck.",
            ".kctddrrrrddtck.",
            ".kcttddrrddttck.",
            "..kcttdrrddtck..",
            "..kclttddttlck..",
            "...kctttttcck...",
            "....kkttttkk....",
            "......kkkk......",
            "................",
            "................",
        ],
    ),
    # 20. Witch Sister — Bùa Nguyền Tam Tỷ Phù Thủy (Triple-moon coven amulet with 3 sister gems)
    "witch_sister": (
        {
            ".": (0, 0, 0, 0),
            "k": (26, 12, 38, 255),      # dark outline
            "s": (132, 138, 162, 255),   # silver shadow
            "h": (208, 214, 236, 255),   # bright silver
            "p": (168, 72, 246, 255),    # Kaidaia violet gem
            "r": (236, 58, 72, 255),     # Malificaia crimson gem
            "c": (56, 206, 248, 255),    # Sylvanaia ice-cyan gem
            "w": (255, 248, 255, 255),   # gem glint
        },
        [
            "......kkkk......",
            ".....khsssk.....",
            "......khhk......",
            ".kkk..kppk..kkk.",
            "khsk.kpwwpk.kshk",
            "khk.kkppppkk.khk",
            "khkkrhkhhkhckkhk",
            "khkrwkhsskhwckhk",
            "khkkrhkhhkhckkhk",
            "khsk.khhhhk.kshk",
            ".kkk..khhk..kkk.",
            ".....kshhsk.....",
            "......khhk......",
            ".......kk.......",
            "................",
            "................",
        ],
    ),
}

# ==============================================================================
# 6 SUMMON RELICS — 16x16 Shaded Pixel Art (grid + palette)
# ==============================================================================
SUMMON_SPRITES: dict[str, tuple[dict[str, tuple[int, int, int, int]], list[str]]] = {
    # 1. abyssal_pearl_summon — Chuông Triệu Hồi Vực Thẳm (Ornate abyssal bell with glowing cyan pearl)
    "abyssal_pearl_summon": (
        {
            ".": (0, 0, 0, 0),
            "k": (12, 24, 34, 255),      # deep ocean outline
            "d": (32, 82, 92, 255),      # dark prismarine
            "t": (58, 138, 146, 255),    # prismarine mid
            "b": (196, 152, 58, 255),    # antique bronze trim
            "g": (244, 208, 102, 255),   # gold trim highlight
            "c": (24, 208, 236, 255),    # glowing abyssal cyan
            "w": (218, 255, 255, 255),   # pearl gleam
        },
        [
            "......kkkk......",
            ".....kggbbk.....",
            "......kbbk......",
            ".....kttttk.....",
            "....kttddttk....",
            "...kttdccdttk...",
            "...ktdcwwcdtk...",
            "..kttdccccdttk..",
            "..ktddddddddtk..",
            ".kttddddddddttk.",
            ".kggbbbbbbbbggk.",
            "..kkkkkkkkkkkk..",
            "......kcck......",
            ".....kcwwck.....",
            "......kcck......",
            ".......kk.......",
        ],
    ),
    # 2. amber_curiosity_summon — Hổ Phách Cổ Đại (Glowing volcanic amber orb with fossil claw inside)
    "amber_curiosity_summon": (
        {
            ".": (0, 0, 0, 0),
            "k": (46, 18, 8, 255),       # dark outline
            "d": (166, 56, 12, 255),     # deep amber shadow
            "o": (236, 114, 18, 255),    # volcanic amber
            "y": (255, 186, 46, 255),    # luminous gold amber
            "w": (255, 244, 178, 255),   # specular gleam
            "f": (66, 30, 18, 255),      # fossil silhouette
        },
        [
            "....kkkkkkkk....",
            "...kdyyyyyydk...",
            "..kdywwyyooodk..",
            ".kdywyyyooooddk.",
            ".kdyyyfffoooddk.",
            ".kdyyfyfyoooddk.",
            ".kdyyfyffoooddk.",
            ".kdyyfyffoooddk.",
            ".kdoyyfffoooddk.",
            ".kdoyyyoooodddk.",
            ".kdooyyoooodddk.",
            "..kdoooodddddk..",
            "...kddddddddk...",
            "....kkkkkkkk....",
            "................",
            "................",
        ],
    ),
    # 3. coven_chalice_summon — Chén Độc Tam Tỷ (Ornate witch silver chalice with bubbling purple brew)
    "coven_chalice_summon": (
        {
            ".": (0, 0, 0, 0),
            "k": (26, 12, 38, 255),      # dark outline
            "p": (132, 42, 212, 255),    # hex brew purple
            "m": (208, 96, 255, 255),    # bright brew bubble
            "w": (250, 224, 255, 255),   # bubble glint
            "s": (118, 122, 146, 255),   # silver shadow
            "h": (196, 202, 224, 255),   # silver highlight
            "g": (232, 182, 58, 255),    # ornate gold band
        },
        [
            ".....k..k.......",
            "....kmk.kmk.....",
            "......kwwk......",
            "..kkkkkkkkkkkk..",
            ".kpmwpmmpmwpmpk.",
            ".khhgggggggghhk.",
            "..khsspppppshk..",
            "..khssppmmpshk..",
            "...khhsssshhk...",
            "....kkhssskk....",
            "......khhk......",
            "......kssk......",
            ".....kghhgk.....",
            "....khhsshhk....",
            "...kkkkkkkkkk...",
            "................",
        ],
    ),
    # 4. hemolymph_sac — Bọc Huyết Tương Biến Dị (Pulsing crimson-teal organic bio-sac)
    "hemolymph_sac": (
        {
            ".": (0, 0, 0, 0),
            "k": (22, 16, 26, 255),      # dark organic outline
            "t": (18, 142, 134, 255),    # warped teal cap/veins
            "c": (68, 228, 212, 255),    # bright warped highlight
            "d": (128, 16, 38, 255),     # dark crimson sac
            "r": (208, 38, 68, 255),     # pulsing blood red
            "p": (255, 128, 148, 255),   # bright highlight
        },
        [
            ".....kkkkkk.....",
            "....kccctttk....",
            "...kcttttttk....",
            "....kkttttkk....",
            "...kddrrrrddk...",
            "..kdrpprrrtrdk..",
            ".kdrpprrrtcrddk.",
            ".kdrprrrttrrddk.",
            ".kddrrrttrrrddk.",
            ".kddrrtcrprrddk.",
            "..kddrrrrrrddk..",
            "..kdddrrrrdddk..",
            "...kddddddddk...",
            "....kkddddkk....",
            "......kkkk......",
            "................",
        ],
    ),
    # 5. mysterious_worm — Trùng Hư Vô Bí Ẩn (Coiled cosmic violet void-worm larva with magenta eyes)
    "mysterious_worm": (
        {
            ".": (0, 0, 0, 0),
            "k": (20, 8, 34, 255),       # void outline
            "d": (68, 24, 122, 255),     # deep violet segment
            "p": (136, 58, 216, 255),    # cosmic purple body
            "l": (196, 126, 255, 255),   # segment ridge highlight
            "m": (246, 76, 226, 255),    # glowing magenta eye/aura
            "w": (255, 232, 255, 255),   # starlight glint
        },
        [
            "....kkkkkk......",
            "...kllppddk.....",
            "..klmwpplddk....",
            "..kppppppldk....",
            "...kkddppplk....",
            ".....kddpppk....",
            "...kkdpppldk....",
            "..kllppdddk.....",
            ".klppddkk.......",
            ".kppdk..kkk.....",
            ".kpldk.kllpk....",
            "..kpdkkppddk....",
            "..kddppdddk.....",
            "...kkddddk......",
            ".....kkkk.......",
            "................",
        ],
    ),
    # 6. nuclear_core_summon — Thanh Nhiên Liệu Uranium (Glowing neon-green uranium fuel rod)
    "nuclear_core_summon": (
        {
            ".": (0, 0, 0, 0),
            "k": (14, 24, 16, 255),      # dark outline
            "m": (62, 74, 72, 255),      # industrial steel
            "s": (136, 152, 148, 255),   # steel highlight
            "y": (236, 198, 42, 255),    # hazard yellow band
            "d": (24, 138, 46, 255),     # dark uranium green
            "g": (52, 228, 86, 255),     # bright uranium glow
            "w": (220, 255, 192, 255),   # fission core glint
        },
        [
            ".....kkkkkk.....",
            "....kssmmssk....",
            "....kykmmkyk....",
            "....ksmmmmsk....",
            "....kdgwwgdk....",
            "....kdgwwgdk....",
            "....ksmmmmsk....",
            "....kdgwwgdk....",
            "....kdgwwgdk....",
            "....ksmmmmsk....",
            "....kdgwwgdk....",
            "....kdgwwgdk....",
            "....ksmmmmsk....",
            "....kykmmkyk....",
            "....kssmmssk....",
            ".....kkkkkk.....",
        ],
    ),
}


def write_json(path: Path, obj: dict | list) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def render_sprite(palette: dict[str, tuple[int, int, int, int]], grid: list[str], out_path: Path) -> None:
    if len(grid) != 16:
        raise ValueError(f"{out_path.name}: expected 16 rows, got {len(grid)}")
    img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    px = img.load()
    opaque = 0
    for y, row in enumerate(grid):
        if len(row) != 16:
            raise ValueError(f"{out_path.name}: row {y} length is {len(row)}, expected 16")
        for x, ch in enumerate(row):
            if ch not in palette:
                raise ValueError(f"{out_path.name}: unknown palette key {ch!r} at ({x},{y})")
            rgba = palette[ch]
            px[x, y] = rgba
            if rgba[3] > 0:
                opaque += 1
    if opaque < 32:
        raise ValueError(f"{out_path.name}: too few opaque pixels ({opaque})")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, format="PNG")


def emit_rp_item(category: str, item_id: str, palette: dict[str, tuple[int, int, int, int]], grid: list[str]) -> None:
    # 1. Texture
    tex_path = RP_NS / "textures" / "item" / category / f"{item_id}.png"
    render_sprite(palette, grid, tex_path)

    # 2. Item model (minecraft:item/generated)
    model_path = RP_NS / "models" / "item" / category / f"{item_id}.json"
    write_json(
        model_path,
        {
            "parent": "minecraft:item/generated",
            "textures": {
                "layer0": f"{NS}:item/{category}/{item_id}",
            },
        },
    )

    # 3. MC 26.3 items/<category>/<id>.json definition
    items_path = RP_NS / "items" / category / f"{item_id}.json"
    write_json(
        items_path,
        {
            "model": {
                "type": "minecraft:model",
                "model": f"{NS}:item/{category}/{item_id}",
            }
        },
    )


def patch_loot_table_base_and_model(lt_path: Path, new_base: str, item_model: str | None) -> None:
    data = json.loads(lt_path.read_text(encoding="utf-8"))
    for pool in data.get("pools", []):
        for entry in pool.get("entries", []):
            if entry.get("type") != "minecraft:item":
                continue
            entry["name"] = new_base
            mods = entry.get("modifier") or entry.get("functions") or []
            for mod in mods:
                if mod.get("type") == "minecraft:set_components" or mod.get("function") == "minecraft:set_components":
                    comps = mod.setdefault("components", {})
                    if item_model is not None:
                        # Place minecraft:item_model right after minecraft:item_name for clean readability
                        ordered = {}
                        inserted = False
                        for k, v in comps.items():
                            ordered[k] = v
                            if k == "minecraft:item_name":
                                ordered["minecraft:item_model"] = item_model
                                inserted = True
                        if not inserted:
                            ordered["minecraft:item_model"] = item_model
                        mod["components"] = ordered
    write_json(lt_path, data)


def main() -> int:
    # 1. Generate 20 Boss Trophy textures + RP models/items + patch 20 loot tables
    trophy_files = sorted((DP_LT / "boss_trophy").glob("*.json"))
    assert len(trophy_files) == 20, f"Expected 20 boss_trophy files, found {len(trophy_files)}"
    for lt in trophy_files:
        tid = lt.stem
        if tid not in TROPHY_SPRITES:
            raise KeyError(f"Missing trophy sprite definition for {tid}")
        pal, grid = TROPHY_SPRITES[tid]
        emit_rp_item("trophy", tid, pal, grid)
        patch_loot_table_base_and_model(lt, "minecraft:flint", f"{NS}:trophy/{tid}")

    # 2. Generate 6 Summon Relic textures + RP models/items + patch 6 loot tables
    summon_files = sorted((DP_LT / "summon").glob("*.json"))
    assert len(summon_files) == 6, f"Expected 6 summon files, found {len(summon_files)}"
    for lt in summon_files:
        sid = lt.stem
        if sid not in SUMMON_SPRITES:
            raise KeyError(f"Missing summon sprite definition for {sid}")
        pal, grid = SUMMON_SPRITES[sid]
        emit_rp_item("summon", sid, pal, grid)
        patch_loot_table_base_and_model(lt, "minecraft:flint", f"{NS}:summon/{sid}")

    # 3. Fix weapon/farseer_watcher_claymore.json (Boss Relic: Nhãn Cầu Tiên Tri Farseer, NECKLACE)
    # Previously minecraft:ender_eye (throwable!). Switch to inert minecraft:flint while preserving
    # its existing item_model (trip_monogatari:relic/farseer_oracle_eye), custom_data, attributes, lore.
    farseer_lt = DP_LT / "weapon" / "farseer_watcher_claymore.json"
    patch_loot_table_base_and_model(farseer_lt, "minecraft:flint", None)

    print(
        "[OK] Generated 26 custom 16x16 pixel-art PNGs + 26 RP models + 26 RP item definitions, "
        "and updated 20 boss trophies, 6 summon relics, and farseer_watcher_claymore to inert minecraft:flint."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
