scoreboard players operation #window tm.misc = @s tm.trial_phase
execute if score #window tm.misc matches 4..5 run scoreboard players add @s tm.sr_trial_prog 1
execute if score #window tm.misc matches 4..5 run playsound minecraft:block.beacon.power_select player @s ~ ~ ~ 0.8 1.35
execute if score #window tm.misc matches 4..5 run tellraw @s [{"text":"[✦ Mặt Hồ Tĩnh Lặng] ","color":"aqua","bold":true},{"text":"Cộng hưởng hoàn hảo (","color":"white"},{"score":{"name":"@s","objective":"tm.sr_trial_prog"},"color":"green"},{"text":"/3)!","color":"white"}]
execute if score #window tm.misc matches 4..5 run scoreboard players set @s tm.trial_phase 0
execute unless score #window tm.misc matches 4..5 run scoreboard players set @s tm.sr_trial_prog 0
execute unless score #window tm.misc matches 4..5 run scoreboard players add @s tm.trial_fails 1
execute unless score #window tm.misc matches 4..5 run playsound minecraft:block.note_block.bass player @s ~ ~ ~ 0.7 0.7
execute unless score #window tm.misc matches 4..5 run tellraw @s [{"text":"[Tideborn Warden] ","color":"red","bold":true},{"text":"Bạn chạm quá vội khi mặt hồ đang xao động! Hãy lắng nghe tiếng chuông tĩnh lặng.","color":"yellow"}]
execute unless score #window tm.misc matches 4..5 run execute if score @s tm.trial_fails matches 2 run function trip_monogatari:spirit_realm/water/tideborn_warden/hint
execute unless score #window tm.misc matches 4..5 run execute if score @s tm.trial_fails matches 4 run function trip_monogatari:spirit_realm/water/tideborn_warden/hint
execute if score @s tm.sr_trial_prog matches 3.. run function trip_monogatari:spirit_realm/water/tideborn_warden/confirm
