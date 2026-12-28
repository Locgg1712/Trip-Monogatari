---
name: mc-combat-vfx-art-direction
description: V3 · Định hướng thẩm mỹ, thiết kế VFX theo nguyên tố, nhịp animation chiến đấu, biên đạo camera (mxCamera), âm thanh và cổng chấm mù Readability vs Art cho Minecraft RPG (Blockbench, BetterModel, MythicMobs, MythicExpansion, ItemsAdder — không dùng Blender).
---

# Minecraft RPG · Combat VFX & Art Direction

Skill này chắt lọc các nguyên tắc thẩm mỹ, chuyển động, thiết kế VFX, biên đạo camera và cổng QA mù cho **Minecraft RPG thuần** (`Blockbench .bbmodel`, `bbmodel-mcp`, `BetterModel`, `ItemsAdder`, `MythicMobs`, `MythicExpansion`). Không dùng Blender/Cycles — mọi quy chuẩn đều dịch thẳng sang đơn vị Blockbench (`16u = 1 block`), pixel-art shading + emissive `_e.png`, đồng hồ **20 TPS** và particle/camera runtime của server.

## Khi nào dùng

- Thiết kế hoặc nâng cấp ngoại hình VFX theo nguyên tố (lửa, sét, băng, nước/tinh thể, hư không/amethyst).
- Đánh bóng animation chiến đấu của boss, mob, vũ khí cầm tay hoặc clip lặp idle/aura.
- Biên đạo góc quay `mxCamera` / `CinematicEngine` và layering âm thanh 4 lớp cho chiêu thức.
- Chấm lỗi thị giác độc lập (**Readability** tách riêng **Art**) trước khi đóng gói hoặc phát hành pack.

Dùng kèm:
- [`minecraft-rpg-3d-modeling`](../minecraft-rpg-3d-modeling/SKILL.md) khi cần dựng/sửa hình học, UV, rig `.bbmodel`.
- [`mc-classpack-recreation`](../mc-classpack-recreation/SKILL.md) khi cần xuất ItemsAdder/resource pack và gắn mechanic MythicMobs/MythicExpansion.

## Quy trình 4 bước

### 1. Khóa dáng & bản sắc trước khi đánh bóng

- Viết **1 câu đọc nhanh trong 1 giây** ở cự ly chơi (VD: *"Lưỡi băng mảnh có lõi xanh đen, vệt cắt hình lưỡi liềm xé chéo và mảnh băng văng ra theo pháp tuyến tường"*).
- Kiểm hình khối khi **chưa sơn texture (clay pass)** ở kích thước nhỏ (`360px` cho mob/VFX, `16px` & `32px` cho icon vũ khí). Nếu không nhận ra vai trò/hướng lực mà không cần màu, phải sửa khối lớn, độ dày hoặc khoảng hở trước.
- **Bảo vệ phong cách stylised voxel của MC:** ưu tiên đường bao mạnh và mảng sáng–tối rõ thay vì nhồi cube vụn gây nhiễu (rối silhouette, vỡ pixel khi nhìn xa).
- Dùng đúng điểm cầm/pivot thật; tách tư thế cầm trong rig khỏi model item Display.

### 2. Thiết kế VFX theo nguyên tố & chống cảm giác "robot"

Đọc [công thức VFX theo nguyên tố](references/elemental_vfx_recipes.md) trước khi dựng `.bbmodel` VFX hoặc chọn particle:

- Tách rõ 4 thành phần: **lõi sáng (core)**, **vỏ/hình bao (shell/corona)**, **đuôi trễ theo quán tính (trail/wake)** và **dư chấn bám bề mặt (surface aftermath)**.
- **Chống bay cứng kiểu robot:** áp dụng **Wave Cascade** (cho các mảnh/xương phóng lệch pha `1–3 tick`) và **Progressive Peel / Unfold** (cho vòng domain, nhát chém, trụ tinh thể bung dần trong `4–10 tick`, không bật/tắt 1 frame).
- **Chống lóa trắng & mù chi tiết:** giữ khoảng tách giá trị giữa lõi `_e.png` và vỏ tối; thử trên cả **nền tối (ban đêm/obsidian)** lẫn **nền sáng (ban ngày/tuyết)**.
- Thiết kế kèm **chế độ giảm hiệu ứng** (giữ nguyên quỹ đạo chính và điểm chạm, cắt nhánh phụ/tia lửa/rung màn hình).

