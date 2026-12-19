# Trip Monogatari Core Init (MC 26.3)
scoreboard objectives add tm.misc dummy
scoreboard objectives add tm.clock dummy
scoreboard objectives add tm.cfg dummy
scoreboard objectives add tm.dmg dummy
scoreboard objectives add tm.dmg_ap dummy
scoreboard objectives add tm.fld_cd dummy
scoreboard objectives add tm.eyes_count dummy
scoreboard objectives add tm.got_sh_map dummy
scoreboard objectives add tm_dialog trigger
scoreboard objectives add tm_waystone trigger
scoreboard objectives add tm_curios trigger
scoreboard objectives add tm_char trigger
scoreboard objectives add tm_skill trigger
scoreboard objectives add tm_rank trigger
scoreboard objectives add tm_dummy trigger
scoreboard objectives add tm_compass trigger
scoreboard objectives add tm_titles trigger
scoreboard objectives add tm.boss_base_hp dummy
scoreboard objectives add tm.boss_peak dummy
scoreboard objectives add tm.boss_scaled_n dummy
function trip_monogatari:boss_engine/init
function trip_monogatari:dp_boss/init
function trip_monogatari:dragon_addon/init
function trip_monogatari:enchants/init
function trip_monogatari:spirit_realm/init
function trip_monogatari:classes/init
function trip_monogatari:fishing_v2/init
function trip_monogatari:mod_wave1/init
function trip_monogatari:mod_wave2/init
scoreboard objectives add tm.plague dummy
scoreboard objectives add tm.plague_exp dummy
scoreboard objectives add tm.d_h1 dummy
scoreboard objectives add tm.d_h2 dummy
scoreboard objectives add tm.d_h3 dummy
scoreboard objectives add tm.d_h4 dummy
scoreboard objectives add tm.d_h5 dummy
scoreboard objectives add tm.pid dummy
scoreboard objectives add tm.thirst dummy
scoreboard objectives add tm.temp dummy
scoreboard objectives add tm.thirst_drain dummy
scoreboard objectives add tm.deaths deathCount
scoreboard objectives add tm.hud_alert_cd dummy
scoreboard objectives add tm.ws_count dummy
scoreboard objectives add tm.ws_cd dummy
scoreboard objectives add tm.race_id dummy
scoreboard objectives add tm.elem_id dummy
scoreboard objectives add tm.elem_cd_until dummy
scoreboard objectives add tm.elem_cd_sec dummy
scoreboard objectives add tm.cand1 dummy
scoreboard objectives add tm.cand2 dummy
scoreboard objectives add tm.cand3 dummy
scoreboard objectives add tm.awaken_t dummy
scoreboard objectives add tm.cur_head dummy
scoreboard objectives add tm.cur_necklace dummy
scoreboard objectives add tm.cur_ring dummy
scoreboard objectives add tm.cur_belt dummy
scoreboard objectives add tm.cur_hands dummy
scoreboard objectives add tm.cur_boots dummy
scoreboard objectives add tm.ic_stacks dummy
scoreboard objectives add tm.ic_icd dummy
scoreboard objectives add tm.ic_exp dummy
scoreboard objectives add tm.ic_cd dummy
scoreboard objectives add tm.last_hurt dummy
scoreboard objectives add tm.rs_cd dummy
scoreboard objectives add tm.ed_cd dummy
scoreboard objectives add tm.sd_cd dummy
scoreboard objectives add tm.sd_ticks dummy
scoreboard objectives add tm.cc_stacks dummy
scoreboard objectives add tm.cc_exp dummy
scoreboard objectives add tm.pp_cd dummy
scoreboard objectives add tm.echo_stk dummy
scoreboard objectives add tm.echo_cd dummy
scoreboard objectives add tm.shammer_cd dummy
scoreboard objectives add tm.wblade_cd dummy
scoreboard objectives add tm.sfrags dummy
scoreboard objectives add tm.sreap_cd dummy
scoreboard objectives add tm.iaxe_cd dummy
scoreboard objectives add tm.pswd_stk dummy
scoreboard objectives add tm.pswd_cd dummy
scoreboard objectives add tm.geode_cd dummy
scoreboard objectives add tm.pick_cd dummy
scoreboard objectives add tm.m_amethyst minecraft.mined:minecraft.amethyst_cluster
scoreboard objectives add tm.m_ameth_lbud minecraft.mined:minecraft.large_amethyst_bud
scoreboard objectives add tm.m_ameth_mbud minecraft.mined:minecraft.medium_amethyst_bud
scoreboard objectives add tm.m_ameth_sbud minecraft.mined:minecraft.small_amethyst_bud
scoreboard objectives add tm.m_ameth_blk minecraft.mined:minecraft.amethyst_block
scoreboard objectives add tm.m_sculk minecraft.mined:minecraft.sculk
scoreboard objectives add tm.m_sculk_vein minecraft.mined:minecraft.sculk_vein
scoreboard objectives add tm.m_sculk_sensor minecraft.mined:minecraft.sculk_sensor
scoreboard objectives add tm.m_sculk_csensor minecraft.mined:minecraft.calibrated_sculk_sensor
scoreboard objectives add tm.m_sculk_cat minecraft.mined:minecraft.sculk_catalyst
scoreboard objectives add tm.m_sculk_shr minecraft.mined:minecraft.sculk_shrieker
scoreboard objectives add tm.m_hell_ore minecraft.mined:minecraft.ancient_debris
scoreboard objectives add tm.m_quartz_ore minecraft.mined:minecraft.nether_quartz_ore
scoreboard objectives add tm.whq_w dummy
scoreboard objectives add tm.whq_h dummy
scoreboard objectives add tm.whq_q dummy
scoreboard objectives add tm.whq_wither_seen dummy
scoreboard objectives add tm.whq_deaths deathCount
scoreboard objectives add tm.cc_icd dummy
scoreboard objectives add tm.echo_exp dummy
scoreboard objectives add tm.sculk_res dummy
scoreboard objectives add tm.sculk_cd dummy
scoreboard objectives add tm.sfrags_exp dummy
scoreboard objectives add tm.pswd_exp dummy
scoreboard objectives add tm.rap_stk dummy
scoreboard objectives add tm.rap_exp dummy
scoreboard objectives add tm.rap_cd dummy
scoreboard objectives add tm.prism_cd dummy
scoreboard objectives add tm.qmark dummy
scoreboard objectives add tm.qmark_exp dummy
scoreboard objectives add tm.qmark_cd dummy
scoreboard objectives add tm.sol_count dummy
scoreboard objectives add tm.lava_bite dummy
scoreboard objectives add tm.vfx_ttl dummy
scoreboard objectives add tm.lava_window dummy
scoreboard objectives add tm.lava_timer dummy
scoreboard objectives add tm.combo dummy
scoreboard objectives add tm.shield_cd dummy
scoreboard objectives add tm.used_stick minecraft.used:minecraft.warped_fungus_on_a_stick
scoreboard objectives add tm.relic_cd dummy
scoreboard objectives add tm.soul_cd dummy
scoreboard objectives add tm.wp_cd dummy
scoreboard objectives add tm.sa_cd dummy
scoreboard objectives add tm.sol_v_apple dummy
scoreboard objectives add tm.sol_v_baked_potato dummy
scoreboard objectives add tm.sol_v_beetroot_soup dummy
scoreboard objectives add tm.sol_v_bread dummy
scoreboard objectives add tm.sol_v_carrot dummy
scoreboard objectives add tm.sol_v_chorus_fruit dummy
scoreboard objectives add tm.sol_v_cooked_beef dummy
scoreboard objectives add tm.sol_v_cooked_chicken dummy
scoreboard objectives add tm.sol_v_cooked_cod dummy
scoreboard objectives add tm.sol_v_cooked_mutton dummy
scoreboard objectives add tm.sol_v_cooked_porkchop dummy
scoreboard objectives add tm.sol_v_cooked_rabbit dummy
scoreboard objectives add tm.sol_v_cooked_salmon dummy
scoreboard objectives add tm.sol_v_cookie dummy
scoreboard objectives add tm.sol_v_dried_kelp dummy
scoreboard objectives add tm.sol_v_glow_berries dummy
scoreboard objectives add tm.sol_v_golden_apple dummy
scoreboard objectives add tm.sol_v_golden_carrot dummy
scoreboard objectives add tm.sol_v_honey_bottle dummy
scoreboard objectives add tm.sol_v_melon_slice dummy
scoreboard objectives add tm.sol_v_mushroom_stew dummy
scoreboard objectives add tm.sol_v_pumpkin_pie dummy
scoreboard objectives add tm.sol_v_rabbit_stew dummy
scoreboard objectives add tm.sol_v_sweet_berries dummy
scoreboard objectives add tm.sol_f_brown_trout dummy
scoreboard objectives add tm.sol_f_rainbow_trout dummy
scoreboard objectives add tm.sol_f_smallmouth_bass dummy
scoreboard objectives add tm.sol_f_catfish dummy
scoreboard objectives add tm.sol_f_arapaima dummy
scoreboard objectives add tm.sol_f_piranha dummy
scoreboard objectives add tm.sol_f_gar dummy
scoreboard objectives add tm.sol_f_tuna dummy
scoreboard objectives add tm.sol_f_atlantic_halibut dummy
scoreboard objectives add tm.sol_f_pink_salmon dummy
scoreboard objectives add tm.sol_f_blazefish dummy
scoreboard objectives add tm.sol_f_searing_cod dummy
scoreboard objectives add tm.sol_f_glowdine dummy
scoreboard objectives add tm.sol_f_magmacubefish dummy
scoreboard objectives add tm.sol_f_obsidianfish dummy
scoreboard objectives add tm.sol_f_soulsucker dummy
scoreboard objectives add tm.eye_old_eye dummy
scoreboard objectives add tm.eye_rogue_eye dummy
scoreboard objectives add tm.eye_cold_eye dummy
scoreboard objectives add tm.eye_lost_eye dummy
scoreboard objectives add tm.eye_black_eye dummy
scoreboard objectives add tm.eye_guardian_eye dummy
scoreboard objectives add tm.eye_magical_eye dummy
scoreboard objectives add tm.eye_witch_eye dummy
scoreboard objectives add tm.eye_undead_eye dummy
scoreboard objectives add tm.eye_nether_eye dummy
scoreboard objectives add tm.eye_cursed_eye dummy
scoreboard objectives add tm.eye_wither_eye dummy
scoreboard objectives add tm.eye_corrupted_eye dummy
scoreboard objectives add tm.eye_cryptic_eye dummy
scoreboard objectives add tm.eye_evil_eye dummy
scoreboard objectives add tm.eye_exotic_eye dummy

