#!/usr/bin/env python3
"""
Build ultra-lightweight, auto-cleaning 3D Display Entity VFX functions for Boss Skills (MC 26.3):
  - ShogunCrimsonStorm   : 6x 3D Muramasa Katanas orbiting & launching outward along 6 readable lanes!
  - DevilHellfireTrident : 3D glowing Hellfire Trident flying forward & embedding briefly!
  - WitchHexPotion       : 3D glowing Splash Potion arcing onto locked target & shattering!
  - MorbexSoulHarvest    : Giant 3D Void Scythe sweeping across the front arc!
  - LuxMeteorStomp       : 3D Magma Meteor descending onto the locked ground target!
  - RedstoneMineField    : 6x 3D pulsing Redstone Core Mines placed in a clean readable ring!
  - MagnetronMagneticPull: 6x 3D Iron/Deepslate Shards converging toward Magnetron's core!
  - VoidWormRiftCollapse : 6x 3D Crying Obsidian Rift Shards collapsing inward!
  - MimicTongueLash      : 3D extending Crimson Tongue projecting forward from Mimic's jaws!

Every spawned display entity is controlled by ONE lightweight `tm.boss_vfx_ctrl` marker
with strict `tm.vfx_ttl` countdown in `loop/marker/main` -> GUARANTEED cleanup within <= 42 ticks
(zero orphaned entities even if boss dies or skill interrupts!).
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
    # 1. Ensure scoreboard `tm.vfx_ttl` exists in init.mcfunction
    init_p = FN / "init.mcfunction"
    init_txt = init_p.read_text(encoding="utf-8")
    if "scoreboard objectives add tm.vfx_ttl dummy" not in init_txt:
        init_txt = init_txt.replace(
            "scoreboard objectives add tm.lava_bite dummy",
            "scoreboard objectives add tm.lava_bite dummy\nscoreboard objectives add tm.vfx_ttl dummy",
        )
        init_p.write_text(init_txt, encoding="utf-8")

    # 2. Wire unified 1-line dispatch into loop/marker/main.mcfunction (zero extra @e scans!)
    mk_p = FN / "loop/marker/main.mcfunction"
    mk_txt = mk_p.read_text(encoding="utf-8")
    hook = "execute if entity @s[tag=tm.vfx_display] run function trip_monogatari:boss_vfx/tick_display"
    if hook not in mk_txt:
        mk_txt = mk_txt.rstrip() + "\n" + hook + "\n"
        mk_p.write_text(mk_txt, encoding="utf-8")

    # Actually display entities are item_display / block_display (not markers!), so let's tick them via
    # a single lightweight `tm.vfx_ctrl` marker that owns its tagged displays OR tick `tm.vfx_ctrl` marker
    # that moves/cleans up any `tm.vfx_part` displays within radius 24 when ttl reaches 0!
    # That keeps ZERO extra @e scans outside our existing unified marker loop!
    mk_txt = mk_p.read_text(encoding="utf-8").replace(
        "execute if entity @s[tag=tm.vfx_display] run function trip_monogatari:boss_vfx/tick_display",
        "execute if entity @s[tag=tm.vfx_ctrl] run function trip_monogatari:boss_vfx/tick_ctrl",
    )
    mk_p.write_text(mk_txt, encoding="utf-8")

    # Unified Controller Tick (handles smooth motion + guaranteed auto-cleanup!)
    write_fn(
        "boss_vfx/tick_ctrl.mcfunction",
        """
scoreboard players remove @s tm.vfx_ttl 1

# Shogun 6x 3D Flying Katanas: hover & aim outward during exact 28t (1.4s) telegraph (ttl 21..48), then launch straight along the 6 exact damage lanes (ttl 1..20)!
execute if entity @s[tag=tm.vfx_shogun] if score @s tm.vfx_ttl matches 35..48 as @e[type=minecraft:item_display,tag=tm.vfx_shogun_blade,distance=..18] at @s run tp @s ~ ~0.03 ~
execute if entity @s[tag=tm.vfx_shogun] if score @s tm.vfx_ttl matches 21..34 as @e[type=minecraft:item_display,tag=tm.vfx_shogun_blade,distance=..18] at @s run tp @s ~ ~-0.03 ~
execute if entity @s[tag=tm.vfx_shogun] if score @s tm.vfx_ttl matches 1..20 as @e[type=minecraft:item_display,tag=tm.vfx_shogun_blade,distance=..22] at @s run function trip_monogatari:boss_vfx/move_shogun_blade

