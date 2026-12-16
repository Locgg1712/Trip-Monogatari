# Wave E: Tide-Style Interactive Fishing V2 Init (Stellarity End-Safe)
scoreboard objectives add tm_fish trigger
scoreboard objectives add tm.fish_total dummy
scoreboard objectives add tm.fish_best_cm dummy
scoreboard objectives add tm.fish_epic dummy
scoreboard objectives add tm.fish_crates dummy
scoreboard objectives add tm.fish_cm dummy
scoreboard objectives add tm.fish_rarity dummy
scoreboard objectives add tm.fish_bar dummy
scoreboard objectives add tm.fish_dir dummy
scoreboard objectives add tm.fish_step dummy
scoreboard objectives add tm.fish_sweet dummy
scoreboard objectives add tm.fish_grace dummy
scoreboard objectives add tm.fish_ui_cd dummy
execute unless score #fishing_v2 tm.cfg matches 0..1 run scoreboard players set #fishing_v2 tm.cfg 1
scoreboard players enable @a tm_fish
