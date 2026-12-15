advancement revoke @s only trip_monogatari:event/whq_on_kill
execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:whq_weapon":"soul_reaper"}] run return 0
execute store result score #now tm.misc run time query gametime
execute if score #now tm.misc < @s tm.sreap_cd run return 0
scoreboard players operation @s tm.sreap_cd = #now tm.misc
scoreboard players add @s tm.sreap_cd 100
scoreboard players add @s tm.sfrags 1
execute if predicate trip_monogatari:whq/full_hell run scoreboard players add @s tm.sfrags 1
execute if score @s tm.sfrags matches 4.. run scoreboard players set @s tm.sfrags 3
playsound minecraft:particle.soul_escape player @s ~ ~ ~ 0.9 1.2
