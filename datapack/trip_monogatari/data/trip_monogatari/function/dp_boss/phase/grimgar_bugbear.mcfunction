# Phase Gates (<65% P2, <35% P3 Enrage) — grimgar_bugbear
execute if score @s tm.boss_pct matches ..65 if entity @s[tag=!tm.p2_done] run function trip_monogatari:boss_engine/phase_enter {boss:"grimgar_bugbear",phase:2}
execute if score @s tm.boss_pct matches ..65 if entity @s[tag=tm.p2_done,tag=!tm.dp_p2_buff] run effect give @s minecraft:resistance 3 3 true
execute if score @s tm.boss_pct matches ..65 if entity @s[tag=tm.p2_done,tag=!tm.dp_p2_buff] run tag @s add tm.dp_p2_buff
execute if score @s tm.boss_pct matches ..35 if entity @s[tag=!tm.p3_done] run function trip_monogatari:boss_engine/phase_enter {boss:"grimgar_bugbear",phase:3}
execute if score @s tm.boss_pct matches ..35 if entity @s[tag=tm.p3_done,tag=!tm.dp_p3_buff] run effect give @s minecraft:speed 30 1 true
execute if score @s tm.boss_pct matches ..35 if entity @s[tag=tm.p3_done,tag=!tm.dp_p3_buff] run effect give @s minecraft:strength 30 0 true
execute if score @s tm.boss_pct matches ..35 if entity @s[tag=tm.p3_done,tag=!tm.dp_p3_buff] run tag @s add tm.dp_p3_buff
