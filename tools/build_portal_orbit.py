#!/usr/bin/env python3
"""Generate pure-datapack Stellarity-style floating & orbiting 12 custom End Eyes (MC 26.3).

Creates under datapack/trip_monogatari/data/trip_monogatari/function/end_remastered/portal/:
  - launch_stellarity_macro.mcfunction   (spawns cinematic hub + calls spawn_orbs_macro)
  - spawn_orbs_macro.mcfunction          (poofs socketed displays, spawns 12 glowing item_display eye_orbs)
  - cinematic_tick.mcfunction            (120-tick opening animation driver)
  - anim/f_01.mcfunction .. f_29.mcfunction (4-tick keyframes: ascension -> vortex -> burst -> outer halo)
  - orbit_tick.mcfunction                (persistent 36-step outer halo orbit with auto-cleanup & 36b range guard)
  - orbit/s_00.mcfunction .. s_35.mcfunction
  - cleanup_orbit.mcfunction

Removes obsolete armor_stand swap functions:
  - swap_orbiting_eyes.mcfunction
  - swap_orbiting_macro.mcfunction
"""
from __future__ import annotations

import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PORTAL_FN = ROOT / "datapack" / "trip_monogatari" / "data" / "trip_monogatari" / "function" / "end_remastered" / "portal"
NS = "trip_monogatari"


def write_fn(rel: str, lines: list[str]) -> None:
    p = PORTAL_FN / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8", newline="\n")


def fmt(val: float) -> str:
    return f"{val:.3f}"


def quat_y_axis(deg: float) -> str:
    rad = math.radians(deg)
    s = math.sin(rad * 0.5)
    c = math.cos(rad * 0.5)
    return f"[0.0f,{s:.4f}f,0.0f,{c:.4f}f]"


def build_launch_and_spawn() -> None:
    write_fn(
        "launch_stellarity_macro.mcfunction",
        [
            "# Clean stale portal animation / orbit entities around this 3x3 portal center",
            "$execute positioned $(cx) $(cy) $(cz) align xyz positioned ~0.5 ~ ~0.5 run kill @e[type=minecraft:marker,tag=tm.portal_cinematic,distance=..9]",
            "$execute positioned $(cx) $(cy) $(cz) align xyz positioned ~0.5 ~ ~0.5 run kill @e[type=minecraft:marker,tag=tm.portal_orbit_hub,distance=..9]",
            "$execute positioned $(cx) $(cy) $(cz) align xyz positioned ~0.5 ~ ~0.5 run kill @e[type=minecraft:item_display,tag=tm.orbit_eye,distance=..9]",
            "# Spawn pure-datapack cinematic hub marker at portal center",
            "$execute positioned $(cx) $(cy) $(cz) align xyz positioned ~0.5 ~ ~0.5 run summon minecraft:marker ~ ~ ~ {Tags:[\"tm.portal_cinematic\",\"tm.marker\",\"smithed.entity\",\"smithed.strict\"]}",
            "# Launch the 12 EXACT chosen 3D Eye Orbs from the portal frame ring",
            "$execute positioned $(cx) $(cy) $(cz) align xyz positioned ~0.5 ~ ~0.5 run function trip_monogatari:end_remastered/portal/spawn_orbs_macro with storage trip_monogatari:portal",
        ],
    )

    spawn_lines = [
        "# Poof and remove the 12 flat socketed frame displays as the 12 glowing 3D Eye Orbs lift off!",
        "execute as @e[type=minecraft:item_display,tag=tm.socketed_eye,distance=..8] at @s run particle minecraft:poof ~ ~0.4 ~ 0.12 0.12 0.12 0.04 8 force",
        "kill @e[type=minecraft:item_display,tag=tm.socketed_eye,distance=..8]",
    ]
    r0 = 2.55
    y0 = 0.85
    for k in range(1, 13):
        ang = math.radians((k - 1) * 30.0)
        x = r0 * math.cos(ang)
        z = r0 * math.sin(ang)
        yaw = ((k - 1) * 30.0 + 90.0) % 360.0
        spawn_lines.append(
            f'$summon minecraft:item_display ~{fmt(x)} ~{fmt(y0)} ~{fmt(z)} '
            f'{{Rotation:[{yaw:.1f}f,0.0f],teleport_duration:4,interpolation_duration:4,'
            f'brightness:{{block:15,sky:15}},item_display:"fixed",'
            f'transformation:{{left_rotation:[0.0f,0.0f,0.0f,1.0f],right_rotation:[0.0f,0.0f,0.0f,1.0f],'
            f'translation:[0.0f,0.0f,0.0f],scale:[0.88f,0.88f,0.88f]}},'
            f'item:{{id:"minecraft:echo_shard",count:1,components:{{"minecraft:item_model":"$(eye_{k})"}}}},'
            f'Tags:["tm.orbit_eye","tm.orbit_slot_{k}","smithed.entity","smithed.strict"]}}'
        )
    spawn_lines += [
        "playsound minecraft:block.beacon.activate block @a[distance=..32] ~ ~1.0 ~ 1.4 0.9",
        "particle minecraft:end_rod ~ ~0.9 ~ 2.2 0.2 2.2 0.03 24 force @a[distance=..32]",
    ]
    write_fn("spawn_orbs_macro.mcfunction", spawn_lines)


