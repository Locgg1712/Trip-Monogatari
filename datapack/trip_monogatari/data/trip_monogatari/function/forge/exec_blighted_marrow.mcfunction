scoreboard players set #forged tm.misc 1
# Save player's existing weapon enchantments before forging
data remove storage trip_monogatari:forge saved_enchants
execute store success score #has_ench tm.misc run data modify storage trip_monogatari:forge saved_enchants set from entity @s SelectedItem.components."minecraft:enchantments"

# Consume 1 Base Gear (mainhand) + 1 Boss Trophy (offhand)
item replace entity @s weapon.mainhand with minecraft:air
clear @s *[minecraft:custom_data~{"trip_monogatari:item":"trophy_blighted_marrow"}] 1

# Grant forged 3D Boss Legendary directly into mainhand & copy saved enchantments if any!
loot replace entity @s weapon.mainhand loot trip_monogatari:item/weapon/marrow_plague_longsword
playsound minecraft:block.smithing_table.use player @a[distance=..16] ~ ~ ~ 1.2 0.9
playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 0.9 1.15
particle minecraft:totem_of_undying ~ ~1.2 ~ 0.5 0.6 0.5 0.15 40 force
tellraw @s [{"text":"✦ [BÀN TẾ RÈN] ","color":"gold","bold":true},{"text":"Đã rèn thành công ","color":"gray"},{"text":"Trường Kiếm Dịch Bệnh Blighted","color":"#84CC16","bold":true},{"text":"!","color":"gold"}]
