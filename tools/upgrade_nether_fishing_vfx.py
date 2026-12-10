#!/usr/bin/env python3
"""
Upgrade Nether Lava Fishing to Stellarity-grade multi-stage visual & audio polish (MC 26.3):
  1. Cast & Float: Bobber floats invulnerably on Nether lava + spawns 1 lightweight marker node.
  2. Idle Ambience: Subtle warm flame wisps, lava embers, campfire smoke & crackle sound.
  3. Fish Approaching Trail (60 ticks -> 0): Glowing orange dust + flame + lava bubble trail
     swimming across the lava surface toward the bobber with organic wiggle (just like Stellarity Void Fishing!).
  4. Bite Window (50 ticks = 2.5s): Explosive lava/flame splash, golden dust flash, triple-layer
     sound cue (splash + lava.pop + blaze.shoot) & Actionbar alert to reel in!
  5. Reel-In Catch Celebration: 24-ray 360-degree expanding molten shockwave ring (3 concentric
     molten ripples), fiery fountain burst, XP orbs & safe direct loot grant (never burns in lava!).
  Strictly gated to `trip_monogatari:dim/is_nether` -> ZERO conflict with Stellarity End Void Fishing!
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(r"c:\Users\Admin\Downloads\Trip Monogatari")
DP = ROOT / "datapack" / "trip_monogatari"
NS = "trip_monogatari"
FN = DP / f"data/{NS}/function"


def write_fn(rel: str, text: str) -> None:
    p = FN / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text.strip() + "\n", encoding="utf-8")


def main() -> int:
    # 1. Ensure scoreboards exist in init.mcfunction
    init_p = FN / "init.mcfunction"
    init_txt = init_p.read_text(encoding="utf-8")
    needed_objs = [
        "scoreboard objectives add tm.lava_timer dummy",
        "scoreboard objectives add tm.lava_window dummy",
    ]
    for line in needed_objs:
        if line not in init_txt:
            init_txt = init_txt.replace(
                "scoreboard objectives add tm.lava_bite dummy",
                f"scoreboard objectives add tm.lava_bite dummy\n{line}",
            )
    init_p.write_text(init_txt, encoding="utf-8")

    # 2. Wire 1-tick player check (ultra-light: only runs if player is in Nether holding Lava Rod!)
    m1t_p = FN / "loop/player/main_1t.mcfunction"
    m1t_txt = m1t_p.read_text(encoding="utf-8")
    hook_1t = (
        'execute if predicate trip_monogatari:dim/is_nether '
        'if items entity @s weapon.mainhand minecraft:fishing_rod[minecraft:custom_data~{"trip_monogatari:is_lava_rod":true}] '
        'run function trip_monogatari:fishing/scan_lava_bobber'
    )
    if hook_1t not in m1t_txt:
        m1t_txt = m1t_txt.rstrip() + "\n" + hook_1t + "\n"
        m1t_p.write_text(m1t_txt, encoding="utf-8")

    # Remove old 1-second auto-catch call from main_1s.mcfunction so it doesn't double-trigger
    m1s_p = FN / "loop/player/main_1s.mcfunction"
    m1s_lines = [
        l for l in m1s_p.read_text(encoding="utf-8").splitlines()
        if "fishing/tick_lava_rod" not in l
    ]
    m1s_p.write_text("\n".join(m1s_lines) + "\n", encoding="utf-8")

    # 3. Wire unified marker dispatch
    mk_p = FN / "loop/marker/main.mcfunction"
    mk_txt = mk_p.read_text(encoding="utf-8")
    mk_hook = "execute if entity @s[tag=tm.lava_fish_node] run function trip_monogatari:fishing/lava_node/tick"
    if mk_hook not in mk_txt:
        mk_txt = mk_txt.rstrip() + "\n" + mk_hook + "\n"
        mk_p.write_text(mk_txt, encoding="utf-8")

    # 4. Scan for newly-cast Lava Bobber touching Nether Lava
    write_fn(
        "fishing/scan_lava_bobber.mcfunction",
        """
# Runs 1t only when angler is in The Nether holding a Lava Fishing Rod (leaves Stellarity End Void Fishing untouched!)
execute as @e[type=minecraft:fishing_bobber,distance=..32,tag=!tm.lava_bobber] at @s if block ~ ~ ~ minecraft:lava run function trip_monogatari:fishing/lava_node/start
execute as @e[type=minecraft:fishing_bobber,distance=..32,tag=!tm.lava_bobber] at @s if block ~ ~-0.35 ~ minecraft:lava run function trip_monogatari:fishing/lava_node/start
execute as @e[type=minecraft:fishing_bobber,distance=..32,tag=tm.lava_bobber] run data merge entity @s {Invulnerable:1b,Fire:0s,NoGravity:1b}
""",
    )

    # 5. Start Lava Fishing Node at bobber
    write_fn(
        "fishing/lava_node/start.mcfunction",
        """