def build_cinematic_keyframes() -> None:
    tick_lines = [
        "# Pure-datapack 120-tick (6.0s) Stellarity-style End Portal opening cinematic",
        "scoreboard players add @s tm.clock 1",
    ]
    for frame in range(1, 30):
        t = frame * 4
        tick_lines.append(
            f"execute if score @s tm.clock matches {t} run function {NS}:end_remastered/portal/anim/f_{frame:02d}"
        )
    tick_lines += [
        "execute if score @s tm.clock matches 120 run tag @s remove tm.portal_cinematic",
        "execute if score @s tm.clock matches 120 run tag @s add tm.portal_orbit_hub",
        "execute if score @s tm.clock matches 120 run scoreboard players set @s tm.clock 0",
    ]
    write_fn("cinematic_tick.mcfunction", tick_lines)

    for frame in range(1, 30):
        lines: list[str] = [f"# Opening cinematic keyframe f_{frame:02d} (tick {frame * 4})"]
        if frame <= 12:
            # Ascension phase (ticks 4..48): lift out of frame ring & expand slightly
            p = frame / 12.0
            smooth = p * p * (3.0 - 2.0 * p)
            radius = 2.55 + 0.40 * smooth
            y_base = 0.85 + 1.80 * smooth
            rot_deg = p * 75.0
            pitch = 0.75 + 0.45 * p
            if frame % 3 == 0:
                lines.append(f"playsound minecraft:block.amethyst_block.chime block @a[distance=..32] ~ ~1.5 ~ 1.1 {pitch:.2f}")
            lines.append(f"particle minecraft:reverse_portal ~ ~{fmt(y_base)} ~ 1.8 0.35 1.8 0.04 12 force @a[distance=..32]")
            bob_amp = 0.14
            scale = 0.88 + 0.08 * smooth
        elif frame <= 28:
            # Vortex charge phase (ticks 52..112): accelerate orbit & draw inward toward center
            p = (frame - 12) / 16.0
            smooth = p * p * (3.0 - 2.0 * p)
            radius = 2.95 - 0.80 * smooth
            y_base = 2.65 - 0.55 * smooth
            rot_deg = 75.0 + (p ** 1.35) * 320.0
            pitch = 0.65 + 0.85 * p
            if frame % 4 == 0:
                lines.append(f"playsound minecraft:block.respawn_anchor.charge block @a[distance=..32] ~ ~1.5 ~ 1.0 {pitch:.2f}")
            lines.append(f"particle minecraft:portal ~ ~{fmt(y_base)} ~ 1.4 0.4 1.4 0.12 18 force @a[distance=..32]")
            lines.append("particle minecraft:dragon_breath ~ ~1.1 ~ 0.9 0.25 0.9 0.02 6 force @a[distance=..32]")
            bob_amp = 0.20
            scale = 0.96 + 0.08 * p
        else:
            # Frame 29 (tick 116): IGNITION BURST into Stellarity outer floating halo!
            radius = 3.35
            y_base = 1.75
            rot_deg = 395.0
            bob_amp = 0.28
            scale = 0.95
            lines += [
                "fill ~-1 ~ ~-1 ~1 ~ ~1 minecraft:end_portal replace minecraft:air",
                "fill ~-1 ~ ~-1 ~1 ~ ~1 minecraft:end_portal replace minecraft:cave_air",
                "fill ~-1 ~ ~-1 ~1 ~ ~1 minecraft:end_portal replace minecraft:void_air",
                "playsound minecraft:block.end_portal.spawn master @a[distance=..48] ~ ~ ~ 1.5 1.0",
                "playsound minecraft:entity.ender_dragon.growl hostile @a[distance=..48] ~ ~ ~ 1.0 1.15",
                "particle minecraft:sonic_boom ~ ~1.2 ~ 0 0 0 0 1 force @a[distance=..48]",
                "particle minecraft:end_rod ~ ~1.2 ~ 2.6 0.8 2.6 0.18 48 force @a[distance=..48]",
                "particle minecraft:reverse_portal ~ ~1.5 ~ 2.5 0.9 2.5 0.25 36 force @a[distance=..48]",
            ]

        for k in range(1, 13):
            slot_phase = (k - 1) * 30.0
            ang = math.radians(slot_phase + rot_deg)
            x = radius * math.cos(ang)
            z = radius * math.sin(ang)
            y = y_base + bob_amp * math.sin(2.0 * ang + math.radians(slot_phase))
            yaw = (slot_phase + rot_deg + 90.0) % 360.0
            lines.append(
                f"tp @n[type=minecraft:item_display,tag=tm.orbit_eye,tag=tm.orbit_slot_{k},distance=..9] "
                f"~{fmt(x)} ~{fmt(y)} ~{fmt(z)} {yaw:.1f} 0.0"
            )
            if frame in (1, 13, 29):
                lines.append(
                    f"data merge entity @n[type=minecraft:item_display,tag=tm.orbit_eye,tag=tm.orbit_slot_{k},distance=..9] "
                    f"{{transformation:{{scale:[{scale:.2f}f,{scale:.2f}f,{scale:.2f}f]}}}}"
                )
            if frame <= 28 and (frame + k) % 3 == 0:
                lines.append(
                    f"particle minecraft:end_rod ~{fmt(x)} ~{fmt(y)} ~{fmt(z)} 0.04 0.04 0.04 0.01 1 force @a[distance=..32]"
                )
        write_fn(f"anim/f_{frame:02d}.mcfunction", lines)


