# Anti-softlock safe trial stage reset (preserves saved checkpoint tm.trial_cp!)
function trip_monogatari:spirit_realm/trials/cleanup_player
execute if score @s tm.sr_trial_id matches 1 run return run function trip_monogatari:spirit_realm/fire/ignis_warden/reset
execute if score @s tm.sr_trial_id matches 2 run return run function trip_monogatari:spirit_realm/water/tideborn_warden/reset
execute if score @s tm.sr_trial_id matches 3 run return run function trip_monogatari:spirit_realm/air/gale_sentinel/reset
execute if score @s tm.sr_trial_id matches 4 run return run function trip_monogatari:spirit_realm/earth/rootwarden/reset
scoreboard players set @s tm.sr_trial_id 0
scoreboard players set @s tm.sr_trial_stage 0
