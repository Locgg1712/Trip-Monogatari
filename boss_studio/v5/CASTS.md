# Hiệu ứng thi triển V5 · 16 boss, 74 chiêu

Mốc tích hợp là `eb60e2c`. Phần chiến đấu giữ quyền chọn chiêu, khóa hướng, xác định vùng trúng, phát âm thanh và tính HP. Phần dựng thêm 74 file Blockbench, 185 bộ phận và 19 atlas cho các đợt 3 và 4. Mỗi chiêu gọi ba hàm `begin`, `tick`, `clear`. Có tối đa 6 bộ phận hiển thị thêm trong một lượt. Một số chiêu dùng chung cách tạo hình và đường chuyển động. Đã dựng riêng hoạt ảnh thân cho 3/74 chiêu. 71 bản nháp còn lại dùng chuyển động V4.

[Tiến độ từng chiêu](TIEN_DO.md) · [Bảng ảnh bản nháp ban đầu](casts.png) · [Kịch bản](CHIEU.md) · [Nguồn model](../../models/vfx)

## 065 · Bóng Tối Vực Thẳm

![Nhật thực và hai vùng trú trong lần quét thứ nhất, hình dựng ngoài game](darkness.jpg)

Forsaken nâng một mặt trời đen lên trên đầu. Hãy đứng gần tâm của một trong hai dấu xanh ở phía trước boss cho đến khi đợt thứ ba đi qua. Hai vùng trú có bán kính 2,2 khối và cách boss lần lượt 6 và 10 khối. Đường viền bát giác nằm trong tiết diện vùng an toàn trên mặt phẳng. Chênh lệch độ cao làm giảm phạm vi trú thực tế.

| Tick | Tín hiệu | Bán kính tính từ boss |
|---|---|---|
| 34 | Tay trái hạ, viền lửa mở ra | 8 khối |
| 46 | Tay phải quét ngang, đá mọc xiên | 11,5 khối |
| 58 | Hai cánh giật xuống, mặt trời vỡ và nền nứt | 14,5 khối |

- [x] [Chuyển động](../../tools/v5_darkness.py) và [mô hình](build_darkness.py) chạy một lượt. Dùng chung tọa độ với lệnh xét trúng. Một người chỉ nhận sát thương tối đa một lần trong cả lượt, mức gốc 11 HP.
- [x] Thử trên Paper ở hướng 90°. Ba đợt có hệ số ngang 16, 23 và 29 tại t34, t46 và t58. Mốc giữa hai dấu xanh giữ ở 8 khối. Sáu bộ phận biến mất sau khi đánh xong và khi hủy sau đợt đầu.
- [ ] Xác minh tầm nhìn trong client và lượng máu mất khi đứng ở tâm, mép và ngoài vùng trú.

## 064 · Vồ Bóng Tối

![Móng chạm đất ở t26, hình dựng ngoài game](pounce.jpg)

| Tick | Chuyển động và cách né |
|---|---|
| 0–14 | Mắt xanh mở trên nền cách 6 khối. Forsaken co chân, nghiêng vai và gập cánh. |
| 16–24 | Boss bật tới khi mắt khép. Chạy khỏi vòng đứt nét trước khi móng chạm đất. |
| 26 | Một lần xét trúng, tâm cao 0,8 khối, bán kính 2,2 khối, tối đa 9 HP. |
| 28–36 | Hai bên đá văng lệch nhịp. Ba vết cào tồn tại sau va chạm và không gây thêm sát thương. |
| 38–56 | Cánh đẩy thân lùi về chỗ cũ. Hồi chiêu 11 giây. |

- [x] [Hoạt ảnh](../../tools/v5_pounce.py) và [hiệu ứng](build_pounce.py) riêng. Chọn `ForsakenShadowPounce` trong `out/boss_v5_dev/models/forsaken_v5.bbmodel`.
- [x] Trên Paper, ép chiêu ở 0° và 90° kể cả sau khi một boss khác dùng biến UID. Ở t20, vùng tương tác tiến 1,5 khối và nhấc cao 1,3125 khối. Tại t26, thân tiến 3,625 khối, móng và điểm đánh ở phía trước. Vùng tương tác trở về khi kết thúc hoặc hủy. Thực thể giữ máu đứng tại chỗ để tránh dịch chuyển vào vật cản.
- [ ] Kiểm tra trong client ở địa hình dốc và khi cận chiến, gồm độ trễ giữa mô hình, vùng tương tác và phản hồi sát thương.

