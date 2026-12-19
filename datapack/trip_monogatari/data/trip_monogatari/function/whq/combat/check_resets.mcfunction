# Reset timed combat stacks on death (cooldowns persist across death/relog/dimension!)
execute if score @s tm.whq_deaths matches 1.. run scoreboard players set @s tm.cc_stacks 0
execute if score @s tm.whq_deaths matches 1.. run scoreboard players set @s tm.echo_stk 0
execute if score @s tm.whq_deaths matches 1.. run scoreboard players set @s tm.sfrags 0
execute if score @s tm.whq_deaths matches 1.. run scoreboard players set @s tm.pswd_stk 0
execute if score @s tm.whq_deaths matches 1.. run scoreboard players set @s tm.rap_stk 0
execute if score @s tm.whq_deaths matches 1.. run scoreboard players set @s tm.whq_wither_seen 0
execute if score @s tm.whq_deaths matches 1.. run scoreboard players set @s tm.whq_deaths 0
# Timed stack expiries
execute if score @s tm.cc_stacks matches 1.. if score #now tm.misc >= @s tm.cc_exp run scoreboard players set @s tm.cc_stacks 0
execute if score @s tm.echo_stk matches 1.. if score #now tm.misc >= @s tm.echo_exp run scoreboard players set @s tm.echo_stk 0
execute if score @s tm.sfrags matches 1.. if score #now tm.misc >= @s tm.sfrags_exp run scoreboard players set @s tm.sfrags 0
execute if score @s tm.pswd_stk matches 1.. if score #now tm.misc >= @s tm.pswd_exp run scoreboard players set @s tm.pswd_stk 0
execute if score @s tm.rap_stk matches 1.. if score #now tm.misc >= @s tm.rap_exp run scoreboard players set @s tm.rap_stk 0
# Clear weapon stacks if player no longer carries that weapon (anti-transfer/anti-dupe)
execute if score @s tm.sfrags matches 1.. unless items entity @s container.* *[minecraft:custom_data~{"trip_monogatari:whq_weapon":"soul_reaper"}] run scoreboard players set @s tm.sfrags 0
execute if score @s tm.pswd_stk matches 1.. unless items entity @s container.* *[minecraft:custom_data~{"trip_monogatari:whq_weapon":"prismatic_sword"}] run scoreboard players set @s tm.pswd_stk 0
execute if score @s tm.rap_stk matches 1.. unless items entity @s container.* *[minecraft:custom_data~{"trip_monogatari:whq_weapon":"crystal_rapier"}] run scoreboard players set @s tm.rap_stk 0
