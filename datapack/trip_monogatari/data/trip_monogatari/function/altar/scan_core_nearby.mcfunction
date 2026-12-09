# Only runs when dropped items exist within 6 blocks of a player (once per second)
execute as @e[type=item,distance=..6,nbt={Item:{components:{"minecraft:custom_data":{"trip_monogatari:item":"forge_altar_core"}}}}] at @s if block ~ ~-0.35 ~ #trip_monogatari:altar_bases run function trip_monogatari:altar/activate_from_core
