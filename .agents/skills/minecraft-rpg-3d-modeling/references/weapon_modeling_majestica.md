# Dựng vũ khí có chiều sâu

## Mốc hình dáng

Chọn trục cán trước. Với ảnh chéo đo hướng từ cuối chuôi đến mũi thật, tránh mặc định 45°. Biểu diễn mốc bằng tỷ lệ chiều dài từ 0 đến 1. Chọn chiều dài theo kích thước người cầm, chuyển thành tọa độ và kiểm khoảng hở. Độ dày phải được xác nhận từ ảnh cạnh hoặc ghi là ước lượng.

| Loại | Bắt đầu với | Cách thử hình |
|---|---|---|
| Kiếm lớn | Trọng tâm ở chắn tay, sống dày, thân vát, cạnh mảnh | Quay ngang, kiểm mũi và bề dày giữa lưỡi |
| Katana | Mảng cong bằng UV hoặc đoạn nối lệch nhỏ | Kiểm cả hai cạnh, tránh bẻ góc vượt profile |
| Thương | Cổ nối, mũi và đối trọng, hai vùng cầm nếu cần | Tay chính đặt ở vùng grip duy nhất để auto-grip không lấy trung bình hai tay |
| Rìu hoặc liềm | Mặt cắt hình nêm, khấc trong, cạnh ngoài có alpha | Nhìn từ xa để giữ khoảng trống giữa cán và lưỡi |
| Trượng | Càng ôm tinh thể, tách vật liệu lõi | Kiểm vùng giữa các càng, chỉ đánh dấu phần bay có chủ đích |
| Búa | Đầu nặng và cán đủ dày | Xem trước tay, tỷ lệ và độ che ở góc thứ nhất |

Lưỡi dài có thể thử sống 1–1.4u, thân 0.4–0.8u, cạnh 0–0.25u. Thu hẹp dần ở đầu bằng hình thoi xoay hoặc mặt cắt alpha. Với plane chỉ bật hai mặt đối diện. Tránh hai mặt đồng phẳng chồng nhau vì dễ nhấp nháy. Gối khối ở cổ nối khoảng 0.3–0.6u rồi kiểm ở cạnh và góc chéo.

## Cán và Display

Bản xuất mẫu nhận cán hướng +Y, đặt tên `grip`, `handle` hoặc `wrap` thành từ riêng. Khi dùng --strict-rig khoảng phủ theo Y từ 4u trở lên. Tên chỉ để nhận diện, cần kiểm vị trí ngón tay thật. Với vũ khí ngắn, nằm ngang hoặc hai tay, chỉnh riêng bằng Blockbench nếu không hợp quy ước này.

Preset xuất gồm sword, greatsword, katana, axe, scythe, staff, spear_melee và spear_ranged. Thử `--auto-grip` trên bản sao. Công cụ ước lượng vị trí từ tâm vùng cầm sau biến đổi. Slot được tác giả đặt sẵn có ưu tiên cao hơn preset. Với item đã có GUI, chỉnh bằng tay nếu ảnh sát mép. `delivery.py` tự căn khi thiếu slot GUI.

Dấu sáng nên nằm trên phần tách riêng. Ưu tiên khai báo light_emission rõ ràng từ 0 tới 15. Khi thiếu, bộ xuất Python suy đoán từ tên glow, eye, core, emissive hoặc nhóm glow_. Kiểm lại để tránh sáng cả chuôi. Có thể dùng --no-emissive khi gọi export-java.

## Kiểm nhanh

```bash
python scripts/bbmodel_studio.py render blade.bbmodel --view iso --clay --out qa/form.png
python scripts/bbmodel_studio.py contact-sheet blade.bbmodel --out qa/views.png
python scripts/bbmodel_studio.py export-java blade.bbmodel --preset sword --texture reef:item/blade --auto-grip --out qa/blade.json
python scripts/bbmodel_studio.py display-sheet qa/blade.json --texture-png blade.png --preset sword --out qa/display.png
```

Đây là lệnh dùng khi có bản nguồn và PNG tương ứng. Khi xuất bằng bbmodel_export_java_block, thay bước export-java bằng tệp MCP xuất. Không ghi đè bản đã duyệt.
