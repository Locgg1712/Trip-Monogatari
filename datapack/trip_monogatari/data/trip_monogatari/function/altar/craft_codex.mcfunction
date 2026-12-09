scoreboard players set #altar_crafted tm.misc 1
tag @e[type=item,distance=..2.2] add tm.altar_old
execute as @n[type=item,distance=..1.6,nbt={Item:{id:"minecraft:book"}}] run function trip_monogatari:altar/consume_one
loot spawn ~ ~0.35 ~ loot trip_monogatari:item/forge_codex
execute as @n[type=item,distance=..1.5,tag=!tm.altar_old] run data merge entity @s {Motion:[0.0,0.32,0.0],Invulnerable:1b,Glowing:1b,PickupDelay:12s}
tag @e[type=item,distance=..2.5,tag=tm.altar_old] remove tm.altar_old
particle minecraft:enchant ~ ~0.6 ~ 0.6 0.6 0.6 0.15 45 force
particle minecraft:end_rod ~ ~0.5 ~ 0.5 0.5 0.5 0.1 24 force
playsound minecraft:block.enchantment_table.use player @a[distance=..20] ~ ~ ~ 1.2 1.0
playsound minecraft:ui.toast.challenge_complete player @a[distance=..20] ~ ~ ~ 0.8 1.2
tellraw @a[distance=..16] [{"text":"📖 [THẦN BINH CỔ THƯ] ","color":"gold","bold":true},{"text":"Bàn Tế đã khai ấn quyển ","color":"gray"},{"text":"Thần Binh Cổ Thư","color":"yellow","bold":true},{"text":" — mở đọc trọn bộ công thức rèn 24 Thần Binh 3D!","color":"gray"}]
