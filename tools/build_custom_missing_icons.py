#!/usr/bin/env python3
"""
Trip Monogatari (Paper 26.3 · Zero-Shader) — Dedicated Custom Pixel-Art & item_model Builder.

Eliminates ALL non-map custom items that previously used vanilla Minecraft textures with only a renamed title:
  - 10 Non-Hat Curios Artifacts -> inert minecraft:flint + dedicated 16x16 pixel-art PNG + trip_monogatari:artifact/<id>
  - forge_altar_core (loot + recipe) -> inert minecraft:flint (prevents accidental block placement) + trip_monogatari:forge_altar_core
  - blank_codex_book (keeps minecraft:book for altar/check_items.mcfunction) + trip_monogatari:blank_codex_book
  - boss_guide_book (loot + recipe, keeps written_book readable) + trip_monogatari:boss_guide_book
  - forge_codex & whq_codex (keep written_book readable) + trip_monogatari:forge_codex / whq_codex
  - element_focus (keeps warped_fungus_on_a_stick right-click trigger) + trip_monogatari:element_focus
  - Aligns models/item/ranged/heimdall_horn_tooting.json to parent trip_monogatari:item/ranged/heimdall_horn
  - Mirrors the 10 new artifact PNGs into wiki/assets/artifacts/<id>.png for 1:1 wiki fidelity.
"""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
DP = ROOT / "datapack" / "trip_monogatari" / "data" / "trip_monogatari"
RP = ROOT / "resourcepack" / "trip_monogatari" / "assets" / "trip_monogatari"
WIKI_ART = ROOT / "wiki" / "assets" / "artifacts"
NS = "trip_monogatari"


def write_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def paint_16(rows: list[str], pal: dict[str, tuple[int, int, int, int]]) -> Image.Image:
    assert len(rows) == 16 and all(len(r) == 16 for r in rows), "Sprite must be exactly 16x16"
    im = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    px = im.load()
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch != "." and ch in pal:
                px[x, y] = pal[ch]
    return im


def save_item_asset(rel_model_id: str, tex_rel_path: str, img: Image.Image) -> None:
    tex_path = RP / "textures" / f"{tex_rel_path}.png"
    tex_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(tex_path)

    model_path = RP / "models" / f"{tex_rel_path}.json"
    write_json(model_path, {
        "parent": "minecraft:item/generated",
        "textures": {"layer0": f"{NS}:{tex_rel_path}"},
    })

    item_def_path = RP / "items" / f"{rel_model_id}.json"
    write_json(item_def_path, {
        "model": {
            "type": "minecraft:model",
            "model": f"{NS}:{tex_rel_path}",
        }
    })


