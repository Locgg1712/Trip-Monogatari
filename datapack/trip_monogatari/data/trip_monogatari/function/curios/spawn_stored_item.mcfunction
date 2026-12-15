summon minecraft:item ~ ~0.25 ~ {PickupDelay:0s,Tags:["tm.cur_give"],Item:{id:"minecraft:stone",count:1}}
$data modify entity @n[type=minecraft:item,tag=tm.cur_give,distance=..2] Item set from storage trip_monogatari:curios players."p$(pid)"."$(slot)"
tag @n[type=minecraft:item,tag=tm.cur_give,distance=..2] remove tm.cur_give
$data remove storage trip_monogatari:curios players."p$(pid)"."$(slot)"
