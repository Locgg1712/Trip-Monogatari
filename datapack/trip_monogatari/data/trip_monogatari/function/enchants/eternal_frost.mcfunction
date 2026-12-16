execute if entity @s[type=#trip_monogatari:invalid_targets] run return 0
data modify entity @s TicksFrozen set value 160
particle minecraft:snowflake ~ ~1.0 ~ 0.45 0.5 0.45 0.04 12 force @a[distance=..32]
playsound minecraft:block.glass.break player @a[distance=..24] ~ ~ ~ 0.4 1.8
