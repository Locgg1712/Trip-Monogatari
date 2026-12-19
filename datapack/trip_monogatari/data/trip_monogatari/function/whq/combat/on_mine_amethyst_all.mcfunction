scoreboard players operation #am_clust tm.misc = @s tm.m_amethyst
scoreboard players set @s tm.m_amethyst 0
scoreboard players operation #am_total tm.misc = #am_clust tm.misc
scoreboard players operation #am_total tm.misc += @s tm.m_ameth_lbud
scoreboard players operation #am_total tm.misc += @s tm.m_ameth_mbud
scoreboard players operation #am_total tm.misc += @s tm.m_ameth_sbud
scoreboard players operation #am_total tm.misc += @s tm.m_ameth_blk
scoreboard players set @s tm.m_ameth_lbud 0
scoreboard players set @s tm.m_ameth_mbud 0
scoreboard players set @s tm.m_ameth_sbud 0
scoreboard players set @s tm.m_ameth_blk 0
execute if score #am_clust tm.misc matches 1.. run function trip_monogatari:whq/combat/on_mine_amethyst
execute if score #am_total tm.misc matches 1.. run function trip_monogatari:whq/combat/on_mine_prism
