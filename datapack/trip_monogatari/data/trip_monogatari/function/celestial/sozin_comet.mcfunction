function trip_monogatari:celestial/stop
scoreboard players set #active_event tm.cel 4
scoreboard players set #sozin_comet tm.cel 1
scoreboard players set #timer_s tm.cel 240
data merge storage trip_monogatari:celestial {"tm.event.sozin_comet":1b}
title @a title {"text":"☄ SAO CHỔI SOZIN (SOZIN'S COMET)","color":"gold","bold":true}
title @a subtitle {"text":"Hỏa Thuật tăng cường tầm & uy lực (4 phút)!","color":"yellow"}
playsound minecraft:entity.ender_dragon.growl player @a ~ ~ ~ 0.7 0.85
tellraw @a [{"text":"[Thiên Văn] ","color":"gold","bold":true},{"text":"Sao Chổi Sozin rực sáng trên bầu trời! Kỹ năng Hỏa được cường hóa mạnh mẽ trong 240 giây.","color":"yellow"}]
