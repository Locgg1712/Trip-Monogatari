# Hell Pickaxe Infernal Auto-Smelt V2: freshly mined drops only, preserves Fortune count, 0 bonus XP, leaves on ground if full
execute if data entity @s Thrower run return 0
execute store result score #item_age tm.misc run data get entity @s Age 1
execute unless score #item_age tm.misc matches ..8 run return 0
tag @s add tm.whq_smelted
tag @s add tm.no_smelt
scoreboard players set #did_smelt tm.misc 0
execute if items entity @s contents minecraft:raw_iron store success score #did_smelt tm.misc run data modify entity @s Item.id set value "minecraft:iron_ingot"
execute if items entity @s contents minecraft:raw_gold store success score #did_smelt tm.misc run data modify entity @s Item.id set value "minecraft:gold_ingot"
execute if items entity @s contents minecraft:raw_copper store success score #did_smelt tm.misc run data modify entity @s Item.id set value "minecraft:copper_ingot"
execute if items entity @s contents minecraft:ancient_debris store success score #did_smelt tm.misc run data modify entity @s Item.id set value "minecraft:netherite_scrap"
execute if items entity @s contents minecraft:cobblestone store success score #did_smelt tm.misc run data modify entity @s Item.id set value "minecraft:stone"
execute if items entity @s contents minecraft:cobbled_deepslate store success score #did_smelt tm.misc run data modify entity @s Item.id set value "minecraft:deepslate"
execute if items entity @s contents minecraft:netherrack store success score #did_smelt tm.misc run data modify entity @s Item.id set value "minecraft:nether_brick"
execute if items entity @s contents minecraft:basalt store success score #did_smelt tm.misc run data modify entity @s Item.id set value "minecraft:smooth_basalt"
execute if items entity @s contents minecraft:sandstone store success score #did_smelt tm.misc run data modify entity @s Item.id set value "minecraft:smooth_sandstone"
execute if items entity @s contents minecraft:red_sandstone store success score #did_smelt tm.misc run data modify entity @s Item.id set value "minecraft:smooth_red_sandstone"
execute if items entity @s contents minecraft:quartz_block store success score #did_smelt tm.misc run data modify entity @s Item.id set value "minecraft:smooth_quartz"
execute if items entity @s contents minecraft:stone_bricks store success score #did_smelt tm.misc run data modify entity @s Item.id set value "minecraft:cracked_stone_bricks"
execute if items entity @s contents minecraft:deepslate_bricks store success score #did_smelt tm.misc run data modify entity @s Item.id set value "minecraft:cracked_deepslate_bricks"
execute if items entity @s contents minecraft:deepslate_tiles store success score #did_smelt tm.misc run data modify entity @s Item.id set value "minecraft:cracked_deepslate_tiles"
execute if items entity @s contents minecraft:nether_bricks store success score #did_smelt tm.misc run data modify entity @s Item.id set value "minecraft:cracked_nether_bricks"
execute if items entity @s contents minecraft:polished_blackstone_bricks store success score #did_smelt tm.misc run data modify entity @s Item.id set value "minecraft:cracked_polished_blackstone_bricks"
execute if items entity @s contents minecraft:wet_sponge store success score #did_smelt tm.misc run data modify entity @s Item.id set value "minecraft:sponge"
execute if score #did_smelt tm.misc matches 1 run particle minecraft:flame ~ ~0.2 ~ 0.15 0.15 0.15 0.01 4
execute if score #did_smelt tm.misc matches 1 run playsound minecraft:block.fire.extinguish block @a[distance=..16] ~ ~ ~ 0.25 1.8