execute unless score #fast_leaf_decay tm.cfg matches 0..1 run scoreboard players set #fast_leaf_decay tm.cfg 1
execute unless score #end_remastered tm.cfg matches 0..1 run scoreboard players set #end_remastered tm.cfg 1
execute unless score #sol_carrot tm.cfg matches 0..1 run scoreboard players set #sol_carrot tm.cfg 1
execute unless score #thirst_temp tm.cfg matches 0..1 run scoreboard players set #thirst_temp tm.cfg 1
execute unless score #waystones tm.cfg matches 0..1 run scoreboard players set #waystones tm.cfg 1
execute unless score #curios_dp tm.cfg matches 0..1 run scoreboard players set #curios_dp tm.cfg 0
execute unless score #initialized tm.misc matches 1 run scoreboard players set #initialized tm.misc 1

scoreboard players enable @a tm_dialog
scoreboard players enable @a tm_waystone
scoreboard players enable @a tm_curios
scoreboard players enable @a tm_char
scoreboard players enable @a tm_skill
scoreboard players enable @a tm_rank
scoreboard players enable @a tm_dummy
scoreboard players enable @a tm_compass
scoreboard players enable @a tm_titles
tellraw @a[tag=tm.admin] [{"text":"[Trip Monogatari] ","color":"gold","bold":true},{"text":"Core + 16 Mắt Ender 3D (26.3) đã tải thành công!","color":"green"}]
