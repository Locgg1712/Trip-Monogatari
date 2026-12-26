"""Sanctuary and guardian rules applied to the isolated Boss V4 build only."""

import json
from itertools import product

from build_step4b_structures_and_altars import SUMMON_ALTARS, STRUCTURE_GUARDIANS
from v4_guard_courts import COURTS
from v4_terrain import build_sites, altar_model

NS = "trip_monogatari"
SA = "summon_altar/"
CALL = "function trip_monogatari:"
# Base of a fallback pedestal must be supported by known full blocks. In
# particular, NOT replaceable does not mean solid (fences, lava, doors...).
FLOOR = """
#planks #logs #base_stone_overworld #base_stone_nether #dirt #sand #terracotta
amethyst_block andesite coarse_dirt stone_bricks cracked_stone_bricks mossy_stone_bricks chiseled_stone_bricks
cobblestone mossy_cobblestone smooth_stone bricks sandstone red_sandstone
cut_sandstone smooth_sandstone gravel mud_bricks packed_mud clay mud
deepslate_bricks deepslate_tiles polished_deepslate cobbled_deepslate
tuff_bricks polished_tuff prismarine prismarine_bricks dark_prismarine sea_lantern
obsidian crying_obsidian end_stone end_stone_bricks purpur_block purpur_pillar
polished_blackstone polished_blackstone_bricks cracked_polished_blackstone_bricks
nether_bricks red_nether_bricks gilded_blackstone warped_nylium crimson_nylium
warped_wart_block nether_wart_block sculk packed_ice snow_block basalt smooth_basalt
""".split()
DRY = "air cave_air short_grass tall_grass fern large_fern".split()


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf8")


def pos(x, y, z):
    return " ".join(f"~{i or ''}" for i in (x, y, z))


def footing(radius, medium):
    """Allow a one-block step only across safe space with real support below."""
    for x, z in product(range(-radius, radius + 1), repeat=2):
        top = pos(x, -1, z)
        allowed = f"unless block {top} {medium}"
        if medium != "minecraft:water":
            # The Roman dais has stairs resting on a sandstone foundation.
            allowed += f" unless block {top} minecraft:sandstone_stairs"
        check = f"execute unless block {top} #{NS}:v4_floor"
        yield f"{check} {allowed} run return 0"
        yield f"{check} unless block {pos(x,-2,z)} #{NS}:v4_floor run return 0"


def volume(radius, height, medium, floor=-1, *, clearance=False, extra=()):
    """Small full collision volume, not a per-tick scan of the whole arena."""
    for x, z in sorted(product(range(-radius, radius + 1), repeat=2), key=lambda p: sum(map(abs, p))):
        if floor is not None:
            yield f"execute unless block {pos(x, floor, z)} #{NS}:v4_floor run return 0"
        for y in range(height):
            # Only relax entity clearance. Never use these exceptions to place blocks.
            at = pos(x, y, z)
            allowed = [medium]
            if clearance and medium == "minecraft:water":
                allowed.extend(("minecraft:seagrass", "minecraft:tall_seagrass"))
            elif clearance and y == 0:
                allowed.append("minecraft:snow[layers=1]")
            allowed.extend(extra)
            yield "execute" + "".join(f" unless block {at} {b}" for b in allowed) + " run return 0"


