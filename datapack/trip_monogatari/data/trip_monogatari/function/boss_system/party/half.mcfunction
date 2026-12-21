execute unless entity @s[gamemode=!spectator,gamemode=!creative] run return 0
experience add @s 150 points
tellraw @s {"text":"✦ [Thưởng tổ đội] Bạn nhận 150 EXP từ đóng góp cá nhân.","color":"aqua"}
