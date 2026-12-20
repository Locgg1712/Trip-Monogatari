"""Generate trial NPC motion. Each display stays at the anchor with a local pivot."""

from math import sin, cos, radians

if __package__:
    from .spirit_flight import bake
else:
    from spirit_flight import bake

BASE = "trip_monogatari:spirit_realm/entities"
MEMORY = "trip_monogatari:spirit_motion"
TARGET = "@p[gamemode=!spectator,distance=0.8..6]"
OWNER = "if score @s tm.se_uid = #se_uid tm.se_uid"


def quaternion(x=0, y=0, z=0):
    a, b, c = map(lambda angle: radians(angle) / 2, (x, y, z))
    q = (
        sin(a) * cos(b) * cos(c) - cos(a) * sin(b) * sin(c),
        cos(a) * sin(b) * cos(c) + sin(a) * cos(b) * sin(c),
        cos(a) * cos(b) * sin(c) - sin(a) * sin(b) * cos(c),
        cos(a) * cos(b) * cos(c) + sin(a) * sin(b) * sin(c),
    )
    return "[" + ",".join(f"{v:.6f}f" for v in q) + "]"


def pose_lines():
    lines = ["data modify entity @s start_interpolation set value 0"]
    # Acknowledge and bless poses return to the idle track at the next cycle.
    for pose in range(3):
        for phase in range(2):
            sign = 1 if phase else -1
            rotations = {
                "head": quaternion(x=(6, 12, 3)[pose] + sign * 2),
            }
            for side, direction in (("l", 1), ("r", -1)):
                rotations["arm_" + side] = quaternion(
                    x=(-2, -10, -24)[pose] + sign * 2, z=direction * ((0, 8, 17)[pose] + sign * 1.5)
                )
            for role, q in rotations.items():
                lines.append(
                    f"execute if entity @s[tag=tm.se_role.{role}] if score #se_pose tm.se_pose matches {pose} if score #se_anim tm.se_anim matches {phase} run data modify entity @s transformation.left_rotation set value {q}"
                )
    return lines


def turn_lines():
    # The head score stores a relative look angle, so crossing north cannot twist the neck.
    return [
        f"execute unless entity {TARGET} if score @s tm.se_head matches 0 run return 0",
        "scoreboard players operation #target tm.se_yaw = @s tm.se_yaw",
        f"execute if entity {TARGET} run rotate @s facing entity {TARGET} feet",
        f"execute if entity {TARGET} store result score #target tm.se_yaw run data get entity @s Rotation[0] 1",
        "scoreboard players operation #delta tm.se_yaw = #target tm.se_yaw",
        "scoreboard players operation #delta tm.se_yaw -= @s tm.se_yaw",
        "execute if score #delta tm.se_yaw matches 181.. run scoreboard players remove #delta tm.se_yaw 360",
        "execute if score #delta tm.se_yaw matches ..-181 run scoreboard players add #delta tm.se_yaw 360",
        "# Turn 12 degrees per four ticks outside the resting cone. Eyes lead by up to 24 degrees.",
        "scoreboard players set #step tm.se_yaw 0",
        "execute if score #delta tm.se_yaw matches 13.. run scoreboard players set #step tm.se_yaw 12",
        "execute if score #delta tm.se_yaw matches ..-13 run scoreboard players set #step tm.se_yaw -12",
        "scoreboard players operation #delta tm.se_yaw -= #step tm.se_yaw",
        "execute if score #delta tm.se_yaw matches 25.. run scoreboard players set #delta tm.se_yaw 24",
        "execute if score #delta tm.se_yaw matches ..-25 run scoreboard players set #delta tm.se_yaw -24",
        "scoreboard players operation #delta tm.se_yaw -= @s tm.se_head",
        "execute if score #step tm.se_yaw matches 0 if score #delta tm.se_yaw matches 0 run return 0",
        "execute if score #delta tm.se_yaw matches 11.. run scoreboard players set #delta tm.se_yaw 10",
        "execute if score #delta tm.se_yaw matches ..-11 run scoreboard players set #delta tm.se_yaw -10",
        "scoreboard players operation @s tm.se_head += #delta tm.se_yaw",
        "scoreboard players operation @s tm.se_yaw += #step tm.se_yaw",
        "execute if score @s tm.se_yaw matches 181.. run scoreboard players remove @s tm.se_yaw 360",
        "execute if score @s tm.se_yaw matches ..-181 run scoreboard players add @s tm.se_yaw 360",
        "scoreboard players operation #se_uid tm.se_uid = @s tm.se_uid",
        "scoreboard players operation #head tm.se_yaw = @s tm.se_yaw",
        "scoreboard players operation #head tm.se_yaw += @s tm.se_head",
        f"execute store result storage {MEMORY} body int 1 run scoreboard players get @s tm.se_yaw",
        f"execute store result storage {MEMORY} head int 1 run scoreboard players get #head tm.se_yaw",
        f"function {BASE}/orient with storage {MEMORY}",
    ]


