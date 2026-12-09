# Zero-Tick Shield Counter: Thánh Quang Hồi Sinh (1.5s gametime cooldown)
advancement revoke @s only trip_monogatari:event/shield_block_holy_well_aegis
execute store result score #now tm.misc run time query gametime
scoreboard players operation #diff tm.misc = #now tm.misc
scoreboard players operation #diff tm.misc -= @s tm.shield_cd
execute if score #diff tm.misc matches 30.. run function trip_monogatari:item/shield/exec_holy_well_aegis
execute unless score @s tm.shield_cd matches 1.. run function trip_monogatari:item/shield/exec_holy_well_aegis
