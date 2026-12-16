# Wave D2: 5 Independent Classes & Data-Driven Skill Tree Init (MC 26.3)
scoreboard objectives add tm_class trigger
scoreboard objectives add tm.class_id dummy
scoreboard objectives add tm.skill_pts dummy
scoreboard objectives add tm.skill_pts_earned dummy
scoreboard objectives add tm.skill_pts_spent dummy
scoreboard objectives add tm.cls_ui_cd dummy
scoreboard objectives add tm.cls_perk_cd dummy
scoreboard objectives add tm.cls_aura_t dummy
scoreboard objectives add tm.cls_kill_cd dummy
scoreboard objectives add tm.cls_bar_t dummy
scoreboard objectives add tm.cls_res_t dummy
execute unless score #classes_d2 tm.cfg matches 0..1 run scoreboard players set #classes_d2 tm.cfg 1
scoreboard players enable @a tm_class
