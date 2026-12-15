scoreboard players set @s tm.m_hell_ore 0
execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:whq_weapon":"hell_pickaxe"}] run return 0
playsound minecraft:block.anvil.place player @s ~ ~ ~ 0.35 1.7
