advancement revoke @s only trip_monogatari:event/whq_kill_warden
execute store result score #whq_w1 tm.misc run random value 1..100
execute if score #whq_w1 tm.misc matches 1..50 run loot give @s loot trip_monogatari:item/whq/echo_core
execute if score #whq_w1 tm.misc matches 1..50 run tellraw @s {"text":"✦ Hạ gục Warden rơi Lõi Cộng Hưởng Echo (Echo Core)!","color":"#22D3EE","bold":true}
execute store result score #whq_w2 tm.misc run random value 1..100
execute if score #whq_w2 tm.misc matches 1..35 run loot give @s loot trip_monogatari:item/whq/echo_smithing_template
execute if score #whq_w2 tm.misc matches 1..35 run tellraw @s {"text":"✦ Hạ gục Warden rơi Echo Smithing Template!","color":"#22D3EE","bold":true}
