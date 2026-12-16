# Trip Monogatari 26 Custom Enchantments — Scoreboards & Config
scoreboard objectives add tm.ench_vamp_cd dummy
scoreboard objectives add tm.ench_exec_cd dummy
scoreboard objectives add tm.ench_soul_cd dummy
scoreboard objectives add tm.ench_storm_cd dummy
scoreboard objectives add tm.ench_echo_cd dummy
scoreboard objectives add tm.ench_lava_cd dummy
scoreboard objectives add tm.ench_prop_cd dummy
scoreboard objectives add tm.ench_tmp dummy
scoreboard objectives add tm.ench_crop_w minecraft.mined:minecraft.wheat
scoreboard objectives add tm.ench_crop_c minecraft.mined:minecraft.carrots
scoreboard objectives add tm.ench_crop_p minecraft.mined:minecraft.potatoes
scoreboard objectives add tm.ench_crop_b minecraft.mined:minecraft.beetroots
scoreboard objectives add tm.ench_crop_n minecraft.mined:minecraft.nether_wart
execute unless score #custom_enchants tm.cfg matches 0..1 run scoreboard players set #custom_enchants tm.cfg 1
