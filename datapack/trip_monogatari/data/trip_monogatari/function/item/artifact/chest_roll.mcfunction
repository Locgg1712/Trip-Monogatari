advancement revoke @s only trip_monogatari:event/artifact_chest
execute store result score #roll tm.misc run random value 1..100
execute if score #roll tm.misc matches 1..18 run loot give @s loot trip_monogatari:item/artifact/random_artifact
execute if score #roll tm.misc matches 1..18 run playsound minecraft:entity.player.levelup master @s ~ ~ ~ 0.7 1.4
execute if score #roll tm.misc matches 1..18 run tellraw @s [{"text":"✦ [CỔ VẬT] ","color":"gold","bold":true},{"text":"Bạn vừa tìm thấy một Cổ Vật Huyền Thoại trong rương kho báu!","color":"yellow"}]
