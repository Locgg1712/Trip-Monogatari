# Safe stage-local reset for The Trial of Endurance (Thử Thách Kiên Định) (NEVER wipes saved checkpoint!)
function trip_monogatari:spirit_realm/trials/cleanup_player
tellraw @s [{"text":"[Rootwarden] ","color":"#86EFAC","bold":true},{"text":"Đã đặt lại giai đoạn hiện tại một cách an toàn — tiến độ Checkpoint vẫn được giữ nguyên!","color":"yellow"}]
function trip_monogatari:spirit_realm/earth/rootwarden/trial_start
