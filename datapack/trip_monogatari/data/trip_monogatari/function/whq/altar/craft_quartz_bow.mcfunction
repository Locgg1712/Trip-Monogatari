scoreboard players set #altar_crafted tm.misc 1
data remove storage trip_monogatari:altar saved_enchants
data remove storage trip_monogatari:altar saved_name
data remove storage trip_monogatari:altar saved_dmg
execute store success score #has_ench tm.misc run data modify storage trip_monogatari:altar saved_enchants set from entity @n[type=item,distance=..1.6,tag=tm.whq_plain,nbt={Item:{id:"minecraft:bow"}}] Item.components."minecraft:enchantments"
execute store success score #has_name tm.misc run data modify storage trip_monogatari:altar saved_name set from entity @n[type=item,distance=..1.6,tag=tm.whq_plain,nbt={Item:{id:"minecraft:bow"}}] Item.components."minecraft:custom_name"
execute store success score #has_dmg tm.misc run data modify storage trip_monogatari:altar saved_dmg set from entity @n[type=item,distance=..1.6,tag=tm.whq_plain,nbt={Item:{id:"minecraft:bow"}}] Item.components."minecraft:damage"
tag @e[type=item,distance=..2.2] add tm.altar_old
execute as @n[type=item,distance=..1.6,tag=tm.whq_plain,nbt={Item:{id:"minecraft:bow"}}] run function trip_monogatari:altar/consume_one
execute as @n[type=item,distance=..1.6,nbt={Item:{components:{"minecraft:custom_data":{"trip_monogatari:whq_template":"quartz"}}}}] run function trip_monogatari:altar/consume_one
execute as @n[type=item,distance=..1.6,nbt={Item:{components:{"minecraft:custom_data":{"trip_monogatari:whq_core":"quartz"}}}}] run function trip_monogatari:altar/consume_one
loot spawn ~ ~0.35 ~ loot trip_monogatari:item/whq/quartz_bow
execute as @n[type=item,distance=..1.5,tag=!tm.altar_old] run function trip_monogatari:whq/altar/post_spawn_merge
execute as @n[type=item,distance=..1.5,tag=!tm.altar_old] run data modify entity @s Item.components."minecraft:enchantments"."trip_monogatari:_technical/quartz_crystal_mark" set value 1
tag @e[type=item,distance=..2.5,tag=tm.altar_old] remove tm.altar_old
particle minecraft:totem_of_undying ~ ~0.6 ~ 0.55 0.55 0.55 0.14 40 force
particle minecraft:end_rod ~ ~0.5 ~ 0.45 0.45 0.45 0.1 20 force
playsound minecraft:block.smithing_table.use player @a[distance=..24] ~ ~ ~ 1.3 0.9
playsound minecraft:ui.toast.challenge_complete player @a[distance=..24] ~ ~ ~ 0.85 1.15
tellraw @a[distance=..18] [{"text":"✦ [BÀN TẾ WHQ] ","color":"gold","bold":true},{"text":"Đã nâng cấp thành công ","color":"gray"},{"text":"Cung Lăng Kính Quartz","color":"#E879F9","bold":true},{"text":" (giữ 100% Phù Phép & khóa nhánh)!","color":"green"}]
