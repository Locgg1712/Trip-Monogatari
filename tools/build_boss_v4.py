"""Build the 22-rig trial without editing release packs."""

from pathlib import Path
import json, math, tempfile, hashlib
import build_shogun_trial as trial
from build_datapack_boss_rigs import BOSS_SPECS
from remaster_v3 import DESIGNS
from v4_rig import BossRig
import v4_cast as fx
from v4_impact import strike, rhythm
from v4_sanctuaries import Sanctuaries
from v4_compat import upgrade_registry_entries
from v4_notices import compact_notices
from v4_patterns import pattern, aims
from v4_clips import last_wave
from v4_ai import slots, decisions, TIMERS, SUMMON, target_search, candidate

CALL = trial.CALL + "arena/"
UID = trial.UID
ANCHOR = f"as @e[type=marker,tag=tm.dp_anchor,distance=..32] {UID}"
DISPLAYS = f"as @e[type=item_display,tag=tm.v4.rig,distance=..32] {UID}"
STORE = trial.STORE
OPEN = trial.OPEN
NODES = {
    "redstone_golem": ("redstone_block", 3),
    "morbex_feared": ("soul_lantern", 3),
    "the_immortal": ("lantern", 2),
    "warped_mosco": ("red_wool", 2),
    "blazing_devil": ("blaze_rod", 2),
    "magnetron": ("iron_block", 2),
}
RUSH = {
    "GuardPhalanxWall": 4,
    "ChallengerJudgmentThrust": 5,
    "MegaIronCharge": 5,
    "GrimgarWarlordRampage": 6,
    "ImmortalSoulBite": 2,
    "HullbreakerAbyssalLunge": 10,
}
PROP = f"as @e[type=item_display,tag=tm.v4.prop,distance=..32] {UID}"


def fn(key, *lines):
    trial.fn("arena/" + key, *lines)


def at(t, cmd):
    return f"execute if score @s v4.time matches {t} run {cmd}"