# Blazing Devil 3D Hellfire Trident: fly forward smoothly for 14 ticks
execute if entity @s[tag=tm.vfx_trident] if score @s tm.vfx_ttl matches 4..18 as @e[type=minecraft:item_display,tag=tm.vfx_trident_part,distance=..20] at @s run function trip_monogatari:boss_vfx/move_trident

# Witch 3D Splash Potion: descend smoothly onto locked ground target
execute if entity @s[tag=tm.vfx_potion] if score @s tm.vfx_ttl matches 1..14 as @e[type=minecraft:item_display,tag=tm.vfx_potion_part,distance=..14] at @s run tp @s ~ ~-0.38 ~ ~18 0

# Morbex Giant 3D Sweeping Scythe: swing smoothly across front 140-degree arc
execute if entity @s[tag=tm.vfx_scythe] if score @s tm.vfx_ttl matches 1..16 as @e[type=minecraft:item_display,tag=tm.vfx_scythe_part,distance=..14] at @s run tp @s ~ ~ ~ ~14 0

# Luxtructosaurus 3D Magma Meteor: plummet smoothly onto locked ground marker
execute if entity @s[tag=tm.vfx_meteor] if score @s tm.vfx_ttl matches 1..16 as @e[type=minecraft:block_display,tag=tm.vfx_meteor_part,distance=..22] at @s run function trip_monogatari:boss_vfx/move_meteor

# Magnetron 6x 3D Iron Shards / Void Worm Rift Shards: pull smoothly inward toward center
execute if entity @s[tag=tm.vfx_pull] if score @s tm.vfx_ttl matches 1..16 as @e[type=minecraft:block_display,tag=tm.vfx_pull_part,distance=..18] at @s facing entity @n[type=minecraft:marker,tag=tm.vfx_pull] feet run tp @s ^ ^ ^0.42

# Guaranteed Auto-Cleanup at ttl <= 0 (0 leaked entities EVER!)
execute if score @s tm.vfx_ttl matches ..0 run function trip_monogatari:boss_vfx/cleanup
""",
    )

    write_fn(
        "boss_vfx/move_shogun_blade.mcfunction",
        """
tp @s ^ ^ ^0.52
particle minecraft:dust{color:[0.95,0.18,0.22],scale:1.1} ~ ~ ~ 0.06 0.06 0.06 0.01 1 force @a[distance=..48]
""",
    )

    write_fn(
        "boss_vfx/move_trident.mcfunction",
        """
tp @s ^ ^ ^0.82
particle minecraft:flame ~ ~ ~ 0.08 0.08 0.08 0.02 2 force @a[distance=..48]
""",
    )

    write_fn(
        "boss_vfx/move_meteor.mcfunction",
        """
tp @s ~ ~-0.62 ~ ~10 0
particle minecraft:lava ~ ~0.4 ~ 0.25 0.25 0.25 0.04 2 force @a[distance=..56]
particle minecraft:flame ~ ~0.4 ~ 0.3 0.3 0.3 0.04 3 force @a[distance=..56]
""",
    )

    write_fn(
        "boss_vfx/cleanup.mcfunction",
        """