def write_motion(dp, root, entities, write, parts):
    def emit(name, lines):
        write(root / (name + ".mcfunction"), lines)

    emit(
        "init",
        [
            *[
                f"scoreboard objectives add tm.se_{name} dummy"
                for name in ("uid", "pose", "frame", "anim", "yaw", "head")
            ],
            "execute unless score #next_se_uid tm.se_uid matches 1.. run scoreboard players set #next_se_uid tm.se_uid 500",
        ],
    )
    emit(
        "bind",
        [
            "# Bind all entities summoned in this synchronous function, including the elevated label.",
            "execute unless score @s tm.se_uid matches 1.. run scoreboard players add #next_se_uid tm.se_uid 1",
            "execute unless score @s tm.se_uid matches 1.. run scoreboard players operation @s tm.se_uid = #next_se_uid tm.se_uid",
            "scoreboard players operation #se_uid tm.se_uid = @s tm.se_uid",
            "execute as @e[tag=tm.se_new,distance=..8] run scoreboard players operation @s tm.se_uid = #se_uid tm.se_uid",
            "tag @e[tag=tm.se_new,distance=..8] remove tm.se_new",
            "scoreboard players add @s tm.se_pose 0",
            *[f"scoreboard players set @s tm.se_{k} 0" for k in ("anim", "yaw", "head", "frame")],
            "tag @s add tm.se_flight_v3",
        ],
    )
    bake(entities, parts, emit, BASE, OWNER)
    emit("anim_pose", pose_lines())
    emit("track", turn_lines())
    emit(
        "orient",
        [
            f"$execute unless score #step tm.se_yaw matches 0 as @e[type=minecraft:item_display,tag=tm.se_part,tag=!tm.se_role.head,distance=..0.1] {OWNER} run tp @s ~ ~ ~ $(body) 0",
            f"$execute as @e[type=minecraft:item_display,tag=tm.se_part,tag=tm.se_role.head,distance=..0.1] {OWNER} run tp @s ~ ~ ~ $(head) 0",
        ],
    )
    emit(
        "tick_one",
        [
            *[
                f"execute unless entity @s[tag=tm.se_flight_v3] if entity @s[tag=tm.se_id.{m.entity_id}] run function {BASE}/{m.entity_id}/upgrade"
                for m in entities
            ],
            "scoreboard players operation #se_uid tm.se_uid = @s tm.se_uid",
            "scoreboard players add @s tm.se_anim 1",
            "execute if score @s tm.se_anim matches 2.. run scoreboard players set @s tm.se_anim 0",
            "scoreboard players operation #se_anim tm.se_anim = @s tm.se_anim",
            "scoreboard players operation #se_pose tm.se_pose = @s tm.se_pose",
            "execute if score @s tm.se_pose matches 1.. if score @s tm.se_anim matches 0 run scoreboard players set @s tm.se_pose 0",
            f"execute as @e[type=minecraft:item_display,tag=tm.se_part,tag=!tm.se_role.torso,tag=!tm.se_drift,distance=..0.1] {OWNER} run function {BASE}/anim_pose",
            *[
                f"execute if entity @s[tag=tm.se_id.{m.entity_id}] run particle {m.aura_particle} ~ ~2.2 ~ 0.9 1.3 0.9 0.015 {m.aura_count}"
                for m in entities
            ],
        ],
    )
    emit(
        "tick_1s",
        [
            f"execute as @e[type=minecraft:marker,tag=tm.se_root] at @s if entity @p[distance=..48] run function {BASE}/tick_one"
        ],
    )
    emit("nearby", [f"function {BASE}/track", f"function {BASE}/drift"])
    dispatch = dp / "loop/marker/main.mcfunction"
    lines = [
        l for l in dispatch.read_text().splitlines() if not l.endswith((f"{BASE}/track", f"{BASE}/nearby"))
    ]
    write(
        dispatch,
        lines
        + [
            f"execute if score #tick_4t tm.clock matches 0 if entity @s[tag=tm.se_root,tag=tm.se_flight_v3] if entity @p[distance=..48] run function {BASE}/nearby"
        ],
    )
