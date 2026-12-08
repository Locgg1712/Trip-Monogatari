advancement revoke @s only trip_monogatari:event/fishing_catch
# Strictly Overworld only — leaves Stellarity Void Fishing in The End 100% untouched!
execute unless predicate trip_monogatari:dim/is_overworld run return 0
execute store result score #roll tm.misc run random value 1..100
# 45% base chance (65% with Neptunium Fishing Rod!) to award bonus biome-specific Aquaculture fish!
scoreboard players set #thresh tm.misc 45
execute if items entity @s weapon.mainhand minecraft:fishing_rod[minecraft:custom_data~{"trip_monogatari:item":"neptunium_fishing_rod"}] run scoreboard players set #thresh tm.misc 65
execute if score #roll tm.misc <= #thresh tm.misc run function trip_monogatari:fishing/grant_biome_fish
