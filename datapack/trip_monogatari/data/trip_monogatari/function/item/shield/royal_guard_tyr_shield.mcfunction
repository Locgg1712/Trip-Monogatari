# Zero-Tick Shield Counter: Phản Xung Phalanx (1.5s gametime cooldown)
advancement revoke @s only trip_monogatari:event/shield_block_royal_guard_tyr_shield
execute store result score #now tm.misc run time query gametime
scoreboard players operation #diff tm.misc = #now tm.misc
scoreboard players operation #diff tm.misc -= @s tm.shield_cd
execute if score #diff tm.misc matches 30.. run function trip_monogatari:item/shield/exec_royal_guard_tyr_shield
execute unless score @s tm.shield_cd matches 1.. run function trip_monogatari:item/shield/exec_royal_guard_tyr_shield