def build_persistent_orbit() -> None:
    write_fn(
        "cleanup_orbit.mcfunction",
        [
            "kill @e[type=minecraft:item_display,tag=tm.orbit_eye,distance=..9]",
            "kill @s",
        ],
    )

    orbit_lines = [
        "# Auto-clean all 12 orbiting Eye Orbs if the End Portal center block is broken",
        f"execute unless block ~ ~ ~ minecraft:end_portal run return run function {NS}:end_remastered/portal/cleanup_orbit",
        "# Zero TPS cost when no players are nearby",
        "execute unless entity @a[distance=..36] run return 0",
        "# Advance smoothly every 4 ticks (teleport_duration=4 gives silky 60 FPS interpolation)",
        "execute unless score #tick_4t tm.clock matches 0 run return 0",
        "scoreboard players add @s tm.clock 1",
        "execute if score @s tm.clock matches 36.. run scoreboard players set @s tm.clock 0",
    ]
    for step in range(36):
        orbit_lines.append(
            f"execute if score @s tm.clock matches {step} run function {NS}:end_remastered/portal/orbit/s_{step:02d}"
        )
    write_fn("orbit_tick.mcfunction", orbit_lines)

    radius = 3.35
    y_base = 1.75
    bob_amp = 0.28
    for step in range(36):
        rot_deg = step * 10.0
        lines = [f"# Persistent outer-halo orbit step {step:02d} ({rot_deg:.0f} deg)"]
        for k in range(1, 13):
            slot_phase = (k - 1) * 30.0
            ang = math.radians(slot_phase + rot_deg)
            x = radius * math.cos(ang)
            z = radius * math.sin(ang)
            y = y_base + bob_amp * math.sin(2.0 * ang + math.radians(slot_phase))
            yaw = (slot_phase + rot_deg + 90.0) % 360.0
            lines.append(
                f"tp @n[type=minecraft:item_display,tag=tm.orbit_eye,tag=tm.orbit_slot_{k},distance=..9] "
                f"~{fmt(x)} ~{fmt(y)} ~{fmt(z)} {yaw:.1f} 0.0"
            )
            # Subtle ambient trail budget: 4 particles/step (1 per 3 eyes)
            if (k + step) % 3 == 0:
                p_type = "minecraft:end_rod" if k % 2 == 0 else "minecraft:reverse_portal"
                lines.append(
                    f"particle {p_type} ~{fmt(x)} ~{fmt(y)} ~{fmt(z)} 0.04 0.04 0.04 0.01 1 force @a[distance=..32]"
                )
        write_fn(f"orbit/s_{step:02d}.mcfunction", lines)


def remove_legacy_files() -> None:
    for old in ("swap_orbiting_eyes.mcfunction", "swap_orbiting_macro.mcfunction"):
        p = PORTAL_FN / old
        if p.exists():
            p.unlink()


def main() -> int:
    remove_legacy_files()
    build_launch_and_spawn()
    build_cinematic_keyframes()
    build_persistent_orbit()
    print("[PORTAL-ORBIT] Generated launch_stellarity_macro, spawn_orbs_macro, 29 anim keyframes, 36 orbit steps, cleanup_orbit.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