tag @s add tm.lava_bobber
data merge entity @s {Invulnerable:1b,Fire:0s,NoGravity:1b,Motion:[0.0d,0.0d,0.0d]}
# Initial molten splash when bobber hits lava
particle minecraft:lava ~ ~0.25 ~ 0.25 0.15 0.25 0.05 8 force @a[distance=..48]
particle minecraft:flame ~ ~0.25 ~ 0.28 0.15 0.28 0.04 10 force @a[distance=..48]
particle minecraft:campfire_cosy_smoke ~ ~0.35 ~ 0.15 0.1 0.15 0.02 4 force @a[distance=..48]
playsound minecraft:block.lava.extinguish block @a[distance=..24] ~ ~ ~ 0.55 1.35
playsound minecraft:block.lava.pop block @a[distance=..24] ~ ~ ~ 0.9 1.1
# Spawn single lightweight marker node (zero AreaEffectCloud overhead!)
summon minecraft:marker ~ ~ ~ {Tags:["tm.marker","tm.lava_fish_node","tm.lava_node_init","smithed.entity"]}
execute as @n[type=minecraft:marker,tag=tm.lava_node_init,distance=..1] at @s run function trip_monogatari:fishing/lava_node/roll_timer
""",
    )

    # 6. Roll wait timer (respects Lure enchantment on angler's Lava Rod!)
    write_fn(
        "fishing/lava_node/roll_timer.mcfunction",
        """
tag @s remove tm.lava_node_init
tag @s remove tm.lava_bite_ready
scoreboard players set @s tm.lava_window 0
# Base wait: 130..250 ticks (6.5s - 12.5s), reduced by 28 ticks per Lure level (min 75 ticks)
execute store result score @s tm.lava_timer run random value 130..250
scoreboard players set #lure tm.misc 0
execute store result score #lure tm.misc run data get entity @p[distance=..32,predicate=trip_monogatari:dim/is_nether] SelectedItem.components."minecraft:enchantments"."minecraft:lure" 1
scoreboard players set #lure_step tm.misc 28
scoreboard players operation #lure tm.misc *= #lure_step tm.misc
scoreboard players operation @s tm.lava_timer -= #lure tm.misc
execute if score @s tm.lava_timer matches ..74 run scoreboard players set @s tm.lava_timer 75
# Pick random 360-degree approach yaw for the swimming lava fish trail
execute store result entity @s Rotation[0] float 1 run random value 0..359
""",
    )

    # 7. Per-tick Lava Node State Machine
    write_fn(
        "fishing/lava_node/tick.mcfunction",
        """
# Case 1: Bobber disappeared while bite is ready -> CATCH WITH 360-DEGREE MOLTEN SHOCKWAVE!
execute if entity @s[tag=tm.lava_bite_ready] unless entity @e[type=minecraft:fishing_bobber,tag=tm.lava_bobber,distance=..2.5,limit=1] run return run function trip_monogatari:fishing/lava_node/catch

# Case 2: Bobber disappeared before bite -> cancel cleanly
execute unless entity @s[tag=tm.lava_bite_ready] unless entity @e[type=minecraft:fishing_bobber,tag=tm.lava_bobber,distance=..2.5,limit=1] run return run kill @s

# Case 3: Bite window active (50 ticks = 2.5s) -> urgent pulsing molten beacon & countdown
execute if entity @s[tag=tm.lava_bite_ready] run return run function trip_monogatari:fishing/lava_node/tick_bite_window

# Stage A: Warm molten ambient aura around bobber (Stellarity-style gentle shimmer)
execute if score #tick tm.clock matches 0 run particle minecraft:lava ~ ~0.18 ~ 1.4 0.1 1.4 0.02 2 force @a[distance=..48]
execute if score #tick tm.clock matches 10 run particle minecraft:flame ~ ~0.18 ~ 1.5 0.1 1.5 0.015 2 force @a[distance=..48]
execute if score #tick tm.clock matches 5 run particle minecraft:campfire_cosy_smoke ~ ~0.22 ~ 0.9 0.15 0.9 0.01 1 force @a[distance=..48]
execute if score #tick tm.clock matches 0 run playsound minecraft:block.lava.ambient block @a[distance=..16] ~ ~ ~ 0.35 1.2

# Count down to bite
scoreboard players remove @s tm.lava_timer 1

# Stage B: Fish Approaching Trail (60 ticks down to 1 -> swims inward across lava surface!)
execute if score @s tm.lava_timer matches 1..60 run function trip_monogatari:fishing/lava_node/approach