def common(dp):
    with (trial.base / "init.mcfunction").open("a") as out:
        print("scoreboard objectives add v4.aim dummy", file=out)
    trial.write(
        dp / "data/trip_monogatari/predicate/v4_quiet.json",
        [
            json.dumps(
                {
                    "type": "minecraft:entity_properties",
                    "entity": "this",
                    "predicate": {"flags": {"is_sneaking": True}},
                }
            )
        ],
    )
    trial.patch(
        "core_1s",
        "# AI Skill Rotation",
        "execute if entity @s[tag=tm.v4.arena] run return 0\n# AI Skill Rotation",
    )
    trial.patch(
        "sync_core",
        "# Handle post-strike",
        f"execute if entity @s[tag=tm.v4.arena] run return run {CALL}tick\n# Handle post-strike",
    )
    trial.patch(
        "handle_anchor_death",
        "function trip_monogatari:dp_boss/bar_remove",
        # Shogun has a separate death animation and no arena anchor tag.
        f"execute unless entity @s[tag=tm.dp_despawning] run {CALL}start_cooldown\n"
        f"execute if entity @s[tag=tm.v4.anchor] run {CALL}cleanup\nfunction trip_monogatari:dp_boss/bar_remove",
    )
    # Both watchdogs run every two ticks. Allow a second for chunk transitions.
    for key, alive in (("sync_anchor", "#a_alive"), ("watchdog_part", "#w_alive")):
        old = f"execute if score {alive} tm.misc matches 0 run"
        trial.patch(key, old, "\n".join([
            f"execute if score {alive} tm.misc matches 1 run scoreboard players set @s tm.clock 0",
            f"execute if score {alive} tm.misc matches 0 run scoreboard players add @s tm.clock 1",
            f"execute if score @s tm.clock matches 10.. if score {alive} tm.misc matches 0 run",
        ]))
    fn(
        "start_cooldown",
        "scoreboard players operation #defeated tm.boss_uid = @s tm.boss_uid",
        "execute as @e[type=marker,tag=tm.v4.site] if score @s tm.boss_uid = #defeated tm.boss_uid run scoreboard players set @s tm.sa_cd 6000",
    )
    fn(
        "cleanup",
        f"{trial.CALL}clear with storage trip_monogatari:dp_boss",
        "scoreboard players operation #v4 tm.boss_uid = @s tm.boss_uid",
        CALL + "clear_prop",
        f"execute as @e[tag=tm.v4.node,distance=..40] {UID} run kill @s",
    )
    fn(
        "tick",
        "scoreboard players operation #v4 tm.boss_uid = @s tm.boss_uid",
        f"execute store result storage {STORE} uid int 1 run scoreboard players get @s tm.boss_uid",
        f"execute unless score @s v4.mode matches 0..4 run {CALL}init",
        *[
            f"execute if score @s v4.{timer} matches 1.. run scoreboard players remove @s v4.{timer} 2"
            for timer in ("cd", *TIMERS.values())
        ],
        *[f"execute if entity @s[tag=tm.bid.{n}] run {CALL}{n}/brain" for n in DESIGNS],
        f"execute at @s rotated ~ 0 {DISPLAYS} run tp @s ~ ~ ~ ~ 0",
        "execute at @s run function trip_monogatari:dp_boss/hitbox_sync_dispatch",
    )
    fn(
        "init",
        "scoreboard players set @s v4.mode 0",
        "scoreboard players set @s v4.time 0",
        "scoreboard players set @s v4.cd 100",
        "scoreboard players set @s v4.ult 200",
        "scoreboard players set @s v4.first 0",
        "scoreboard players set @s v4.second 0",
        "scoreboard players set @s v4.prev 0",
    )
    fn(
        "begin",
        "tag @s add tm.v4.lock",
        "data merge entity @s {NoAI:1b,Motion:[0d,0d,0d]}",
        "scoreboard players set @s v4.time 0",
        "scoreboard players set @s v4.hits 0",
        "scoreboard players operation @s v4.prev = @s v4.mode",
        "tp @s ~ ~ ~ ~ 0",
        f"execute {ANCHOR} run tp @s ~ ~ ~ ~ 0",
        f"{trial.CALL}clear with storage {STORE}",
        "playsound minecraft:block.note_block.bell hostile @a[distance=..36] ~ ~ ~ 1 0.75",
    )
    trial.patch(
        "hitbox_sync_dispatch",
        "# Sync interaction",
        "execute if entity @s[tag=tm.bid.void_worm] if score @s v4.mode matches 1..4 run return 0\n# Sync interaction",
    )
    body = f"as @e[type=interaction,tag=tm.hitbox_body,distance=..32] {UID}"
    fn(
        "bury",
        "tag @s add tm.v4.buried",
        "data merge entity @s {Invulnerable:1b}",
        f"execute {DISPLAYS} run data merge entity @s {{view_range:0f}}",
        f"execute {body} run data merge entity @s {{width:0f,height:0f}}",
    )
    fn(
        "surface",
        "tag @s remove tm.v4.buried",
        "data merge entity @s {Invulnerable:0b}",
        f"execute {DISPLAYS} run data merge entity @s {{view_range:1f}}",
        f"execute {body} run data merge entity @s {{width:3.2f,height:6.2f}}",
        "execute at @s run particle minecraft:soul ~ ~0.5 ~ 0.7 0.35 0.7 0.12 18",
    )
    fn("clear_prop", f"execute {PROP} run kill @s")
    fn(
        "rest",
        CALL + "clear_prop",
        f"execute if entity @s[tag=tm.v4.buried] run {CALL}surface",
        "scoreboard players set @s v4.mode 3",
        "scoreboard players set @s v4.time 0",
        "tag @s remove tm.v4.winding",
        "tag @s add tm.v4.open",
        f"execute at @s rotated ~ 0 {ANCHOR} run tp @s ~ ~ ~ ~ 0",
        f"{trial.CALL}clear with storage {STORE}",
        "execute at @s run function trip_monogatari:vfx/shared/recovery/cue",
    )
    fn(
        "release",
        CALL + "clear_prop",
        f"execute if entity @s[tag=tm.v4.buried] run {CALL}surface",
        "data merge entity @s {NoAI:0b}",
        "scoreboard players set @s v4.mode 0",
        "scoreboard players set @s v4.time 0",
        f"{trial.CALL}clear with storage {STORE}",
        *[f"tag @s remove tm.v4.{t}" for t in ("open", "lock", "winding", "interrupt", "stopped")],
    )

    fn(
        "repel",
        *[
            f"execute unless block ^{x} ^{y} ^{z} {OPEN} run return 0"
            for x in (-0.31, 0.31)
            for y in (0.1, 1, 1.8)
            for z in (-0.5, -1)
        ],
        "execute unless block ^ ^-0.2 ^-1 minecraft:air run tp @s ^ ^ ^-1",
    )
    fn("reset_position", "tp @s ~ ~ ~ ~ 0")
    fn(
        "guard_step",
        *[
            f"execute unless block ^{x} ^{y} ^{z} {OPEN} run tag @s add tm.v4.stopped"
            for x in (-0.35, 0.35)
            for y in (0.1, 1, 1.9)
            for z in (0.5, 1.25)
        ],
        "execute if block ^ ^-0.1 ^1 minecraft:air run tag @s add tm.v4.stopped",
        "execute unless entity @s[tag=tm.v4.stopped] run tp @s ^ ^ ^1 ~ 0",
    )
    fn("step", f"execute at @s rotated ~ 0 run {CALL}guard_step")
    fn(
        "rest_tick",
        "scoreboard players remove @s v4.wait 2",
        f"execute if score @s v4.wait matches ..0 run {CALL}release",
    )
    fn("clear_nodes", *[f"tag @s remove tm.v4.nodes{i}" for i in range(4)])
    fn(
        "count_nodes",
        "scoreboard players set #nodes v4.hits 0",
        f"execute as @e[type=interaction,tag=tm.v4.node,distance=..32] {UID} at @s run {CALL}node",
        *[
            f"execute if score #nodes v4.hits matches {i} unless entity @s[tag=tm.v4.nodes{i}] run {CALL}count_{i}"
            for i in range(4)
        ],
    )
    for i in range(4):
        fn("count_" + str(i), CALL + "clear_nodes", f"tag @s add tm.v4.nodes{i}")
    fn(
        "node",
        "execute if data entity @s attack run return run " + CALL + "shatter",
        "scoreboard players add #nodes v4.hits 1",
        "particle minecraft:enchant ~ ~1 ~ 0.15 0.18 0.15 0.2 2 normal @a[distance=..24]",
    )
    fn(
        "shatter",
        f"execute as @e[type=item_display,tag=tm.v4.node,distance=..1] {UID} run kill @s",
        "particle minecraft:crit ~ ~0.6 ~ 0.4 0.4 0.4 0.3 15",
        "playsound minecraft:block.amethyst_block.break hostile @a[distance=..24] ~ ~ ~ 1 1",
        "kill @s",
    )
    # Bind immediately using execute summon, never by nearest unowned entity.
    fn(
        "bind",
        "scoreboard players operation @s tm.boss_uid = #v4 tm.boss_uid",
        "tag @s add tm.v4.node",
        "tag @s add tm.dp_part",
    )
    fn("node_hitbox", CALL + "bind", "data merge entity @s {height:1.4f,width:1.2f,response:1b}")
    for name, (item, count) in NODES.items():
        fn(
            name + "/token",
            CALL + "bind",
            'data merge entity @s {Glowing:1b,item_display:"fixed",item:{id:"minecraft:'
            + item
            + '",count:1}}',
        )
        fn(
            name + "/nodes",
            *[
                f"execute positioned ^{x} ^ ^{z} if block ~ ~ ~ {OPEN} if block ~ ~1 ~ {OPEN} positioned ~ ~{height} ~ summon minecraft:{entity} run {CALL}{action}"
                for x, z in [(-3, 2), (3, 2), (0, -3)][:count]
                for entity, height, action in [
                    ("interaction", 0, "node_hitbox"),
                    ("item_display", 0.65, name + "/token"),
                ]
            ],
        )