### 3. Đồng bộ nhịp chiến đấu 20 TPS, loop & camera/âm thanh

Đọc [nhịp chuyển động, camera & âm thanh](references/combat_motion_camera_audio.md):

- Khai báo chung một bảng mốc tick cho cả animation BetterModel, sát thương/va chạm (`mxDamage`, `mxRaytrace`, `mxChainMissile`, `mxProjectile`) và âm thanh: `telegraph_start → release → hit_tick → hitstop_ticks → recovery_end`.
- Thiết kế tối thiểu **1 khung hình đỉnh (pause-worthy peak)** cho mỗi chiêu thức.
- Với clip lặp (`idle`, `aura`, `spin`, `orbital`): khớp seam `t = 0` và `t = T` (vị trí, góc, vận tốc), dùng số vòng quay nguyên; tách động tác chính khỏi **chuyển động phụ trễ pha** (áo choàng, dải lụa, mảnh bay quanh).
- Với `mxCamera` / `CinematicEngine`: tách vị trí camera, điểm nhìn (`lookAt`) và độ nghiêng (`roll`); mọi cú đẩy máy phải có lý do rồi **giữ ổn định** để mắt đọc dáng; đặt micro-jolt đúng `hit_tick` rồi tắt dần.
- Dựng **4 lớp âm thanh** (Telegraph, Whiff/Whoosh, Hit Confirm tách biệt hẳn Whiff, Elemental Tail), nhưng bắt buộc qua bước **kiểm duyệt tắt tiếng** trước.

### 4. Cổng chấm mù 2 thang đo (Readability vs Art) & Red-Team Critic

Đọc [thang điểm & giao thức chấm mù](references/blind_visual_qa_rubric.md) trước khi chốt bàn giao:

- **Không gộp điểm:** luôn báo riêng **Readability (0–10)** và **Art (0–10)**. Một skill có thể đạt `7/10` Readability nhưng chỉ `3/10` Art (hoặc ngược lại).
- Chuẩn bị đủ bằng chứng ảnh thật: clay/silhouette `360px`, **contact strip nhiều tick** (`bbmodel_contact_sheet` / `contact-sheet`), **crop 1:1** tại điểm rủi ro nhất (khớp, mép phát sáng `_e.png`, điểm chạm đất) và log `bbmodel_validate` / `motion_qa.py`.
- Khi cần nghiệm thu chất lượng cao, giao bộ ảnh đó cho **2 lượt chấm mù độc lập (chỉ đọc, không xem code hay ghi chú tác giả)** và **lấy điểm thấp hơn**.
- Bắt buộc trả lời thêm 2 câu hỏi Red-Team:
  1. **Silent-Playback Verdict:** tắt tiếng có đọc ra nguyên nhân → lực → điểm chạm → dư chấn không?
  2. **Over-Correction Check:** lần sửa vừa rồi có làm tối chết, khựng nhịp, mất tương phản nền–nhân vật hay làm sai vùng đánh không?

## Ranh giới kiểm chứng

- Ảnh preview từ `bbmodel-mcp` hoặc script Python là bằng chứng mô phỏng/dựng hình, **không thay thế** kiểm tra client Minecraft thật (FOV, ánh sáng shader/vanilla, tốc độ tick server và góc nhìn thứ nhất/ba).
- Không dùng từ ngữ quảng cáo mơ hồ ("rất đẹp", "mượt rồi") trong biên bản QA — luôn gắn kết luận với **tick cụ thể, góc nhìn, tệp ảnh và trạng thái đo được**.
