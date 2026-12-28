# Nhịp chuyển động 20 TPS, Camera (`mxCamera`) & Âm thanh 4 lớp

## 1. Hợp đồng đồng hồ 20 TPS (Single Combat Clock)

Mọi kỹ năng chiến đấu (melee, thương/cung, boss phase, projectile, raytrace, chain) phải chốt bảng tick trước khi key animation và viết YAML:

| Mốc | Vai trò | Yêu cầu đồng bộ |
|---|---|---|
| `telegraph_start` | Bắt đầu báo hiệu | Tư thế kéo ngược (anticipation), âm báo hiệu và vòng cảnh báo vùng nguy hiểm bắt đầu cùng lúc |
| `release` | Thời điểm rời tay / khai hỏa | Đạn/tia/VFX rời điểm neo **đúng tick vũ khí mở lực**, chuyển sang tọa độ thế giới (world space) |
| `hit_tick` | Tick va chạm / sát thương | Animation chạm đỉnh + `mxDamage`/`mxRaytrace`/`mxChainMissile` + âm trúng đòn + rung camera xảy ra cùng tick |
| `hitstop_ticks` | Khoảng giữ lực (`1–3 tick`) | Đòn nặng giữ pose/freeze nhẹ đồng bộ cả vũ khí lẫn VFX để người chơi "cảm" được trọng lượng |
| `recovery_end` | Hồi về idle | Đưa pivot và trọng tâm về khớp seam với clip `idle` mà không trượt chân hay bật ngược |

**Luật vàng:** Sát thương không được nhảy trước khung hình vũ khí chạm đích, và không được trễ quá 1–2 tick sau khi VFX đã biến mất.

## 2. Kỷ luật rig, vòng lặp & chuyển động phụ

### Giữ tỷ lệ và khớp sạch
- Đặt pivot ngay tâm khớp quay (vai, khuỷu, cổ tay, háng, đầu gối, chuôi cầm vũ khí).
- **Tránh gập/vặn quá mức:** kiểm các khung vươn xa nhất để tay/vũ khí không xuyên ngực, không trượt chuôi, và vũ khí không bị "gãy" khỏi hướng cẳng tay.
- **Chân bám sàn:** với clip tấn công/đứng trên đất, kiểm chân trụ bằng `motion_qa.py --ground`; không để toàn thân trượt trên sàn trừ khi có bước lướt/dash thật.
- **Chuyển động 2 lớp:** tách **động tác chính** (thân, vai, cánh tay, lưỡi vũ khí) khỏi **động tác phụ trễ pha `1–4 tick`** (áo choàng, dải băng, mảnh tinh thể nổi, orbital). Chọn **1 khung hình đỉnh (pause-worthy)** mà nếu dừng video lại vẫn trông như poster.

### Luật vòng lặp mượt (Seamless Loop)
Áp dụng cho `idle`, `hover`, `charge_loop`, `aura`, `orbital`:
- Đặt số tick `N` cho cả chu kỳ (`t = tick / N` trong `[0, 1)`).
- Khớp vị trí, góc xoay **và hướng vận tốc** giữa khung `0` và khung `N` (chỉ xuất `[0, N-1]`).
- Mọi xương quay tròn, dao động hoặc orbital phải hoàn thành **số vòng nguyên** trong đúng `N` tick.
- Kiểm tra riêng `frame(N-1) → frame(0)` trong contact sheet để bắt giật seam.

### Đọc được từ cả 2 góc camera
- Một tư thế nhìn đẹp ở góc chính diện (`front` Blockbench) rất dễ che mất mũi vũ khí hoặc trông gãy góc ở góc nhìn **người thứ nhất (FOV 70)** hoặc **người thứ ba từ sau lưng**. Luôn kiểm cả 2 góc với khung nhân cao `32u`.

## 3. Biên đạo camera cho `mxCamera` / `CinematicEngine`

Khi dựng chuỗi điểm spline `mxCamera`:
- **Tách riêng 3 kênh:** `position` (đường đi), `lookAt` (điểm giữ mắt người xem) và `roll` (độ nghiêng quang học).
- **Mọi cú đẩy máy (push-in) đều phải có lý do:** đẩy vào để lộ vũ khí/khuôn mặt boss/dấu ấn phase, sau đó **tạo 1 đoạn giữ ổn định (`10–25 tick`)** để mắt người chơi kịp đọc dáng. Tránh lia vòng vô nghĩa.
- **Micro-jolt đúng nhịp va chạm:** đặt cú giật biên độ nhỏ đúng `hit_tick` và tắt dần theo hàm mũ trong `3–8 tick`; tránh cắt cảnh cứng giữa lúc camera đang quét tốc độ cao.
- **Đảm bảo góc nhìn sạch:** kiểm tiền cảnh không bị cột/tường hoặc hạt particle trắng che kín mặt boss ở điểm camera tiến gần nhất.

## 4. Layering âm thanh 4 lớp & Kiểm duyệt tắt tiếng

| Lớp | Mục đích | Ví dụ thiết kế OGG / Minecraft sound |
|---|---|---|
| **1. Telegraph** | Báo trước nguy hiểm | Âm tụ lực tần số tăng dần / tiếng tinh thể ngân trước khi chém |
| **2. Whiff / Whoosh** | Chuyển động dù trượt | Tiếng xé gió / lướt nhẹ bám đúng tốc độ vung vũ khí |
| **3. Hit Confirm** | Xác nhận trúng thật | Tiếng va chạm đanh/nặng **khác hẳn** lớp Whiff; chỉ phát khi trúng entity hợp lệ |
| **4. Elemental Tail** | Bản sắc nguyên tố & dư âm | Tiếng rạn băng, xì hơi lửa, rền sấm hoặc chuông thạch anh tắt dần |

**Quy tắc kiểm duyệt tắt tiếng (Silent-Playback Rule):**
- Trước khi chỉnh volume/pitch âm thanh, hãy xem toàn bộ contact strip/clip ở trạng thái **tắt tiếng**. Nếu tắt tiếng mà không hiểu chiêu nào là báo hiệu, lúc nào chạm đích và đâu là dư chấn → phải sửa **animation và VFX trước**, không dùng âm thanh để vá lỗi nhịp.
