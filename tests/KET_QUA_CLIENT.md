# Lượt chơi Minecraft 26.3 trên Paper 220

Clone main 80065bc, seed 1100994573130129320, client test 960 × 600, GUI 2, gói boss_v4_unified. Dùng bản sao world cũ với Core, test_only.zip thay bảng loot ngoài và không có GravesX. Dịch chuyển bằng lệnh, quan sát địa hình ở Spectator, thử chiến đấu ở Survival có Kháng cự V và Sức mạnh II. Không suy rộng sang mọi seed hay toàn bộ 22 boss.

## Kết quả theo phản hồi

- [x] Mimic ở 953.5 67 -584.5 giữ 220 HP qua hai lần đo trước sát thương. Hạ bằng hai lệnh damage player_attack by test. Chưa đo lượng loot hoặc kiểm tra các boss khác tại sân tự nhiên.
- [x] Trong bán kính 60 khối, đếm 0 core khi còn 113 tick. Lúc 05:11:27 và 05:11:39 có 1 core cùng UUID, 220 HP. Chờ đủ bộ đếm 6000 tick, giữ chunk tải, có lưu và khởi động lại giữa lượt. Dòng Test failed trong log là phép if entity tìm được 0 thực thể.
- [ ] Shift+F và S+F bấm nhanh vẫn có thể đổi tay. W+F chưa xác nhận. Ba nút Phong qua menu đều chạy. Lướt trên đường trống từ Z 101.5 đến 108.5. Trước sửa, cấp AIR phát ba ấn. Sau sửa, kiểm tra lần lượt cả bốn hệ không có ấn mới. Đã bỏ phát ấn và yêu cầu ô trống ở bệ, cần chơi lại luồng liên kết bằng linh hồn khi đầy túi. Giữ vật phẩm cũ của người chơi.
- [x] Lượt trước 4b0ef66 ở đền cổ 58.5 84 205.5 đã nhấp Người vẽ bản đồ, nhận bản đồ và mở nhật ký. Lượt mới vẫn thấy dân làng. Chưa kiểm hết NPC khác.
- [x] Lượt trước đặt đủ sáu món bằng chuột, lưu đủ sáu hàng SQLite. Lượt mới mở lại đủ sáu, máu tối đa 24. Chưa xác nhận Shift-click liên tiếp.
- [x] Rút ngắn tiêu đề túi và tab Hành trình. Ảnh 05.09.28 xác nhận tiêu đề túi vừa khung. Cần xem lại tab sau sửa.
- [x] Nhật ký ở lượt trước chỉ hiện bốn hệ. Kiểm tra ZIP mới xác nhận menu chính. Chưa rà từng trang phụ.
- [x] Lượt trước chọn Nhân loại và mở cây nghề bằng L sau khi cấp nút qua lệnh. Lượt mới tm.lineage vẫn là 3.
- [x] Lượt trước một túi trước và sau chết khi keep_inventory tắt, sách đủ năm trang. Chưa thử với GravesX.
- [x] Đã bổ sung kiểm tra trong tests/check_v4_player.py. Gradle test build, kiểm tra ZIP và tests/validate.py đạt.

## Kiểm tra bổ sung trên clone mới

Quan sát trực tiếp bốn sân và đối chiếu thẻ interaction gần hộ vệ. Phong có Gale Sentinel, Hỏa có Ignis Warden, Thủy có Tideborn Warden, Thổ có Rootwarden. Đã xem bàn tế phù thủy từ trên cao. Chưa chơi lại 20 chặng hoặc gọi phù thủy. Client cảnh báo thiếu texture cho 345 model boss và 33 model entity. Mimic và bốn hộ vệ có màu trong ảnh, cần phân loại các model cảnh báo.

Dùng lệnh đặt tm_skill_cfg 11–13 từng hệ, đo số tick hồi còn lại sau khi kích hoạt. Đây là mẫu đo, không phải thời lượng chuẩn. Chưa xác minh sát thương từng chiêu.

| Hệ | Ô 1 | Ô 2 | Ô 3 |
| --- | ---: | ---: | ---: |
| Hỏa | 101 | 261 | 439 |
| Thủy | 184 | 381 | 343 |
| Thổ | 381 | 301 | 181 |
| Phong | 341 | 221 | 260 |

