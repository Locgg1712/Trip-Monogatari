"""Check V4 random-spread candidates, before biome checks. No server or chunks generated."""

from itertools import product
import json
from pathlib import Path
import sys
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
PREFIX = "data/trip_monogatari/worldgen/"
SEEDS = (0, -1, 1, -(1 << 63), (1 << 63) - 1, 2603, 1712, 20261220) + tuple(
    (-1) ** i * (i + 1) * 1234567891011 for i in range(56)
)
RADIUS = 256  # chunk starts within +/- 4096 blocks
# Each pair has a shared vanilla biome. A template’s starting corner may be
# rotated toward the other template; six chunks cover 50 + 46 blocks.
PAIRS = {
    "court_blighted_marrow": ("sanctuary_witch_sister", "swamp"),
    "court_farseer": ("sanctuary_void_worm", "end_highlands"),
    "court_redstone_golem": ("tremorzilla_arena", "stony_peaks"),
}
BUFFER = 6


def offsets(seed, bound):
    """Two java.util.Random.nextInt(bound) draws for uniform random_spread."""
    multiplier = 0x5DEECE66D
    mask = (1 << 48) - 1
    state = (seed ^ multiplier) & mask
    out = []
    while len(out) < 2:
        state = (state * multiplier + 11) & mask
        value = state >> 17
        if bound & (bound - 1) == 0:
            out.append((value * bound) >> 31)
        elif value - value % bound + bound - 1 < 1 << 31:
            out.append(value % bound)
    return tuple(out)


def candidates(seed, placement, radius):
    assert placement["type"] == "minecraft:random_spread"
    assert placement.get("spread_type", "linear") == "linear"
    assert placement.get("frequency", 1) == 1
    step = placement["spacing"]
    bound = step - placement["separation"]
    assert 0 < BUFFER < placement["separation"] < step
    regions = range(-radius // step, radius // step + 1)
    for x, z in product(regions, repeat=2):
        a, b = offsets(seed + x * 341873128712 + z * 132897987541 + placement["salt"], bound)
        pos = x * step + a, z * step + b
        if max(map(abs, pos)) <= radius:
            yield pos


def check(dp):
    # Reference draws from java.util.Random, including a power-of-two bound.
    assert offsets(0, 100) == (60, 48) and offsets(0, 16) == (11, 13)
    configs = {}
    for path in dp.namelist():
        key = Path(path).stem
        if path.startswith(PREFIX + "structure_set/") and (
            key.startswith(("sanctuary_", "court_")) or key == "tremorzilla_arena"
        ):
            configs[key] = json.loads(dp.read(path))["placement"]
    assert len(configs) == len({p["salt"] for p in configs.values()}) == 20
    for key, (other, biome) in PAIRS.items():
        for name in (key, other):
            biomes = json.loads(dp.read(PREFIX + f"structure/{name}.json"))["biomes"]
            if isinstance(biomes, str):
                biomes = json.loads(
                    dp.read("data/trip_monogatari/tags/worldgen/biome/" + biomes.split(":")[1] + ".json")
                )["values"]
            assert "minecraft:" + biome in biomes
        assert "exclusion_zone" not in configs[other]
    stats = {key: [0, 0, 0] for key in PAIRS}
    total = 0
    for seed in SEEDS:
        points = {key: set(candidates(seed, p, RADIUS + BUFFER)) for key, p in configs.items()}
        for key, locations in points.items():
            inside = [(x, z) for x, z in locations if max(abs(x), abs(z)) <= RADIUS]
            assert inside, (key, seed)
            total += len(inside)
            if key not in PAIRS:
                continue
            other, _ = PAIRS[key]
            zone = configs[key].get("exclusion_zone", {})
            if zone:
                assert zone["other_set"] == "trip_monogatari:" + other
            distance = zone.get("chunk_count", 0)
            kept = 0
            for x, z in inside:
                near = min(max(abs(x - u), abs(z - v)) for u, v in points[other])
                excluded = bool(zone) and near <= distance
                stats[key][0] += 1
                stats[key][1] += near <= BUFFER
                stats[key][2] += near <= BUFFER and not excluded
                kept += not excluded
            assert kept > 0, (key, seed)
    print(f"{len(SEEDS)} seeds, {len(configs)} V4 sets, {total} candidate starts before biome filtering")
    for key, (count, before, after) in stats.items():
        print(f"{key}: {count} starts, within {BUFFER} chunks before/after: {before}/{after}")
    for key, (other, _) in PAIRS.items():
        assert configs[key].get("exclusion_zone") == {
            "other_set": "trip_monogatari:" + other,
            "chunk_count": BUFFER,
        }, key
        assert stats[key][1] and not stats[key][2], key


if __name__ == "__main__":
    folder = "boss_v4_local" if "--local" in sys.argv else "boss_v4"
    with ZipFile(ROOT / "out" / folder / "zzzz_trip_monogatari_26_3.zip") as archive:
        check(archive)
