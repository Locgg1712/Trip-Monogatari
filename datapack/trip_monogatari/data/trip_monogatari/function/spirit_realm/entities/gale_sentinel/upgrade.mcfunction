# Replace only pre-upgrade models at this anchor. Keep the NPC, name and trial state.
kill @e[type=minecraft:item_display,tag=tm.se_part,tag=tm.se_id.gale_sentinel,tag=!tm.se_flight_v3,distance=..0.1]
function trip_monogatari:spirit_realm/entities/gale_sentinel/parts
function trip_monogatari:spirit_realm/entities/bind
