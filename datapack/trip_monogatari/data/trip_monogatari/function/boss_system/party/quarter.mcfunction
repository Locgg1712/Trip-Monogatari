execute unless entity @s[gamemode=!spectator,gamemode=!creative] run return 0
experience add @s 75 points
tellraw @s {"text":"✦ [Thưởng tổ đội] Bạn nhận 75 EXP từ đóng góp cá nhân.","color":"aqua"}
