# Full clean respec: refund all spent Skill Points and clear class modifiers
execute unless score @s tm.class_id matches 1.. run tellraw @s [{"text":"[Chức Nghiệp] ","color":"gray"},{"text":"Bạn chưa chọn chức nghiệp nào!","color":"yellow"}]
execute unless score @s tm.class_id matches 1.. run return 0
tag @s remove tm.cn.war_sa_1
tag @s remove tm.cn.war_sa_2
tag @s remove tm.cn.war_sa_3
tag @s remove tm.cn.war_sa_4
tag @s remove tm.cn.war_un_1
tag @s remove tm.cn.war_un_2
tag @s remove tm.cn.war_un_3
tag @s remove tm.cn.war_un_4
tag @s remove tm.cn.war_ab_1
tag @s remove tm.cn.war_ab_2
tag @s remove tm.cn.war_ab_3
tag @s remove tm.cn.war_ab_4
tag @s remove tm.cn.mag_re_1
tag @s remove tm.cn.mag_re_2
tag @s remove tm.cn.mag_re_3
tag @s remove tm.cn.mag_re_4
tag @s remove tm.cn.mag_wa_1
tag @s remove tm.cn.mag_wa_2
tag @s remove tm.cn.mag_wa_3
tag @s remove tm.cn.mag_wa_4
tag @s remove tm.cn.mag_as_1
tag @s remove tm.cn.mag_as_2
tag @s remove tm.cn.mag_as_3
tag @s remove tm.cn.mag_as_4
tag @s remove tm.cn.rng_de_1
tag @s remove tm.cn.rng_de_2
tag @s remove tm.cn.rng_de_3
tag @s remove tm.cn.rng_de_4
tag @s remove tm.cn.rng_sk_1
tag @s remove tm.cn.rng_sk_2
tag @s remove tm.cn.rng_sk_3
tag @s remove tm.cn.rng_sk_4
tag @s remove tm.cn.rng_tr_1
tag @s remove tm.cn.rng_tr_2
tag @s remove tm.cn.rng_tr_3
tag @s remove tm.cn.rng_tr_4
tag @s remove tm.cn.pal_ae_1
tag @s remove tm.cn.pal_ae_2
tag @s remove tm.cn.pal_ae_3
tag @s remove tm.cn.pal_ae_4
tag @s remove tm.cn.pal_vg_1
tag @s remove tm.cn.pal_vg_2
tag @s remove tm.cn.pal_vg_3
tag @s remove tm.cn.pal_vg_4
tag @s remove tm.cn.pal_rt_1
tag @s remove tm.cn.pal_rt_2
tag @s remove tm.cn.pal_rt_3
tag @s remove tm.cn.pal_rt_4
tag @s remove tm.cn.asn_ss_1
tag @s remove tm.cn.asn_ss_2
tag @s remove tm.cn.asn_ss_3
tag @s remove tm.cn.asn_ss_4
tag @s remove tm.cn.asn_le_1
tag @s remove tm.cn.asn_le_2
tag @s remove tm.cn.asn_le_3
tag @s remove tm.cn.asn_le_4
tag @s remove tm.cn.asn_vs_1
tag @s remove tm.cn.asn_vs_2
tag @s remove tm.cn.asn_vs_3
tag @s remove tm.cn.asn_vs_4
scoreboard players operation @s tm.skill_pts = @s tm.skill_pts_earned
scoreboard players set @s tm.skill_pts_spent 0
scoreboard players set @s tm.class_id 0
function trip_monogatari:classes/recalc_stats
playsound minecraft:block.beacon.deactivate player @s ~ ~ ~ 0.8 1.25
tellraw @s [{"text":"♻ [Chức Nghiệp] ","color":"yellow","bold":true},{"text":"Đã tẩy toàn bộ Cây Kỹ Năng và hoàn lại ","color":"gray"},{"score":{"name":"@s","objective":"tm.skill_pts"},"color":"green","bold":true},{"text":" Điểm Kỹ Năng! Bạn có thể chọn phái mới ngay.","color":"gray"}]
dialog show @s trip_monogatari:class_hub