class Sanctuaries:
    def __init__(self, data, assets):
        self.data = data
        self.assets = assets

    def path(self, name):
        return self.data / "function" / (name + ".mcfunction")

    def read(self, name):
        return self.path(name).read_text(encoding="utf8").splitlines()

    def fn(self, name, *lines):
        path = self.path(name)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("\n".join(lines) + "\n", encoding="utf8")

    def search(self, name, guardian, water=False):
        # Candidate origins aligned to block centers, never to the camera.
        group = "structure_boss/" if guardian else SA
        prefix = group + ("spawn_" if guardian else "place_")
        probe = group + "probe_" + name
        target = group + ("claim_" if guardian else "place_exec_") + name
        pred = "v4_site/" + name
        write_json(
            self.data / f"predicate/{pred}.json",
            {"type": "minecraft:location_check", "predicate": {"structures": f"#{NS}:boss_loc/{name}"}},
        )
        # A fixed sanctuary already owns its anchor, even if the center chunk
        # has not been loaded. Never create a second, dynamic altar inside it.
        exclude = []
        if not guardian:
            write_json(
                self.data / f"predicate/v4_fixed/{name}.json",
                {
                    "type": "minecraft:location_check",
                    "predicate": {"structures": f"#{NS}:v4_sanctuary/{name}"},
                },
            )
            exclude = [f"execute if predicate {NS}:v4_fixed/{name} run return 0"]
        self.fn(
            probe,
            *exclude,
            f"execute unless predicate {NS}:{pred} run return 0",
            "execute if entity @a[distance=..2.5] run return 0",
            *([f"execute unless {CALL}{SA}room_guard run return 0"] if guardian else []),
            f"return run {CALL}{target}",
        )
        distance = 6 if guardian else 4
        points = [(distance, 0), (-distance, 0), (0, distance), (0, -distance)]
        points += list(product((-4, 4), repeat=2))
        levels = (0, -2, -5, -9, -14, -20) if water else (0, -1, 1)
        self.fn(
            prefix + name,
            *exclude,
            "execute unless entity @s[gamemode=survival] run return 0",
            "execute if entity @e[type=marker,tag=tm.sa_cast,distance=..48] run return 0",
            "execute if entity @e[tag=tm.dp_boss_core,distance=..32] run return 0",
            *(
                f"execute align xyz positioned ~0.5 ~ ~0.5 positioned {pos(x,y,z)} "
                f"if loaded ~ ~ ~ if {CALL}{probe} run return 1"
                for y in levels
                for x, z in points
            ),
            "return 0",
        )

    def guardian(self, name):
        self.search(name, True)
        # Only the fixed marker is retired. The claim becomes the next approach point after cooldown.
        self.fn(
            "structure_boss/fixed_" + name,
            f"execute if entity @e[type=marker,tag=tm.guard_claimed_{name},distance=..96] run return 0",
            f"execute if {CALL}structure_boss/claim_{name} run kill @s",
        )
        self.fn(
            "structure_boss/claim_" + name,
            f"{CALL}structure_boss/exec_{name}",
            f"execute unless entity @e[tag=tm.dp_boss_core,tag=tm.bid.{name},distance=..3] run return 0",
            # Keep cooldown at the original court, even when spawning off-center.
            *(f"execute {where} run {command}"
              for where in ("if entity @s[tag=tm.v4.guard] at @s", "unless entity @s[tag=tm.v4.guard]")
              for command in (
                  f'summon minecraft:marker ~ ~ ~ {{Tags:["tm.guard_claimed_{name}","tm.marker","tm.v4.site","smithed.entity"]}}',
                  f"scoreboard players operation @n[type=marker,tag=tm.guard_claimed_{name},distance=..1] tm.boss_uid = #uid tm.boss_uid",
              )),
            "return 1",
        )

    def altar(self, spec):
        n = spec["boss_id"]
        water = n == "hullbreaker"
        block = spec["pedestal_block"]
        boss = "witch_kaidaia" if n == "witch_sister" else n
        self.search(n, False, water)
        place = SA + "place_exec_" + n
        old = self.read(place)
        if not old[4].startswith("summon minecraft:text_display"):
            raise ValueError(f"Check altar layout in {place}")
        # Both secondary witches use the same floor elevation as Kaidaia.
        sisters = []
        if n == "witch_sister":
            for x in (-3, 3):
                for z in (2, 3):
                    sisters.append(f"execute positioned ~{x} ~ ~{z} unless {CALL}{SA}room_guard run return 0")
        # Only create the anchor after the actual block write succeeds.
        self.fn(
            place,
            f"execute unless {CALL}{SA}room_{'water' if water else 'land'} run return 0",
            *sisters,
            f"execute store success score #placed tm.misc run setblock ~ ~ ~ {block} replace",
            "execute unless score #placed tm.misc matches 1 run return 0",
            f'summon minecraft:marker ~ ~1 ~ {{Tags:["tm.marker","tm.summon_altar","tm.sa_{n}",'
            '"tm.sa_needs_visual","smithed.entity"]}',
            *old[5:],
            "return 1",
        )
        altar_model(self.assets, n)
        # Build both displays from the same origin for baked and legacy sites.
        self.fn(
            SA + "init_baked_" + n,
            "tag @s remove tm.sa_needs_visual",
            f'summon minecraft:item_display ~ ~0.7 ~ {{Tags:["tm.sa_disp","tm.sa_disp_{n}","smithed.entity"],'
            'item:{id:"minecraft:flint",count:1,components:{"minecraft:item_model":'
            f'"{NS}:sanctuary/{n}"}}}},brightness:{{block:15,sky:15}}}}',
            old[4].replace("~2.45", "~1.75"),
        )
        trigger = SA + "trigger_" + n
        # Reuse the canonical relic predicate. Hold the stack in place for 60
        # ticks (including underwater), and debit one only after spawn succeeds.
        start = self.read(trigger)
        item = start[2].split(" as ")[1].split(" run ")[0]
        assert spec["mm_id"] in item
        busy = "@e[type=marker,tag=tm.sa_cast,distance=..48]"
        # Pin exactly one stack, including when two players offer the same relic.
        held = item.replace("type=item,", "type=item,tag=tm.sa_offering,")
        self.fn(
            SA + "valid_" + n,
            "execute if score @s tm.sa_cd matches 1.. run return 0",
            f"execute unless block ~ ~-1 ~ {block} run return 0",
            # At start also catch a duplicate marker at the exact same point.
            # At completion keep the nearby check but exclude this altar.
            f"execute unless entity @s[tag=tm.sa_cast] if entity {busy} run return 0",
            "execute if entity @e[type=marker,tag=tm.sa_cast,distance=0.01..48] run return 0",
            "execute if entity @e[tag=tm.dp_boss_core,distance=..64] run return 0",
            "execute unless entity @a[gamemode=survival,distance=..32] run return 0",
            f"execute unless entity {item} run return 0",
            *(line.replace("room_guard", "sister_room") for line in sisters),
            f"return run {CALL}{SA}spawn_{'water' if water else 'land'}",
        )
        self.fn(
            trigger,
            "scoreboard players set #sa_used tm.misc 1",
            f"execute unless {CALL}{SA}valid_{n} run return run {CALL}{SA}blocked",
            "scoreboard players set @s tm.clock 0",
            "tag @s add tm.sa_cast",
            "tag @e[type=item,tag=tm.sa_offering,distance=..1.8] remove tm.sa_offering",
            f"tag {item} add tm.sa_offering",
            f"data merge entity {held} {{PickupDelay:70s,Motion:[0.0d,0.0d,0.0d]}}",
            f"tp {held} ~ ~0.3 ~",
            *start[5:],
        )
        self.fn(
            SA + "cast_" + n,
            "scoreboard players add @s tm.clock 1",
            f"execute unless entity {held} run return run {CALL}{SA}blocked",
            f"tp {held} ~ ~0.3 ~",
            f"particle {spec['particle']} ~ ~1 ~ 1.2 0.5 1.2 0.04 8 normal",
            "execute if score @s tm.clock matches 20 run playsound minecraft:block.beacon.ambient block @a[distance=..48] ~ ~ ~ 1 0.8",
            "execute if score @s tm.clock matches 40 run playsound minecraft:block.beacon.ambient block @a[distance=..48] ~ ~ ~ 1 1.3",
            "execute if score @s tm.clock matches ..59 run return 0",
            f"execute unless {CALL}{SA}valid_{n} run return run {CALL}{SA}blocked",
            f"execute positioned ~ ~{2 if water else 0} ~ if entity @a[distance=..2] run return run {CALL}{SA}blocked",
            *(
                [
                    f"execute positioned ~{x} ~ ~2.5 if entity @a[distance=..1.5] run return run {CALL}{SA}blocked"
                    for x in (-3, 3)
                ]
                if n == "witch_sister"
                else []
            ),
            f"execute positioned ~ ~{2 if water else 0} ~ run {CALL}dp_boss/spawn/{boss}",
            f"execute unless entity @e[tag=tm.dp_boss_core,tag=tm.bid.{boss},distance=..4] run return run {CALL}{SA}blocked",
            f"execute as {held} run {CALL}{SA}debit",
            # Keep the lock until the spawn check, so blocked can release
            # exactly the offering associated with this active ritual.
            "tag @s remove tm.sa_cast",
            f"scoreboard players operation @s tm.boss_uid = @n[tag=tm.dp_anchor,tag=tm.bid.{boss},distance=..4] tm.boss_uid",
            "tag @s add tm.v4.site",
            "scoreboard players set @s tm.sa_cd 300",
            "particle minecraft:explosion_emitter ~ ~1 ~ 0 0 0 0 1 force",
            "playsound minecraft:entity.ender_dragon.growl hostile @a[distance=..96] ~ ~ ~ 1.5 0.85",
        )

    def build(self):
        build_sites(self.data)
        for key, values in (("floor", FLOOR), ("air", DRY)):
            write_json(
                self.data / f"tags/block/v4_{key}.json",
                {
                    "values": [
                        ("#" if v.startswith("#") else "") + "minecraft:" + v.lstrip("#") for v in values
                    ]
                },
            )
        air = f"#{NS}:v4_air"
        self.fn(
            SA + "sister_room",
            *volume(1, 4, air, floor=None),
            *footing(1, air),
            "return 1",
        )
        self.fn(
            SA + "natural_obstruction",
            *volume(1, 4, air, clearance=True,
                    extra=("#minecraft:leaves", "minecraft:sculk_sensor", "minecraft:sculk_vein")),
            "return 1",
        )
        self.fn(SA + "room_guard", *volume(1, 4, air, clearance=True), "return 1")
        for kind, medium, height in (("land", air, 6), ("water", "minecraft:water", 10)):
            # At discovery the origin is the future pedestal block. Existing
            # markers sit one block above the pedestal, including NBT sites.
            self.fn(
                SA + "room_" + kind,
                *volume(2, 1, medium),
                f"execute positioned ~ ~1 ~ run return run {CALL}{SA}spawn_{kind}",
            )
            self.fn(
                SA + "spawn_" + kind,
                *volume(2, height, medium, floor=None, clearance=True),
                *footing(2, medium),
                "return 1",
            )
        self.fn(
            SA + "release",
            "tag @s remove tm.sa_offering",
            "data merge entity @s {PickupDelay:0s}",
        )
        self.fn(
            SA + "blocked",
            "execute if entity @s[tag=tm.sa_cast] as @e[type=item,tag=tm.sa_offering,distance=..1.8] "
            f"run {CALL}{SA}release",
            "tag @s remove tm.sa_cast",
            "scoreboard players set @s tm.sa_cd 100",
            'tellraw @a[distance=..16] {"text":"Nghi thức dừng. Kiểm tra nền, khoảng trống, nước và boss gần đây. Lùi khỏi bệ. Chưa trừ lễ vật.","color":"gold"}',
        )
        self.fn(
            SA + "debit",
            f"{CALL}{SA}release",
            "execute unless data entity @s Item.count run return run kill @s",
            "execute store result score #offering tm.misc run data get entity @s Item.count",
            "execute if score #offering tm.misc matches 1 run return run kill @s",
            "scoreboard players remove #offering tm.misc 1",
            "execute store result entity @s Item.count int 1 run scoreboard players get #offering tm.misc",
        )
        assert set(COURTS) == {spec["boss_id"] for spec in STRUCTURE_GUARDIANS}
        self.fn("structure_boss/rearm",
                "scoreboard players remove @s tm.sa_cd 1",
                "execute if score @s tm.sa_cd matches 1.. run return 0",
                *(f"execute if entity @s[tag=tm.guard_claimed_{n}] run tag @s add tm.v4.guard.{n}" for n in COURTS),
                *(f"tag @s remove tm.guard_claimed_{n}" for n in COURTS),
                "tag @s remove tm.v4.site",
                "tag @s add tm.v4.guard")
        dispatch = "loop/marker/main"
        self.fn(
            dispatch,
            *self.read(dispatch),
            f"execute if entity @s[tag=tm.v4.site,tag=!tm.summon_altar] if score @s tm.sa_cd matches 1.. run {CALL}structure_boss/rearm",
            "execute if score #tick tm.clock matches 0 if entity @s[tag=tm.v4.guard] "
            f"if entity @a[gamemode=survival,distance=..12] run {CALL}structure_boss/approach",
        )
        self.fn(
            "structure_boss/approach",
            "execute if entity @a[distance=..2.5] run return 0",
            "execute if entity @e[type=marker,tag=tm.sa_cast,distance=..48] run return 0",
            "execute if entity @e[tag=tm.dp_boss_core,distance=..32] run return 0",
            "execute positioned ~-12 ~-3 ~-12 unless entity @a[gamemode=survival,dx=24,dy=6,dz=24] run return 0",
            # Try a bounded set of positions only when the center is obstructed.
            f"execute if {CALL}{SA}room_guard run return run {CALL}structure_boss/ready",
            # Only bypass vegetation and sculk, never a blocked floor or solid structure.
            f"execute unless {CALL}{SA}natural_obstruction run return 0",
            *(f"execute positioned {pos(x,0,z)} unless entity @a[distance=..2.5] "
              f"if {CALL}{SA}room_guard run return run {CALL}structure_boss/ready"
              for r in (3, 5) for x,z in ((r,0),(-r,0),(0,r),(0,-r),(r,r),(-r,r),(r,-r),(-r,-r))),
        )
        self.fn(
            "structure_boss/ready",
            *(
                f"execute if entity @s[tag=tm.v4.guard.{n}] run return run {CALL}structure_boss/fixed_{n}"
                for n in COURTS
            ),
        )
        for spec in STRUCTURE_GUARDIANS:
            self.guardian(spec["boss_id"])
        for spec in SUMMON_ALTARS:
            self.altar(spec)
        names = [s["boss_id"] for s in SUMMON_ALTARS]
        for state, key in (("tm.sa_needs_visual", "init_baked_"), ("tm.sa_cast", "cast_")):
            self.fn(
                SA + state[3:],
                *(f"execute if entity @s[tag=tm.sa_{n}] run return run {CALL}{SA}{key}{n}" for n in names),
            )
        self.fn(
            SA + "tick",
            f"execute if entity @s[tag=tm.sa_needs_visual] run {CALL}{SA}sa_needs_visual",
            f"execute if entity @s[tag=tm.sa_cast] run return run {CALL}{SA}sa_cast",
            *self.read(SA + "tick")[2:],
        )
