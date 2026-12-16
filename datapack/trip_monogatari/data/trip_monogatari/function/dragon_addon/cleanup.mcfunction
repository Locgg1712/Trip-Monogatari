# Cleanup guard phantoms & temporary anchors when dragon dies/despawns
kill @e[type=minecraft:phantom,tag=tm.dragon_phantom,distance=0..300]
kill @e[type=minecraft:marker,tag=tm.drg_anchor,distance=0..300]
scoreboard players set #drg_cd tm.drg_cd 12
scoreboard players set #drg_step tm.drg_step 0
