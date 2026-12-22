# Test nhanh V4 · Creative và lệnh

Dùng [server thử riêng](README.md). Mở [lệnh theo địa điểm](TIM_DUONG.txt) và [phiếu 26 điểm](LUOT_CHOI.csv). Ưu tiên **B01 Mimic → B13 Phù thủy → G01 cổng → G05 Phong → G02 liên kết**. Nếu ổn, quét các điểm còn lại. Không cần xây căn cứ, kiếm đồ hay đánh quái thường.

## Đến thẳng điểm thử

Gõ từng lệnh ở console Paper, thay `test` bằng tên người chơi. Ví dụ với Mimic trong Overworld và cùng tọa độ gốc để tìm.

```text
gamemode creative test
execute in minecraft:overworld positioned 0 80 0 run locate structure trip_monogatari:court_mimic
execute in minecraft:overworld run tp test X 180 Z
```

Thay X và Z bằng kết quả locate. Bật bay và xuống sân. Với hang hoặc Nether, dùng `gamemode spectator test` trước khi TP, tìm khoảng trống rồi trở lại Creative. Nếu không thấy công trình, kiểm tra chiều, gói dữ liệu và thử tìm từ tọa độ khác. Không dùng tọa độ seed cũ. Trước mỗi lần TP tiếp theo nhớ đổi khỏi Survival.

## Boss và bàn tế · B01–B20

1. Bay quanh một vòng xem nền, mô hình và lối vào. Hạ xuống nền cách tâm khoảng 8 khối. Gõ `gamemode survival test` để kích hoạt sân. Với bàn tế, lấy lễ bằng dòng loot trong danh sách rồi thả một món bằng Q vào giữa bệ. Chờ khoảng 3 giây. Riêng nhóm phù thủy có ba con.
2. Đứng quan sát 15 giây không đánh. Nếu boss tự chết hoặc lặp thưởng, ghi tọa độ, tên boss và giờ, quay clip rồi chuyển điểm. Nếu ổn, thử một đòn và né một chiêu. Không cần đánh hết từng trận.
3. Với Mimic và một bàn tế, thử kết liễu để đối chiếu đồ và XP. Chạy hai lệnh đếm trước và sau. Dòng damage dùng được khi chỉ có một boss gần người chơi. Nếu có nhiều con, chọn đúng mục tiêu bằng kiếm. Giữ Survival khi kết liễu.

```text
data get entity test XpTotal
clear test * 0
execute at test run damage @n[tag=tm.dp_boss_core,distance=..20] 10000 minecraft:player_attack by test
```

Giữ số **0** ở lệnh clear để chỉ đếm. Boss có khóa pha có thể cần đánh tiếp. Ra vào sân lần nữa, kiểm tra không nhận thưởng trùng. Chỉ kiểm tra hồi sinh 5 phút ở một sân đang tải hoặc khi nghi có lỗi.

## Sự kiện · G01–G06

- **G01** Nhấp người vẽ bản đồ, xem có nhận đúng bản đồ. Thử cổng. Nếu thiếu mảnh, dùng TP trực tiếp tới Linh Giới và ghi cổng chưa thử xong.
- **G03–G06** Bay tới từng đền, xem tinh linh và hộ vệ, thử nút đi và về. Chuyển Survival nhận thử thách, chạm mục tiêu đầu, xem có phản hồi. Chỉ chạy hết 5 chặng khi cần kiểm tra nhận linh hồn hoặc tái hiện lỗi.
- **G02** Khi đã có linh hồn, đến bệ đúng hệ, giữ trên tay 6 giây. Kiểm tra HUD và Shift + F, thêm A hoặc D cho hai ô còn lại. Nếu chưa có linh hồn, chỉ đánh dấu đã xem bệ.
- **Tiện kiểm tra** Mở `/trigger tm_dialog` trong game, xem tộc, bốn hệ, chữ và cây nghề bằng L. Cấp phụ kiện bằng `loot give test loot trip_monogatari:item/artifact/crystal_heart`, thử Shift-click vào ô cổ rồi mở lại túi.

Mỗi điểm chỉ ghi **ỔN / LỖI / CHƯA THỬ XONG** và một câu nếu lỗi. Nếu chỉ xem mô hình, đừng ghi đã kiểm tra thưởng. Mặc định tất cả chưa chạy.
