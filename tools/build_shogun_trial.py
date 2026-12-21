"""Build an isolated replacement core datapack and RP for a fresh test world."""

import json
import hashlib
import build_step8_quests_and_release as release
import shutil
import tempfile
from pathlib import Path

from v4_ai import SHOGUN
from shogun_motion import Rig, LANES, FIRES, STEPS, flight

ROOT = Path(__file__).resolve().parents[1]
NS = "trip_monogatari"
CALL = "function trip_monogatari:dp_boss/v4/"
BOSS = "tm.bid.master_samurai"
OPEN = "#trip_monogatari:v4_clear"
PLAY = "@a[gamemode=survival,distance=..12]"
UID = "if score @s tm.boss_uid = #v4 tm.boss_uid"
RIG = f"as @e[type=item_display,tag=tm.v4.part,distance=..24] {UID}"
ANCHOR = f"as @e[type=marker,tag=tm.dp_anchor,tag={BOSS},distance=..24] {UID}"
STORE = "trip_monogatari:v4"
CASTER = "@n[type=vindicator,tag=tm.v4.sender,distance=..16]"
MODES = {1: "slash", 2: "dash", 3: "guard", 4: "storm", 5: "rest"}


def write(path, lines):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf8")


def fn(key, *lines):
    write(base / "v4" / f"{key}.mcfunction", lines)


def patch(name, before, after):
    path = base / (name + ".mcfunction")
    text = path.read_text()
    assert text.count(before) == 1, (name, before)
    path.write_text(text.replace(before, after))


def install(rig):
    spawn = base / "spawn/master_samurai.mcfunction"
    lines = spawn.read_text().splitlines()
    index = next(i for i, l in enumerate(lines) if l.startswith("summon minecraft:item_display"))
    lines = [l for l in lines if not l.startswith("summon minecraft:item_display")]
    displays = []
    for name, transform in rig.pose("idle", 0, 64):
        displays.append(
            'summon minecraft:item_display ~ ~ ~ {Tags:["tm.dp_part","tm.v4.part",'
            f'"{BOSS}","tm.v4.{name}","tm.dp_new"],item:{{id:"minecraft:flint",count:1,'
            'components:{"minecraft:item_model":"trip_monogatari:boss/master_samurai/v4_'
            + name
            + '"}},item_display:"fixed",teleport_duration:1,interpolation_duration:1,transformation:'
            + transform
            + "}"
        )
    lines[0] = f"# V4 trial: {len(displays)} parts, one interaction"
    lines[index:index] = displays
    write(spawn, lines)
    for obj in ("mode", "time", "cd", "ult", "prev", "wait", "hits", "first", "second"):
        with (base / "init.mcfunction").open("a") as out:
            print(f"scoreboard objectives add v4.{obj} dummy", file=out)
    patch(
        "core_1s",
        "# AI Skill Rotation",
        f"execute if entity @s[tag={BOSS}] run return 0\n# AI Skill Rotation",
    )
    patch(
        "sync_core",
        "# Handle post-strike",
        f"execute if entity @s[tag={BOSS}] run return run function trip_monogatari:dp_boss/hitbox_sync_dispatch\n# Handle post-strike",
    )
    patch("sync_anchor", "at @s run tp @n", "unless entity @s[tag=tm.v4.lock] at @s run tp @n")
    with (base / "tick.mcfunction").open("a") as out:
        print(
            f"execute as @e[type=vindicator,tag={BOSS},tag=tm.dp_boss_core] at @s run {CALL}tick", file=out
        )
    for suffix in ("exec", "telegraph"):
        write(base / f"skill/master_samurai_{suffix}.mcfunction", ["# Replaced by V4 clock", "return 0"])
    patch(
        "handle_anchor_death",
        "function trip_monogatari:dp_boss/bar_remove",
        f"execute if entity @s[tag={BOSS}] run {CALL}clear with storage trip_monogatari:dp_boss\nfunction trip_monogatari:dp_boss/bar_remove",
    )


