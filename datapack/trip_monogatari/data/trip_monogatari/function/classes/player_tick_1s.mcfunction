scoreboard players enable @s tm_class
execute if score @s tm_class matches 1.. run function trip_monogatari:classes/handle_trigger
execute if score @s tm.cls_ui_cd matches 1.. run scoreboard players remove @s tm.cls_ui_cd 1
execute if score @s tm.cls_perk_cd matches 1.. run scoreboard players remove @s tm.cls_perk_cd 1
execute if score @s tm.cls_kill_cd matches 1.. run scoreboard players remove @s tm.cls_kill_cd 1
# Re-apply capped class attributes cleanly after respawn
execute if score @s tm.deaths matches 1.. if score @s tm.class_id matches 1.. run function trip_monogatari:classes/recalc_stats
# Mage T3 Cộng Hưởng Tinh Thuần: accelerate Element Skill CD (-1s every 4s)
execute if entity @s[tag=tm.cn.mag_re_3] run scoreboard players add @s tm.cls_res_t 1
execute if entity @s[tag=tm.cn.mag_re_3] if score @s tm.cls_res_t matches 4.. run scoreboard players set @s tm.cls_res_t 0
execute if entity @s[tag=tm.cn.mag_re_3] if score @s tm.cls_res_t matches 0 if score @s tm.elem_cd_until matches 20.. run scoreboard players remove @s tm.elem_cd_until 20
# Mage T3 Kết Giới Hộ Mệnh: Absorption I (6s) every 20s
execute if entity @s[tag=tm.cn.mag_wa_3] run scoreboard players add @s tm.cls_bar_t 1
execute if entity @s[tag=tm.cn.mag_wa_3] if score @s tm.cls_bar_t matches 20.. run effect give @s minecraft:absorption 6 0 true
execute if entity @s[tag=tm.cn.mag_wa_3] if score @s tm.cls_bar_t matches 20.. run scoreboard players set @s tm.cls_bar_t 0
# Paladin T2/T3 Team Aura & Cleanse (8b radius)
execute if entity @s[tag=tm.cn.pal_vg_2] run scoreboard players add @s tm.cls_aura_t 1
execute if entity @s[tag=tm.cn.pal_vg_2] if score @s tm.cls_aura_t matches 6 run effect give @a[distance=..8] minecraft:regeneration 3 0 true
execute if entity @s[tag=tm.cn.pal_vg_2] if score @s tm.cls_aura_t matches 6 run particle minecraft:happy_villager ~ ~1.0 ~ 1.5 0.3 1.5 0.02 8 force @a[distance=..24]
execute if entity @s[tag=tm.cn.pal_vg_3] if score @s tm.cls_aura_t matches 8.. run effect clear @a[distance=..8] minecraft:poison
execute if entity @s[tag=tm.cn.pal_vg_3] if score @s tm.cls_aura_t matches 8.. run effect clear @a[distance=..8] minecraft:weakness
execute if entity @s[tag=tm.cn.pal_vg_3] if score @s tm.cls_aura_t matches 8.. run effect clear @a[distance=..8] minecraft:slowness
execute if score @s tm.cls_aura_t matches 8.. run scoreboard players set @s tm.cls_aura_t 0
# Check Boss Trophy & Major Milestone Advancements for automatic +1 SP (co-op safe, capped at 15)
execute unless score @s tm.skill_pts_earned matches 15.. run function trip_monogatari:classes/check_milestones