def build_sprites() -> dict[str, Image.Image]:
    sprites: dict[str, Image.Image] = {}

    # 1. cloud_in_a_bottle — corked cyan glass vial with swirling luminous white-sky cloud inside
    sprites["artifact/cloud_in_a_bottle"] = paint_16([
        "......OOOO......",
        ".....OCCCCO.....",
        ".....OKCCKO.....",
        "......OOOO......",
        ".....OGGGGO.....",
        "....OGS..SGO....",
        "...OGS.WW.SGO...",
        "..OGSWWWWWWSGO..",
        "..OGWWLLLLWWGO..",
        "..OGWLLWWLLWGO..",
        "..OGWWLLLLWWGO..",
        "..OGSLLBBLLSGO..",
        "...OGSBBBBGGO...",
        "....OGGGGGGO....",
        ".....OOOOOO.....",
        "................",
    ], {
        "O": (26, 36, 54, 255),
        "C": (166, 114, 68, 255),
        "K": (118, 76, 42, 255),
        "G": (122, 188, 218, 255),
        "S": (182, 228, 246, 255),
        "W": (248, 253, 255, 255),
        "L": (200, 236, 252, 255),
        "B": (132, 198, 232, 255),
    })

    # 2. crystal_heart — faceted ruby-rose heart crystal with gleaming pink specular facet
    sprites["artifact/crystal_heart"] = paint_16([
        "................",
        "...OOO....OOO...",
        "..ORRRO..ORRRO..",
        ".ORPWPROORRRDRO.",
        ".ORWWPRRRRRRDRO.",
        ".ORPPPRRRRRRDRO.",
        ".ORRRRRRRRRRDRO.",
        "..ORRRRRRRRDRO..",
        "..ORRRPPPRRDRO..",
        "...ORRRRRRDRO...",
        "....ORRRRDRO....",
        ".....ORRDRO.....",
        "......ORRO......",
        ".......OO.......",
        "................",
        "................",
    ], {
        "O": (54, 12, 28, 255),
        "D": (138, 22, 58, 255),
        "R": (224, 52, 98, 255),
        "P": (255, 134, 174, 255),
        "W": (255, 234, 242, 255),
    })

    # 3. digging_claws — triple forged steel & gold mining claws mounted on dark leather knuckle band
    sprites["artifact/digging_claws"] = paint_16([
        "................",
        "..........OO....",
        "......OO.OSSO...",
        ".....OSSOSWSO...",
        "..OO.OSWSOSO....",
        ".OSSOSWSOSO.....",
        ".OSWSSSOOO......",
        "..OSSOGGGGO.....",
        "...OOGLLLLGO....",
        "...OGLLLLLLGO...",
        "..OGLLDDDGGGO...",
        "..OGLLDDDGO.....",
        "...OGGGGGGO.....",
        "....OOOOOO......",
        "................",
        "................",
    ], {
        "O": (28, 24, 30, 255),
        "S": (152, 166, 184, 255),
        "W": (232, 242, 252, 255),
        "G": (214, 162, 56, 255),
        "L": (124, 78, 44, 255),
        "D": (78, 46, 26, 255),
    })

    # 4. lucky_scarf — emerald green woven scarf with gold clover trim
    sprites["artifact/lucky_scarf"] = paint_16([
        "................",
        "....OOOOOOOO....",
        "...OEEEEEEEEO...",
        "..OELGEEEEGEEO..",
        "..OEEEEGGEEEEO..",
        "..OEDEEEEEEEGO..",
        "...OODDDDDDDO...",
        "....OEEO.OEEO...",
        "...OEEEO.OEEEO..",
        "...OEEO...OEEO..",
        "..OEEEO...OEGGO.",
        "..OEGGO...OEEGO.",
        "..OEEGO....OOO..",
        "...OOO..........",
        "................",
        "................",
    ], {
        "O": (16, 44, 28, 255),
        "D": (24, 108, 62, 255),
        "E": (46, 184, 98, 255),
        "L": (128, 244, 162, 255),
        "G": (248, 208, 72, 255),
    })

    # 5. obsidian_skull — carved obsidian skull with glowing amethyst-violet eye sockets
    sprites["artifact/obsidian_skull"] = paint_16([
        "................",
        "....OOOOOOOO....",
        "...OBBBPPBBBO...",
        "..OBBPPPPPPBBO..",
        "..OBPBBBBBBPBO..",
        "..OBBOVVOVVBBO..",
        "..OBBOVWOVWBBO..",
        "..OBBBBOOBBBBO..",
        "...OBBBOOBBBO...",
        "...OBBPBBPBBO...",
        "....OBOBOBBO....",
        "....OBOBOBBO....",
        ".....OOOOOO.....",
        "................",
        "................",
        "................",
    ], {
        "O": (14, 10, 22, 255),
        "B": (38, 28, 56, 255),
        "P": (78, 54, 114, 255),
        "V": (182, 74, 246, 255),
        "W": (244, 198, 255, 255),
    })

    # 6. power_glove — heavy crimson-bronze combat gauntlet with blazing amber core gem
    sprites["artifact/power_glove"] = paint_16([
        "................",
        "....OO.OO.OO....",
        "...ORRORRORRO...",
        "..ORRRORRORRRO..",
        "..ORRRGGGGGGRO..",
        ".OORRGYYYYGRRO..",
        ".ORRRGYWWYGRRO..",
        ".ORRRGYYYYGRRO..",
        "..ORRRGGGGRRRO..",
        "...ORRRRRRRRO...",
        "...OODDDDDDOO...",
        "....OGGGGGGO....",
        "....ORRRRRRO....",
        ".....OOOOOO.....",
        "................",
        "................",
    ], {
        "O": (42, 16, 14, 255),
        "D": (118, 34, 24, 255),
        "R": (196, 56, 36, 255),
        "G": (228, 152, 46, 255),
        "Y": (255, 206, 68, 255),
        "W": (255, 248, 210, 255),
    })

    # 7. running_shoes — winged crimson & gold Hermes speed boot
    sprites["artifact/running_shoes"] = paint_16([
        "................",
        "..OOO...........",
        ".OWWWO...OOOO...",
        "..OWWWO.ORGGRO..",
        "...OWWWORRRRRO..",
        "..OWWWWORRRRRO..",
        "...OOOOORRRRRO..",
        ".......ORRRRRO..",
        "......ORRRRRRO..",
        ".....ORRRRRRRO..",
        "...OORRRRRRRRO..",
        "..ORRRRRRRRRRO..",
        "..OGGGGGGGGGGO..",
        "..OOOOOOOOOOOO..",
        "................",
        "................",
    ], {
        "O": (44, 18, 20, 255),
        "R": (208, 48, 54, 255),
        "G": (244, 198, 68, 255),
        "W": (244, 249, 255, 255),
    })

    # 8. scarab_amulet — golden desert scarab pendant with turquoise wing inlay
    sprites["artifact/scarab_amulet"] = paint_16([
        "......OOOO......",
        ".....OG..GO.....",
        "......OOOO......",
        "....OOGGGGOO....",
        "...OGGTTTTGGO...",
        "..OGTTGGGGTTGO..",
        "..OGTGYWWYGTGO..",
        "..OGTGYGGYGTGO..",
        "..OGTTGYYGTTGO..",
        "...OGGTTTTGGO...",
        "...OGGGYYGGGO...",
        "....OGGGGGGO....",
        ".....OOGGOO.....",
        ".......OO.......",
        "................",
        "................",
    ], {
        "O": (56, 38, 12, 255),
        "G": (214, 156, 42, 255),
        "Y": (252, 214, 86, 255),
        "T": (42, 194, 198, 255),
        "W": (236, 252, 255, 255),
    })

    # 9. steadfast_spikes — dark forged iron boot sole with 4 gleaming steel anti-knockback spikes
    sprites["artifact/steadfast_spikes"] = paint_16([
        "................",
        "................",
        "....OOOOOOOO....",
        "...OIIIIIIIIO...",
        "..OIISSSSSSIIO..",
        "..OIIIIIIIIIIO..",
        ".OOIIIIIIIIIIOO.",
        ".OISSSSSSSSSSIO.",
        ".OIIIIIIIIIIIIO.",
        "..OOIOOIIOOIOO..",
        "..OSSO.OO.OSSO..",
        "..OSWO....OSWO..",
        "...OO......OO...",
        ".....OO..OO.....",
        ".....OW..WO.....",
        "................",
    ], {
        "O": (22, 24, 32, 255),
        "I": (82, 92, 108, 255),
        "S": (158, 170, 188, 255),
        "W": (236, 244, 252, 255),
    })

    # 10. vampiric_ring — dark silver signet band crowned with glowing blood-crimson ruby
    sprites["artifact/vampiric_ring"] = paint_16([
        "................",
        "......OOOO......",
        ".....ORWWRO.....",
        "....ORRRRRRO....",
        "....OORRRROO....",
        "...OSSOOOOSSO...",
        "..OSSSO..OSSSO..",
        "..OSSO....OSSO..",
        "..OSSO....OSSO..",
        "..OSSO....OSSO..",
        "..OSSSO..OSSSO..",
        "...OSSSOOSSSO...",
        "....OSSSSSSO....",
        ".....OOOOOO.....",
        "................",
        "................",
    ], {
        "O": (28, 16, 26, 255),
        "S": (154, 162, 178, 255),
        "R": (212, 24, 52, 255),
        "W": (255, 168, 182, 255),
    })

    # 11. forge_altar_core — blazing golden-amber diamond crystal suspended in obsidian forge runes
    sprites["forge_altar_core"] = paint_16([
        ".......OO.......",
        "......OGGO......",
        ".....OGYYGO.....",
        "..OO.OGWYGO.OO..",
        ".OBBOGYYYYGOBBO.",
        ".OBOOGYWWYGOOBO.",
        "..OOOGYWWYGOOO..",
        "....OGYYYYGO....",
        "....OGYYYYGO....",
        "..OOOGYGGYGOOO..",
        ".OBOOGGGGGGOOBO.",
        ".OBBOOGGGGOOBBO.",
        "..OO..OGGO..OO..",
        "......OGGO......",
        ".......OO.......",
        "................",
    ], {
        "O": (28, 18, 36, 255),
        "B": (76, 52, 112, 255),
        "G": (224, 126, 28, 255),
        "Y": (255, 198, 56, 255),
        "W": (255, 250, 212, 255),
    })

    # 12. blank_codex_book — arcane violet-magenta leather book with glowing blank rune circle
    sprites["blank_codex_book"] = paint_16([
        "................",
        "....OOOOOOOOO...",
        "...OPPPPPPPPPO..",
        "..OPPPGGGGPPPPO.",
        "..OPPMWWWWMPPPO.",
        "..OPPWMMMMWPPPO.",
        "..OPPWM..MWPPPO.",
        "..OPPWMMMMWPPPO.",
        "..OPPMWWWWMPPPO.",
        "..OPPPGGGGPPPPO.",
        "..OPPPPPPPPPPPO.",
        "..OPPPPPPPPPPPO.",
        "..OCCCCCCCCCCCO.",
        "..OCWWWWWWWWCCO.",
        "...OOOOOOOOOOO..",
        "................",
    ], {
        "O": (34, 14, 48, 255),
        "P": (118, 38, 152, 255),
        "M": (198, 86, 232, 255),
        "G": (236, 182, 68, 255),
        "C": (182, 166, 142, 255),
        "W": (248, 236, 255, 255),
    })

    # 13. boss_guide_book — crimson Boss Chronicle with golden dragon crest & ribbon bookmark
    sprites["boss_guide_book"] = paint_16([
        "................",
        "....OOOOOOOOO...",
        "...OGGGRRRRRRO..",
        "..OGRRRRRRRRRRO.",
        "..OGRRGGGGGRRRO.",
        "..OGRRGYYGGRRRO.",
        "..OGRGGWWGGRRRO.",
        "..OGRRGYYGGRRRO.",
        "..OGRRGGGGGRRRO.",
        "..OGRRRRRRRRRRO.",
        "..OGRRRRRRRRRRO.",
        "..OGGGRRRRRRRRO.",
        "..OCCCCCCCCCCCO.",
        "..OCWWWRRWWWCCO.",
        "...OOOOORROOOO..",
        "........OO......",
    ], {
        "O": (42, 14, 18, 255),
        "R": (152, 28, 38, 255),
        "G": (218, 164, 48, 255),
        "Y": (252, 212, 86, 255),
        "C": (188, 174, 148, 255),
        "W": (250, 244, 224, 255),
    })

    # 14. forge_codex — deep navy & gold blacksmith codex with glowing cyan-gold anvil crest
    sprites["forge_codex"] = paint_16([
        "................",
        "....OOOOOOOOO...",
        "...OGGBBBBBBBBO.",
        "..OGBBBBBBBBBBO.",
        "..OGBGGGGGGGBBO.",
        "..OGBBYYYYYBBBO.",
        "..OGBBBYYYBBBBO.",
        "..OGBBYYYYYBBBO.",
        "..OGBGGGGGGGBBO.",
        "..OGBBBBBBBBBBO.",
        "..OGBBBCCCBBBBO.",
        "..OGGBBBBBBBBBO.",
        "..OSSSSSSSSSSSO.",
        "..OSWWWWWWWWSSO.",
        "...OOOOOOOOOOO..",
        "................",
    ], {
        "O": (16, 22, 42, 255),
        "B": (36, 56, 108, 255),
        "G": (222, 164, 46, 255),
        "Y": (255, 218, 92, 255),
        "C": (76, 224, 242, 255),
        "S": (186, 176, 152, 255),
        "W": (246, 244, 232, 255),
    })

    # 15. whq_codex — tri-color Warden-cyan / Hell-orange / Quartz-lilac split forge tome
    sprites["whq_codex"] = paint_16([
        "................",
        "....OOOOOOOOO...",
        "...OSSCCCCCCCSO.",
        "..OSCCCCCCCCCSO.",
        "..OSCCWWWWCCCSO.",
        "..OSSSSSSSSSSSO.",
        "..OSFFFFFFFFFSO.",
        "..OSFFWWWWFFFSO.",
        "..OSSSSSSSSSSSO.",
        "..OSQQQQQQQQQSO.",
        "..OSQQWWWWQQQSO.",
        "..OSSQQQQQQQQSO.",
        "..OPPPPPPPPPPPO.",
        "..OPWWWWWWWWPPO.",
        "...OOOOOOOOOOO..",
        "................",
    ], {
        "O": (22, 20, 32, 255),
        "S": (182, 192, 208, 255),
        "C": (32, 178, 196, 255),
        "F": (228, 102, 34, 255),
        "Q": (184, 112, 234, 255),
        "P": (196, 186, 166, 255),
        "W": (252, 250, 244, 255),
    })

    # 16. element_focus — golden four-element medallion with Fire/Water/Air/Earth crystals
    sprites["element_focus"] = paint_16([
        "......OOOO......",
        ".....OGGGGO.....",
        "...OOGG..GGOO...",
        "..OGGFFGGWWGGO..",
        "..OGFFFGGWWWGO..",
        ".OGGFFGGGGWWGGO.",
        ".OGGGGGYYGGGGGO.",
        ".OGGGGYWWYGGGGO.",
        ".OGGGGGYYGGGGGO.",
        ".OGGAAGGGGEGGGO.",
        "..OGAAAGGGEEGO..",
        "..OGGAAGGEEGGO..",
        "...OOGGGGGGOO...",
        ".....OOGGOO.....",
        ".......OO.......",
        "................",
    ], {
        "O": (38, 28, 18, 255),
        "G": (218, 166, 52, 255),
        "Y": (255, 224, 104, 255),
        "F": (240, 114, 36, 255),
        "W": (62, 198, 232, 255),
        "A": (204, 246, 238, 255),
        "E": (122, 184, 78, 255),
    })

    return sprites


