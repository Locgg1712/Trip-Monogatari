advancement revoke @s only trip_monogatari:event/whq_overworld_loot
execute store result score #whq_r tm.misc run random value 1..100
execute if score #whq_r tm.misc matches 1..20 run loot give @s loot trip_monogatari:item/whq/prismatic_smithing_template
execute if score #whq_r tm.misc matches 1..20 run tellraw @s {"text":"✦ Bạn tìm thấy Prismatic Smithing Template trong kho báu!","color":"#E879F9","bold":true}
execute store result score #whq_c tm.misc run random value 1..100
execute if score #whq_c tm.misc matches 1..15 run loot give @s loot trip_monogatari:item/whq/prismatic_core
execute if score #whq_c tm.misc matches 1..15 run tellraw @s {"text":"✦ Bạn thu được Lõi Lăng Kính Tinh Thể (Prismatic Core)!","color":"#E879F9"}