Thủy 1 và 3 giữ hồi chiêu bằng 0 trên nền khô, chạy sau khi đặt nước ngay dưới chân.

## Lượt tiếp theo tại Royal Guard và đền cổ

- [x] B02 ở -422.5 109 -758.5 hiện model và giữ 320 HP qua nhiều lần đo. Boss hạ test. Hồi sinh còn 1 túi và 24 HP tối đa. Chưa hạ boss để đo hồi tại B02.
- [x] F đổi tay. Bỏ gán riêng S+F và W+F. Shift cuộn từ 3 về 1 khi cầm túi. Khi đã cúi (Sneak Toggle) cuộn chọn và bấm F lần lượt ghi nhận hồi chiêu Phong 290, 159 và 169 tick ở ba lần đo. Đã trả Sneak về Hold.
- [ ] Bấm Shift và F đồng thời có thể đổi tay nếu server chưa nhận trạng thái cúi. Hãy giữ Shift trước rồi bấm F. Paper không phân biệt cuộn với phím số chọn ô kề khi cúi. Chưa xác minh mọi thiết bị cuộn nhanh.

## Quét 26 địa điểm trên Paper sau 0fc1231

Đã tới 26/26 điểm tính cả các lượt trên cùng seed. G02 có đủ bốn marker bệ. Chưa xác minh liên kết bằng linh hồn tại đó. Lượt bổ sung dùng console điều khiển nhân vật test đang kết nối. Đọc tọa độ marker ở Spectator, chuyển Survival cách mốc 6–7 khối, đo Health của tm.dp_boss_core. Với bàn tế, dùng loot spawn đúng vật phẩm tại mốc. Đây là kiểm tra kích hoạt, chưa xác nhận hình ảnh, pha, thưởng hoặc hồi của mọi sân.

| Trạng thái | Sân |
| --- | --- |
| Có boss khi tiếp cận hoặc dâng vật phẩm | B01–03, B06–11, B13, B18 |
| Chỉ thấy boss sau khi sửa địa hình trên bản sao | B04 lá thông, B05 tuyết, B12 sculk, B14 tuyết, B15 cỏ biển |
| Chưa thấy boss dù room_guard trả 1 | B16, B19 |
| Có tm.sa_cast nhưng chưa thấy boss khi đo lại | B17, B20 |

Chi tiết tọa độ trong LUOT_CHOI.csv. B04, B05 và B12 có room_guard bằng 0 trước khi dọn. Chỉ thay khối cản trong vùng 3×4×3 quanh marker bằng không khí. Với B14 và B15 chỉ thay tuyết bằng không khí hoặc cỏ biển bằng nước trong vùng 5×6×5. Thử lại trên world chưa chỉnh để xác nhận bản sửa sau này. Không tự xóa khối trên server người chơi. Chưa có bản sửa địa hình trong lượt này.

## Kiểm tra lại độ khó và 20 chặng

Kết quả mới thay thế bốn trường hợp chưa thấy boss. Paper trả Normal ở Overworld nhưng Peaceful tại Nether, End và Linh Giới. Sau khi đặt Normal cho từng chiều trên máy thử, Farseer xuất hiện ngay tại sân (420 HP), Blazing Devil 920 HP, Warped Mosco và Void Worm cùng 760 HP. Đã gặp boss tại 15/20 sân không sửa địa hình và 5/20 sân sau khi dọn khối. Chưa xác nhận trường hợp tự chết trong cấu hình thật của người chơi.

Gọi trực tiếp stage_a_start đến stage_e_start tại sân từng hệ, tài khoản test ở Spectator. Đọc tm.sr_trial_stage từ 1 đến 5 và đếm interaction có tag tm.trial_ent trong 48 khối. Dọn thực thể thử sau từng hệ. Chưa xác nhận tương tác, thắng, nhận linh hồn hoặc liên kết từ lượt này.

| Hệ | A | B | C | D | E |
|---|---:|---:|---:|---:|---:|
| Hỏa |3|5|3|3|3|
| Thủy |3|4|4|3|1|
| Thổ |4|6|5|2|3|
| Phong |3|4|3|2|2|

Trong Nether, Paper báo lỗi đọc carriedBlockState dùng Name. Sau khi đổi thành id, build và nạp lại ZIP, chạy bốn hàm conv_enderman trên thực thể thử. Đọc lại lần lượt shroomlight, sculk, blue_ice và chiseled_sandstone đúng như dự kiến.