def motion(rig):
    for move, clip, duration, stride in [
        ("idle", "idle", 64, 4),
        ("walk", "walk", 32, 4),
        ("slash", "slash", 22, 2),
        ("dash", SHOGUN["dash"].id, 24, 2),
        ("guard", SHOGUN["guard"].id, 40, 2),
        ("storm", SHOGUN["storm"].id, 62, 1),
        ("rest", "hurt", 16, 2),
        ("death", "death", 72, 2),
    ]:
        previous = {}
        frames = []
        for tick in range(0, duration, stride):
            lines = []
            for name, matrix in rig.pose(clip, tick, duration):
                if previous.get(name) != matrix:
                    # Leave blocked blades at the last clear pose until recovery.
                    gate = ""
                    if move == "storm" and tick < 45 and name.startswith("sword_"):
                        gate = f"unless entity @s[tag=tm.v4.stuck.{name}] "
                    lines.append(
                        f"execute {gate}as @e[type=item_display,tag=tm.v4.{name},distance=..24] {UID} run data merge entity @s "
                        f"{{start_interpolation:0,interpolation_duration:{stride},transformation:{matrix}}}"
                    )
                    previous[name] = matrix
            if lines:
                fn(f"pose/{move}/{tick}", *lines)
                frames.append(f"execute if score @s v4.time matches {tick} run {CALL}pose/{move}/{tick}")
        fn("pose/" + move, *frames)


def death():
    # Keep the anchor just for playback. Remove collision and issue drops once
    # at the original death tick. The global despawn path remains immediate.
    patch(
        "handle_anchor_death",
        "execute as @e[type=minecraft:item_display",
        f"execute if entity @s[tag={BOSS},tag=!tm.dp_despawning] run return run {CALL}fall\nexecute as @e[type=minecraft:item_display",
    )
    patch(
        "sync_anchor",
        "# Anchor Watchdog",
        f"execute if entity @s[tag=tm.v4.falling] run return run {CALL}fall_tick\n# Anchor Watchdog",
    )
    patch(
        "watchdog_part",
        "execute if score #w_alive",
        "execute if entity @s[tag=tm.v4.part] as @e[type=marker,tag=tm.v4.falling,distance=..32] if score @s tm.boss_uid = #w_uid tm.boss_uid run scoreboard players set #w_alive tm.misc 1\nexecute if score #w_alive",
    )
    fn(
        "fall",
        "tag @s add tm.v4.falling",
        "scoreboard players set @s v4.time 0",
        "execute as @e[type=interaction,tag=tm.dp_hitbox,distance=..36] if score @s tm.boss_uid = #d_uid tm.boss_uid run kill @s",
        "function trip_monogatari:dp_boss/death_dispatch",
        CALL + "fall_tick",
    )
    fn(
        "fall_tick",
        "scoreboard players operation #v4 tm.boss_uid = @s tm.boss_uid",
        CALL + "pose/death",
        "scoreboard players add @s v4.time 2",
        f"execute if score @s v4.time matches 74.. {RIG} run kill @s",
        "execute if score @s v4.time matches 74.. run kill @s",
    )


def reset_blades():
    return [f"tag @s remove tm.v4.stuck.sword_{i+1:02}" for i in range(len(LANES))]


