"""Build the 22-rig trial without editing release packs."""

from pathlib import Path
import json, math, tempfile, hashlib
import build_shogun_trial as trial
from build_datapack_boss_rigs import BOSS_SPECS
from remaster_v3 import DESIGNS
from v4_rig import BossRig
from v4_patterns import pattern

CALL = trial.CALL + "arena/"
UID = trial.UID
ANCHOR = f"as @e[type=marker,tag=tm.dp_anchor,distance=..32] {UID}"
DISPLAYS = f"as @e[type=item_display,tag=tm.v4.rig,distance=..32] {UID}"
STORE = trial.STORE
OPEN = "#trip_monogatari:v4_clear"
NODES = {
    "redstone_golem": ("redstone_block", 3),
    "morbex_feared": ("soul_lantern", 3),
    "the_immortal": ("lantern", 2),
    "warped_mosco": ("red_wool", 2),
    "blazing_devil": ("blaze_rod", 2),
    "magnetron": ("iron_block", 2),
}
LEAPS = {"royal_guard": 4, "mimic": 4, "mega_knight": 4, "warped_mosco": 7, "void_worm": 8}


def fn(key, *lines):
    trial.fn("arena/" + key, *lines)


def at(t, cmd):
    return f"execute if score @s v4.time matches {t} run {cmd}"