def spawn(rig):
    name = rig.name
    path = trial.base / f"spawn/{name}.mcfunction"
    lines = path.read_text().splitlines()
    start = next(i for i, l in enumerate(lines) if l.startswith("summon minecraft:item_display"))
    lines = [
        l.replace('"tm.dp_boss_core"', '"tm.dp_boss_core","tm.v4.arena"').replace(
            '"tm.dp_anchor"', '"tm.dp_anchor","tm.v4.anchor"'
        )
        for l in lines
        if not l.startswith("summon minecraft:item_display")
    ]
    lines[0] = f"# V4 trial {name} • {len(rig.parts)} independent parts"
    lines[start:start] = [
        'summon minecraft:item_display ~ ~ ~ {Tags:["tm.dp_part","tm.v4.rig","tm.dp_new","tm.bid.'
        + name
        + '","tm.p.'
        + part
        + '"],item:{id:"minecraft:flint",count:1,components:{"minecraft:item_model":"trip_monogatari:boss/'
        + name
        + "/"
        + part
        + '"}},item_display:"fixed",teleport_duration:2,interpolation_duration:2,transformation:'
        + matrix
        + "}"
        for part, matrix in rig.pose("idle", 0)
    ]
    if name == "witch_kaidaia":
        start = lines.index("# Summon Coven Sisters in triangle formation")
        fn(
            name + "/" + SUMMON.key,
            "# " + SUMMON.id,
            "particle minecraft:witch ~ ~1 ~ 1 0.4 1 0.12 32",
            "playsound minecraft:entity.witch.celebrate hostile @a[distance=..32] ~ ~ ~ 1 0.8",
            *lines[start + 1 :],
        )
        lines[start:] = [CALL + name + "/" + SUMMON.key]
    trial.write(path, lines)
    for suffix in ("exec", "telegraph"):
        trial.write(
            trial.base / f"skill/{name}_{suffix}.mcfunction", ["# Superseded by V4 clock", "return 0"]
        )


