function trip_monogatari:spirit_realm/trials/cleanup_nearby
scoreboard players set @s tm.sr_trial_id 0
scoreboard players set @s tm.sr_trial_stage 0
scoreboard players set @s tm.sr_trial_prog 0
scoreboard players set @s tm.sr_trial_t 0
scoreboard players set @s tm.sr_nymara_done 1
scoreboard players set @s tm.sr_soul_elem 2
tag @s add tm.spirit_trial_done.WATER
tag @s add tm.spirit_trial_complete.WATER
loot give @s loot trip_monogatari:item/spirit/spirit_soul_tide
particle minecraft:totem_of_undying ~ ~1.5 ~ 0.6 0.8 0.6 0.15 44
playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 1 1.0
title @s title {"text":"✦ VƯỢT QUA THỬ THÁCH ✦","color":"#70DCEB","bold":true}
title @s subtitle {"text":"Đã nhận Spirit Soul — Mang tới Heart of Spirits!","color":"gold"}
tellraw @s [{"text":"[Nymara] ","color":"#70DCEB","bold":true},{"text":"❝ Nước không cần thắng bằng cách chống lại mọi thứ. Nó tìm con đường để tiếp tục chảy. ❞","color":"white","italic":true}]
tellraw @s [{"text":"[Spirit Realm] ","color":"aqua","bold":true},{"text":"Hãy mang Spirit Soul tới Điện Tâm Linh (Heart of Spirits) để thực hiện Nghi Thức Liên Kết Nguyên Tố!","color":"green"}]
