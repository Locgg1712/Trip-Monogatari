# Mod Recreation Wave 2 — Init (MC 26.3 Datapack-First)
scoreboard objectives add tm.w2_mob_cd dummy
scoreboard objectives add tm.w2_comp_cd dummy
scoreboard objectives add tm.w2_title_cd dummy
scoreboard objectives add tm.w2_region dummy
scoreboard objectives add tm.w2_press_hint_cd dummy
scoreboard objectives add tm.w2_salvage_cd dummy
scoreboard objectives add tm.w2_m_gravel minecraft.mined:minecraft.gravel
scoreboard objectives add tm.w2_m_magma minecraft.mined:minecraft.magma_block
scoreboard objectives add tm.w2_m_sand minecraft.mined:minecraft.sand
execute unless score #w2_mobs tm.cfg matches 0..1 run scoreboard players set #w2_mobs tm.cfg 1
execute unless score #w2_titles tm.cfg matches 0..1 run scoreboard players set #w2_titles tm.cfg 1
execute unless score #w2_oceans tm.cfg matches 0..1 run scoreboard players set #w2_oceans tm.cfg 1
