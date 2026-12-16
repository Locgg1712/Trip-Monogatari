# 1-second fishing_v2 housekeeping (enable trigger & clear journal cooldown)
execute unless score #fishing_v2 tm.cfg matches 1 run return 0
scoreboard players enable @a tm_fish
execute as @a[scores={tm.fish_ui_cd=1..}] run scoreboard players remove @s tm.fish_ui_cd 1
