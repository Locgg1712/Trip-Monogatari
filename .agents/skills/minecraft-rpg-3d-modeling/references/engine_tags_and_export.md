# Xương và hiệu ứng theo engine

Giữ cây xương nguồn có tên duy nhất. Lưu bảng ánh xạ gồm tên gốc, UUID, tên engine, cha, pivot và chức năng. Kiểm tài liệu và bản plugin thực tế trước khi đổi tên. Một số tên là quy ước dự án, không tự sinh tính năng.

| Vai trò | Tên có thể gặp | Cách kiểm |
|---|---|---|
| Theo dõi đầu | h_head, hi_head | Xoay camera và thân theo hướng ngược nhau |
| Mốc cưỡi | p_saddle, seat | Kiểm vị trí đứng, chuyển hướng và xuống thú |
| Hitbox | b_body, ob_tail, hit_head | Hiện hộp va chạm rồi thử đánh từng vùng |
| Nhãn | tag_name, mtag_name | Kiểm chiều cao ở pose thường và cúi |
| Tay trái, phải | li, ri, hand_l, hand_r | Thử đổi trang bị và vung hai tay |
| Locator | vfx_mouth, vfx_tip | Lấy pose và thử điểm sinh ở tick chạm đích |
| Vùng sáng | glow_core | Kiểm vật liệu engine, không mặc định hiệu lực từ tên |

## Chuyển Bedrock hoặc GeckoLib

1. Đọc geometry, file animation và texture được phép dùng. Chốt đúng identifier nếu có nhiều đối tượng. Chọn plugin hoặc codec tương ứng và giữ bản nhập nguyên trạng.
2. Đối chiếu X bằng một chi tiết bất đối xứng. Trong quy ước của exporter Python, từ Bedrock về không gian mẫu dùng from.x = −(origin.x + size.x) và to.x = −origin.x. Pivot đổi dấu X. Không áp lần nữa khi codec đã đổi. Kiểm thêm mặt trên, dưới và hướng UV bằng một dải màu có hướng.
3. Ánh xạ parent thành cây nhóm, giữ pivot, rotation, inflate và thứ tự. Blockbench 4 có thể lưu thông tin nhóm trong outliner, bản 5 có thể tách groups và outliner theo UUID. Đổi tên phải cập nhật animator, điểm neo và cấu hình sử dụng tên cũ.
4. Dùng công cụ native cho Molang, controller, box UV, mesh, nhiều atlas, UV xoay hoặc trường không được mô phỏng. Không thay biểu thức động bằng số 0. Nếu bake cần ghi rõ giá trị biến, bước lấy mẫu và tính năng bị mất.
5. Export geometry và animation từ cùng revision. Nhập lại bản xuất, đối chiếu tư thế nghỉ, khung cực đại và cuối clip. Kiểm trong engine trước khi tuyên bố hỗ trợ.
