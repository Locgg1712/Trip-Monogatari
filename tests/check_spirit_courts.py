"""Check every trial target against all four rotations in the built datapack."""
import re
from zipfile import ZipFile

from check_v4_sanctuaries import DATA, ROOT, unpack

SITES = {
    "fire": ("ember_sanctum", 17),
    "water": ("moonwell_sanctum", 15),
    "air": ("skyborne_monastery", 14),
    "earth": ("rootbound_citadel", 20),
}


def check(pack, element, key, count):
    _, blocks, markers = unpack(pack, key)
    (center,) = [p for p, tags in markers if "tm.court." + element in tags]
    x, y, z = center
    assert (x, z) == (37, 19)
    assert any(p == (9, y+1, 19) and "tm.spirit_anchor" in tags for p, tags in markers)

    def clear(a, b, height=2):
        assert blocks[a, y-1, b] not in ("air", "water", "lava"), (key, a, b)
        for h in range(height):
            assert blocks[a, y+h, b] == "air", (key, a, b, h)

    for a in range(12, 35):
        for b in range(18, 21):
            clear(a, b)
    for a in range(x-1, x+2):
        for b in range(z-1, z+2):
            clear(a, b, 6)
    lamp = "sea_lantern" if element in ("water", "air") else "shroomlight"
    for dx, dz in ((3, 0), (-3, 0), (0, 3), (0, -3)):
        for origin in (9, x):
            clear(origin+dx, z+dz)
            assert blocks[origin+dx, y-1, z+dz] == lamp

    path = DATA + f"function/spirit_realm/{element}/"
    stages = [p for p in pack.namelist() if p.startswith(path)
              and re.search(r"/stage_[a-e]_start.mcfunction$", p)]
    assert len(stages) == 5
    total = 0
    for stage in stages:
        body = pack.read(stage).decode()
        assert "positioned ~-2 ~ ~-3 run return run function" in body
        for point in re.findall(r"summon minecraft:interaction ~(-?\d+) ~(-?\d+) ~(-?\d+)", body):
            dx, dy, dz = map(int, point)
            dx -= 2
            dz -= 3
            assert dx*dx + dz*dz >= 4, (stage, point)
            for _ in range(4):
                clear(x+dx, z+dz, dy+2)
                dx, dz = -dz, dx
            total += 1
    assert total == count
    print(element, total, "targets x 4 rotations OK")


if __name__ == "__main__":
    with ZipFile(ROOT / "out/boss_v4/zzzz_trip_monogatari_26_3.zip") as pack:
        for element, (key, count) in SITES.items():
            check(pack, element, key, count)
