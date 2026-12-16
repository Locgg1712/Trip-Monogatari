function trip_monogatari:spirit_realm/trials/cleanup_nearby
scoreboard players set @s tm.sr_trial_id 0
scoreboard players set @s tm.sr_trial_stage 0
scoreboard players set @s tm.sr_trial_prog 0
scoreboard players set @s tm.sr_trial_t 0
scoreboard players set @s tm.sr_terrava_done 1
scoreboard players set @s tm.sr_soul_elem 4
tag @s add tm.spirit_trial_done.EARTH
tag @s add tm.spirit_trial_complete.EARTH
loot give @s loot trip_monogatari:item/spirit/spirit_soul_stone
particle minecraft:totem_of_undying ~ ~1.5 ~ 0.6 0.8 0.6 0.15 44
playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 1 1.0
title @s title {"text":"✦ VƯỢT QUA THỬ THÁCH ✦","color":"#8CBF65","bold":true}
title @s subtitle {"text":"Đã nhận Spirit Soul — Mang tới Heart of Spirits!","color":"gold"}
tellraw @s [{"text":"[Terrava] ","color":"#8CBF65","bold":true},{"text":"❝ Vững chãi không có nghĩa là không bao giờ thay đổi. Nó là khả năng đứng lên sau mỗi lần mặt đất rung chuyển. ❞","color":"white","italic":true}]
tellraw @s [{"text":"[Spirit Realm] ","color":"aqua","bold":true},{"text":"Hãy mang Spirit Soul tới Điện Tâm Linh (Heart of Spirits) để thực hiện Nghi Thức Liên Kết Nguyên Tố!","color":"green"}]
