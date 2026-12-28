# Bảng kiểm chất lượng nhìn thấy trong game

Dùng cùng tỷ lệ, hướng, ánh sáng và thời điểm để so ảnh nguồn, bản dựng và bản xuất. Đặt cạnh nhau, giữ tỷ lệ khung, thêm lề nếu cần. Ảnh thiếu mặt sau hoặc có phối cảnh không cho biết chính xác độ dày. Ghi rõ phần tự thiết kế.

| Lượt | Nhìn vào đâu | Dấu hiệu phải sửa | Sửa ở nguồn |
|---|---|---|---|
| 1 · Hình khối | Trước, nghiêng, lưng và 3/4, tắt texture | Mất mũi nhọn, vai lẫn cổ, cạnh biến mất | Đổi khối lớn, tỷ lệ, độ dày và khoảng trống |
| 2 · Kích thước chơi | Xem icon 16 và 32 px, nhân vật ở gần và xa | Không nhận ra loại item hoặc hướng đánh | Gộp cụm pixel nhỏ, tách mảng sáng tối và nhấn một điểm |
| 3 · Vật liệu | Atlas thật, mặt đối diện, ánh sáng ngày và tối | Vân lặp, gương sai, vạch sáng lệch một pixel, sọc nhấp nháy | Sửa UV và hướng vân, loại mặt trùng mặt phẳng, kiểm mips |
| 4 · Điểm nối | Cổ, khớp, tay, chuôi, đuôi, cánh khi xoay | Hở khớp, trôi vũ khí hoặc chìm chân | Dời pivot, kiểm parent, điểm neo và độ chồng khối |
| 5 · Display | Cả hai tay, FOV 70 và FOV thực tế, GUI, ground, fixed | Che tâm, mất đầu kiếm, trượt tay, icon tràn | Chỉnh scale và rotation từng slot trước, sau đó chỉnh translation |
| 6 · Chuyển động | Tick báo hiệu, hit−1, hit, hit+1, hồi, nối vòng | Đòn trúng trước khi thấy, Catmull-Rom vượt biên hoặc khựng | Sửa mốc thời gian, chèn hold, kiểm lại trong engine |
| 7 · VFX | Nền tối/sáng, mục tiêu đứng yên và đang đi | Mất hướng lực, phủ kín mục tiêu, vòng báo sai bán kính | Giảm diện tích trắng, chỉnh alpha, độ dày, điểm neo, thời lượng |
| 8 · Bản chạy | Cài sạch và ghép vào pack có sẵn trên bản sao | Texture tím đen, nhầm ID, âm câm, tụt FPS, entity sót | Kiểm log, namespace, nhánh model, OGG, chi phí mỗi lần tung chiêu |

## Ghi nhận

Mỗi hàng dùng trạng thái **đạt**, **cần sửa**, **chưa thử** hoặc **không áp dụng**. Ghi bằng chứng đi kèm, ví dụ tên ảnh, clip, tick, số revision hay dòng log. Bỏ qua mục không liên quan. Không tính điểm cao để bù cho lỗi hiển thị, tách khớp hoặc mất dữ liệu.

- Hình mẫu cần nhận ra ngay cả khi bỏ ánh sáng. Kiểm lại chi tiết gần và xa sau khi đổi texture. Dùng 60/30/10 như một cách thử phân bổ diện tích màu, không phải định mức.
- Ước lượng độ rối bằng cách tắt từng nhóm phụ. Nếu hình và chức năng không đổi ở cự ly chơi thì cân nhắc vẽ vào texture. Đừng xóa mặt sẽ lộ trong animation.
- `CLEAR` dưới 12% vùng tâm là quy ước mô phỏng. Cần nhìn cả viền màn và vị trí tay. `HIDDEN` nghĩa là không có pixel vũ khí nhìn thấy. Góc nhìn người thứ ba dùng hình nhân cao 32u. Ảnh không thay thế client thực.
- `mc_lint.py` kiểm định lượng và hộp bao ở tư thế nghỉ. Không suy ra khớp tốt chỉ từ hai hộp giao nhau. `motion_qa.py` lấy mẫu tick cho rig số, chưa mô phỏng Molang, controller hoặc nội suy chuyên biệt. Kiểm VFX cố ý tách rời bằng render ở các mốc thật.
- Với asset đã xuất, mở tệp vừa xuất hoặc ảnh từ nó. Kiểm tra lại khi thay bất kỳ tệp nguồn nào. Nếu không có ảnh thực tế, ghi “chưa xem” tại ô tương ứng.

### Mẫu biên bản

| Asset và revision | Đích, phiên bản | Mục kiểm | Kết quả | Bằng chứng | Việc còn lại |
|---|---|---|---|---|---|
| Mẫu r01 | Java 1.21.4 | Tâm ngắm | Đạt trong mô phỏng | renders/display.png | Thử client và tay trái |
| Mẫu r01 | Plugin đích | Hủy giữa đòn | Chưa thử | Chưa có log | Thử lại trên server riêng |

## Cổng chấm mù 2 thang (Readability vs Art) & Red-Team Critic

Dùng kèm [thang điểm & giao thức chấm mù](../../mc-combat-vfx-art-direction/references/blind_visual_qa_rubric.md) khi nghiệm thu VFX, vũ khí chủ lực hoặc boss:

- **Tách riêng 2 thang đo:** luôn báo riêng **Readability (0–10)** và **Art (0–10)**, không cộng gộp.
- **Bộ ảnh tối thiểu:** silhouette/clay ở `360px` (hoặc icon `16/32px`), contact strip nhiều tick (`telegraph`, `hit-1`, `hit`, `hit+1`, `recovery`, và cặp `N-1 → 0` cho clip loop), crop 1:1 vùng khớp/`_e.png`.
- **VFX & nhịp chuyển động:** kiểm lỗi **Wave Cascade** (mảnh bay cứng đồng bộ), **Progressive Peel** (domain/vòng chém pop 1 frame), tương phản nền tối/sáng và **kiểm duyệt tắt tiếng (Silent-Playback Verdict)**.
- **Chấm mù chỉ đọc:** khi cần kết luận khách quan, dùng 2 lượt chấm độc lập không xem code/ghi chú tác giả, **lấy điểm thấp hơn**, và kèm **Over-Correction Check** (xem bản sửa có làm tối chết, khựng nhịp hay mất tương phản không).
