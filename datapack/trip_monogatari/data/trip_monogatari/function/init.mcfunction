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
execute unless score #initialized tm.misc matches 1 run scoreboard players set #initialized tm.misc 1

scoreboard players enable @a tm_dialog
tellraw @a[tag=tm.admin] [{"text":"[Trip Monogatari] ","color":"gold","bold":true},{"text":"Core + 16 Mắt Ender 3D (26.3) đã tải thành công!","color":"green"}]
