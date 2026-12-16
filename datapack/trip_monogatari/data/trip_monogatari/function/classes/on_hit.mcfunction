advancement revoke @s only trip_monogatari:event/class_on_hit
execute if score @s tm.cls_perk_cd matches 1.. run return 0
# Mage T3 Tinh Cầu Phá Hủy: 2 magic splash within 3b (4s CD)
execute if entity @s[tag=tm.cn.mag_as_3] run function trip_monogatari:classes/perk_mage_starburst
# Assassin T3 Ám Sát Khai Cuộc: Speed I (2s) + 2 bonus dmg on nearest foe (4s CD)
execute if entity @s[tag=tm.cn.asn_le_3] run function trip_monogatari:classes/perk_assassin_opening
# Assassin T2 Độc Dược Linh Hoạt: Poison I (3s) on nearest mob (6s CD)
execute if entity @s[tag=tm.cn.asn_vs_2] unless score @s tm.cls_perk_cd matches 1.. run function trip_monogatari:classes/perk_assassin_venom
