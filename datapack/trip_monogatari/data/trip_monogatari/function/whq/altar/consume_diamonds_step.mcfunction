execute unless score #need_dia tm.misc matches 1.. run return 0
execute as @n[type=item,distance=..1.6,nbt={Item:{id:"minecraft:diamond"}}] run function trip_monogatari:altar/consume_one
scoreboard players remove #need_dia tm.misc 1
execute if score #need_dia tm.misc matches 1.. if entity @e[type=item,distance=..1.6,nbt={Item:{id:"minecraft:diamond"}}] run function trip_monogatari:whq/altar/consume_diamonds_step
