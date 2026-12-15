scoreboard players set @s tm.used_stick 0
# Match Element Focus Rune (9 Elements active skill) first
execute if items entity @s weapon.* minecraft:warped_fungus_on_a_stick[minecraft:custom_data~{"trip_monogatari:is_element_focus":true}] run return run function trip_monogatari:character/skill/cast
# Match mainhand or offhand Boss Focuses (warped_fungus_on_a_stick + use_cooldown handles client/server CD!)
execute if items entity @s weapon.* minecraft:warped_fungus_on_a_stick[minecraft:custom_data~{"trip_monogatari:item":"weapon_marrow_plague_longsword"}] run return run function trip_monogatari:item/active/plague_bell
execute if items entity @s weapon.* minecraft:warped_fungus_on_a_stick[minecraft:custom_data~{"trip_monogatari:item":"weapon_tremor_creation_splitter"}] run return run function trip_monogatari:item/active/reactor_core
execute if items entity @s weapon.* minecraft:warped_fungus_on_a_stick[minecraft:custom_data~{"trip_monogatari:item":"weapon_astral_void_blade"}] run return run function trip_monogatari:item/active/void_conduit
execute if items entity @s weapon.* minecraft:warped_fungus_on_a_stick[minecraft:custom_data~{"trip_monogatari:item":"weapon_holy_well_aegis"}] run return run function trip_monogatari:item/active/holy_ward