def clock():
    fn(
        "init",
        "scoreboard players set @s v4.mode 0",
        "scoreboard players set @s v4.time 0",
        "scoreboard players set @s v4.cd 140",
        "scoreboard players set @s v4.ult 0",
        "scoreboard players set @s v4.first 0",
        "scoreboard players set @s v4.second 0",
        "scoreboard players set @s v4.prev 0",
    )
    fn(
        "tick",
        f"execute unless score @s v4.mode matches 0..5 run {CALL}init",
        "scoreboard players operation #v4 tm.boss_uid = @s tm.boss_uid",
        f"execute store result storage {STORE} uid int 1 run scoreboard players get @s tm.boss_uid",
        *[
            f"execute if score @s v4.{o} matches 1.. run scoreboard players remove @s v4.{o} 1"
            for o in ("cd", "ult", "first", "second")
        ],
        f"execute if score @s v4.mode matches 0 run return run {CALL}idle",
        f"execute {ANCHOR} run tag @s add tm.v4.origin",
        f"execute unless entity @n[type=marker,tag=tm.v4.origin,distance=..24] run return run {CALL}release",
        f"execute at @n[type=marker,tag=tm.v4.origin,distance=..24] run {CALL}active",
        "tag @e[type=marker,tag=tm.v4.origin,distance=..24] remove tm.v4.origin",
    )
    fn(
        "idle",
        f"execute rotated ~ 0 {RIG} run tp @s ~ ~ ~ ~ 0",
        "execute if score @s v4.time matches 64.. run scoreboard players set @s v4.time 0",
        "execute if score @s tm.boss_moving matches 1 if score @s v4.time matches 32.. run scoreboard players set @s v4.time 0",
        f"execute if score @s tm.boss_moving matches 1 run {CALL}pose/walk",
        f"execute unless score @s tm.boss_moving matches 1 run {CALL}pose/idle",
        "scoreboard players add @s v4.time 1",
        f"execute if entity {PLAY} facing entity @p[gamemode=survival,distance=..12] feet rotated ~ 0 run {CALL}choose",
    )
    fn(
        "choose",
        "execute if score @s v4.cd matches 1.. if score @s tm.boss_pct matches 45.. run return 0",
        "execute if score @s v4.cd matches 1.. if score @s v4.ult matches 1.. run return 0",
        *[
            f"execute unless entity @a[gamemode=survival,distance=..{d}] unless block ^ ^1 ^{d} minecraft:air run return 0"
            for d in (i / 2 for i in range(1, 23))
        ],
        f"execute if score @s tm.boss_pct matches ..44 if score @s v4.ult matches 0 if entity @a[gamemode=survival,distance=..11] unless score @s v4.prev matches 4 run {CALL}space",
        "execute if score @s v4.mode matches 4 run return 1",
        "execute if score @s v4.cd matches 1.. run return 0",
        f"execute if score @s v4.second matches ..0 if score @s tm.boss_pct matches ..35 if score @s v4.prev matches 2 if entity @a[gamemode=survival,distance=..5] run return run {CALL}begin/guard",
        f"execute if score @s v4.second matches ..0 if entity @a[gamemode=survival,distance=..3.5] if score @s v4.prev matches 1 run return run {CALL}begin/guard",
        f"execute if entity @a[gamemode=survival,distance=..3.5] run return run {CALL}begin/slash",
        f"execute if score @s v4.first matches ..0 if entity @a[gamemode=survival,distance=..6] if block ^ ^1 ^1 minecraft:air run {CALL}begin/dash",
    )
    fn(
        "space",
        "scoreboard players set @s v4.ult 20",
        *[
            f"execute unless block ^{x} ^{y} ^{z} minecraft:air run return 0"
            for x in (*LANES, -4, -3, -2, 2, 3, 4)
            for z in range(1, STEPS + 1)
            for y in (0.2, 1.2)
        ],
        *[
            f"execute if block ^{x} ^-0.2 ^{z} minecraft:air run return 0"
            for x in (-4, -3, -2, 2, 3, 4)
            for z in range(1, STEPS + 1)
        ],
        CALL + "begin/storm",
    )
    for mode, name in MODES.items():
        if name == "rest":
            continue
        timer = {"dash": "first", "guard": "second", "storm": "ult"}.get(name)
        fn(
            "begin/" + name,
            *(
                [f"# {SHOGUN[name].id}", f"scoreboard players set @s v4.{timer} {SHOGUN[name].cooldown}"]
                if timer
                else []
            ),
            *(reset_blades() if name == "storm" else []),
            f"scoreboard players set @s v4.mode {mode}",
            f"scoreboard players set @s v4.prev {mode}",
            "scoreboard players set @s v4.time 0",
            "scoreboard players set @s v4.hits 0",
            "scoreboard players set @s v4.cd 80",
            "tag @s add tm.v4.lock",
            "data merge entity @s {NoAI:1b,Motion:[0d,0d,0d]}",
            "tp @s ~ ~ ~ ~ 0",
            f"execute {ANCHOR} run tp @s ~ ~ ~ ~ 0",
            f"{CALL}clear with storage {STORE}",
            f'playsound minecraft:{"block.bell.use" if mode==4 else "item.armor.equip_iron"} hostile @a[distance=..32] ~ ~ ~ 1 1',
        )
    fn(
        "active",
        "tag @s add tm.v4.sender",
        "execute unless score @s v4.mode matches 2 unless score @s v4.mode matches 4 run tp @s ~ ~ ~ ~ 0",
        "scoreboard players operation #move v4.mode = @s v4.mode",
        *[f"execute if score #move v4.mode matches {i} run {CALL}{name}" for i, name in MODES.items()],
        f"execute at @s rotated ~ 0 {RIG} run tp @s ~ ~ ~ ~ 0",
        "tag @s remove tm.v4.sender",
        "execute if score #move v4.mode = @s v4.mode run scoreboard players add @s v4.time 1",
    )
    fn("clear", "$tag @a[tag=tm.v4.hit.$(uid)] remove tm.v4.hit.$(uid)")
    fn(
        "release",
        "data merge entity @s {NoAI:0b}",
        "scoreboard players set @s v4.mode 0",
        "scoreboard players set @s v4.time 0",
        f"{CALL}clear with storage {STORE}",
        *reset_blades(),
        *[f"tag @s remove tm.v4.{tag}" for tag in ("lock", "guard", "broken", "counter", "recovery")],
    )
    fn(
        "rest",
        CALL + "pose/rest",
        "scoreboard players remove @s v4.wait 1",
        f"execute if score @s v4.wait matches ..0 run {CALL}release",
    )
    for ticks in (20, 40, 60):
        fn(
            f"rest_{ticks}",
            "scoreboard players set @s v4.mode 5",
            f"scoreboard players set @s v4.wait {ticks}",
            "scoreboard players set @s v4.time 0",
            "tag @s remove tm.v4.guard",
            "tag @s remove tm.v4.broken",
            f"execute at @s rotated ~ 0 {ANCHOR} run tp @s ~ ~ ~ ~ 0",
            f"{CALL}clear with storage {STORE}",
            "execute at @s run function trip_monogatari:vfx/shared/recovery/cue",
        )


