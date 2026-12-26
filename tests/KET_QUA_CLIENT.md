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
