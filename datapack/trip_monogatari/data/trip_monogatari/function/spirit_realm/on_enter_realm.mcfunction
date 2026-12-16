advancement revoke @s only trip_monogatari:event/spirit_enter_realm
title @s title {"text":"✦ SPIRIT REALM ✦","color":"aqua","bold":true}
title @s subtitle {"text":"Cõi Giới Của Bốn Linh Thể Cổ Xưa","color":"gray"}
playsound minecraft:block.beacon.activate player @s ~ ~ ~ 0.9 1.15
effect give @s minecraft:slow_falling 5 0 true
tellraw @s [{"text":"[Spirit Realm] ","color":"aqua","bold":true},{"text":"Hãy quan sát dấu hiệu môi trường để tìm bốn Linh Thể, hoặc mở Bản Đồ Linh Giới Rách để đọc lại manh mối.","color":"gray"}]