def at(t, command):
    return f"execute if score @s v4.time matches {t} run " + command


def warn(x, z, safe=False):
    particle = "minecraft:happy_villager" if safe else "minecraft:flame"
    return f"particle {particle} ^{x} ^0.15 ^{z} 0 0 0 0 1 force @a[distance=..32]"


def combat():
    for attack, amount in [("storm", SHOGUN["storm"].damage), ("dash", SHOGUN["dash"].damage), ("normal", 16)]:
        fn(
            "hit/" + attack,
            "$execute if entity @s[tag=tm.v4.hit.$(uid)] run return 0",
            "$tag @s add tm.v4.hit.$(uid)",
            f"scoreboard players add {CASTER} v4.hits 1",
            f"damage @s {amount} minecraft:mob_attack by {CASTER}",
            *(["effect give @s minecraft:weakness 3 0"] if attack == "storm" else []),
        )
    fn(
        "warn/storm",
        *[
            "execute "
            + " ".join(f"if block ^{x} ^1.1 ^{n/2} {OPEN}" for n in range(2 * z + 1))
            + " run "
            + warn(x, z)
            for x in LANES
            for z in range(STEPS + 1)
        ],
        *[warn(x, z, True) for x in (-3, 3) for z in range(1, STEPS + 1)],
    )
    sweeps = {}
    storm = [CALL + "pose/storm", *[at(t, CALL + "warn/storm") for t in range(0, 28, 4)]]
    for fire in sorted(set(FIRES)):
        storm.append(
            at(fire, "playsound minecraft:entity.trident.throw hostile @a[distance=..32] ~ ~ ~ 1 0.8")
        )
    for index, x in enumerate(LANES):
        fire = FIRES[index]
        clear = f"unless entity @s[tag=tm.v4.stuck.sword_{index+1:02}]"
        for tick in range(fire, fire + STEPS):
            end = flight(index, tick)
            # Test the entire segment before damage and pose updates. A blade
            # stays stopped even if the obstacle disappears on a later frame.
            points = (end - 1, end - 0.5, end)
            lines = sweeps.setdefault(tick, [])
            for z in points:
                lines.append(
                    f"execute {clear} unless block ^{x} ^1.1 ^{z} {OPEN} run tag @s add tm.v4.stuck.sword_{index+1:02}"
                )
            for z in points:
                lines.append(
                    f"execute positioned ^{x} ^ ^{z} {clear} as @a[gamemode=survival,distance=..0.72] run {CALL}hit/storm with storage {STORE}"
                )
    # Dispatch just the moving blades instead of checking all samples every tick.
    for tick, lines in sweeps.items():
        fn(f"sweep/{tick}", *lines)
    fn(
        "storm",
        *[at(tick, CALL + f"sweep/{tick}") for tick in sorted(sweeps)],
        *storm,
        *[at(t, CALL + "warn/finish") for t in (36, 40, 44, 47)],
        at(48, "playsound minecraft:entity.player.attack.sweep hostile @a[distance=..36] ~ ~ ~ 1 0.65"),
        *[at(47 + z, CALL + f"finish/{z}") for z in range(1, STEPS + 1)],
        at(62, CALL + "storm_end"),
    )
    fn("warn/finish", *[warn(0, z) for z in range(1, STEPS + 1)])
    fn("storm_end", "scoreboard players set @s v4.cd 140", "tag @s add tm.v4.recovery", CALL + "rest_60")
    fn(
        "counter",
        "tag @s remove tm.v4.counter",
        CALL + "pose/slash/16",
        "particle minecraft:sweep_attack ^ ^1.25 ^1.3 0.3 0.1 0.3 0 3",
        "playsound minecraft:entity.player.attack.sweep hostile @a[distance=..32] ~ ~ ~ 1 1.4",
        CALL + "rest_20",
    )
    fn(
        "guard",
        f"execute if entity @s[tag=tm.v4.counter] run return run {CALL}counter",
        CALL + "pose/guard",
        at("0..15", "particle minecraft:crit ^ ^1.5 ^1 0.3 0.4 0.3 0 4"),
        at(16, "tag @s add tm.v4.guard"),
        at(16, "playsound minecraft:item.shield.block hostile @a[distance=..32] ~ ~ ~ 1 1"),
        at("16..39", "particle minecraft:end_rod ^ ^1.5 ^1 0.4 0.6 0.1 0 4"),
        f"execute if entity @s[tag=tm.v4.broken] run return run {CALL}rest_40",
        at(40, CALL + "rest_20"),
    )
    fn("warn/slash", *[warn(x, z) for x in (-1, 0, 1) for z in (1, 2, 3)])
    fn(
        "cut",
        "particle minecraft:sweep_attack ^ ^1.2 ^1.6 0.25 0 0.25 0 3",
        *[
            f"execute if block ^{x} ^1 ^{z} minecraft:air if block ^{x/2} ^1 ^{z/2} minecraft:air positioned ^{x} ^ ^{z} as @a[gamemode=survival,distance=..0.85] run {CALL}hit/normal with storage {STORE}"
            for x in (-1, 0, 1)
            for z in (1, 2, 3)
        ],
    )
    fn(
        "slash",
        *[
            at(f"{start}..{start+21}", f"function trip_monogatari:dp_boss/v4/swing_{start}")
            for start in (0, 22)
        ],
        at(22, f"{CALL}clear with storage {STORE}"),
        *[at(t, CALL + "warn/slash") for t in (0, 5, 10, 15, 22, 27, 32, 37)],
        at(16, CALL + "cut"),
        at(38, CALL + "cut"),
        f"execute if score @s v4.time matches 44 if score @s v4.first matches ..0 if score @s v4.hits matches 0 if score @s tm.boss_pct matches ..65 if entity @a[gamemode=survival,distance=..6] facing entity @p[gamemode=survival,distance=..6] feet rotated ~ 0 run return run {CALL}begin/dash",
        at(44, CALL + "rest_20"),
    )
    for start in (0, 22):
        fn(
            f"swing_{start}",
            f"scoreboard players remove @s v4.time {start}",
            CALL + "pose/slash",
            f"scoreboard players add @s v4.time {start}",
        )
    reach = SHOGUN["dash"].reach
    fn("warn/dash", *[warn(0, z) for z in range(1, reach + 1)])
    fn(
        "dash",
        CALL + "pose/dash",
        *[at(t, CALL + "warn/dash") for t in range(0, 16, 3)],
        at(16, "playsound minecraft:entity.player.attack.sweep hostile @a[distance=..32] ~ ~ ~ 1 1.7"),
        *[at(15 + z, CALL + f"step/{z}") for z in range(1, reach + 1)],
        at(24, CALL + "rest_20"),
    )
    for path, length, hit, stop in (("step", reach, "dash", "rest_20"), ("finish", STEPS, "storm", "storm_end")):
        for z in range(1, length + 1):
            fn(
                f"{path}/{z}",
                *[
                    f"execute unless block ^{x} ^{y} ^{d} {OPEN} run return run {CALL}{stop}"
                    for x in (-0.31, 0.31)
                    for d in (z - 0.5, z, z + 0.3)
                    for y in (0.1, 1, 1.95)
                ],
                f"execute if block ^ ^-0.1 ^{z} {OPEN} run return run {CALL}{stop}",
                f"tp @s ^ ^ ^{z} ~ 0",
                f"particle minecraft:sweep_attack ^ ^1.2 ^{z} 0.2 0.1 0.2 0 1",
                *[
                    f"execute positioned ^ ^ ^{d} as @a[gamemode=survival,distance=..0.95] run {CALL}hit/{hit} with storage {STORE}"
                    for d in (z - 0.5, z)
                ],
            )


