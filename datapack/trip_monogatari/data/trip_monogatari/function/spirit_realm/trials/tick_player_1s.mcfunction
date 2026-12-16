scoreboard players remove @s tm.sr_trial_t 1
# Periodic readable guardian hazard pulse every 4s in Stage 3 (<= 24 particles, fair dodgeable!)
execute if score @s tm.sr_trial_stage matches 3 if score #tick_4s tm.clock matches 0 run function trip_monogatari:spirit_realm/trials/guardian_pulse
# Subtle rhythm hazard hint in Stage 1
execute if score @s tm.sr_trial_stage matches 1 if score @s tm.sr_trial_id matches 1 if score #tick_2s tm.clock matches 0 run particle minecraft:flame ~ ~0.4 ~ 3.0 0.3 3.0 0.02 18
execute if score @s tm.sr_trial_stage matches 1 if score @s tm.sr_trial_id matches 2 if score #tick_2s tm.clock matches 0 run particle minecraft:splash ~ ~0.5 ~ 3.0 0.4 3.0 0.05 18
execute if score @s tm.sr_trial_stage matches 1 if score @s tm.sr_trial_id matches 3 if score #tick_2s tm.clock matches 0 run particle minecraft:cloud ~ ~0.5 ~ 3.0 0.5 3.0 0.03 14
execute if score @s tm.sr_trial_stage matches 1 if score @s tm.sr_trial_id matches 4 if score #tick_2s tm.clock matches 0 run particle minecraft:block{block_state:"minecraft:deepslate"} ~ ~0.4 ~ 3.0 0.2 3.0 0.04 18
# Timeout safety reset (zero softlock)
execute if score @s tm.sr_trial_t matches ..0 run function trip_monogatari:spirit_realm/trials/reset_current
