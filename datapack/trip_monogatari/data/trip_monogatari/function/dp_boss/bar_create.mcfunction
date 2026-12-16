$bossbar add trip_monogatari:dp_$(uid) {"text":"$(name)","color":"$(tcolor)","bold":true}
$bossbar set trip_monogatari:dp_$(uid) color $(bcolor)
$bossbar set trip_monogatari:dp_$(uid) style notched_10
$bossbar set trip_monogatari:dp_$(uid) max $(max_hp)
$bossbar set trip_monogatari:dp_$(uid) value $(max_hp)
$bossbar set trip_monogatari:dp_$(uid) players @a[distance=..$(range)]
