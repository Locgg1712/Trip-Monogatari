"""Check the item IDs used by the Paper backpack menu against the resource pack."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "resourcepack/trip_monogatari/assets/trip_monogatari"
DATA = ROOT / "datapack/trip_monogatari/data/trip_monogatari"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def local_id(key):
    assert key.startswith("trip_monogatari:"), key
    return key.split(":", 1)[1]


def test_variants():
    source = next((ROOT / "plugin-source").rglob("BackpackManager.java"))
    variants = re.findall(r'new Tier6Variant\("(\w+)"', source.read_text(encoding="utf-8"))
    assert len(variants) == len(set(variants)) == 11
    for skin in variants:
        item = read(ASSETS / f"items/backpack/{skin}.json")
        model_id = local_id(item["model"]["model"])
        model = read(ASSETS / f"models/{model_id}.json")
        textures = model["textures"]
        assert textures, skin
        for value in textures.values():
            if not value.startswith("#"):
                texture = ASSETS / f"textures/{local_id(value)}.png"
                assert texture.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"), texture


def test_lore():
    loot = read(DATA / "loot_table/item/backpack/traveler_backpack.json")
    recipe = read(DATA / "recipe/backpack_traveler.json")
    entry = loot["pools"][0]["entries"][0]
    lore = next(m["lore"] for m in entry["modifier"] if m["type"] == "minecraft:set_lore")
    assert lore == recipe["result"]["components"]["minecraft:lore"]
    assert lore and all(len(line["text"]) <= 40 for line in lore)


if __name__ == "__main__":
    test_variants()
    test_lore()
