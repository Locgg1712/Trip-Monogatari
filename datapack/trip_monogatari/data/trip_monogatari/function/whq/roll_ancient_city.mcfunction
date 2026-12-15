advancement revoke @s only trip_monogatari:event/whq_ancient_city_loot
execute store result score #whq_r tm.misc run random value 1..100
execute if score #whq_r tm.misc matches 1..15 run loot give @s loot trip_monogatari:item/whq/echo_smithing_template
execute if score #whq_r tm.misc matches 1..15 run tellraw @s {"text":"✦ Bạn tìm thấy Echo Smithing Template trong rương Thành Cổ!","color":"#22D3EE","bold":true}
execute store result score #whq_c tm.misc run random value 1..100
execute if score #whq_c tm.misc matches 1..22 run loot give @s loot trip_monogatari:item/whq/echo_core
execute if score #whq_c tm.misc matches 1..22 run tellraw @s {"text":"✦ Bạn thu được Lõi Cộng Hưởng Echo (Echo Core) từ Thành Cổ!","color":"#22D3EE"}
