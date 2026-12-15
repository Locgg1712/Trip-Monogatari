execute unless score #thirst_temp tm.cfg matches 1 run return 0
# Initialize thirst on first join or reset after death
execute unless entity @s[tag=tm.thirst_init] run scoreboard players set @s tm.thirst 20
tag @s add tm.thirst_init
execute if score @s tm.deaths matches 1.. run scoreboard players set @s tm.thirst 20
execute if score @s tm.deaths matches 1.. run scoreboard players set @s tm.thirst_drain 0
execute if score @s tm.deaths matches 1.. run scoreboard players set @s tm.deaths 0
# Decrement alert suppression timer if active
execute if score @s tm.hud_alert_cd matches 1.. run scoreboard players remove @s tm.hud_alert_cd 1
# Only drain / apply debuffs in Survival or Adventure
execute if entity @s[gamemode=creative] run return 0
execute if entity @s[gamemode=spectator] run return 0
# Compute ambient temperature (Celsius)
scoreboard players set @s tm.temp 22
execute if predicate trip_monogatari:dim/is_nether run scoreboard players set @s tm.temp 48
execute if predicate trip_monogatari:dim/is_end run scoreboard players set @s tm.temp 2
execute if predicate trip_monogatari:dim/is_overworld if predicate trip_monogatari:biome/temp_hot run scoreboard players set @s tm.temp 40
execute if predicate trip_monogatari:dim/is_overworld if predicate trip_monogatari:biome/temp_warm run scoreboard players set @s tm.temp 30
execute if predicate trip_monogatari:dim/is_overworld if predicate trip_monogatari:biome/temp_cold run scoreboard players set @s tm.temp -10
execute if predicate trip_monogatari:dim/is_overworld if predicate trip_monogatari:biome/temp_cool run scoreboard players set @s tm.temp 10
execute if predicate trip_monogatari:player/in_water run scoreboard players remove @s tm.temp 8
execute if predicate trip_monogatari:dim/is_overworld if predicate trip_monogatari:player/is_raining run scoreboard players remove @s tm.temp 4
# Drain thirst every ~44s (22 ticks of 2s clock); 2x drain in heat >= 38C
scoreboard players add @s tm.thirst_drain 1
execute if score @s tm.thirst_drain matches 22.. if score @s tm.temp matches 38.. run scoreboard players remove @s tm.thirst 2
execute if score @s tm.thirst_drain matches 22.. if score @s tm.temp matches ..37 run scoreboard players remove @s tm.thirst 1
execute if score @s tm.thirst_drain matches 22.. run scoreboard players set @s tm.thirst_drain 0
execute if score @s tm.thirst matches ..-1 run scoreboard players set @s tm.thirst 0
# Debuffs: Dehydration (<=3), Extreme Heat (>=46C unless Demon or Fire Resistance), Extreme Cold (<=-8C)
execute if score @s tm.thirst matches ..3 run effect give @s minecraft:slowness 4 0 true
execute if score @s tm.temp matches 46.. unless entity @s[tag=tm.race.demon] unless predicate trip_monogatari:player/has_fire_res run effect give @s minecraft:weakness 4 0 true
execute if score @s tm.temp matches ..-8 run effect give @s minecraft:slowness 4 0 true
execute if score @s tm.temp matches ..-8 if score #tick_4s tm.clock matches 0 run damage @s 1 minecraft:freeze
# Render Unified ActionBar HUD (when no transient combat/boss alert is active)
execute unless score @s tm.hud_alert_cd matches 1.. unless entity @s[tag=tm.hud_off] run function trip_monogatari:survival/hud/render_actionbar
