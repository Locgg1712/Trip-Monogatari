# Maintain carrier invisibility
effect give @s minecraft:invisibility 5 0 true
# Read live HP & Max HP, compute HP percentage
execute store result score @s tm.boss_hp run data get entity @s Health 1
execute store result score @s tm.boss_max_hp run attribute @s minecraft:max_health get 1
execute if score @s tm.boss_max_hp matches ..0 run scoreboard players set @s tm.boss_max_hp 1
scoreboard players operation @s tm.boss_pct = @s tm.boss_hp
scoreboard players set #c100 tm.misc 100
scoreboard players operation @s tm.boss_pct *= #c100 tm.misc
scoreboard players operation @s tm.boss_pct /= @s tm.boss_max_hp
# Update BossBar via macro storage
execute store result storage trip_monogatari:dp_boss uid int 1 run scoreboard players get @s tm.boss_uid
execute store result storage trip_monogatari:dp_boss hp int 1 run scoreboard players get @s tm.boss_hp
execute store result storage trip_monogatari:dp_boss max_hp int 1 run scoreboard players get @s tm.boss_max_hp
data modify storage trip_monogatari:dp_boss range set value 64
execute if entity @s[tag=tm.tier.world] run data modify storage trip_monogatari:dp_boss range set value 96
execute if entity @s[tag=tm.tier.mini] run data modify storage trip_monogatari:dp_boss range set value 40
function trip_monogatari:dp_boss/bar_update with storage trip_monogatari:dp_boss
# Phase Gate Check
function trip_monogatari:dp_boss/phase_dispatch
# AI Skill Rotation (when survival player within 22b and not mid-cast)
execute if score @s tm.boss_ai_cd matches 1.. run scoreboard players remove @s tm.boss_ai_cd 1
execute if score @s tm.boss_ai_cd matches ..0 if score @s tm.boss_state matches 0 if entity @a[gamemode=survival,distance=..22] run function trip_monogatari:dp_boss/skill_telegraph_dispatch