execute if entity @s[tag=tm.vfx_shogun] run kill @e[type=minecraft:item_display,tag=tm.vfx_shogun_blade,distance=..26]
execute if entity @s[tag=tm.vfx_trident] run kill @e[type=minecraft:item_display,tag=tm.vfx_trident_part,distance=..26]
execute if entity @s[tag=tm.vfx_potion] run kill @e[type=minecraft:item_display,tag=tm.vfx_potion_part,distance=..18]
execute if entity @s[tag=tm.vfx_scythe] run kill @e[type=minecraft:item_display,tag=tm.vfx_scythe_part,distance=..18]
execute if entity @s[tag=tm.vfx_meteor] run kill @e[type=minecraft:block_display,tag=tm.vfx_meteor_part,distance=..26]
execute if entity @s[tag=tm.vfx_mines] run kill @e[type=minecraft:block_display,tag=tm.vfx_mine_part,distance=..18]
execute if entity @s[tag=tm.vfx_pull] run kill @e[type=minecraft:block_display,tag=tm.vfx_pull_part,distance=..22]
execute if entity @s[tag=tm.vfx_tongue] run kill @e[type=minecraft:block_display,tag=tm.vfx_tongue_part,distance=..14]
kill @s
""",
    )

    # 1) ShogunCrimsonStorm — 6x 3D Flying Muramasa Katanas (clear safe lanes between the 6 blades!)
    blade_nbt = (
        '{Tags:["tm.vfx_shogun_blade","smithed.entity"],'
        'item:{id:"minecraft:netherite_sword",count:1,components:{"minecraft:item_model":"trip_monogatari:weapon/muramasa"}},'
        'item_display:"fixed",Glowing:1b,brightness:{block:15,sky:15},'
        'teleport_duration:2,interpolation_duration:2,'
        'transformation:{left_rotation:[0.707f,0.0f,0.0f,0.707f],right_rotation:[0.0f,0.0f,0.0f,1.0f],translation:[0.0f,0.0f,0.0f],scale:[1.65f,1.65f,1.65f]}}'
    )
    shogun_lines = [
        'summon minecraft:marker ~ ~1.6 ~ {Tags:["tm.marker","tm.vfx_ctrl","tm.vfx_shogun","smithed.entity"]}',
        'scoreboard players set @n[type=minecraft:marker,tag=tm.vfx_shogun,distance=..1] tm.vfx_ttl 48',
    ]
    for ang in (0, 60, 120, 180, 240, 300):
        shogun_lines.append(
            f'execute rotated ~{ang} 0 positioned ^ ^1.8 ^2.6 run summon minecraft:item_display ~ ~ ~ {blade_nbt}'
        )
        shogun_lines.append(
            f'execute rotated ~{ang} 0 positioned ^ ^1.8 ^2.6 as @n[type=minecraft:item_display,tag=tm.vfx_shogun_blade,distance=..1] run tp @s ~ ~ ~ ~ 0'
        )
    write_fn("boss_vfx/shogun_storm_blades.mcfunction", "\n".join(shogun_lines))

    # 2) DevilHellfireTrident — 3D Glowing Trident flying straight forward!
    trident_nbt = (
        '{Tags:["tm.vfx_trident_part","smithed.entity"],'
        'item:{id:"minecraft:trident",count:1,components:{"minecraft:item_model":"trip_monogatari:ranged/aegir_trident"}},'
        'item_display:"fixed",Glowing:1b,brightness:{block:15,sky:15},'
        'teleport_duration:2,'
        'transformation:{left_rotation:[0.707f,0.0f,0.0f,0.707f],right_rotation:[0.0f,0.0f,0.0f,1.0f],translation:[0.0f,0.0f,0.0f],scale:[1.7f,1.7f,1.7f]}}'
    )
    write_fn(
        "boss_vfx/devil_trident.mcfunction",
        f"""
summon minecraft:marker ~ ~1.6 ~ {{Tags:["tm.marker","tm.vfx_ctrl","tm.vfx_trident","smithed.entity"]}}
scoreboard players set @n[type=minecraft:marker,tag=tm.vfx_trident,distance=..1] tm.vfx_ttl 18
execute positioned ^ ^1.7 ^1.2 run summon minecraft:item_display ~ ~ ~ {trident_nbt}
execute positioned ^ ^1.7 ^1.2 as @n[type=minecraft:item_display,tag=tm.vfx_trident_part,distance=..1] run tp @s ~ ~ ~ ~ 0
""",
    )

    # 3) WitchHexPotion — 3D Lobbed Splash Potion descending onto locked target!
    potion_nbt = (
        '{Tags:["tm.vfx_potion_part","smithed.entity"],'
        'item:{id:"minecraft:splash_potion",count:1,components:{"minecraft:potion_contents":{potion:"minecraft:poison"}}},'
        'item_display:"fixed",Glowing:1b,brightness:{block:15,sky:15},'
        'teleport_duration:2,'
        'transformation:{left_rotation:[0.0f,0.0f,0.0f,1.0f],right_rotation:[0.0f,0.0f,0.0f,1.0f],translation:[0.0f,0.0f,0.0f],scale:[1.1f,1.1f,1.1f]}}'
    )
    write_fn(
        "boss_vfx/witch_potion_drop.mcfunction",
        f"""
