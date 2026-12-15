advancement revoke @s only trip_monogatari:event/whq_nether_loot
execute store result score #whq_r tm.misc run random value 1..100
execute if score #whq_r tm.misc matches 1..15 run loot give @s loot trip_monogatari:item/whq/wither_smithing_template
execute if score #whq_r tm.misc matches 1..15 run tellraw @s {"text":"✦ Bạn tìm thấy Wither Smithing Template trong rương Địa Ngục!","color":"#F97316","bold":true}
execute store result score #whq_c tm.misc run random value 1..100
execute if score #whq_c tm.misc matches 1..18 run loot give @s loot trip_monogatari:item/whq/wither_core
execute if score #whq_c tm.misc matches 1..18 run tellraw @s {"text":"✦ Bạn thu được Lõi Linh Hồn Wither (Wither Core)!","color":"#F97316"}
