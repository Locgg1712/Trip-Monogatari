scoreboard players set #dir_x tm.misc 0
scoreboard players set #dir_z tm.misc 0
execute if score #dE tm.misc < #d0 tm.misc run scoreboard players set #dir_x tm.misc 1
execute if score #dE tm.misc > #d0 tm.misc run scoreboard players set #dir_x tm.misc -1
execute if score #dS tm.misc < #d0 tm.misc run scoreboard players set #dir_z tm.misc 1
execute if score #dS tm.misc > #d0 tm.misc run scoreboard players set #dir_z tm.misc -1
execute if score #dir_x tm.misc matches 0 if score #dir_z tm.misc matches -1 run data modify storage trip_monogatari:mod_wave2 comp.dir set value "Bắc (Z-)"
execute if score #dir_x tm.misc matches 1 if score #dir_z tm.misc matches -1 run data modify storage trip_monogatari:mod_wave2 comp.dir set value "Đông Bắc (+X, -Z)"
execute if score #dir_x tm.misc matches 1 if score #dir_z tm.misc matches 0 run data modify storage trip_monogatari:mod_wave2 comp.dir set value "Đông (+X)"
execute if score #dir_x tm.misc matches 1 if score #dir_z tm.misc matches 1 run data modify storage trip_monogatari:mod_wave2 comp.dir set value "Đông Nam (+X, +Z)"
execute if score #dir_x tm.misc matches 0 if score #dir_z tm.misc matches 1 run data modify storage trip_monogatari:mod_wave2 comp.dir set value "Nam (+Z)"
execute if score #dir_x tm.misc matches -1 if score #dir_z tm.misc matches 1 run data modify storage trip_monogatari:mod_wave2 comp.dir set value "Tây Nam (-X, +Z)"
execute if score #dir_x tm.misc matches -1 if score #dir_z tm.misc matches 0 run data modify storage trip_monogatari:mod_wave2 comp.dir set value "Tây (-X)"
execute if score #dir_x tm.misc matches -1 if score #dir_z tm.misc matches -1 run data modify storage trip_monogatari:mod_wave2 comp.dir set value "Tây Bắc (-X, -Z)"
execute if score #dir_x tm.misc matches 0 if score #dir_z tm.misc matches 0 run data modify storage trip_monogatari:mod_wave2 comp.dir set value "Ngay quanh đây"
execute if score #dir_x tm.misc matches -1 if score #dir_z tm.misc matches -1 run particle minecraft:end_rod ~-2 ~1.2 ~-2 0.05 0.05 0.05 0.01 1
execute if score #dir_x tm.misc matches -1 if score #dir_z tm.misc matches 0 run particle minecraft:end_rod ~-2 ~1.2 ~0 0.05 0.05 0.05 0.01 1
execute if score #dir_x tm.misc matches -1 if score #dir_z tm.misc matches 1 run particle minecraft:end_rod ~-2 ~1.2 ~2 0.05 0.05 0.05 0.01 1
execute if score #dir_x tm.misc matches 0 if score #dir_z tm.misc matches -1 run particle minecraft:end_rod ~0 ~1.2 ~-2 0.05 0.05 0.05 0.01 1
execute if score #dir_x tm.misc matches 0 if score #dir_z tm.misc matches 1 run particle minecraft:end_rod ~0 ~1.2 ~2 0.05 0.05 0.05 0.01 1
execute if score #dir_x tm.misc matches 1 if score #dir_z tm.misc matches -1 run particle minecraft:end_rod ~2 ~1.2 ~-2 0.05 0.05 0.05 0.01 1
execute if score #dir_x tm.misc matches 1 if score #dir_z tm.misc matches 0 run particle minecraft:end_rod ~2 ~1.2 ~0 0.05 0.05 0.05 0.01 1
execute if score #dir_x tm.misc matches 1 if score #dir_z tm.misc matches 1 run particle minecraft:end_rod ~2 ~1.2 ~2 0.05 0.05 0.05 0.01 1
execute if score #dir_x tm.misc matches -1 if score #dir_z tm.misc matches -1 run particle minecraft:happy_villager ~-4 ~1.2 ~-4 0.08 0.08 0.08 0.01 2
execute if score #dir_x tm.misc matches -1 if score #dir_z tm.misc matches 0 run particle minecraft:happy_villager ~-4 ~1.2 ~0 0.08 0.08 0.08 0.01 2
execute if score #dir_x tm.misc matches -1 if score #dir_z tm.misc matches 1 run particle minecraft:happy_villager ~-4 ~1.2 ~4 0.08 0.08 0.08 0.01 2
execute if score #dir_x tm.misc matches 0 if score #dir_z tm.misc matches -1 run particle minecraft:happy_villager ~0 ~1.2 ~-4 0.08 0.08 0.08 0.01 2
execute if score #dir_x tm.misc matches 0 if score #dir_z tm.misc matches 1 run particle minecraft:happy_villager ~0 ~1.2 ~4 0.08 0.08 0.08 0.01 2
execute if score #dir_x tm.misc matches 1 if score #dir_z tm.misc matches -1 run particle minecraft:happy_villager ~4 ~1.2 ~-4 0.08 0.08 0.08 0.01 2
execute if score #dir_x tm.misc matches 1 if score #dir_z tm.misc matches 0 run particle minecraft:happy_villager ~4 ~1.2 ~0 0.08 0.08 0.08 0.01 2
execute if score #dir_x tm.misc matches 1 if score #dir_z tm.misc matches 1 run particle minecraft:happy_villager ~4 ~1.2 ~4 0.08 0.08 0.08 0.01 2
execute if score #dir_x tm.misc matches -1 if score #dir_z tm.misc matches -1 run particle minecraft:end_rod ~-6 ~1.2 ~-6 0.05 0.05 0.05 0.01 1
execute if score #dir_x tm.misc matches -1 if score #dir_z tm.misc matches 0 run particle minecraft:end_rod ~-6 ~1.2 ~0 0.05 0.05 0.05 0.01 1
execute if score #dir_x tm.misc matches -1 if score #dir_z tm.misc matches 1 run particle minecraft:end_rod ~-6 ~1.2 ~6 0.05 0.05 0.05 0.01 1
execute if score #dir_x tm.misc matches 0 if score #dir_z tm.misc matches -1 run particle minecraft:end_rod ~0 ~1.2 ~-6 0.05 0.05 0.05 0.01 1
execute if score #dir_x tm.misc matches 0 if score #dir_z tm.misc matches 1 run particle minecraft:end_rod ~0 ~1.2 ~6 0.05 0.05 0.05 0.01 1
execute if score #dir_x tm.misc matches 1 if score #dir_z tm.misc matches -1 run particle minecraft:end_rod ~6 ~1.2 ~-6 0.05 0.05 0.05 0.01 1
execute if score #dir_x tm.misc matches 1 if score #dir_z tm.misc matches 0 run particle minecraft:end_rod ~6 ~1.2 ~0 0.05 0.05 0.05 0.01 1
execute if score #dir_x tm.misc matches 1 if score #dir_z tm.misc matches 1 run particle minecraft:end_rod ~6 ~1.2 ~6 0.05 0.05 0.05 0.01 1
playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.8 1.25
function trip_monogatari:mod_wave2/compass/emit_result_macro with storage trip_monogatari:mod_wave2 comp
