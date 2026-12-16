data modify entity @s Item.id set value "minecraft:copper_ingot"
particle minecraft:flame ~ ~0.2 ~ 0.15 0.15 0.15 0.01 4 force @a[distance=..24]
playsound minecraft:block.fire.extinguish block @a[distance=..16] ~ ~ ~ 0.35 1.8
summon minecraft:experience_orb ~ ~0.2 ~ {Value:1}
