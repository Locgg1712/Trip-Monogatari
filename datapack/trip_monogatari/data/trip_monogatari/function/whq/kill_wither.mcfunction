advancement revoke @s only trip_monogatari:event/whq_kill_wither
loot give @s loot trip_monogatari:item/whq/wither_core
execute store result score #whq_wc tm.misc run random value 1..100
execute if score #whq_wc tm.misc matches 1..50 run loot give @s loot trip_monogatari:item/whq/wither_core
tellraw @s {"text":"✦ Hạ gục Wither thu được Lõi Linh Hồn Wither (Wither Core)!","color":"#F97316","bold":true}
execute store result score #whq_wt tm.misc run random value 1..100
execute if score #whq_wt tm.misc matches 1..35 run loot give @s loot trip_monogatari:item/whq/wither_smithing_template
execute if score #whq_wt tm.misc matches 1..35 run tellraw @s {"text":"✦ Hạ gục Wither rơi Wither Smithing Template!","color":"#F97316","bold":true}
