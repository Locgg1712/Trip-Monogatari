# World-Space Altar Forge: minecraft:netherite_sword + trophy_blighted_marrow -> Trường Kiếm Dịch Bệnh Blighted (Preserves Enchantments!)
scoreboard players set #altar_crafted tm.misc 1
data remove storage trip_monogatari:altar saved_enchants
execute store success score #has_ench tm.misc run data modify storage trip_monogatari:altar saved_enchants set from entity @n[type=item,distance=..1.6,nbt={Item:{id:"minecraft:netherite_sword"}}] Item.components."minecraft:enchantments"
tag @e[type=item,distance=..2.2] add tm.altar_old
execute as @n[type=item,distance=..1.6,nbt={Item:{id:"minecraft:netherite_sword"}}] run function trip_monogatari:altar/consume_one
execute as @n[type=item,distance=..1.6,nbt={Item:{components:{"minecraft:custom_data":{"trip_monogatari:item":"trophy_blighted_marrow"}}}}] run function trip_monogatari:altar/consume_one
loot spawn ~ ~0.35 ~ loot trip_monogatari:item/weapon/marrow_plague_longsword
execute as @n[type=item,distance=..1.5,tag=!tm.altar_old] run function trip_monogatari:altar/post_spawn_merge
tag @e[type=item,distance=..2.5,tag=tm.altar_old] remove tm.altar_old
particle minecraft:totem_of_undying ~ ~0.6 ~ 0.6 0.6 0.6 0.16 50 force
particle minecraft:end_rod ~ ~0.5 ~ 0.5 0.5 0.5 0.1 25 force
playsound minecraft:block.smithing_table.use player @a[distance=..24] ~ ~ ~ 1.3 0.85
playsound minecraft:ui.toast.challenge_complete player @a[distance=..24] ~ ~ ~ 0.9 1.15
tellraw @a[distance=..18] [{"text":"✦ [BÀN TẾ RÈN 3D] ","color":"gold","bold":true},{"text":"Đã rèn thành công ","color":"gray"},{"text":"Trường Kiếm Dịch Bệnh Blighted","color":"#84CC16","bold":true},{"text":" (giữ nguyên toàn bộ Phù Phép)!","color":"green"}]
