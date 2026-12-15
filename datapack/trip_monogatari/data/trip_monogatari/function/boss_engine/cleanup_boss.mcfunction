# Phase 5 CLEANUP_ENGINE — Purge all temporary VFX controllers & display entities on Boss death/abort
execute as @e[type=minecraft:marker,tag=tm.vfx_ctrl,distance=..36] at @s run function trip_monogatari:boss_vfx/cleanup
kill @e[type=minecraft:item_display,tag=tm.vfx_telegraph_part,distance=..36]
kill @e[type=minecraft:item_display,tag=tm.vfx_beam_part,distance=..36]
kill @e[type=minecraft:item_display,tag=tm.vfx_discharge_part,distance=..36]
kill @e[type=minecraft:item_display,tag=tm.vfx_shogun_blade,distance=..36]
kill @e[type=minecraft:item_display,tag=tm.vfx_trident_part,distance=..36]
kill @e[type=minecraft:item_display,tag=tm.vfx_potion_part,distance=..36]
kill @e[type=minecraft:item_display,tag=tm.vfx_scythe_part,distance=..36]
kill @e[type=minecraft:block_display,tag=tm.vfx_meteor_part,distance=..36]
kill @e[type=minecraft:block_display,tag=tm.vfx_mine_part,distance=..36]
kill @e[type=minecraft:block_display,tag=tm.vfx_pull_part,distance=..36]
kill @e[type=minecraft:block_display,tag=tm.vfx_tongue_part,distance=..36]
execute if score #debug tm.boss_dbg matches 1.. run tellraw @a[tag=tm.admin,distance=..64] [{"text":"[BossEngine] ","color":"gold"},{"text":"CLEANUP_ENGINE purged active Boss VFX (r=36b)","color":"green"}]
