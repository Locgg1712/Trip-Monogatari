# Wave D1 — Spirit Realm & Celestial Events Scoreboard Initialization
scoreboard objectives add tm_spirit trigger
scoreboard objectives add tm.sr_frags dummy
scoreboard objectives add tm.sr_f1 dummy
scoreboard objectives add tm.sr_f2 dummy
scoreboard objectives add tm.sr_f3 dummy
scoreboard objectives add tm.sr_gate_open dummy
scoreboard objectives add tm.sr_trial_id dummy
scoreboard objectives add tm.sr_trial_stage dummy
scoreboard objectives add tm.sr_trial_prog dummy
scoreboard objectives add tm.sr_trial_t dummy
scoreboard objectives add tm.sr_trial_cd dummy
scoreboard objectives add tm.sr_ritual_t dummy
scoreboard objectives add tm.sr_ritual_el dummy
scoreboard objectives add tm.sr_cinder_done dummy
scoreboard objectives add tm.sr_nymara_done dummy
scoreboard objectives add tm.sr_zephyra_done dummy
scoreboard objectives add tm.sr_terrava_done dummy
scoreboard objectives add tm.sr_soul_elem dummy
scoreboard objectives add tm.sr_ret_x dummy
scoreboard objectives add tm.sr_ret_y dummy
scoreboard objectives add tm.sr_ret_z dummy
scoreboard objectives add tm.sr_chk_x dummy
scoreboard objectives add tm.sr_chk_y dummy
scoreboard objectives add tm.sr_chk_z dummy
scoreboard objectives add tm.sr_node_id dummy
scoreboard objectives add tm.fs_cycle dummy
scoreboard objectives add tm.fs_step dummy
scoreboard players enable @a tm_spirit
function trip_monogatari:ability/init
function trip_monogatari:celestial/init
