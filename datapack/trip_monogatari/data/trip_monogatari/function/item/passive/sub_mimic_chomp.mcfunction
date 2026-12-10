scoreboard players set @p[distance=..7] tm.combo 0
execute store result score @p[distance=..7] tm.wp_cd run time query gametime
particle minecraft:wax_on ~ ~1 ~ 0.6 0.6 0.6 0.1 18 force
playsound minecraft:entity.evoker_fangs.attack player @a[distance=..16] ~ ~ ~ 0.65 1.35
damage @s 2.5 trip_monogatari:rpg_magic
effect give @p[distance=..7] minecraft:luck 8 1 true
execute store result score #gold tm.misc run random value 1..100
execute if score #gold tm.misc matches 1..20 run summon minecraft:item ~ ~0.6 ~ {Item:{id:"minecraft:gold_nugget",count:1}}