# Stage C: Bite strikes at 0!
execute if score @s tm.lava_timer matches ..0 run function trip_monogatari:fishing/lava_node/bite
""",
    )

    # 8. Fish Approaching Trail (macro distance + organic wiggle, Stellarity-style!)
    write_fn(
        "fishing/lava_node/approach.mcfunction",
        """
# Organic swimming wiggle (-3..+3 degrees yaw per tick)
execute store result score #wiggle tm.misc run random value -3..3
execute if score #wiggle tm.misc matches -3..-1 run tp @s ~ ~ ~ ~-2.5 0
execute if score #wiggle tm.misc matches 1..3 run tp @s ~ ~ ~ ~2.5 0
# Compute distance = tm.lava_timer * 0.085 blocks (5.1 blocks -> 0.085 blocks)
execute store result storage trip_monogatari:temp lava_fish.dist double 0.085 run scoreboard players get @s tm.lava_timer
function trip_monogatari:fishing/lava_node/approach_fx with storage trip_monogatari:temp lava_fish
# Escalating bubble audio as fish closes in
execute if score @s tm.lava_timer matches 45 run playsound minecraft:block.lava.pop block @a[distance=..24] ~ ~ ~ 0.65 0.9
execute if score @s tm.lava_timer matches 28 run playsound minecraft:block.lava.pop block @a[distance=..24] ~ ~ ~ 0.8 1.1
execute if score @s tm.lava_timer matches 12 run playsound minecraft:block.lava.pop block @a[distance=..24] ~ ~ ~ 1.0 1.35
""",
    )

    write_fn(
        "fishing/lava_node/approach_fx.mcfunction",
        """
$particle minecraft:dust{color:[1.0,0.42,0.04],scale:1.25} ^ ^0.18 ^$(dist) 0.08 0.04 0.08 0.01 2 force @a[distance=..48]
$particle minecraft:flame ^ ^0.16 ^$(dist) 0.06 0.05 0.06 0.015 2 force @a[distance=..48]
$particle minecraft:lava ^ ^0.18 ^$(dist) 0.05 0.05 0.05 0.02 1 force @a[distance=..48]
""",
    )

    # 9. Bite Strike (Unmistakable visual + audio + actionbar cue!)
    write_fn(
        "fishing/lava_node/bite.mcfunction",
        """
tag @s add tm.lava_bite_ready
scoreboard players set @s tm.lava_window 50
# Explosive molten splash right at bobber!
particle minecraft:lava ~ ~0.28 ~ 0.35 0.28 0.35 0.12 22 force @a[distance=..48]
particle minecraft:flame ~ ~0.28 ~ 0.42 0.32 0.42 0.1 28 force @a[distance=..48]
particle minecraft:dust{color:[1.0,0.84,0.12],scale:1.65} ~ ~0.35 ~ 0.35 0.22 0.35 0.05 18 force @a[distance=..48]
playsound minecraft:entity.fishing_bobber.splash block @a[distance=..28] ~ ~ ~ 1.5 0.78
playsound minecraft:block.lava.pop block @a[distance=..28] ~ ~ ~ 1.4 1.35
playsound minecraft:entity.blaze.shoot block @a[distance=..28] ~ ~ ~ 0.65 1.55
# Actionbar urgent alert to angler!
title @p[distance=..32] actionbar [{"text":"✦ [CÁ DUNG NHAM CẮN CÂU!] ","color":"gold","bold":true},{"text":"Giật cần (Chuột Phải) ngay!","color":"yellow"}]
""",
    )

    # 10. Bite Window Tick (2.5s pulsing glow; if missed, fish escapes and re-rolls!)
    write_fn(
        "fishing/lava_node/tick_bite_window.mcfunction",
        """
