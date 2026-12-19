advancement revoke @s only trip_monogatari:event/wave1_totem_void
execute store result score #py tm.misc run data get entity @s Pos[1] 1
execute if predicate trip_monogatari:dim/is_end if score #py tm.misc matches ..-1 run tp @s ~ 76 ~
execute if predicate trip_monogatari:dim/is_end if score #py tm.misc matches ..-1 run effect give @s minecraft:slow_falling 20 0 true
execute if predicate trip_monogatari:dim/is_end if score #py tm.misc matches ..-1 run particle minecraft:portal ~ ~1 ~ 1.0 1.0 1.0 0.2 35 force
execute if predicate trip_monogatari:dim/is_end if score #py tm.misc matches ..-1 run playsound minecraft:item.chorus_fruit.teleport player @a[distance=..24] ~ ~ ~ 1.0 1.0
execute if predicate trip_monogatari:dim/is_end if score #py tm.misc matches ..-1 run title @s actionbar [{"text":"✦ Bùa Hư Không: ","color":"#C084FC","bold":true},{"text":"Đã kéo bạn khỏi Vực Thẳm The End!","color":"light_purple"}]