def patch_loot_table(path: Path, item_model: str, force_base_id: str | None = None, fix_curios_lore: bool = False) -> None:
    data = json.loads(path.read_text(encoding="utf-8"))
    for pool in data.get("pools") or []:
        for entry in pool.get("entries") or []:
            if force_base_id and entry.get("type") == "minecraft:item":
                entry["name"] = force_base_id
            for mod in entry.get("modifier") or []:
                if mod.get("type") == "minecraft:set_components":
                    comps = mod.setdefault("components", {})
                    comps["minecraft:item_model"] = item_model
                if fix_curios_lore and mod.get("type") == "minecraft:set_lore":
                    for line in mod.get("lore") or []:
                        if isinstance(line, dict) and isinstance(line.get("text"), str):
                            line["text"] = line["text"].replace("/trip curios", "Hộp Cổ Vật (6 Ô Phụ Kiện)")
    write_json(path, data)


def patch_recipe(path: Path, item_model: str, force_base_id: str | None = None) -> None:
    data = json.loads(path.read_text(encoding="utf-8"))
    res = data.get("result") or {}
    if force_base_id:
        res["id"] = force_base_id
    comps = res.setdefault("components", {})
    comps["minecraft:item_model"] = item_model
    write_json(path, data)


def main() -> None:
    sprites = build_sprites()

    # 1. Save 10 artifact assets + patch 10 artifact loot tables + update wiki/assets/artifacts/
    artifacts = [
        "cloud_in_a_bottle", "crystal_heart", "digging_claws", "lucky_scarf",
        "obsidian_skull", "power_glove", "running_shoes", "scarab_amulet",
        "steadfast_spikes", "vampiric_ring",
    ]
    for art_id in artifacts:
        img = sprites[f"artifact/{art_id}"]
        save_item_asset(f"artifact/{art_id}", f"item/artifact/{art_id}", img)
        patch_loot_table(
            DP / "loot_table" / "item" / "artifact" / f"{art_id}.json",
            item_model=f"{NS}:artifact/{art_id}",
            force_base_id="minecraft:flint",
            fix_curios_lore=True,
        )
        # Mirror crisp upscaled 64x64 preview to wiki/assets/artifacts/
        WIKI_ART.mkdir(parents=True, exist_ok=True)
        img.resize((64, 64), Image.NEAREST).save(WIKI_ART / f"{art_id}.png")

    # 2. Save 6 book / altar core / focus assets + patch loot tables & recipes
    specials = [
        ("forge_altar_core", DP / "loot_table" / "item" / "forge_altar_core.json", DP / "recipe" / "forge_altar_core.json", "minecraft:flint"),
        ("blank_codex_book", DP / "loot_table" / "item" / "blank_codex_book.json", None, None),
        ("boss_guide_book", DP / "loot_table" / "item" / "boss_guide_book.json", DP / "recipe" / "boss_guide_book.json", None),
        ("forge_codex", DP / "loot_table" / "item" / "forge_codex.json", None, None),
        ("whq_codex", DP / "loot_table" / "item" / "whq" / "whq_codex.json", None, None),
        ("element_focus", DP / "loot_table" / "item" / "character" / "element_focus.json", None, None),
    ]
    for sid, lt_path, rec_path, force_id in specials:
        save_item_asset(sid, f"item/{sid}", sprites[sid])
        patch_loot_table(lt_path, item_model=f"{NS}:{sid}", force_base_id=force_id)
        if rec_path is not None and rec_path.exists():
            patch_recipe(rec_path, item_model=f"{NS}:{sid}", force_base_id=force_id)

    # 3. Fix models/item/ranged/heimdall_horn_tooting.json so it uses our custom 3D Heimdall Horn model instead of vanilla item/goat_horn
    horn_toot = RP / "models" / "item" / "ranged" / "heimdall_horn_tooting.json"
    if horn_toot.exists():
        hd = json.loads(horn_toot.read_text(encoding="utf-8-sig"))
        hd["parent"] = f"{NS}:item/ranged/heimdall_horn"
        hd["textures"] = {"0": f"{NS}:item/ranged/heimdall_horn"}
        write_json(horn_toot, hd)

    print(f"[OK] Built {len(sprites)} custom 16x16 pixel-art icons, patched 16 loot tables + 2 recipes + heimdall_horn_tooting.")


if __name__ == "__main__":
    main()
