# Verify at least 7 diamonds on altar before consuming (per-entity sum)
scoreboard players set #dia_cnt tm.misc 0
execute as @e[type=item,distance=..1.6,nbt={Item:{id:"minecraft:diamond"}}] run function trip_monogatari:whq/altar/add_dia_count
execute unless score #dia_cnt tm.misc matches 7.. run return 0
scoreboard players set #altar_crafted tm.misc 1
execute as @n[type=item,distance=..1.6,nbt={Item:{components:{"minecraft:custom_data":{"trip_monogatari:whq_template":"quartz"}}}}] run function trip_monogatari:altar/consume_one
execute as @n[type=item,distance=..1.6,nbt={Item:{id:"minecraft:amethyst_block"}}] run function trip_monogatari:altar/consume_one
scoreboard players set #need_dia tm.misc 7
function trip_monogatari:whq/altar/consume_diamonds_step
loot spawn ~ ~0.35 ~ loot trip_monogatari:item/whq/prismatic_smithing_template
loot spawn ~ ~0.35 ~ loot trip_monogatari:item/whq/prismatic_smithing_template
particle minecraft:end_rod ~ ~0.55 ~ 0.45 0.45 0.45 0.08 24 force
playsound minecraft:block.smithing_table.use player @a[distance=..20] ~ ~ ~ 1.1 1.15
tellraw @a[distance=..16] [{"text":"✦ [BÀN TẾ WHQ] ","color":"gold","bold":true},{"text":"Đã nhân bản thành công 2× ","color":"gray"},{"text":"Prismatic Smithing Template","color":"#E879F9","bold":true},{"text":"!","color":"green"}]