def motion(rig):
    n = rig.name
    tracks = [("idle", "idle", 48, 6, None), ("walk", "walk", 24, 4, None), ("rest", "hurt", 16, 4, None)]
    for move in slots(n).values():
        tracks.append((move.key, move.id, last_wave(move) + 14, 2, move))
    if n == "witch_kaidaia":
        tracks.append((SUMMON.key, SUMMON.id, 36, 2, None))
    for state, clip, length, step, move in tracks:
        frames = []
        settle = []
        last = {}
        for t in range(0, length + 1, step):
            lines = []
            # Send each authored target one interpolation interval in advance.
            fraction = min(1, (t + step) / length) if clip in rig.skill_names else t / length
            for part, matrix in rig.pose(clip, fraction):
                if matrix == last.get(part):
                    continue
                last[part] = matrix
                lines.append(
                    f"execute as @e[type=item_display,tag=tm.v4.rig,tag=tm.p.{part},distance=..32] {UID} run data merge entity @s {{start_interpolation:0,interpolation_duration:{step},transformation:{matrix}}}"
                )
            if n == "void_worm" and move:
                # Hitboxes follow the current pose. The client interpolates the
                # display target sent above over the following two ticks.
                parts = {g["name"]: g["uuid"] for g in rig.model["groups"]}
                current = dict(rig.pose(clip, t / length))
                for zone, bone in (("head", "head"), ("body", "segment_07"), ("tail", "segment_11")):
                    matrix = current[rig.parts[parts[bone]].part_name]
                    x, y, z = [float(v[:-1]) for v in matrix[1:-1].split(",")[3:12:4]]
                    lines.append(
                        f"execute positioned ^{x} ^{y-1.15:.3f} ^{z} as @e[type=interaction,tag=tm.hitbox_{zone},distance=..32] {UID} run tp @s ~ ~ ~"
                    )
            if lines:
                key = f"{n}/pose/{state}/{t}"
                fn(key, *lines)
                if move and t > length - 12:
                    settle.append(at(t - length + 10, CALL + key))
                else:
                    frames.append(at(t, CALL + key))
        fn(f"{n}/pose/{state}", *frames)
        if settle:
            fn(f"{n}/pose/{state}/settle", *settle)
    fn(
        n + "/recover",
        f"execute if entity @s[tag=tm.v4.interrupt] run return run {CALL}{n}/pose/rest",
        *[
            f"execute if score @s v4.prev matches {mode} run return run {CALL}{n}/pose/{m.key}/settle"
            for mode, m in slots(n).items()
        ],
        CALL + n + "/pose/rest",
    )


def sight(x, z):
    # Follow the ray to each sample, including water for aquatic bosses.
    length = max(1, math.ceil(math.hypot(x, z)))
    return " ".join(f"if block ^{x*i/length:.3f} ^1 ^{z*i/length:.3f} {OPEN}" for i in range(1, length + 1))