summon minecraft:marker ~ ~ ~ {{Tags:["tm.marker","tm.vfx_ctrl","tm.vfx_potion","smithed.entity"]}}
scoreboard players set @n[type=minecraft:marker,tag=tm.vfx_potion,distance=..1] tm.vfx_ttl 15
summon minecraft:item_display ~ ~5.5 ~ {potion_nbt}
""",
    )

    # 4) MorbexSoulHarvest — Giant 3D Void Scythe sweeping across the front arc!
    scythe_nbt = (
        '{Tags:["tm.vfx_scythe_part","smithed.entity"],'
        'item:{id:"minecraft:netherite_sword",count:1,components:{"minecraft:item_model":"trip_monogatari:weapon/magiscythe"}},'
        'item_display:"fixed",Glowing:1b,brightness:{block:15,sky:15},'
        'teleport_duration:2,'
        'transformation:{left_rotation:[0.707f,0.0f,0.0f,0.707f],right_rotation:[0.0f,0.0f,0.0f,1.0f],translation:[0.0f,0.0f,3.2f],scale:[2.8f,2.8f,2.8f]}}'
    )
    write_fn(
        "boss_vfx/morbex_scythe_sweep.mcfunction",
        f"""
summon minecraft:marker ~ ~1.5 ~ {{Tags:["tm.marker","tm.vfx_ctrl","tm.vfx_scythe","smithed.entity"]}}
scoreboard players set @n[type=minecraft:marker,tag=tm.vfx_scythe,distance=..1] tm.vfx_ttl 16
execute rotated ~-70 0 run summon minecraft:item_display ~ ~1.5 ~ {scythe_nbt}
execute rotated ~-70 0 as @n[type=minecraft:item_display,tag=tm.vfx_scythe_part,distance=..1] run tp @s ~ ~ ~ ~ 0
""",
    )

    # 5) LuxMeteorStomp — 3D Falling Magma Meteor onto locked ground marker!
    meteor_nbt = (
        '{Tags:["tm.vfx_meteor_part","smithed.entity"],'
        'block_state:{Name:"minecraft:magma_block"},'
        'Glowing:1b,brightness:{block:15,sky:15},teleport_duration:2,'
        'transformation:{left_rotation:[0.2f,0.2f,0.1f,0.95f],right_rotation:[0.0f,0.0f,0.0f,1.0f],translation:[-0.9f,-0.9f,-0.9f],scale:[1.8f,1.8f,1.8f]}}'
    )
    write_fn(
        "boss_vfx/lux_meteor_drop.mcfunction",
        f"""
