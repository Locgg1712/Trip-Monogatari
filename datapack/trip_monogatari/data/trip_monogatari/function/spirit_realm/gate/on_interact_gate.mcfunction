# Check if player already unlocked Spirit Gate
execute if score @s tm.sr_gate_open matches 1 run return run function trip_monogatari:spirit_realm/gate/enter_realm
# Check if player holds or collected 3 Spirit Fragments
execute unless score @s tm.sr_frags matches 3.. run tellraw @s [{"text":"[Spirit Gate] ","color":"aqua","bold":true},{"text":"Cổng Linh Giới cần đủ 3 Mảnh Linh Giới (hiện có: ","color":"yellow"},{"score":{"name":"@s","objective":"tm.sr_frags"},"color":"gold","bold":true},{"text":"/3). Hãy gặp Spirit Cartographer gần đây để nhận Bản Đồ Rách!","color":"yellow"}]
execute unless score @s tm.sr_frags matches 3.. run playsound minecraft:block.iron_door.close player @s ~ ~ ~ 0.7 0.7
execute unless score @s tm.sr_frags matches 3.. run return 0

# Unlock Spirit Gate permanently for this player & consume fragments
clear @s minecraft:flint[minecraft:custom_data~{"trip_monogatari:item":"spirit_fragment_1"}] 1
clear @s minecraft:flint[minecraft:custom_data~{"trip_monogatari:item":"spirit_fragment_2"}] 1
clear @s minecraft:flint[minecraft:custom_data~{"trip_monogatari:item":"spirit_fragment_3"}] 1
scoreboard players set @s tm.sr_gate_open 1
particle minecraft:end_rod ~ ~1.5 ~ 0.8 1.2 0.8 0.05 40
playsound minecraft:block.end_portal.spawn player @s ~ ~ ~ 0.8 1.2
tellraw @s [{"text":"[Spirit Gate] ","color":"aqua","bold":true},{"text":"Spirit Core bừng sáng! Cổng Spirit Realm đã mở — tương tác lần nữa để bước vào Linh Giới!","color":"green","bold":true}]
