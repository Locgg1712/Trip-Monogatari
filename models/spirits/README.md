# Trip Monogatari · Chuyển động nguyên tố và bốn boss V4

Bản thử cho Paper 26.3 và Vanilla Client 26.3 trên nhánh `codex/boss-remaster-v4`. Bản này giữ bảng màu và các đoạn chuyển động gốc trong Blockbench. Cánh, vây và hào quang được ghép từ các khối có đủ sáu mặt. Cánh lửa xếp thành quạt, vây Nymara chia hai tầng, cánh Zephyra có lông thuôn dài và cánh Gale Sentinel có viền giáp vàng. Một số dải lụa và hiệu ứng phụ vẫn dùng mặt phẳng trong suốt.

Xem `preview/details.png` để so góc 0°, 50° và 90° của từng cánh và vành sáng khi tách khỏi thân. Vành sáng của Nymara mở phía trên, còn Ignis Warden và Rootwarden có vòm hở phía dưới.

| Nguyên tố | Linh thể | Hộ vệ |
|---|---|---|
| Hỏa | eternal_flame | ignis_warden |
| Thủy | nymara | tideborn_warden |
| Phong | zephyra | gale_sentinel |
| Thổ | terrava | rootwarden |

## Chuyển động

Mở `models/spirits/` trong Blockbench, chọn Animate và phát `elemental_drift`. Vòng chuyển động dài 4,8 giây. Đầu cánh Phong và Hỏa đổi hướng chậm hơn gốc cánh. Hai tầng vây của Nymara có điểm xoay riêng. Các cụm lá đung đưa nhẹ, còn hào quang vừa nâng hạ vừa nghiêng. Ignis Warden giữ giáp vai cố định và chỉ chuyển động vòm sáng trong đoạn này.

Trong Minecraft, các bộ phận chuyển động nhận tư thế mới mỗi 4 tick khi có người trong phạm vi 48 block. Máy khách nội suy giữa hai tư thế. Lúc đối thoại và trao thưởng, cánh xòe thêm và vòng sáng nâng lên. Các khớp mới tăng số phần hiển thị của cả tám mẫu từ 62 lên 76.

## Bốn boss được chỉnh

Mở các tệp trong `models/bosses/` và phát `v4_signature`. Xem `preview/quartet.png` để so bốn góc và `preview/quartet.gif` để xem động tác. Bản dựng GIF giữ lâu hơn ở tư thế đầu và lúc ra đòn. Nhịp ra đòn trong game vẫn do bộ đếm trận đấu điều khiển.

| ID | Thay đổi |
|---|---|
| blighted_marrow | Lưng và đuôi dài hơn, đuôi có móc và vung qua hai khớp. |
| forsaken | Đầu chúi về phía trước, hai chân lệch nhau, cánh quét ra sau và tay vươn khi tấn công. |
| mega_knight | Búa lớn, găng tay nặng, giáp vai rộng và điểm phát sáng màu than hồng. |
| royal_guard | Thương dài, khiên hoàng gia, mũ có chùm lông và áo choàng xanh. |

Trên thế giới thử, dùng `/function trip_monogatari:dp_boss/spawn/royal_guard` và thay ID cuối để thử từng boss. Nên kết thúc các trận đang diễn ra trước khi đổi gói. Vùng trúng đòn, sát thương và phần thưởng vẫn dùng cấu hình V4 cũ. Phần đuôi dài thêm và vũ khí mới chỉ thay đổi hình ảnh.

## Dùng gói thử

- Xem `preview/flight.gif` để so nhịp cánh và hào quang ở tư thế nghỉ. Ảnh được dựng ngoại tuyến từ mô hình Minecraft cùng vị trí và tỉ lệ trong datapack. Mở các tệp trong `models/spirits/` bằng Blockbench để chỉnh sửa.
- Dừng và sao lưu máy thử Trip Monogatari 26.3 có sẵn các gói nền. Thay đồng thời `world/datapacks/zzzz_trip_monogatari_26_3.zip` và `resourcepacks/boss_v4_unified.zip`. Dùng đúng một bản resource pack hợp nhất. Nếu máy chủ cấp pack, cập nhật URL và mã trong `SHA1.txt`. Gói thử giữ các boss V4 và kèm lại JAR TripMonogatariCore của bản V4. Có thể giữ JAR nếu đang dùng đúng bản này.
- Khởi động lại máy thử. Cả bản 360° cũ cũng cần thay đồng thời hai gói vì tỉ lệ cánh đã thay đổi. Khi có người đến trong vòng 48 block, datapack thay các bộ phận hiển thị cũ ở đúng vị trí nhân vật, giữ lại điểm tương tác và tiến trình. Để quay về bản trước, khôi phục cả thế giới và gói cũ từ bản sao lưu.

## Xem trong game

Trên bãi trống của thế giới thử, dùng `/function trip_monogatari:spirit_realm/entities/nymara/spawn`. Thay `nymara` bằng ID trong bảng để xem mẫu khác. Lệnh `/function trip_monogatari:spirit_realm/entities/nymara/despawn` xóa tất cả nhân vật cùng ID trong vòng 12 block, chỉ dùng trong khu thử riêng.

1. Đứng cách hơn 6 block và đi một vòng. Kiểm tra cánh, vũ khí, phù hiệu và lớp giáp lưng.
2. Đến gần trong khoảng 0,8–6 block ở chế độ ngoài Spectator. Đầu nhìn theo người gần nhất, thân quay tối đa 12° mỗi 4 tick. Bước ra ngoài khoảng này, đầu trở về hướng thân. Khi có nhiều người ở gần, mọi người nhìn thấy cùng một tư thế.
3. Thử đối thoại và nhận phần thưởng. Kiểm tra mắt, tay và phần phát sáng đi theo khớp, kể cả khi hai nhân vật đứng gần nhau.

Đã kiểm tra ngoại tuyến. Mô hình nguyên khối trong Blockbench vượt phạm vi tọa độ của một vật phẩm Java và một số mẫu vượt ngân sách khối cho vật phẩm đơn. Trình dựng chia 8 mẫu thành 76 phần, mỗi phần có tối đa 70 khối và nằm trong giới hạn tọa độ khi xuất. Không xuất trực tiếp toàn bộ nhân vật thành một vật phẩm. Chưa xác nhận chuyển động và việc nâng cấp nhân vật cũ trong phiên chơi thật.

## Dựng lại từ repo

Chạy `python tools/build_four_elements_entities.py` để xuất mô hình và lệnh từ nguồn Blockbench, sau đó chạy `python tools/preview_flight.py` và `python tools/preview_spirits.py` để tạo ảnh trong `out/spirits/`. Sau khi dựng gói bằng `python tools/build_boss_v4.py`, chạy `python tests/check_spirit_models.py` để đối chiếu các tệp trong hai ZIP.

Dùng `python tools/remaster_v3.py` để tạo lại các boss trước khi đóng gói và `python tools/preview_quartet.py` để dựng hình bốn boss. Các tệp cập nhật của boss được đóng vào gói thử V4 riêng.
