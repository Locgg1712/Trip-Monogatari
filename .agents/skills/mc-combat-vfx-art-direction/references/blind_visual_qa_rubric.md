# Thang chấm mù 2 tiêu chuẩn (Readability vs Art) & Red-Team Critic

## 1. Tách riêng 2 thang đo (không bao giờ cộng gộp)

Một kỹ năng hoặc asset có thể đạt `7/10` về **Readability** nhưng chỉ `3/10` về **Art**. Luôn báo điểm kèm đúng tên thang đo:

### Thang A — Readability (0–10 · Mục tiêu: ≥ 6/10 cho mọi skill)

| Tiêu chí | 0 điểm | 1 điểm | 2 điểm |
|---|---|---|---|
| **Nhận diện 1 giây** | Không rõ là đòn gì / đánh hướng nào | Đọc được ở cự ly gần, mơ hồ từ xa | Đọc rõ ngay từ cự ly chơi ở cả nền sáng lẫn tối |
| **Timing vs Hit sync** | Sát thương lệch hẳn hình ảnh | Lệch nhẹ nhưng chưa rõ cảm giác | Báo hiệu → chạm → sát thương → hồi khớp đúng tick |
| **Pose thân / vũ khí** | Tư thế cứng, lặp, mất trục lực | Có tư thế nhưng chưa nổi đỉnh | Dáng riêng biệt, có 1 khung peak nhìn là hiểu ý đồ |
| **Trung thực VFX / bán kính** | Che kín mục tiêu hoặc vẽ sai tầm đánh | Gần đúng tầm, còn hơi rối | Đúng hướng lực, đúng bán kính hitbox, không nuốt mất mục tiêu |
| **Phản ứng & dư chấn** | Trúng xong biến mất cụt lủn | Có hit cơ bản nhưng mờ nhạt | Đích phản ứng rõ, dư chấn bám bề mặt và tắt tự nhiên |

### Thang B — Art (0–10 · Mục tiêu: ≥ 7/10 cho pack chủ lực)

| Tiêu chí | 0 điểm | 1 điểm | 2 điểm |
|---|---|---|---|
| **Silhouette & phân khối** | Khối hộp/trụ phẳng, nhìn clay bị dính bết | Đọc được vai trò ở góc chính diện | Đẹp và rõ ở `360px` / `16–32px` cả trước, nghiêng, lưng, không cần màu |
| **Giá trị màu & `_e.png`** | Phẳng, bết sáng trắng hoặc nhiễu pixel | Có shading nhưng còn lặp/phát sáng quá tay | Mảng sáng–tối mạch lạc, lõi sáng rõ tách khỏi vỏ, giữ phong cách pixel MC |
| **Độ mượt & Wave Cascade** | Bay cứng đồng bộ / pop 1 frame / giật seam | Easing tạm ổn, còn 1–2 chỗ cứng | Nhịp tự nhiên, có lệch pha wave cascade, secondary motion & loop kín seam |
| **Lực va chạm & tương phản** | Nhạt nhòa trên nền ngày hoặc cháy trắng ban đêm | Rõ trên 1 loại nền | Đẹp và tách bạch cả ban ngày lẫn ban đêm, hitstop/impact có lực |
| **Nhất quán thẩm mỹ MC** | Lệch style (nhồi voxel vụn như scan 3D lỗi) | Phần lớn hợp nhưng lạc 1–2 chi tiết | Giữ trọn kỷ luật stylised của Minecraft RPG, nhìn ra cùng 1 bộ pack |

## 2. Gói bằng chứng bắt buộc trước khi chấm

Không chấm điểm chỉ bằng suy đoán từ code YAML hay file JSON. Phải mở ảnh thật:

1. **Clay / untextured silhouette** (`360px` cho mob/VFX, `16px` & `32px` cho icon item).
2. **Contact strip nhiều mốc** (`bbmodel_contact_sheet` / `contact-sheet`) gồm `telegraph`, `hit-1`, `hit`, `hit+1`, `recovery` (và cặp `N-1 → 0` với clip loop).
3. **Crop 1:1 tại vùng rủi ro nhất:** khớp xoay, điểm cầm tay, mép phát sáng `_e.png`, điểm tiếp đất.
4. **Kết quả đo định lượng:** `bbmodel_validate` (tier + target) và `motion_qa.py` (nếu có rig).

## 3. Giao thức chấm mù 2 lượt & Red-Team Critic

- Khi kiểm tra chất lượng cao, dùng **2 lượt chấm mù độc lập** (subagent mới, chỉ đọc):
  - Chỉ cung cấp: **rubric này + danh sách ảnh + 1 câu mô tả mục tiêu**.
  - **Không cho xem:** code, lịch sử sửa lỗi, điểm vòng trước hay ghi chú tự biện hộ của tác giả.
  - **Lấy điểm thấp hơn** giữa 2 giám khảo. Không làm tròn lên. Không tự chấm ảnh của mình.
- Mẫu prompt chỉ đọc cho **Red-Team Critic**:

```text
Bạn là giám khảo thị giác độc lập, CHỈ ĐỌC (không sửa file, không mở code/ghi chú tác giả).
Nhiệm vụ của bạn là TÌM LỖI khiến một gói Minecraft RPG mất chất lượng — khen chung chung "đẹp rồi" là KHÔNG đạt.

Bằng chứng bạn BẮT BUỘC phải mở xem trước khi kết luận:
1. Ảnh silhouette / clay 360px (hoặc icon 16/32px)
2. Contact strip animation theo các tick chính (bao gồm hit-1, hit, hit+1 và seam loop nếu có)
3. Crop 1:1 vùng rủi ro (khớp nối, chuôi cầm, mép _e.png, điểm chạm sàn)
4. Báo cáo kỹ thuật (validate / motion_qa nếu có)

Định dạng trả lời bắt buộc:
- Điểm Readability (5 tiêu chí × 0–2 = /10) và Điểm Art (5 tiêu chí × 0–2 = /10) — KHÔNG gộp chung.
- Top 1–3 Lỗi Bắt Buộc Sửa (ghi rõ tick/góc nhìn, dấu hiệu thấy trên ảnh, nguyên nhân gốc, cách sửa tối thiểu ở nguồn). Nếu không còn lỗi chặn, vẫn phải nêu 3 điểm chưa hoàn hảo nhỏ nhất và giải thích vì sao không chặn phát hành.
- Silent-Playback Verdict: tắt tiếng có đọc được báo hiệu → va chạm → dư chấn không?
- Over-Correction Check: bản sửa gần nhất có làm tối quá, mất tương phản, khựng nhịp hay che mục tiêu không?
- Ghi rõ phần nào ĐÃ xác nhận từ ảnh, phần nào CHƯA kiểm chứng trên client Minecraft thật.
```

## 4. Xác minh phản hồi giám khảo

- Đối chiếu từng lỗi giám khảo nêu với **ảnh gốc độ phân giải đầy đủ** và số đo rig (`bbmodel_validate` / `motion_qa.py`) trước khi sửa.
- Mỗi vòng chỉ sửa **nhóm lỗi đang tốn điểm nhiều nhất**, chụp lại đúng **cùng góc nhìn và cùng bộ tick** để so sánh trước/sau.
- Với lỗi được phát hiện ở test mới: kiểm lại bằng đúng phép đo đã bắt được nó để chắc chắn không tái phát.