scoreboard players remove @s tm.lava_window 1
# Rapid bright pulsing ember beacon every 3 ticks while bite is ready
execute if score @s tm.lava_window matches 47 run particle minecraft:dust{color:[1.0,0.88,0.2],scale:1.5} ~ ~0.32 ~ 0.25 0.18 0.25 0.02 6 force @a[distance=..48]
execute if score @s tm.lava_window matches 40 run particle minecraft:flame ~ ~0.28 ~ 0.28 0.2 0.28 0.06 8 force @a[distance=..48]
execute if score @s tm.lava_window matches 32 run particle minecraft:dust{color:[1.0,0.88,0.2],scale:1.5} ~ ~0.32 ~ 0.25 0.18 0.25 0.02 6 force @a[distance=..48]
execute if score @s tm.lava_window matches 24 run particle minecraft:lava ~ ~0.28 ~ 0.25 0.2 0.25 0.06 6 force @a[distance=..48]
execute if score @s tm.lava_window matches 16 run particle minecraft:dust{color:[1.0,0.55,0.1],scale:1.4} ~ ~0.32 ~ 0.25 0.18 0.25 0.02 6 force @a[distance=..48]
execute if score @s tm.lava_window matches 8 run particle minecraft:flame ~ ~0.28 ~ 0.25 0.2 0.25 0.05 6 force @a[distance=..48]
# Missed bite -> puff of smoke & seamlessly wait for next fish!
execute if score @s tm.lava_window matches ..0 run particle minecraft:smoke ~ ~0.3 ~ 0.3 0.2 0.3 0.04 12 force @a[distance=..48]
execute if score @s tm.lava_window matches ..0 run playsound minecraft:block.fire.extinguish block @a[distance=..24] ~ ~ ~ 0.6 1.1
execute if score @s tm.lava_window matches ..0 run title @p[distance=..32] actionbar {"text":"Cá dung nham đã vuột mất... Chờ đợt tiếp theo!","color":"gray"}
execute if score @s tm.lava_window matches ..0 run function trip_monogatari:fishing/lava_node/roll_timer
""",
    )

    # 11. Catch Celebration + 360-degree Expanding Molten Shockwave Ring (Stellarity Wave!)
    write_fn(
        "fishing/lava_node/catch.mcfunction",
        """
tag @s remove tm.lava_bite_ready
# Fiery celebration fountain
particle minecraft:flame ~ ~0.45 ~ 0.35 0.45 0.35 0.12 36 force @a[distance=..56]
particle minecraft:lava ~ ~0.4 ~ 0.35 0.35 0.35 0.14 24 force @a[distance=..56]
particle minecraft:dust{color:[1.0,0.78,0.12],scale:1.7} ~ ~0.55 ~ 0.45 0.45 0.45 0.06 24 force @a[distance=..56]
particle minecraft:campfire_cosy_smoke ~ ~0.6 ~ 0.25 0.35 0.25 0.04 10 force @a[distance=..56]
# 360-degree expanding molten ripple wave (Stellarity Void Fishing style!)
scoreboard players set #lwave tm.misc 0
function trip_monogatari:fishing/lava_node/wave
# Triumphant sounds
playsound minecraft:block.lava.pop block @a[distance=..28] ~ ~ ~ 1.4 1.15
playsound minecraft:entity.player.levelup master @p[distance=..32] ~ ~ ~ 0.55 1.45
playsound minecraft:entity.experience_orb.pickup master @p[distance=..32] ~ ~ ~ 0.8 1.2
# Grant Nether Lava Fish safely directly to angler + XP (never burns in lava!)
loot give @p[distance=..32] loot trip_monogatari:fishing/nether_lava
xp add @p[distance=..32] 6 points
title @p[distance=..32] actionbar [{"text":"✦ [CÂU DUNG NHAM] ","color":"gold","bold":true},{"text":"Giật cần thành công! Cá Địa Ngục đã vào túi đồ!","color":"yellow"}]
tellraw @p[distance=..32] [{"text":"✦ [Câu Dung Nham] ","color":"gold","bold":true},{"text":"Kéo lên thành công một loài Cá Địa Ngục quý hiếm! (+6 XP)","color":"yellow"}]
kill @s
""",
    )

    write_fn(
        "fishing/lava_node/wave.mcfunction",
        """
# 24-ray 360-degree concentric molten shockwave ripple (3 radii: 0.9b, 1.7b, 2.5b)
scoreboard players add #lwave tm.misc 1
execute rotated ~15 0 run particle minecraft:flame ^ ^0.18 ^0.95 0.04 0.04 0.04 0.02 2 force @a[distance=..56]
execute rotated ~15 0 run particle minecraft:dust{color:[1.0,0.48,0.06],scale:1.45} ^ ^0.22 ^1.75 0.04 0.04 0.04 0.01 1 force @a[distance=..56]
execute rotated ~15 0 run particle minecraft:lava ^ ^0.2 ^2.5 0.05 0.05 0.05 0.02 1 force @a[distance=..56]
execute unless score #lwave tm.misc matches 24.. rotated ~15 0 run function trip_monogatari:fishing/lava_node/wave
execute if score #lwave tm.misc matches 24.. run scoreboard players reset #lwave tm.misc
""",
    )

    # Remove obsolete 1s bobber files so dp_lint stays 100% clean
    for old_f in ("fishing/bobber_in_lava.mcfunction", "fishing/lava_bite_catch.mcfunction", "fishing/tick_lava_rod.mcfunction"):
        op = FN / old_f
        if op.exists():
            op.unlink()

    print("[OK] Built Stellarity-grade Nether Lava Fishing VFX & active reel-in system (9 mcfunctions)!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
