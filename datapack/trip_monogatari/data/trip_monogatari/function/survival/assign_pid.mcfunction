# Assign unique persistent numeric player ID for multiplayer-safe data storage
scoreboard players add #next_pid tm.misc 1
scoreboard players operation @s tm.pid = #next_pid tm.misc