## Kiểm tra bản sửa năm sân bị chặn

- Paper 26.3, bản sao sân Grimgar đặt bằng template. Đá tại (110,245,105) chặn kích hoạt. Thay đá bằng lá thông, boss xuất hiện với 680 HP tại (113.5,244,105.5), cách mốc gốc 3 khối. Lá và mốc ở (110.5,244,105.5) vẫn nguyên. Phiên console bị ngắt khi thử Fair Challenger.
- Vanilla GameTest 26.3, chạy tests/check_v4_rituals.py với người chơi mô phỏng. B04 lá thông, B05 tuyết một lớp, B12 cảm biến sculk, B14 tuyết một lớp và B15 cỏ biển đều đạt. Kiểm tra vật cản đá, liên kết model, mốc sau hồi và trừ vật phẩm nghi lễ vẫn đạt. Chưa chạy lại cả năm sân tự nhiên trên world mới bằng client.
- Vị trí thay thế chỉ áp dụng cho sân hộ vệ khi nền vẫn hợp lệ và vật cản thuộc nhóm lá hoặc sculk đã liệt kê. Kiểm tra tối đa 16 điểm cùng cao độ, không dọn khối. Nếu không có chỗ an toàn thì không sinh. Tuyết dày hơn một lớp vẫn chặn.

## Kiểm tra Paper trên world mới · 5 sân và tỷ lệ máu

Paper 220, Normal, cùng seed 1100994573130129320, Core và test_only.zip. Dùng tài khoản test qua giao thức, không chụp hình. TP Spectator đến mốc rồi chuyển Survival, hai bàn tế dùng loot spawn. Hai lần đo cách nhau khoảng 2,5 giây cho cùng UUID ở từng sân. Đọc lại region sau save-all flush xác nhận vật cản vẫn còn.

| Sân | Khối trong vùng kiểm tra | HP hai lần |
|---|---|---|
| Grimgar | 9 lá thông và 2 dương xỉ | 680 → 680 |
| Fair Challenger | 9 lớp tuyết mỏng | 360 → 360 |
| Forsaken | 1 cảm biến và 2 vân sculk | 1024 → 1012 |
| Tremorzilla | 5 lớp tuyết mỏng | 750 → 750 |
| Hullbreaker | 10 khối cỏ biển cao và 1 cỏ biển | 759 → 759 |

Hạ từng boss bằng damage player_attack, có đợi khóa pha. Kiểm tra bộ đếm gần 6000 rồi rút xuống 65 tick. Tại 36–37 tick không còn core, sau hồi đếm đúng 1 core cùng loại trong 45 khối, có dâng lại vật phẩm ở hai bàn tế. Chưa kiểm số lượng thưởng. Không dùng kết quả này để kết luận đã chờ đủ 5 phút.

### Lỗi trần máu

Trước sửa, hàm scaling chia máu cho giới hạn cơ sở thay vì giới hạn thực. Khi đặt cơ sở 2200 và Paper chặn ở 1024, thực thể thử đủ máu còn 759 sau scaling solo. Sau sửa, reload ZIP rồi gọi update_one trên bò thử mang tag tm.tier.world. Với trần 1024, 1024 và 512 được giữ nguyên. Với trần 8192 trên máy thử thứ hai, 1100/2200 thành 825/1650. Gọi Hullbreaker riêng và chạy update_one ngay, xác nhận 1024 trên máy có trần mặc định. Đây là lỗi giảm máu, chưa chứng minh là nguyên nhân mọi ca chết tự động.

### Grimgar — kiểm tra thưởng khi quay lại

Paper 26.3, người chơi test qua giao thức. Sau lần hạ thứ hai tại điểm tự nhiên, clear với số lượng 0 đếm được 2 trophy_grimgar_bugbear. Khi hồi còn 4947 tick, chuyển Survival và dịch chuyển ra 1744 rồi về 1728. Sau 6 giây vẫn 2 cúp và không có core Grimgar trong 25 khối. Chưa thử rời hẳn phạm vi tải chunk ở bước này. Thử riêng loot spawn trên cao 20 lần được tổng 44 vật phẩm, đã dọn tại chỗ. Đây là mẫu nhỏ, chưa xác minh tỉ lệ từng món.
