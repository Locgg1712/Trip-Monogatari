# Phase Gate (Mini-Boss <50%) — fair_challenger
execute if score @s tm.boss_pct matches ..50 if entity @s[tag=!tm.p2_done] run function trip_monogatari:boss_engine/phase_enter {boss:"fair_challenger",phase:2}
execute if score @s tm.boss_pct matches ..50 if entity @s[tag=tm.p2_done,tag=!tm.dp_p2_buff] run effect give @s minecraft:resistance 3 2 true
execute if score @s tm.boss_pct matches ..50 if entity @s[tag=tm.p2_done,tag=!tm.dp_p2_buff] run tag @s add tm.dp_p2_buff