## 063 · Tiếng Thét Sóng Âm

![Forsaken ở tick 20, hình dựng minh họa ngoài game](screech.jpg)

*Hình dựng ngoài game. Sân, ánh sáng và góc máy dùng để xem chuyển động.*

| Tick | Dấu hiệu trong trận |
|---|---|
| 0–14 | Forsaken nghiêng đầu, kéo một vai ra sau và mở hai nhánh bên tai. Các vạch trên nền báo hai mép vùng nguy hiểm. |
| 16–18 | Hàm mở, thân chúi xuống. Một hàm nanh bằng sóng âm tách khỏi miệng và mở rộng tới mốc 6 khối. |
| 20 | Đầu sóng đến mốc 12 khối. Bốn vùng trúng cùng kích hoạt một lần, tối đa 8 HP trước giảm trừ. |
| 22–26 | Vạch báo tắt, đầu sóng và đuôi sóng tan ở phía xa. Không gây thêm sát thương. |
| 28–50 | Hàm khép, hai cánh hạ lệch nhịp rồi thân trở về tư thế ban đầu. |

Để né, chạy ngang ra ngoài hàng vạch trước tick 20. Bốn tâm cách boss 3, 6, 9 và 12 khối, cao 1 khối. Bán kính tương ứng là 1,8 / 2,8 / 3,6 / 4,4 khối. Vạch lấy mẫu tiết diện rộng nhất trên nền bằng. Mép xa có thể tới 16,4 khối. Lệnh đánh không kiểm tra tường chắn.

- [x] [Dựng thân](../../tools/v5_screech.py) và [hiệu ứng](build_screech.py) độc lập. Mở `out/boss_v5_dev/models/forsaken_v5.bbmodel` và chọn `ForsakenSonicScreech`. [File hiệu ứng](../../models/vfx/forsaken/forsakensonicscreech.bbmodel) chạy một lượt dài 36 tick.
- [x] Thử Paper bằng lệnh ép chiêu. Có 6 display khi bắt đầu. Tại t20, vị trí tương đối của đầu sóng là [0, 2, 12]. Kết thúc và hủy giữa chừng đều sạch.
- [x] Thử bộ chọn chiêu V5 trên Forsaken. Khi có lựa chọn khác, trọng số chiêu vừa dùng về 0. Khi chỉ còn chiêu thường vừa dùng, AI chờ hai lần, mỗi lần 12 tick. Với trọng số thử 10, ba lần kiểm tra liên tiếp cho tổng 0, 0, 10. Chiêu cuối vẫn bị chặn nếu vừa dùng.
- [ ] Chơi bằng client vanilla để kiểm tra tầm nhìn ở sát hàm, độ sáng, khả năng né ở mép vùng và số HP thực mất.

## Dựng lại

Tại gốc dự án, dùng Python 3.12 với thư viện trong `.agents/skills/minecraft-rpg-3d-modeling/requirements.txt`.

```sh
python boss_studio/v5/build_cast_props.py
python tools/build_boss_v5_dev.py --local
python tests/check_art_models.py
python tests/check_boss_v5_dev.py
python tests/check_v5_screech.py
python tests/check_v5_pounce.py
python tests/check_v5_directed.py
python tests/validate.py
```

Chạy `python tools/build_boss_v5_dev.py` khi có đủ hai resource pack bên ngoài trong manifest. Trong `out/boss_v5_dev/`, dùng một resource pack `boss_v5_dev_unified.zip` trên client và một datapack lõi `zzzz_trip_monogatari_26_3.zip` trên máy chủ thử có sẵn các gói phụ thuộc Trip. Không bật cùng lúc hai bản lõi V4 và V5. File `boss_v5_dev_local.zip` chỉ có tài nguyên Trip.

## Quy ước biên tập

