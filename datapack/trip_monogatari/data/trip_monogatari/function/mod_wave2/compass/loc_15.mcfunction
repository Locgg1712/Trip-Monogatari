data modify storage trip_monogatari:mod_wave2 comp set value {name:"Thung Lũng Linh Hồn",color:"#67E8F9",dir:""}
scoreboard players set #c_ok tm.misc 0
scoreboard players set #d0 tm.misc 0
execute store success score #c_ok tm.misc store result score #d0 tm.misc run locate biome minecraft:soul_sand_valley
execute if score #c_ok tm.misc matches 0 run scoreboard players set @s tm.w2_comp_cd 3
execute if score #c_ok tm.misc matches 0 run return run function trip_monogatari:mod_wave2/compass/emit_not_found_macro with storage trip_monogatari:mod_wave2 comp
scoreboard players set @s tm.w2_comp_cd 10
execute if score #d0 tm.misc matches ..19 run playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.8 1.45
execute if score #d0 tm.misc matches ..19 run return run function trip_monogatari:mod_wave2/compass/emit_inside_macro with storage trip_monogatari:mod_wave2 comp
scoreboard players operation #dE tm.misc = #d0 tm.misc
scoreboard players operation #dS tm.misc = #d0 tm.misc
execute positioned ~16 ~ ~ store result score #dE tm.misc run locate biome minecraft:soul_sand_valley
execute positioned ~ ~ ~16 store result score #dS tm.misc run locate biome minecraft:soul_sand_valley
function trip_monogatari:mod_wave2/compass/emit_result