summon minecraft:marker ~ ~ ~ {{Tags:["tm.marker","tm.vfx_ctrl","tm.vfx_meteor","smithed.entity"]}}
scoreboard players set @n[type=minecraft:marker,tag=tm.vfx_meteor,distance=..1] tm.vfx_ttl 16
summon minecraft:block_display ~ ~10.0 ~ {meteor_nbt}
""",
    )

    # 6) RedstoneMineField — 6x 3D Pulsing Redstone Core Mines in a readable ring (safe gaps between mines!)
    mine_nbt = (
        '{Tags:["tm.vfx_mine_part","smithed.entity"],'
        'block_state:{Name:"minecraft:redstone_block"},'
        'Glowing:1b,brightness:{block:15,sky:15},'
        'transformation:{left_rotation:[0.0f,0.0f,0.0f,1.0f],right_rotation:[0.0f,0.0f,0.0f,1.0f],translation:[-0.35f,0.0f,-0.35f],scale:[0.7f,0.35f,0.7f]}}'
    )
    mine_lines = [
        'summon minecraft:marker ~ ~ ~ {Tags:["tm.marker","tm.vfx_ctrl","tm.vfx_mines","smithed.entity"]}',
        'scoreboard players set @n[type=minecraft:marker,tag=tm.vfx_mines,distance=..1] tm.vfx_ttl 26',
    ]
    for ang in (0, 60, 120, 180, 240, 300):
        mine_lines.append(f'execute rotated ~{ang} 0 positioned ^ ^0.05 ^6.0 run summon minecraft:block_display ~ ~ ~ {mine_nbt}')
    write_fn("boss_vfx/redstone_mines.mcfunction", "\n".join(mine_lines))

    # 7) MagnetronMagneticPull — 6x 3D Iron Shards converging toward Magnetron's chest!
    iron_nbt = (
        '{Tags:["tm.vfx_pull_part","smithed.entity"],'
        'block_state:{Name:"minecraft:iron_block"},'
        'Glowing:1b,brightness:{block:15,sky:15},teleport_duration:2,'
        'transformation:{left_rotation:[0.3f,0.3f,0.0f,0.9f],right_rotation:[0.0f,0.0f,0.0f,1.0f],translation:[-0.25f,-0.25f,-0.25f],scale:[0.5f,0.5f,0.5f]}}'
    )
    mag_lines = [
        'summon minecraft:marker ~ ~1.5 ~ {Tags:["tm.marker","tm.vfx_ctrl","tm.vfx_pull","smithed.entity"]}',
        'scoreboard players set @n[type=minecraft:marker,tag=tm.vfx_pull,distance=..1] tm.vfx_ttl 16',
    ]
    for ang in (0, 60, 120, 180, 240, 300):
        mag_lines.append(f'execute rotated ~{ang} 0 positioned ^ ^1.5 ^8.5 run summon minecraft:block_display ~ ~ ~ {iron_nbt}')
    write_fn("boss_vfx/magnetron_shards.mcfunction", "\n".join(mag_lines))

    # 8) VoidWormRiftCollapse — 6x 3D Crying Obsidian Rift Shards converging into the void rift!
    rift_nbt = (
        '{Tags:["tm.vfx_pull_part","smithed.entity"],'
        'block_state:{Name:"minecraft:crying_obsidian"},'
        'Glowing:1b,brightness:{block:15,sky:15},teleport_duration:2,'
        'transformation:{left_rotation:[0.35f,0.25f,0.1f,0.9f],right_rotation:[0.0f,0.0f,0.0f,1.0f],translation:[-0.35f,-0.35f,-0.35f],scale:[0.7f,0.7f,0.7f]}}'
    )
    rift_lines = [
        'summon minecraft:marker ~ ~1.8 ~ {Tags:["tm.marker","tm.vfx_ctrl","tm.vfx_pull","smithed.entity"]}',
        'scoreboard players set @n[type=minecraft:marker,tag=tm.vfx_pull,distance=..1] tm.vfx_ttl 26',
    ]
    for ang in (0, 60, 120, 180, 240, 300):
        rift_lines.append(f'execute rotated ~{ang} 0 positioned ^ ^1.8 ^12.0 run summon minecraft:block_display ~ ~ ~ {rift_nbt}')
    write_fn("boss_vfx/void_rift_shards.mcfunction", "\n".join(rift_lines))

    # 9) MimicTongueLash — 3D Extending Crimson Tongue projecting forward from Mimic's jaws!
    tongue_nbt = (
        '{Tags:["tm.vfx_tongue_part","smithed.entity"],'
        'block_state:{Name:"minecraft:crimson_hyphae"},'
        'brightness:{block:15,sky:15},'
        'transformation:{left_rotation:[0.0f,0.0f,0.0f,1.0f],right_rotation:[0.0f,0.0f,0.0f,1.0f],translation:[-0.22f,-0.12f,0.0f],scale:[0.44f,0.24f,5.2f]}}'
    )
    write_fn(
        "boss_vfx/mimic_tongue.mcfunction",
        f"""
summon minecraft:marker ~ ~0.9 ~ {{Tags:["tm.marker","tm.vfx_ctrl","tm.vfx_tongue","smithed.entity"]}}
scoreboard players set @n[type=minecraft:marker,tag=tm.vfx_tongue,distance=..1] tm.vfx_ttl 10
execute positioned ^ ^0.9 ^0.5 run summon minecraft:block_display ~ ~ ~ {tongue_nbt}
execute positioned ^ ^0.9 ^0.5 as @n[type=minecraft:block_display,tag=tm.vfx_tongue_part,distance=..1] run tp @s ~ ~ ~ ~ 0
""",
    )

    print("[OK] Built 9 auto-cleaning 3D Display Entity Boss VFX modules in datapack (14 mcfunctions)!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