def common(dp):
    trial.write(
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
    trial.write(
        dp / "data/trip_monogatari/predicate/v4_quiet.json",
        [
            json.dumps(
                {
                    "condition": "minecraft:entity_properties",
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
        f"execute if entity @s[tag=tm.v4.anchor] run {CALL}cleanup\nfunction trip_monogatari:dp_boss/bar_remove",
    )
    fn(
        "cleanup",
        f"{trial.CALL}clear with storage trip_monogatari:dp_boss",
        "scoreboard players operation #v4 tm.boss_uid = @s tm.boss_uid",
        f"execute as @e[tag=tm.v4.node,distance=..40] {UID} run kill @s",
    )
    fn(
        "tick",
        "scoreboard players operation #v4 tm.boss_uid = @s tm.boss_uid",
        f"execute store result storage {STORE} uid int 1 run scoreboard players get @s tm.boss_uid",
        f"execute unless score @s v4.mode matches 0..3 run {CALL}init",
        *[
            f"execute if score @s v4.{timer} matches 1.. run scoreboard players remove @s v4.{timer} 2"
            for timer in ("cd", "ult")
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
    fn(
        "rest",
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
        "data merge entity @s {NoAI:0b}",
        "scoreboard players set @s v4.mode 0",
        "scoreboard players set @s v4.time 0",
        f"{trial.CALL}clear with storage {STORE}",
        *[f"tag @s remove tm.v4.{t}" for t in ("open", "lock", "winding", "interrupt", "stopped")],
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
    trial.write(path, lines)
    for suffix in ("exec", "telegraph"):
        trial.write(
            trial.base / f"skill/{name}_{suffix}.mcfunction", ["# Superseded by V4 clock", "return 0"]
        )


def motion(rig):
    n = rig.name
    for state, clip, length, step in [
        ("idle", "idle", 48, 6),
        ("walk", "walk", 24, 4),
        ("normal", "v4_signature", 16, 2),
        ("ultimate", "v4_signature", 28, 2),
        ("rest", "hurt", 16, 4),
    ]:
        frames = []
        last = {}
        for t in range(0, length + 1, step):
            fraction = t / length
            if clip == "v4_signature":
                fraction = min(1, (t + step) / length) * 0.5
            lines = []
            for part, matrix in rig.pose(clip, fraction):
                if matrix == last.get(part):
                    continue
                last[part] = matrix
                lines.append(
                    f"execute as @e[type=item_display,tag=tm.v4.rig,tag=tm.p.{part},distance=..32] {UID} run data merge entity @s {{start_interpolation:0,interpolation_duration:{step},transformation:{matrix}}}"
                )
            if lines:
                key = f"{n}/pose/{state}/{t}"
                fn(key, *lines)
                frames.append(at(t, CALL + key))
        fn(f"{n}/pose/{state}", *frames)


def sight(x, z):
    # Follow the ray to each sample, including water for aquatic bosses.
    length = max(1, math.ceil(math.hypot(x, z)))
    return " ".join(f"if block ^{x*i/length:.3f} ^1 ^{z*i/length:.3f} {OPEN}" for i in range(1, length + 1))


def attack(name, ultimate):
    spec = BOSS_SPECS[name]
    reach = spec.skill_r_out
    state = "ultimate" if ultimate else "normal"
    key = f"{name}/{state}"
    start = 28 if ultimate else 16
    points = pattern(name, reach, ultimate)
    end = start + max(p.delay for p in points) + 2
    # Compile both passes from exactly the same occlusion and coordinates.
    marks = []
    waves = {}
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
        waves.setdefault(start + p.delay, []).extend(
            [
                f"{origin} run particle minecraft:crit ~ ~0.5 ~ 0.18 0.3 0.18 0.12 3 normal @a[distance=..36]",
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
    if name == "void_worm":
        for x, z in ([(0, 8), (-5, 3)] if ultimate else [(0, 8)]):
            for k in range(18):
                angle = k * math.pi / 9
                px = x + 1.6 * math.cos(angle)
                py = 1.9 + 1.6 * math.sin(angle)
                marks.append(
                    f"particle minecraft:reverse_portal ^{px:.3f} ^{py:.3f} ^{z} 0 0 0 0 2 force @a[distance=..38]"
                )
    if name == "mega_knight":
        marks.extend(
            f"particle minecraft:electric_spark ^ ^{y} ^4 0.04 0.04 0.04 0 2 force @a[distance=..38]"
            for y in range(1, 6)
        )
    if name == "blighted_marrow":
        marks.append(
            "execute as @a[gamemode=survival,distance=..12] at @s if entity @a[gamemode=survival,distance=0.01..3] run particle minecraft:witch ~ ~2 ~ 0.2 0.1 0.2 0 5"
        )
    fn(key + "/warn", *marks)
    for delay, commands in waves.items():
        fn(
            key + f"/wave_{delay}",
            *commands,
            f"execute as @a[tag=tm.v4.pending,gamemode=survival,distance=..{reach}] at @s run {CALL}{name}/hit with storage {STORE}",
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
    extra = []
    if name in LEAPS:
        for i in range(LEAPS[name]):
            # Two substeps each update, never pass through a blocked cell.
            extra.append(at(start + 2 * (i // 2), CALL + "step"))
        end = max(end, start + 2 * math.ceil(LEAPS[name] / 2))
    else:
        extra.append(CALL + "reset_position")
    if name == "mega_knight":
        extra.append(
            at(start, "playsound minecraft:block.anvil.land hostile @a[distance=..32] ^ ^ ^4 1 0.65")
        )
    if name == "the_immortal":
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
    if name in ("magnetron", "hullbreaker"):
        # Drag towards the caster (or repel on polarity reversal). Never cross a wall.
        push = name == "magnetron" and ultimate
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
        extra.append(at(0, "playsound minecraft:block.beacon.activate hostile @a[distance=..32] ~ ~ ~ 1 0.7"))
    fn(
        key,
        CALL + name + "/pose/" + state,
        *extra,
        *[at(t, CALL + key + "/warn") for t in range(0, start, 6)],
        at(start, "tag @s remove tm.v4.winding"),
        at(start, "playsound minecraft:entity.player.attack.sweep hostile @a[distance=..36] ~ ~ ~ 1.2 0.65"),
        *[at(delay, CALL + key + f"/wave_{delay}") for delay in sorted(waves)],
        at(end, CALL + "rest"),
    )


def brain(n):
    spec = BOSS_SPECS[n]
    base = CALL + n + "/"
    target_range = min(15, spec.skill_r_out)
    audible = ",predicate=!trip_monogatari:v4_quiet" if n == "forsaken" else ""
    target = f"@p[gamemode=survival,distance=..{target_range}{audible}]"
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
        f"execute if entity {target} facing entity {target} feet rotated ~ 0 run {base}choose",
    )
    fn(
        n + "/choose",
        "execute if score @s v4.cd matches 1.. unless entity @s[tag=tm.p2_done] run return 0",
        "execute if score @s v4.cd matches 1.. if score @s v4.ult matches 1.. run return 0",
        *[
            f"execute unless entity @a[gamemode=survival,distance=..{i}] unless block ^ ^1 ^{i} {OPEN} run return 0"
            for i in range(1, math.ceil(target_range))
        ],
        f"execute if entity @s[tag=tm.p2_done] if score @s v4.ult matches ..0 unless score @s v4.prev matches 2 run return run {base}charge",
        f"execute if score @s v4.cd matches ..0 run {base}prepare",
    )
    fn(
        n + "/charge",
        "scoreboard players set @s v4.mode 2",
        "scoreboard players set @s v4.ult 480",
        f"scoreboard players set @s v4.cd {spec.skill_cd_s*20}",
        "scoreboard players set @s v4.wait 60",
        "tag @s add tm.v4.winding",
        CALL + "begin",
    )
    fn(
        n + "/prepare",
        "scoreboard players set @s v4.mode 1",
        f"scoreboard players set @s v4.cd {spec.skill_cd_s*20}",
        f"scoreboard players set @s v4.wait {stagger}",
        "tag @s add tm.v4.winding",
        CALL + "begin",
    )
    fn(
        n + "/active",
        "scoreboard players operation #state v4.mode = @s v4.mode",
        f"execute if score #state v4.mode matches 1 run {base}normal",
        f"execute if score #state v4.mode matches 2 run {base}ultimate",
        f"execute if score #state v4.mode matches 3 run {base}pose/rest",
        f"execute if score #state v4.mode matches 3 run {CALL}rest_tick",
        "execute if score #state v4.mode = @s v4.mode run scoreboard players add @s v4.time 2",
    )
    caster = f"@n[type=minecraft:{spec.carrier},tag=tm.v4.casting,distance=..32]"
    fn(
        n + "/hit",
        "$execute if entity @s[tag=tm.v4.hit.$(uid)] run return 0",
        "$tag @s add tm.v4.hit.$(uid)",
        f"scoreboard players add {caster} v4.hits 1",
        f"damage @s {spec.skill_dmg} {spec.skill_dmg_type} by {caster}",
        *([f"effect give @s {spec.debuff}"] if spec.debuff else []),
        *(
            [
                "function trip_monogatari:boss_system/plague/apply_stack",
                "execute as @a[gamemode=survival,distance=0.01..3,tag=!tm.v4.pending,tag=!tm.v4.exposed] run tag @s add tm.v4.exposed",
            ]
            if n == "blighted_marrow"
            else []
        ),
    )
    attack(n, False)
    attack(n, True)


def build(out):
    trial.build(out)
    dp = out / "core"
    common(dp)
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
    parts = 26
    for n in DESIGNS:
        rig = BossRig(n)
        parts += len(rig.parts)
        rig.export(out / "resources/assets/trip_monogatari")
        spawn(rig)
        motion(rig)
        brain(n)
    print(f'22 rigs, {parts} parts; {len(list(trial.base.rglob("*.mcfunction")))} boss functions')


def package(dest):
    dest.mkdir(exist_ok=True, parents=True)
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp)
        build(out)
        release = trial.release
        release.RP = out / "resources"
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
    package(trial.ROOT / "out/boss_v4")
