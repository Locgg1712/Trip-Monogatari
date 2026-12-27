"""Check item-model entity textures in the assembled Minecraft 26.3 pack."""
import json
import re
import sys
from pathlib import Path
from zipfile import ZipFile


def check(archive):
    with ZipFile(archive) as pack:
        names = set(pack.namelist())
        assert not pack.testzip()
        invalid = [n for n in names if n.startswith("assets/") and not re.fullmatch(r"[a-z0-9_./-]+", n)]
        assert not invalid, invalid
        sources = json.loads(pack.read("assets/minecraft/atlases/items.json"))["sources"]
        sprites = {s.get("sprite", s["resource"]): s["resource"]
                   for s in sources if s["type"] == "minecraft:single"}
        used = set()
        for name in names:
            if "/models/" not in name or not name.endswith(".json"):
                continue
            model = json.loads(pack.read(name))
            for key in model.get("textures", {}).values():
                if isinstance(key, str) and key.startswith(("cnk:entity/", "trip_monogatari:entity/")):
                    used.add(key)
        assert used, "No entity textures found"
        for key in sorted(used):
            assert key in sprites, key
            texture = "assets/" + sprites[key].replace(":", "/textures/") + ".png"
            assert texture in names, texture
        print(f"Verified {len(used)} entity sprites")


if __name__ == "__main__":
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else
          Path(__file__).resolve().parents[1] / "out/boss_v4/boss_v4_unified.zip")
