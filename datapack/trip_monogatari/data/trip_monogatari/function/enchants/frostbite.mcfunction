execute if entity @s[type=#trip_monogatari:invalid_targets] run return 0
data modify entity @s TicksFrozen set value 100
particle minecraft:snowflake ~ ~1.0 ~ 0.35 0.4 0.35 0.03 8 force @a[distance=..32]