def build(out):
    global base
    dp, rp = out / "core", out / "resources"
    shutil.copytree(ROOT / "datapack" / NS, dp)
    shutil.copytree(ROOT / "resourcepack" / NS, rp)
    base = dp / "data" / NS / "function/dp_boss"
    rig = Rig()
    (out / "models").mkdir(exist_ok=True)
    (out / "models/master_samurai.bbmodel").write_text(
        json.dumps(rig.model, ensure_ascii=False, separators=(",", ":"))
    )
    rig.export(rp / "assets" / NS)
    write(
        dp / "data/trip_monogatari/tags/block/v4_clear.json",
        [
            json.dumps(
                {
                    "values": [
                        "minecraft:" + x
                        for x in (
                            "air",
                            "cave_air",
                            "void_air",
                            "water",
                            "short_grass",
                            "tall_grass",
                            "snow",
                            "seagrass",
                            "tall_seagrass",
                            "bubble_column",
                        )
                    ]
                }
            )
        ],
    )
    install(rig)
    motion(rig)
    death()
    clock()
    combat()
    print(f'{len(rig.parts)} displays, {len(list((base/"v4").rglob("*.mcfunction")))} V4 functions')


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        out = Path(folder)
        build(out)
        dest = ROOT / "out/shogun_trial"
        dest.mkdir(parents=True, exist_ok=True)
        release.EXT_RP = ROOT / "external-packs/resourcepacks-26.3"
        release.RP = out / "resources"
        for pack in json.loads((ROOT / "external-packs/MANIFEST_26_3.json").read_text())["resourcepacks"]:
            path = ROOT / pack["file"]
            if not path.exists() or hashlib.sha512(path.read_bytes()).hexdigest() != pack["sha512"]:
                raise ValueError(f"Missing or incorrect external resource pack: {path}")
        release.zip_dir(out / "core", dest / "zzzz_trip_monogatari_26_3.zip")
        print(release.build_unified_rp(dest / "shogun_unified.zip", strip_shaders=True))
