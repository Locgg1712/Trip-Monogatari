# Công thức VFX theo nguyên tố (Minecraft / BetterModel / MythicMobs)

Mọi hiệu ứng kỹ năng nên gồm 4 lớp rõ ràng để đọc được ở tốc độ chơi thật mà không bị "mù trắng":

1. **Core (Lõi):** gọn, độ sáng cao nhất (`_e.png` có kiểm soát), giữ hình sắc nét qua bloom/shader.
2. **Shell / Corona (Vỏ bao):** bão hòa màu hơn, tối hơn lõi 1–2 bậc giá trị để tạo đường biên.
3. **Wake / Trail (Đuôi quán tính):** bay trễ hơn hướng chuyển động, thu nhỏ và thưa dần theo thời gian.
4. **Surface Aftermath (Dư chấn bề mặt):** xoay theo **pháp tuyến bề mặt va chạm** (tường/sàn/thực thể), biến mất theo thứ tự ngược lại thay vì cắt phụt.

## Bảng silhouette theo nguyên tố

| Nguyên tố | Dáng đang bay / kích hoạt (`.bbmodel` + bone) | Ngân sách màu & `_e.png` | Dư chấn khi trúng & particle MythicMobs |
|---|---|---|---|
| **Fire (Lửa)** | Lõi nhiệt nhỏ hình giọt nước + vỏ cam rách lệch tâm; tàn lửa bay chậm hơn lõi và trễ pha khi đổi hướng | Lõi vàng kem, vỏ cam đậm, khói xám than; chỉ phát sáng lõi và mép trong vỏ | Ép phẳng ngọn lửa đầu tiên vào mặt chạm, sau đó khói/tia bốc lên ngược trọng lực (`FLAME`, `SMOKE`, `LAVA`) |
| **Lightning (Sét)** | Sợi mảnh trắng nối đúng **điểm neo thật** (caster → target A → target B) + quầng xanh mỏng; nhánh phụ ngắn, thon, không gây sát thương | Sợi trắng hẹp (`1–2px`), quầng xanh lam/tím bão hòa; **tạo gấp khúc 1 lần/đợt phóng** rồi chớp restrike dọc cùng đường | Bừng sáng lần lượt tại từng mục tiêu theo đúng thứ tự hop; chừa nhịp tắt ngắn để mắt hồi (`ELECTRIC_SPARK`, `END_ROD`) |
| **Frost / Ice (Băng)** | Mảnh tinh thể thon, vát cạnh sắc; cạnh dẫn sáng rõ, lõi xanh đậm; trục dài **khóa theo vector vận tốc** | Mép dẫn xanh băng nhạt, thân xanh lam sâu, vết sương mờ; tránh làm khối trắng đục | Tách mảnh văng ra ngoài theo pháp tuyến, phủ sương mặt sàn rộng rồi mờ dần từ ngoài vào (`SNOWFLAKE`, `ITEM_SNOWBALL`) |
| **Water / Crystal (Nước & Tinh thể)** | Nước có viền sáng mỏng (bạc/lục ngọc) và mặt tối phía ngược sáng; tinh thể là khối đa diện lồi có **mặt vát rõ tương phản** thay vì hộp kính sơn đều màu | Vùng thân không phát sáng toàn bộ; nhấn viền cạnh và điểm gãy khúc trên `_e.png` để giả độ trong/phản xạ trong MC | Vòng gợn lan đồng tâm trên mặt nước/sàn, giọt bắn có trọng lực rơi về đúng mặt phẳng y (`SPLASH`, `DRIPPING_WATER`, `GLOW`) |
| **Void / Amethyst (Hư không & Thạch anh)** | Gai tinh thể/nhát chém sắc góc với khoảng rỗng (negative space) lớn ở tâm để giữ silhouette chữ V/vòng cung | Lõi hồng tím nhạt hoặc trắng hẹp, vỏ tím đậm/chàm đen làm nền tương phản; **không phủ toàn bộ tím neon** | Dấu nứt/domain bung dần từ tâm, mảnh tinh thể lơ lửng trễ pha rồi sụp xuống (`PORTAL`, `REVERSE_PORTAL`, `AMETHYST`) |

## 4 kỹ thuật chống VFX "rẻ tiền / robot"

### 1. Wave Cascade (Lệch pha theo làn sóng)
- **Triệu chứng lỗi:** 6–20 mảnh thương/tinh thể/lửa cùng bật, cùng bay và cùng biến mất ở đúng 1 tick → trông cứng như khối gạch.
- **Cách sửa trong `.bbmodel` / MythicMobs:** Chia cụm thành 3–5 nhóm xương hoặc sub-skill; phóng lệch nhau **`1–3 tick`**, thay đổi nhẹ biên độ xoay/cao độ (`±8–15%`) và giữ lại 20–30% mảnh nhỏ bay đuổi phía sau.

### 2. Progressive Peel / Unfold (Bung dần thay vì pop 1 frame)
- **Triệu chứng lỗi:** Domain, lá chắn hoặc vòng chém xuất hiện nguyên khối chỉ trong 1 tick (`scale 0 → 1`) hoặc biến mất đột ngột.
- **Cách sửa:** Tách bone theo hướng nở (gốc → thân → mũi, hoặc trong → ngoài); mở trong **`4–10 tick`** bằng easing nhanh đầu–chậm cuối, và thu hồi ngược lại (hoặc tan bằng alpha/scale lệch pha) trong `5–12 tick`.

### 3. Core vs Corona & Chống bết sáng
- Luôn đảm bảo **tỷ lệ diện tích màu trắng tinh không quá 15–25%** trên mặt trước VFX.
- Nếu đặt particle/mesh trong môi trường **ban đêm** lẫn **ban ngày**:
  - Đêm: lõi nổi nhưng dễ cháy lóa nếu vỏ cũng full emissive.
  - Ngày/tuyết: VFX màu sáng mảnh rất dễ mất dấu → phải có **vỏ/viền tối hoặc màu bão hòa** bao quanh lõi.
- Kiểm tra riêng với **`mxRaytrace` / `mxChainMissile`**: VFX nối đúng từ điểm gốc vũ khí/caster tới **bề mặt thật của mục tiêu bị trúng**; nhánh trang trí không gây sát thương giả.

### 4. Bản giảm hiệu ứng (Reduced-Effects Profile)
Với server đông người hoặc đánh boss dài, giữ sẵn 1 biến thể gọn:
- **Cắt:** mảnh phụ, tia lửa rải rác, nhánh sét trang trí, camera shake mạnh, pulse dư.
- **Giữ nguyên:** quỹ đạo chính, thời điểm báo hiệu (telegraph), vòng bán kính thật (hitbox honesty) và dấu chạm đích.

## Chế độ kiểm nhanh trước khi xuất BetterModel

- [ ] Chỉ nhìn **silhouette đen–trắng** ở `360px` vẫn phân biệt được 2 nguyên tố khác nhau.
- [ ] Vòng/mặt phẳng VFX **khớp bán kính sát thương thật** trong YAML MythicMobs (không vẽ rộng hơn hoặc hẹp hơn đáng kể).
- [ ] Đã xem nền tối **và** nền sáng; mục tiêu đứng trong vùng VFX không bị che kín hoàn toàn.
- [ ] Đã giới hạn số entity/particle tối đa và có đường dọn sạch khi hủy chiêu, mob chết hoặc người chơi rời khu vực.
