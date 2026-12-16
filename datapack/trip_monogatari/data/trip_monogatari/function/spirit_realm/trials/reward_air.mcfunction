function trip_monogatari:spirit_realm/trials/cleanup_nearby
scoreboard players set @s tm.sr_trial_id 0
scoreboard players set @s tm.sr_trial_stage 0
scoreboard players set @s tm.sr_trial_prog 0
scoreboard players set @s tm.sr_trial_t 0
scoreboard players set @s tm.sr_zephyra_done 1
scoreboard players set @s tm.sr_soul_elem 3
tag @s add tm.spirit_trial_done.AIR
tag @s add tm.spirit_trial_complete.AIR
loot give @s loot trip_monogatari:item/spirit/spirit_soul_gale
particle minecraft:totem_of_undying ~ ~1.5 ~ 0.6 0.8 0.6 0.15 44
playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 1 1.0
title @s title {"text":"✦ VƯỢT QUA THỬ THÁCH ✦","color":"#B8F5E8","bold":true}
title @s subtitle {"text":"Đã nhận Spirit Soul — Mang tới Heart of Spirits!","color":"gold"}
tellraw @s [{"text":"[Zephyra] ","color":"#B8F5E8","bold":true},{"text":"❝ Tự do không phải là chạy khỏi mọi thứ. Đó là biết khi nào nên tiến lên và khi nào nên buông mình theo gió. ❞","color":"white","italic":true}]
tellraw @s [{"text":"[Spirit Realm] ","color":"aqua","bold":true},{"text":"Hãy mang Spirit Soul tới Điện Tâm Linh (Heart of Spirits) để thực hiện Nghi Thức Liên Kết Nguyên Tố!","color":"green"}]
