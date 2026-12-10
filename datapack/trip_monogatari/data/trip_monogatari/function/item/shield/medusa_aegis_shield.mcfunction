# Zero-Tick Shield Counter: Ánh Nhìn Hóa Đá (120t gametime cooldown)
advancement revoke @s only trip_monogatari:event/shield_block_medusa_aegis_shield
execute store result score #now tm.misc run time query gametime
scoreboard players operation #diff tm.misc = #now tm.misc
scoreboard players operation #diff tm.misc -= @s tm.shield_cd
execute if score #diff tm.misc matches 120.. run function trip_monogatari:item/shield/exec_medusa_aegis_shield
execute unless score @s tm.shield_cd matches 1.. run function trip_monogatari:item/shield/exec_medusa_aegis_shield
