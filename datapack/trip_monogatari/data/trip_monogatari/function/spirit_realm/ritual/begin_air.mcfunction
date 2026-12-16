scoreboard players set @s tm.sr_ritual_t 6
scoreboard players set @s tm.sr_ritual_el 3
title @s title {"text":"✦ NGHI THỨC LIÊN KẾT ✦","color":"#B8F5E8","bold":true}
title @s subtitle {"text":"Đang hòa quyện cùng Linh Hồn Phong (Air)...","color":"white"}
playsound minecraft:block.beacon.power_select player @s ~ ~ ~ 1 0.85
tellraw @s [{"text":"[Heart of Spirits] ","color":"aqua","bold":true},{"text":"Giữ nguyên Spirit Soul trên tay trong 6 giây để hoàn tất liên kết nguyên tử!","color":"#B8F5E8"}]
