# Hiệu ứng thi triển V5 · 16 boss, 74 chiêu

Mốc tích hợp là `eb60e2c`. Phần chiến đấu giữ quyền chọn chiêu, khóa hướng, xác định vùng trúng, phát âm thanh và tính HP. Phần dựng thêm 74 file Blockbench, 174 bộ phận và 16 atlas cho các đợt 3 và 4. Mỗi chiêu gọi ba hàm `begin`, `tick`, `clear`. Có tối đa 6 bộ phận hiển thị thêm trong một lượt. Một số chiêu dùng chung cách tạo hình và đường chuyển động. 16 boss này vẫn dùng hoạt ảnh thân V4.

[Ảnh từng đạo cụ ở khung tiếp xúc](casts.png) · [Kịch bản](CHIEU.md) · [Nguồn model](../../models/vfx)

## Dựng lại

Tại gốc dự án, dùng Python 3.12 với thư viện trong `.agents/skills/minecraft-rpg-3d-modeling/requirements.txt`.

```sh
python boss_studio/v5/build_cast_props.py
python tools/build_boss_v5_dev.py --local
python tests/check_art_models.py
python tests/check_boss_v5_dev.py
python tests/validate.py
```

Chạy `python tools/build_boss_v5_dev.py` khi có đủ hai resource pack bên ngoài trong manifest. Trong `out/boss_v5_dev/`, dùng một resource pack `boss_v5_dev_unified.zip` trên client và một datapack lõi `zzzz_trip_monogatari_26_3.zip` trên máy chủ thử có sẵn các gói phụ thuộc Trip. Không bật cùng lúc hai bản lõi V4 và V5. File `boss_v5_dev_local.zip` chỉ có tài nguyên Trip.

## Quy ước biên tập

- [Bảng SHOTS và bộ dựng](build_cast_props.py) ánh xạ ID sang hình, kiểu chuyển động và các điểm đặt. Mỗi điểm có tọa độ trái, trước tính theo khối và độ trễ tính theo tick so với `contact_tick`. Góc nhìn lấy từ boss khi bắt đầu. Kích thước 16 đơn vị Blockbench bằng một khối.
- Ví dụ, hai xu của Mimic ở trái ±2,5 và trước 5 khối tại t22. Hai chuông Forsaken đặt đối xứng, chuông thật rung và sáng. Sáu kiếm của Shogun lao xuống ở hai làn ngoài. Mưa kiếm vẫn dùng đòn lướt tiếp theo trong phần chiến đấu.
- [Trình biên dịch](../../tools/v5_cast_art.py) đọc các xương, xuất item model, giữ UID của boss và lượt thi triển, gửi tư thế trước 2 tick để client nội suy. Đạo cụ nằm tại gốc, dịch chuyển bằng ma trận. Đạo cụ không gây sát thương, không có loot và không thực hiện dịch chuyển người chơi.
- [x] Kiểm tra ngoại tuyến 74 file qua profile Java display, lấy mẫu độ cao ở 20 TPS, đối chiếu 174 đường dẫn item → model → atlas và 222 hàm thật trong ZIP. Đã cố định hạt giống tạo atlas theo tên boss để chạy lại không làm đổi màu ngẫu nhiên.
- [x] Sửa 20 hàm `hit_apply` có tiền tố macro sai, hạt xu của Mimic, màu flash thiên thạch và đăng ký `trip_monogatari:boss_lux_fire`. Loại sát thương riêng dùng hiệu ứng cháy và hệ số cố định. Không thêm vào nhóm bỏ qua giáp.
- [ ] Kiểm tra bằng client vanilla 26.3, đặc biệt hướng xoay, độ sáng trên tuyết và tầm nhìn ở sát boss. Các đòn nhiều nhịp cần so từng vùng gây sát thương với hình ảnh. Chưa thay hoạt ảnh thân riêng cho 74 chiêu hoặc nghiệm thu đủ 100 trận thi triển.

## Kiểm tra máy chủ Paper 26.3 build 220

Đã chạy trong thế giới thử trống, Java 25, không plugin, dùng bảng loot trống cho các cấu trúc bên ngoài bị thiếu. Không kiểm tra loot hay địa hình trong lượt này. Gói thử ban đầu có 22 hàm không nạp được. Lần khởi động cuối không có hàm bị từ chối. Việc kiểm tra phiên bản Paper và dịch vụ xác thực bên ngoài gặp lỗi kết nối.

Để tái hiện trên máy chủ thử dùng một lần, chạy `python tests/build_v5_cast_probe.py`, chép thêm `art_qa.zip` vào thư mục datapack rồi khởi động lại. Gói này tạo và xóa mục tiêu thử, chỉ dùng khi sân trống. Không phát hành gói này.

```mcfunction
forceload add 0 0
tick freeze
execute positioned 8 90 8 rotated 90 0 run function cast_qa:props
scoreboard players get #passed v5.hits
scoreboard players get #clean v5.hits
execute positioned 8 90 8 run function cast_qa:hits
scoreboard players get #damage v5.hits
scoreboard players get #once v5.hits
tick unfreeze
```

| Phép thử | Kết quả thực tế |
|---|---|
| Sinh, cập nhật một khung, thử xóa sai lượt, kiểm tra UID và item | 174/174 bộ phận còn đúng |
| Xóa đúng lượt | 74/74 chiêu sạch |
| Gọi mỗi hàm gây sát thương hai lần cùng UID và lượt, truyền 3 HP lên bò thử | 20/20 có mất máu, 20/20 chỉ tăng bộ đếm một lần |
| Ép Mimic dùng `mimiccointrap`, hủy rồi thi triển lại quay 90° | 2 xu và 2 marker, đúng góc, dọn sạch khi hủy và khi kết thúc |

Các phép thử hàm trực tiếp không đo sát thương thực của từng chiêu lên người chơi, không xác nhận giao diện hay texture trong client.
