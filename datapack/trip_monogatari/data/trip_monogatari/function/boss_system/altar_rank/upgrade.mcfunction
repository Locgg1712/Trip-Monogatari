execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:is_boss_weapon":true}] run tellraw @s [{"text":"[Rank Bàn Tế] ","color":"red"},{"text":"Tay chính phải cầm Vũ Khí / Pháp Khí / Di Vật Boss!","color":"yellow"}]
execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:is_boss_weapon":true}] run return 0
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:is_artifact":true}] run tellraw @s [{"text":"[Rank Bàn Tế] ","color":"red"},{"text":"16 Cổ Vật (Artifacts) không áp dụng nâng Rank Bàn Tế!","color":"yellow"}]
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:is_artifact":true}] run return 0
execute unless items entity @s weapon.offhand *[minecraft:custom_data~{"trip_monogatari:boss_trophy":true}] run tellraw @s [{"text":"[Rank Bàn Tế] ","color":"red"},{"text":"Tay phụ phải cầm 1 Chiến Lợi Phẩm Boss (Boss Trophy) để làm nguyên liệu nâng Rank!","color":"yellow"}]
execute unless items entity @s weapon.offhand *[minecraft:custom_data~{"trip_monogatari:boss_trophy":true}] run return 0
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:altar_rank":3}] run tellraw @s [{"text":"[Rank Bàn Tế] ","color":"gold"},{"text":"Trang bị này đã đạt mức tối đa Rank III (+12% DMG)!","color":"yellow"}]
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:altar_rank":3}] run return 0
scoreboard players set #next_r tm.misc 1
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:altar_rank":1}] run scoreboard players set #next_r tm.misc 2
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{"trip_monogatari:altar_rank":2}] run scoreboard players set #next_r tm.misc 3
execute if score #next_r tm.misc matches 1 run item modify entity @s weapon.mainhand trip_monogatari:altar_rank_1
execute if score #next_r tm.misc matches 2 run item modify entity @s weapon.mainhand trip_monogatari:altar_rank_2
execute if score #next_r tm.misc matches 3 run item modify entity @s weapon.mainhand trip_monogatari:altar_rank_3
item modify entity @s weapon.offhand trip_monogatari:consume_one
playsound minecraft:block.anvil.use player @s ~ ~ ~ 0.9 1.25
playsound minecraft:entity.player.levelup player @s ~ ~ ~ 0.8 1.3
particle minecraft:enchant ~ ~1.2 ~ 0.5 0.5 0.5 0.1 30
tellraw @s [{"text":"✦ [Rank Bàn Tế] ","color":"gold","bold":true},{"text":"Đã nâng trang bị lên Rank ","color":"green"},{"score":{"name":"#next_r","objective":"tm.misc"},"color":"aqua","bold":true},{"text":"/3 (+4% DMG/cấp)!","color":"green"}]
