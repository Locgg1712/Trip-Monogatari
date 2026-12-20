# Trip Monogatari · Thử thách nguyên tố 360°

Bản thử cho Paper 26.3 và Vanilla Client 26.3 trên nhánh `codex/boss-remaster-v4`. Mỗi mô hình giữ màu, mặt trước và các đoạn chuyển động gốc trong Blockbench. Cánh và vây nghiêng ra sau, các lớp giáp có độ dày và mỗi nguyên tố có phù hiệu trên lưng. Một số họa tiết mảnh như vòng sáng và dải lụa vẫn dùng mặt phẳng trong suốt.

| Nguyên tố | Linh thể | Hộ vệ |
|---|---|---|
| Hỏa | eternal_flame | ignis_warden |
| Thủy | nymara | tideborn_warden |
| Phong | zephyra | gale_sentinel |
| Thổ | terrava | rootwarden |

## Dùng gói thử

- Xem `preview/spirits-360.gif` để so góc nghiêng và lưng. Ảnh được dựng ngoại tuyến từ mô hình Minecraft cùng vị trí và tỉ lệ trong datapack. Mở các tệp trong `models/spirits/` bằng Blockbench để chỉnh sửa.
- Dừng và sao lưu máy thử Trip Monogatari 26.3 có sẵn các gói nền. Thay đồng thời `world/datapacks/zzzz_trip_monogatari_26_3.zip` và `resourcepacks/boss_v4_unified.zip`. Dùng đúng một bản resource pack hợp nhất. Nếu máy chủ cấp pack, cập nhật URL và mã trong `SHA1.txt`. Gói thử giữ các boss V4 và kèm lại JAR TripMonogatariCore của bản V4. Có thể giữ JAR nếu đang dùng đúng bản này.
- Khởi động lại máy thử. Khi có người đến trong vòng 48 block, datapack thay các bộ phận hiển thị cũ ở đúng vị trí nhân vật, giữ lại điểm tương tác và tiến trình. Để quay về bản trước, khôi phục cả thế giới và gói cũ từ bản sao lưu.

## Xem trong game

Trên bãi trống của thế giới thử, dùng `/function trip_monogatari:spirit_realm/entities/nymara/spawn`. Thay `nymara` bằng ID trong bảng để xem mẫu khác. Lệnh `/function trip_monogatari:spirit_realm/entities/nymara/despawn` xóa tất cả nhân vật cùng ID trong vòng 12 block, chỉ dùng trong khu thử riêng.

1. Đứng cách hơn 6 block và đi một vòng. Kiểm tra cánh, vũ khí, phù hiệu và lớp giáp lưng.
2. Đến gần trong khoảng 0,8–6 block ở chế độ ngoài Spectator. Đầu nhìn theo người gần nhất, thân quay tối đa 12° mỗi 4 tick. Bước ra ngoài khoảng này, đầu trở về hướng thân. Khi có nhiều người ở gần, mọi người nhìn thấy cùng một tư thế.
3. Thử đối thoại và nhận phần thưởng. Kiểm tra mắt, tay và phần phát sáng đi theo khớp, kể cả khi hai nhân vật đứng gần nhau.

Đã kiểm tra ngoại tuyến. Chưa xác nhận chuyển động và việc nâng cấp nhân vật cũ trong phiên chơi thật.

## Dựng lại từ repo

Chạy `python tools/build_four_elements_entities.py` để xuất mô hình và lệnh từ nguồn Blockbench, sau đó chạy `python tools/preview_spirits.py` để tạo ảnh trong `out/spirits/`. Sau khi dựng gói bằng `python tools/build_boss_v4.py`, chạy `python tests/check_spirit_models.py` để đối chiếu các tệp trong hai ZIP.
