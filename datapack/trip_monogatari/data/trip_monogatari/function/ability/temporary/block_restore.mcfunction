scoreboard players remove @s tm.temp_ttl 1
execute if score @s tm.temp_ttl matches 1.. run return 0
# Restore ONLY temporary deepslate back to air (100% safe!)
execute if block ~ ~ ~ minecraft:deepslate run setblock ~ ~ ~ minecraft:air replace
particle minecraft:block{block_state:"minecraft:deepslate"} ~ ~0.5 ~ 0.3 0.3 0.3 0.04 6
kill @s
