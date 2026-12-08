execute unless score @s tm.eye_corrupted_eye matches 1 run scoreboard players set @s tm.eye_corrupted_eye 1
execute unless score #global tm.eye_corrupted_eye matches 1 run scoreboard players set #global tm.eye_corrupted_eye 1
playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.8 1.25
function trip_monogatari:end_remastered/recount_eyes
