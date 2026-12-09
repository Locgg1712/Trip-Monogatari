# Zero-Tick Signature Ability: Phán Quyết Băng Vương (Băng Giá & Combo 3)
particle minecraft:snowflake ~ ~1 ~ 0.4 0.5 0.4 0.05 16 force
playsound minecraft:block.glass.break player @a[distance=..16] ~ ~ ~ 0.4 1.5
effect give @s minecraft:slowness 3 1 true
damage @s 1.5 trip_monogatari:rpg_magic
scoreboard players add @p[distance=..7] tm.combo 1
execute if score @p[distance=..7] tm.combo matches 3.. run function trip_monogatari:item/passive/sub_challenger_judge
