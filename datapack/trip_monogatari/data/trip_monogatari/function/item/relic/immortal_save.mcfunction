execute store result score #now tm.misc run time query gametime
scoreboard players set #cd_ok tm.misc 0
execute unless score @s tm.soul_cd matches 1.. run scoreboard players set #cd_ok tm.misc 1
scoreboard players operation #diff tm.misc = #now tm.misc
scoreboard players operation #diff tm.misc -= @s tm.soul_cd
execute if score #diff tm.misc matches 900.. run scoreboard players set #cd_ok tm.misc 1
execute if score #cd_ok tm.misc matches 1 run function trip_monogatari:item/relic/immortal_save_exec