def attack(name, move, aim):
    reach = move.reach
    state = move.key
    key = f"{name}/{move.key}/at_{aim}"
    start = move.warning
    points = pattern(move, aim)
    end = start + max(p.delay for p in points) + 2
    # Compile both passes from exactly the same occlusion and coordinates.
    marks = []
    waves = {}
    reminders = {}
    for p in points:
        origin = f"execute {sight(p.x,p.z)} positioned ^{p.x} ^ ^{p.z}"
        particle = "minecraft:soul_fire_flame" if p.delay else "minecraft:flame"
        if name == "hullbreaker":
            particle = "minecraft:bubble"
        marks.append(f"{origin} run particle {particle} ~ ~0.22 ~ 0 0 0 0 1 force @a[distance=..38]")
        if p.radius >= 1.5:
            for angle in range(0, 360, 45):
                dx, dz = p.radius * math.cos(math.radians(angle)), p.radius * math.sin(math.radians(angle))
                marks.append(
                    f"{origin} run particle {particle} ~{dx:.2f} ~0.22 ~{dz:.2f} 0 0 0 0 1 force @a[distance=..38]"
                )
        # Flash the imminent front separately from the complete forecast.
        # Avoid repeating the opening tell for instantaneous attacks.
        if p.delay >= 4:
            reminders.setdefault(start + p.delay, []).append(
                f"{origin} run particle minecraft:end_rod ~ ~0.34 ~ 0 0 0 0 1 normal @a[distance=..32]"
            )
        waves.setdefault(start + p.delay, []).extend(
            [
                strike(move, p, origin),
                f"{origin} as @a[gamemode=survival,distance=..{p.radius}] run tag @s add tm.v4.pending",
            ]
        )
    # Local orientation stays on the encounter anchor for the full charge.
    if name == "farseer":
        # Hollow side eyes are decoys. Only the true eye has a vertical pupil.
        for offset in (-3, 0, 3):
            for k in range(12):
                angle = k * math.pi / 6
                x = offset + math.cos(angle)
                y = 2.6 + 0.48 * math.sin(angle)
                marks.append(
                    f"particle minecraft:enchant ^{x:.3f} ^{y:.3f} ^1 0 0 0 0 1 force @a[distance=..38]"
                )
        for y in (2.35, 2.6, 2.85):
            marks.append(f"particle minecraft:end_rod ^ ^{y} ^1 0 0 0 0 1 force @a[distance=..38]")
    if move.id == "VoidWormRiftCollapse":
        for x, z in [(0, 8), (-5, 3)]:
            for k in range(18):
                angle = k * math.pi / 9
                px = x + 1.6 * math.cos(angle)
                py = 1.9 + 1.6 * math.sin(angle)
                marks.append(
                    f"particle minecraft:reverse_portal ^{px:.3f} ^{py:.3f} ^{z} 0 0 0 0 2 force @a[distance=..38]"
                )
    if move.id == "MegaLeapSlam":
        marks.extend(
            f"particle minecraft:electric_spark ^ ^{y} ^{aim} 0.04 0.04 0.04 0 2 force @a[distance=..38]"
            for y in range(1, 6)
        )
    if name == "blighted_marrow":
        marks.append(
            "execute as @a[gamemode=survival,distance=..12] at @s if entity @a[gamemode=survival,distance=0.01..3] run particle minecraft:witch ~ ~2 ~ 0.2 0.1 0.2 0 5"
        )
    fn(key + "/warn", *marks)
    for tick, cues in reminders.items():
        fn(key + f"/next_{tick}", *cues[:: math.ceil(len(cues) / 12)])
    for delay, commands in waves.items():
        fn(
            key + f"/wave_{delay}",
            *commands,
            f"execute as @a[tag=tm.v4.pending,gamemode=survival,distance=..24] facing entity @s feet rotated ~ 0 run {CALL}{name}/{move.key}/hit with storage {STORE}",
            *(
                [
                    "execute as @a[tag=tm.v4.exposed,distance=..24] at @s run function trip_monogatari:boss_system/plague/apply_stack",
                    "tag @a[tag=tm.v4.exposed,distance=..24] remove tm.v4.exposed",
                ]
                if name == "blighted_marrow"
                else []
            ),
            "tag @a[tag=tm.v4.pending,distance=..24] remove tm.v4.pending",
        )
    extra = list(fx.fragments(move, key, at, CALL, fn, UID))
    steps = RUSH.get(move.id, 0)
    if move.id == "ImmortalBurrowAmbush":
        # No terrain edits. Move only the soul trail, then teleport the hidden
        # carrier once at eruption. Recheck the exit before reappearing.
        for t in (start, start + 10):
            for i in range(1, 2 * aim + 1):
                z = i / 2
                extra.append(
                    f"execute if score @s v4.time matches {t} if block ^ ^-0.2 ^{z} {OPEN} run return run {CALL}rest"
                )
                for x in (-0.36, 0.36):
                    for y in (0.2, 1.2, 2.35):
                        extra.append(
                            f"execute if score @s v4.time matches {t} unless block ^{x} ^{y} ^{z} {OPEN} run return run {CALL}rest"
                        )
        extra.append(at(start, CALL + "bury"))
        for t in range(0, 10, 2):
            extra.append(
                at(
                    start + t,
                    f"particle minecraft:soul_fire_flame ^ ^0.15 ^{aim*t/10} 0.24 0.1 0.24 0.03 8",
                )
            )
            extra.append(at(start + t, f"particle minecraft:soul ^ ^0.35 ^{aim} 0.35 0 0.35 0 2"))
        extra.extend([at(start + 10, f"tp @s ^ ^ ^{aim} ~ 0"), at(start + 10, CALL + "surface")])
    elif move.id in fx.FLIGHT:
        extra.extend(fx.leap_commands(move, aim, at, CALL, OPEN))
    elif steps:
        offset = 6 if move.id == "GrimgarWarlordRampage" else 0
        duration = steps if move.id != "GuardPhalanxWall" else 8
        for i in range(steps):
            t = start + offset + 2 * (i * duration // (2 * steps))
            extra.append(at(t, CALL + "step"))
            end = max(end, t + 2)
        extra.append("execute if entity @s[tag=tm.v4.stopped] run return run " + CALL + "rest")
    else:
        extra.append(CALL + "reset_position")
    if move.id in fx.PROPS:
        for tick, position, scale in fx.prop_path(move, aim):
            if tick == 0:
                fn(
                    key + "/prop",
                    "scoreboard players operation @s tm.boss_uid = #v4 tm.boss_uid",
                    "tag @s add tm.dp_part",
                    "tag @s add tm.v4.prop",
                    fx.prop_init(move, scale),
                )
                extra.append(at(start, f"execute summon minecraft:item_display run {CALL}{key}/prop"))
            elif move.id == "MimicTongueLash":
                extra.append(
                    at(
                        start + tick,
                        f"execute {PROP} run data modify entity @s transformation.scale[2] set value {scale[2]:.3f}f",
                    )
                )
            extra.append(at(start + tick, f"execute {PROP} run tp @s {position}"))
        extra.append(at(start + fx.PROPS[move.id][1] + 2, CALL + "clear_prop"))
    if move.id == "ImmortalUndyingSurge":
        extra.append(
            at(
                start,
                "execute if score @s tm.boss_pct matches ..35 run effect give @s minecraft:regeneration 3 1 true",
            )
        )
    if name == "warped_mosco":
        extra.append(
            at(
                end,
                f"execute if score @s v4.hits matches 1.. unless entity @s[tag=tm.v4.nodes0] run effect give @s minecraft:regeneration 2 1 true",
            )
        )
    if name in ("hullbreaker", "fair_challenger") or name.startswith("witch_"):
        pause = 50 if name == "hullbreaker" else 30
        extra.insert(
            0, f"execute if entity @s[tag=tm.v4.interrupt] run scoreboard players set @s v4.wait {pause}"
        )
        extra.insert(1, "execute if entity @s[tag=tm.v4.interrupt] run return run " + CALL + "rest")
        extra.append(
            at(0, "playsound minecraft:block.amethyst_block.chime hostile @a[distance=..40] ~ ~ ~ 1 1.5")
        )
        extra.append(
            at(
                f"0..{start-2}",
                "particle minecraft:end_rod ~ ~2 ~ 0.3 0.3 0.3 0.02 4 normal @a[distance=..36]",
            )
        )
    if move.id in (
        "MagnetronMagneticPull",
        "MagnetronPolarityBeam",
        "HullbreakerMaelstrom",
        "VoidWormRiftCollapse",
    ):
        # Drag towards the caster (or repel on polarity reversal). Never cross a wall.
        push = move.id == "MagnetronPolarityBeam"
        pull = key + "/current"
        step = -0.35 if push else 0.35
        terrain = "" if name == "hullbreaker" else f" unless block ^ ^-0.2 ^{step} minecraft:air"
        fn(
            pull,
            *[
                f"execute unless entity @n[tag=tm.v4.casting,distance=..{d}] unless block ^ ^1 ^{d} {OPEN} run return 0"
                for d in range(1, math.ceil(reach))
            ],
            f"execute if block ^ ^ ^{step} {OPEN} if block ^ ^1 ^{step} {OPEN}{terrain} run tp @s ^ ^ ^{step}",
        )
        for tick in range(2, start - 4, 4):
            extra.append(
                at(
                    tick,
                    f"execute unless entity @s[tag=tm.v4.nodes0] as @a[gamemode=survival,distance=2..{reach}] at @s facing entity @n[tag=tm.v4.casting,distance=..20] feet rotated ~ 0 run {CALL}{pull}",
                )
            )
        extra.append(
            at(0, "playsound minecraft:block.beacon.activate hostile @a[distance=..32] ~ ~ ~ 1 0.7")
        )
    fn(
        key,
        CALL + name + "/pose/" + state,
        *extra,
        *[at(t, CALL + key + "/warn") for t in range(0, start, 6)],
        at(start, "tag @s remove tm.v4.winding"),
        *[at(t - 4, CALL + key + f"/next_{t}") for t in sorted(reminders)],
        *rhythm(move, aim, points, at),
        *fx.accents(move, aim, points, at),
        *[at(delay, CALL + key + f"/wave_{delay}") for delay in sorted(waves)],
        at(end, CALL + "rest"),
    )


def brain(n):
    base = CALL + n + "/"
    menu = slots(n)
    target_range = max(m.reach for m in menu.values())
    audible = ",predicate=!trip_monogatari:v4_quiet" if n == "forsaken" else ""
    targets = f"@a[gamemode=survival,distance=..{target_range}{audible},sort=nearest,limit=4]"
    stagger = {"mimic": 40, "mega_knight": 50, "grimgar_bugbear": 40, "royal_guard": 30, "farseer": 24}.get(
        n, 24
    )
    setup = []
    if n in NODES:
        setup = [
            f"execute unless entity @s[tag=tm.v4.bound] run {base}nodes",
            "tag @s add tm.v4.bound",
            CALL + "count_nodes",
        ]
    if n.startswith("witch_"):
        # Stagger the three casts so the whole coven does not attack in one tick.
        delay = {"witch_kaidaia": 100, "witch_malificaia": 148, "witch_sylvanaia": 196}[n]
        setup = [
            f"execute unless entity @s[tag=tm.v4.bound] run scoreboard players set @s v4.cd {delay}",
            "tag @s add tm.v4.bound",
        ]
    if n == "witch_kaidaia":
        fn(n + "/intro", base + "pose/" + SUMMON.key, "scoreboard players add @s v4.time 2")
        setup.extend(
            [
                f"execute if score @s v4.cd matches 66..100 run return run {base}intro",
                "execute if score @s v4.cd matches 64 run scoreboard players set @s v4.time 0",
            ]
        )
    fn(
        n + "/brain",
        *setup,
        f"execute if score @s v4.mode matches 0 run return run {base}idle",
        f"execute {ANCHOR} run tag @s add tm.v4.focus",
        f"execute unless entity @n[type=marker,tag=tm.v4.focus,distance=..32] run return run {CALL}release",
        "tag @s add tm.v4.casting",
        f"execute at @n[type=marker,tag=tm.v4.focus,distance=..32] run {base}active",
        "tag @s remove tm.v4.casting",
        "tag @e[type=marker,tag=tm.v4.focus,distance=..32] remove tm.v4.focus",
    )
    fn(
        n + "/idle",
        "execute if score @s v4.time matches 48.. run scoreboard players set @s v4.time 0",
        "execute if score @s tm.boss_moving matches 1 if score @s v4.time matches 24.. run scoreboard players set @s v4.time 0",
        f"execute if score @s tm.boss_moving matches 1 run {base}pose/walk",
        f"execute unless score @s tm.boss_moving matches 1 run {base}pose/idle",
        "scoreboard players add @s v4.time 2",
        "execute if score @s v4.cd matches 1.. run return 0",
        # Check at most four candidates, once per six ticks when idle.
        "scoreboard players set @s v4.cd 6",
        *target_search(base, targets),
    )
    preflight = []
    for mode, move in menu.items():
        if move.id not in fx.FLIGHT:
            continue
        # Pick the same landing band as /begin. Skip the leap before spending
        # its cooldown if the arc is blocked, then try the next ready attack.
        for z in aims(move):
            checks = [
                f"execute {guard} run return run tag @s add tm.v4.grounded"
                for _, _, _, guards in fx.flight_segments(move, z, OPEN)
                for guard in guards
            ]
            fn(n + f"/path/{z}", *checks)
        fn(
            n + "/preflight",
            *[
                f"execute if entity @a[tag=tm.v4.target,distance=..{z+1}] run return run {base}path/{z}"
                for z in aims(move)
            ],
        )
        preflight.append(f"execute if score @s v4.{TIMERS[mode]} matches ..0 run {base}preflight")
    fn(n + "/candidate", *candidate(base, target_range, OPEN, UID))
    if preflight:
        fn(n + "/choose", *preflight, base + "select", "tag @s remove tm.v4.grounded")
        fn(n + "/select", *decisions(n, base))
    else:
        fn(n + "/choose", *decisions(n, base))
    fn(
        n + "/active",
        "scoreboard players operation #state v4.mode = @s v4.mode",
        *[
            f"execute if score #state v4.mode matches {mode} run {base}{m.key}/cast"
            for mode, m in menu.items()
        ],
        f"execute if score #state v4.mode matches 3 run {base}recover",
        f"execute if score #state v4.mode matches 3 run {CALL}rest_tick",
        "execute if score #state v4.mode = @s v4.mode run scoreboard players add @s v4.time 2",
    )
    for mode, move in menu.items():
        action(n, mode, move, stagger)


def action(n, mode, move, stagger):
    spec = BOSS_SPECS[n]
    key = f"{n}/{move.key}"
    bands = aims(move)
    fn(
        key + "/begin",
        f"# {move.id}",
        f"scoreboard players set @s v4.mode {mode}",
        f"scoreboard players set @s v4.{TIMERS[mode]} {move.cooldown}",
        "scoreboard players set @s v4.cd 64",
        f"scoreboard players set @s v4.wait {60 if move.ultimate else stagger}",
        f"scoreboard players set @s v4.aim {bands[-1]}",
        *[
            f"execute if entity @a[tag=tm.v4.target,distance=..{z+1}] run scoreboard players set @s v4.aim {z}"
            for z in reversed(bands[:-1])
        ],
        "tag @s add tm.v4.winding",
        CALL + "begin",
    )
    fn(key + "/cast", *[f"execute if score @s v4.aim matches {z} run {CALL}{key}/at_{z}" for z in bands])
    caster = f"@n[type=minecraft:{spec.carrier},tag=tm.v4.casting,distance=..32]"
    effects = {
        "ForsakenAbyssalDarkness": "minecraft:darkness 4 0",
        "WitchHexPotion": "minecraft:poison 4 0",
        "ImmortalBurrowAmbush": "minecraft:slowness 2 1",
        "HullbreakerDepthCrush": "minecraft:weakness 4 1",
    }
    debuff = effects.get(move.id, spec.debuff)
    fn(
        key + "/hit",
        "$execute if entity @s[tag=tm.v4.hit.$(uid)] run return 0",
        # A disk can overlap cover even if its centre is visible. Ray-test
        # the actual victim from the locked origin before consuming their hit.
        *[
            f"execute unless entity @s[distance=..{i/2}] unless block ^ ^1 ^{i/2} {OPEN} run return 0"
            for i in range(1, 2 * (move.reach + 5))
        ],
        "$tag @s add tm.v4.hit.$(uid)",
        f"scoreboard players add {caster} v4.hits 1",
        f"damage @s {move.damage} {spec.skill_dmg_type} by {caster}",
        *([f"effect give @s {debuff}"] if debuff else []),
        *(
            [
                f"execute at @s facing entity @n[type=marker,tag=tm.v4.focus,distance=..24] feet rotated ~ 0 run {CALL}repel"
            ]
            if move.id in ("GuardPhalanxWall", "RedstoneOverload", "ImmortalUndyingSurge", "MegaIronCharge")
            else []
        ),
        *(
            [
                "execute at @s run function trip_monogatari:boss_system/plague/apply_stack",
                "execute at @s as @a[gamemode=survival,distance=0.01..3,tag=!tm.v4.pending,tag=!tm.v4.exposed] run tag @s add tm.v4.exposed",
            ]
            if n == "blighted_marrow"
            else []
        ),
    )
    for z in bands:
        attack(n, move, z)


def build(out):
    trial.build(out)
    dp = out / "core"
    common(dp)
    upgrade_registry_entries(dp / "data" / trial.NS)
    Sanctuaries(dp / "data" / trial.NS, out / "resources/assets" / trial.NS).build()
    trial.patch(
        "tick_2t",
        "# Belt-and-suspenders",
        "execute as @e[type=interaction,tag=tm.v4.node] at @s run function trip_monogatari:dp_boss/watchdog_part\n# Belt-and-suspenders",
    )
    trial.patch(
        "despawn_all",
        "kill @e[type=minecraft:marker,tag=tm.dp_anchor]",
        "kill @e[type=interaction,tag=tm.v4.node]\nkill @e[type=minecraft:marker,tag=tm.dp_anchor]",
    )
    (out / "models").mkdir(exist_ok=True)
    parts = 26
    for n in DESIGNS:
        rig = BossRig(n)
        (out / "models" / f"{n}.bbmodel").write_text(
            json.dumps(rig.model, ensure_ascii=False, separators=(",", ":"))
        )
        parts += len(rig.parts)
        rig.export(out / "resources/assets/trip_monogatari")
        spawn(rig)
        motion(rig)
        brain(n)
    import v4_player
    v4_player.build(dp / "data" / trial.NS)
    compact_notices(dp / "data" / trial.NS / "function")
    print(f'22 rigs, {parts} parts; {len(list(trial.base.rglob("*.mcfunction")))} boss functions')


def package(dest, *, local=False):
    dest.mkdir(exist_ok=True, parents=True)
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp)
        build(out)
        import shutil

        shutil.copytree(out / "models", dest / "models", dirs_exist_ok=True)
        release = trial.release
        release.RP = out / "resources"
        if local:
            # Never replace a tested unified pack with a partial resource pack.
            release.zip_dir(out / "core", dest / "zzzz_trip_monogatari_26_3.zip")
            release.zip_dir(out / "resources", dest / "boss_v4_local.zip")
            print("Local trial only (Trip assets, no Stellarity or Crop & Kettle):", dest)
            return
        release.EXT_RP = trial.ROOT / "external-packs/resourcepacks-26.3"
        for dep in json.loads((trial.ROOT / "external-packs/MANIFEST_26_3.json").read_bytes())[
            "resourcepacks"
        ]:
            path = trial.ROOT / dep["file"]
            if not path.exists() or hashlib.sha512(path.read_bytes()).hexdigest() != dep["sha512"]:
                raise ValueError(f"Expected pack from manifest: {path}")
        release.zip_dir(out / "core", dest / "zzzz_trip_monogatari_26_3.zip")
        print(release.build_unified_rp(dest / "boss_v4_unified.zip", strip_shaders=True))


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--local", action="store_true", help="Build a separate offline trial with only Trip resources"
    )
    args = parser.parse_args()
    package(trial.ROOT / ("out/boss_v4_local" if args.local else "out/boss_v4"), local=args.local)