- [Bảng SHOTS và bộ dựng](build_cast_props.py) ánh xạ ID sang hình, kiểu chuyển động và các điểm đặt. Mỗi điểm có tọa độ trái, trước tính theo khối và độ trễ tính theo tick so với `contact_tick`. Góc nhìn lấy từ boss khi bắt đầu. Kích thước 16 đơn vị Blockbench bằng một khối.
- Ví dụ, hai xu của Mimic ở trái ±2,5 và trước 5 khối tại t22. Hai chuông Forsaken đặt đối xứng, chuông thật rung và sáng. Sáu kiếm của Shogun lao xuống ở hai làn ngoài. Mưa kiếm vẫn dùng đòn lướt tiếp theo trong phần chiến đấu.
- [Trình biên dịch](../../tools/v5_cast_art.py) đọc các xương, xuất item model, giữ UID của boss và lượt thi triển, gửi tư thế trước 2 tick để client nội suy. Đạo cụ nằm tại gốc, dịch chuyển bằng ma trận. Đạo cụ không gây sát thương, không có loot và không thực hiện dịch chuyển người chơi.
- [x] Kiểm tra ngoại tuyến 74 file qua profile Java display, lấy mẫu độ cao ở 20 TPS, đối chiếu 185 đường dẫn item → model → atlas và 222 hàm thật trong ZIP. Đã cố định hạt giống tạo atlas theo tên boss để chạy lại không làm đổi màu ngẫu nhiên.
- [x] Sửa 20 hàm `hit_apply` có tiền tố macro sai, hạt xu của Mimic, màu flash thiên thạch và đăng ký `trip_monogatari:boss_lux_fire`. Loại sát thương riêng dùng hiệu ứng cháy và hệ số cố định. Không thêm vào nhóm bỏ qua giáp.
- [ ] Kiểm tra bằng client vanilla 26.3, đặc biệt hướng xoay, độ sáng trên tuyết và tầm nhìn ở sát boss. Các đòn nhiều nhịp cần so từng vùng gây sát thương với hình ảnh. Chưa nghiệm thu đủ 100 chiêu trong trận.

## Kiểm tra máy chủ Paper 26.3 build 220

Đã chạy trong thế giới thử trống, Java 25, không plugin, dùng bảng loot trống cho các cấu trúc bên ngoài bị thiếu. Không kiểm tra loot hay địa hình trong lượt này. Gói thử ban đầu có 22 hàm không nạp được. Lần khởi động cuối không có hàm bị từ chối. Việc kiểm tra phiên bản Paper và dịch vụ xác thực bên ngoài gặp lỗi kết nối.

Để tái hiện trên máy chủ thử dùng một lần, chạy `python tests/build_v5_cast_probe.py`, chép thêm `art_qa.zip` vào thư mục datapack rồi khởi động lại. Gói này tạo và xóa mục tiêu thử, chỉ dùng khi sân trống. Không phát hành gói này.

```mcfunction
forceload add 0 0
tick freeze
execute positioned 8 90 8 rotated 90 0 run function cast_qa:props
scoreboard players get #passed v5.hits
scoreboard players get #contact v5.hits
scoreboard players get #clean v5.hits
execute positioned 8 90 8 run function cast_qa:hits
scoreboard players get #damage v5.hits
scoreboard players get #once v5.hits
tick unfreeze
```

| Phép thử | Kết quả thực tế |
|---|---|
| Sinh, thử xóa sai lượt, kiểm tra UID và item | 185/185 bộ phận còn đúng |
| Hiện hoặc đã tắt đúng lịch khi chạm | 185/185 bộ phận |
| Xóa đúng lượt | 74/74 chiêu sạch |
| Gọi mỗi hàm gây sát thương hai lần cùng UID và lượt, truyền 3 HP lên bò thử | 20/20 có mất máu, 20/20 chỉ tăng bộ đếm một lần |
| Ép Mimic dùng `mimiccointrap`, hủy rồi thi triển lại quay 90° | 2 xu và 2 marker, đúng góc, dọn sạch khi hủy và khi kết thúc |

Các phép thử hàm trực tiếp không đo sát thương thực của từng chiêu lên người chơi, không xác nhận giao diện hay texture trong client.
