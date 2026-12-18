# 1-second active trial timer & stage-specific mechanism heartbeat
scoreboard players remove @s tm.sr_trial_t 1
execute if score @s tm.sr_trial_t matches ..0 run return run function trip_monogatari:spirit_realm/trials/reset_current
execute if score @s tm.sr_trial_id matches 1 if score @s tm.sr_trial_stage matches 1 run return run function trip_monogatari:spirit_realm/fire/ignis_warden/stage_a_tick
execute if score @s tm.sr_trial_id matches 1 if score @s tm.sr_trial_stage matches 2 run return run function trip_monogatari:spirit_realm/fire/ignis_warden/stage_b_tick
execute if score @s tm.sr_trial_id matches 1 if score @s tm.sr_trial_stage matches 3 run return run function trip_monogatari:spirit_realm/fire/ignis_warden/stage_c_tick
execute if score @s tm.sr_trial_id matches 1 if score @s tm.sr_trial_stage matches 4 run return run function trip_monogatari:spirit_realm/fire/ignis_warden/stage_d_tick
execute if score @s tm.sr_trial_id matches 1 if score @s tm.sr_trial_stage matches 5 run return run function trip_monogatari:spirit_realm/fire/ignis_warden/stage_e_tick
execute if score @s tm.sr_trial_id matches 2 if score @s tm.sr_trial_stage matches 1 run return run function trip_monogatari:spirit_realm/water/tideborn_warden/stage_a_tick
execute if score @s tm.sr_trial_id matches 2 if score @s tm.sr_trial_stage matches 2 run return run function trip_monogatari:spirit_realm/water/tideborn_warden/stage_b_tick
execute if score @s tm.sr_trial_id matches 2 if score @s tm.sr_trial_stage matches 3 run return run function trip_monogatari:spirit_realm/water/tideborn_warden/stage_c_tick
execute if score @s tm.sr_trial_id matches 2 if score @s tm.sr_trial_stage matches 4 run return run function trip_monogatari:spirit_realm/water/tideborn_warden/stage_d_tick
execute if score @s tm.sr_trial_id matches 2 if score @s tm.sr_trial_stage matches 5 run return run function trip_monogatari:spirit_realm/water/tideborn_warden/stage_e_tick
execute if score @s tm.sr_trial_id matches 3 if score @s tm.sr_trial_stage matches 1 run return run function trip_monogatari:spirit_realm/air/gale_sentinel/stage_a_tick
execute if score @s tm.sr_trial_id matches 3 if score @s tm.sr_trial_stage matches 2 run return run function trip_monogatari:spirit_realm/air/gale_sentinel/stage_b_tick
execute if score @s tm.sr_trial_id matches 3 if score @s tm.sr_trial_stage matches 3 run return run function trip_monogatari:spirit_realm/air/gale_sentinel/stage_c_tick
execute if score @s tm.sr_trial_id matches 3 if score @s tm.sr_trial_stage matches 4 run return run function trip_monogatari:spirit_realm/air/gale_sentinel/stage_d_tick
execute if score @s tm.sr_trial_id matches 3 if score @s tm.sr_trial_stage matches 5 run return run function trip_monogatari:spirit_realm/air/gale_sentinel/stage_e_tick
execute if score @s tm.sr_trial_id matches 4 if score @s tm.sr_trial_stage matches 1 run return run function trip_monogatari:spirit_realm/earth/rootwarden/stage_a_tick
execute if score @s tm.sr_trial_id matches 4 if score @s tm.sr_trial_stage matches 2 run return run function trip_monogatari:spirit_realm/earth/rootwarden/stage_b_tick
execute if score @s tm.sr_trial_id matches 4 if score @s tm.sr_trial_stage matches 3 run return run function trip_monogatari:spirit_realm/earth/rootwarden/stage_c_tick
execute if score @s tm.sr_trial_id matches 4 if score @s tm.sr_trial_stage matches 4 run return run function trip_monogatari:spirit_realm/earth/rootwarden/stage_d_tick
execute if score @s tm.sr_trial_id matches 4 if score @s tm.sr_trial_stage matches 5 run return run function trip_monogatari:spirit_realm/earth/rootwarden/stage_e_tick
