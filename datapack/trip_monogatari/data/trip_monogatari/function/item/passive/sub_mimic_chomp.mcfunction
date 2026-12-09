# Combo 4/4: Ngoạm Răng Vàng (Mimic)
scoreboard players set @p[distance=..7] tm.combo 0
particle minecraft:wax_on ~ ~1 ~ 0.6 0.6 0.6 0.1 18 force
playsound minecraft:entity.evoker_fangs.attack player @a[distance=..16] ~ ~ ~ 0.65 1.3
damage @s 3.0 trip_monogatari:rpg_pierce
effect give @p[distance=..7] minecraft:haste 4 0 true
execute store result score #gold tm.misc run random value 1..100
execute if score #gold tm.misc matches 1..15 run summon minecraft:item ~ ~0.6 ~ {Item:{id:"minecraft:gold_nugget",count:1}}
