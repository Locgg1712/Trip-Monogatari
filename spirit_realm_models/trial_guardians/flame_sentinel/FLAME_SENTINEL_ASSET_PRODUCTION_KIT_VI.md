# 🔥 FLAME SENTINEL — THE ETERNAL FLAME GUARDIAN
## Tài Liệu Kỹ Thuật Bộ Tài Nguyên Chiến Đấu (Deliverable F · PaperMC 26.3 · Zero-Shader · Datapack-First)

> **Phiên bản mô hình:** `V4 Combat Production Kit` (`102` phần tử · `47` xương · `28` animation clips · Atlas `256×256` trích xuất trực tiếp từ artwork gốc)  
> **Môi trường đích:** PaperMC `26.3` · Java `25 LTS` · Vanilla Client `26.3` (**Zero-Shader**, 100% tương thích Datapack `item_display` + Blockbench 4.0+/5.0 + Bedrock/GeckoLib 4+)  
> **Trạng thái trung thực:** `IMPLEMENTED` *(vượt `bbmodel_validate_animations` `28/28` clips `0` lỗi/cảnh báo & `tests/validate.py` `0` lỗi/cảnh báo — chờ nghiệm thu trực tiếp `TESTED` trên server Paper 26.3)*

---

## 1. Kích Thước Chuẩn & Hình Khối Giải Phẫu

| Thông số | Giá trị thiết kế | Thực tế trong `.bbmodel` (`1 block = 16u`) |
|---|---|---|
| Tổng chiều cao | `5.5` block | `88.0` units (`Y = 0.0 .. 88.0`, lơ lửng từ mũi xoáy lửa) |
| Chiều rộng tối đa (tính cả 4 cánh lửa) | `4.0` block | `~62` units (bề ngang vai `~48u = 3.0b`) |
| Độ sâu tối đa | `3.0` block | `~32` units (mở rộng khi tung chiêu) |
| Đầu / Mặt nạ | `0.9` block | `10.6u` hộp sọ + vương miện lửa alpha-cutout |
| Thân trên (Torso) | `1.6` block | `25.6u` thuôn chữ V (`16.4 → 13.8 → 11.4` units) |
| Cánh tay | `1.5` block | Tay phải tăng khối lượng `+8%` cho đòn chủ lực `Flame Cleave` |
| Lõi Vĩnh Hằng (`eternal_flame_core`) | `0.65` block | Tinh thể lục giác `6.6 × 9.2u` tách riêng khung (`core_frame`), nhân (`core_inner`) & hào quang (`core_energy`) |
| 4 Cánh Lửa Lưng | `4` cánh × `2` đốt | Tách độc lập đốt gốc (`upper/lower_*`) và đốt ngọn (`*_tip`) |

**Cấu trúc Cuboid & Mềm Hóa Hình Khối:**
- **Giáp núi lửa sống (hữu cơ):** Dùng các mảng vát góc nhiều tầng (`chest_left/right` xoay `±16°`, 3 tầng giáp vai cong `-12° / -24° / -34°`, cẳng tay thuôn về cổ tay, 5 ngón tay uốn tự nhiên) — tránh hoàn toàn cảm giác khối hộp cứng hay hiệp sĩ mặc giáp sắt thông thường.
- **Lửa sống Alpha-Cutout (`0.25u` cạnh trong suốt):** Toàn bộ vương miện lửa, lửa vai, lửa cẳng tay, vây răng cưa 4 cánh lưng, lõi lục giác, cột lửa xoáy chữ S và 2 dải cánh lửa thân dưới dùng mặt phẳng mỏng `0.25u` với UV trong suốt `[0,0,2,2]` ở 4 cạnh mỏng — vừa đạt chuẩn Blockbench 5.0 (đủ 6 mặt, không cảnh báo cuboid suy biến), vừa giữ đường cắt lửa sắc nét không viền hộp.

---

## 2. Cấu Trúc Xương (Group Hierarchy) & Tọa Độ Pivot

| Nhóm xương (`path`) | Tọa độ Pivot `[X, Y, Z]` | Vai trò chiến đấu & Animation |
|---|---|---|
| `root` | `[0, 0, 0]` | Gốc tọa độ tại mặt đất dưới mũi cột lửa |
| `body` | `[0, 42, 0]` | Nhịp lơ lửng `idle`, nâng cao khi `awakening` / `inferno_slam` / `eternal_inferno_cast` |
| `torso` (`chest_left/right`, `abdomen`, `back_plates`) | `[0, 42, 0]` | Xoay vặn thân `±34°` cho `flame_cleave`, gập trước `+34°` cho `inferno_slam_impact`, giật lùi `stagger` |
| `head` (`mask`, `left_eye`, `right_eye`, `forehead_mark`, `flame_crown`) | `[0, 66, 0]` | Pivot tại cổ; nghiêng đầu `idle`, khóa mục tiêu khi telegraph, ngửa trời khi `eternal_inferno_cast`, cúi gục `defeat` |
| `eternal_flame_core` (`core_frame`, `core_inner`, `core_energy`) | `[0, 53.5, -6.5]` | Tách hoàn toàn khỏi `torso`: `core_frame` giãn nở `1.26×` tách khỏi `core_energy` `1.44×` khi `core_overload` / Ultimate |
| `left_arm → left_upper_arm → left_elbow → left_forearm → left_hand → left_fingers` | Vai `[12.8,61,0]` · Khuỷu `[15.2,46,0]` · Cổ tay `[16.4,29.5,0]` | Mở lòng bàn tay hướng lõi tụ cầu lửa và phóng thẳng trong `blazing_spear_charge/release` |
| `right_arm → right_upper_arm → right_elbow → right_forearm → right_hand → right_fingers` | Vai `[-12.8,61,0]` · Khuỷu `[-15.4,46,0]` · Cổ tay `[-16.6,29.5,0]` | Nắm đấm siết chặt, kéo vai sau và vung quét ngang uy lực trong `flame_cleave` |
| `back_appendages → upper/lower_{left,right} → *_tip` | Gốc `[±6,57,6.5]` / `[±5.5,49,6.5]` · Ngọn `[±14.2,70,9.6]` / `[±13.8,41.2,8.8]` | Xoay 2 đốt độc lập: mở hình sao đối xứng (`ring_of_cinders`), gập sập (`inferno_slam`), dang tối đa (`eternal_inferno`), cụp tắt (`defeat`) |
| `lower_fire_body` (`flame_base`, `flame_left`, `flame_right`, `floating_fragments`) | `[0, 36, 0]` · Mảnh bay `[0, 22, 0]` | Lắc trễ theo quán tính khi `approach`/`retreat`, xoay quỹ đạo mảnh dung nham quanh trục Y |
| `animation_helpers` (`attack_orientation`, `projectile_reference`, `ground_impact_reference`) | `[0,48,-12]` · `[16.4,52,-26]` · `[0,1,-16]` | 3 điểm neo tham chiếu hướng đánh, điểm phóng thương lửa và tâm đập đất cho VFX/Hitbox |

---

## 3. Chiến Lược Texture Atlas `256×256`, UV Mapping & Tách Albedo / Emissive

- **Nguồn dựng tự động:** Script [`tools/build_flame_sentinel_v3.py`](../../../tools/build_flame_sentinel_v3.py) trích xuất trực tiếp pixel-art từ `concept/sheet2_uv_atlas.jpg` (khung ALBEDO + khung EMISSIVE gốc), lọc sạch nền caro xám bằng ngưỡng bão hòa & độ sáng emissive (khử viền halo JPEG), nội suy mượt góc giáp cho bề mặt đặc và giữ nhị phân alpha `0/255` sắc nét cho toàn bộ lửa/tinh thể.
- **Phân vùng 10 đảo UV trên `256×256` (`flame_sentinel_uv.png`):**
  - `HEAD [0,0..84,80]` · `CROWN [84,0..160,80]` · `APPENDAGES [160,0..256,88]` · `TORSO [0,80..104,152]` · `SHOULDERS [104,80..148,152]` · `CORE [148,88..180,152]` · `ARMS [180,88..220,152]` · `HANDS [220,88..256,152]` · `LOWER BODY [0,152..176,256]` · `FRAGMENTS [176,152..256,256]`.
- **Tách Albedo & Emissive:**
  - `flame_sentinel.png`: Albedo đầy đủ độ tương phản sáng/tối giúp hiển thị rõ ràng ngay cả trên **Vanilla Client Zero-Shader** (`brightness:{sky:15,block:15}` trên `item_display`).
  - `flame_sentinel_e.png`: Lớp phát sáng độc lập (mắt, ấn trán, lõi Eternal Flame Core, vết nứt ngực/vai/tay, dải năng lượng 4 cánh lưng, cột lửa thân dưới; toàn bộ phần đá núi lửa là `#000000` alpha `0`) sẵn sàng cho GeckoLib `AutoGlowingGeoLayer` hoặc Bedrock `entity_emissive_alpha`.

---

## 4. Thư Viện 28 Animation Clips & 5 Đòn Tấn Công Đặc Trưng (Datapack 26.3)

Toàn bộ `28` clip trong `flame_sentinel.bbmodel` và `flame_sentinel.animation.json` đã vượt kiểm định `bbmodel_validate_animations` (**0 lỗi, 0 cảnh báo**):
- **6 Core clips:** `core_idle`, `core_charge`, `core_overload`, `core_attack_flash`, `core_stagger`, `core_shutdown`.
- **8 Idle/Movement clips:** `idle`, `guardian_stance`, `awakening`, `turn_left`, `turn_right`, `walk_or_hover`, `approach`, `retreat`.
- **5 Reaction/State clips:** `stagger`, `heavy_stagger`, `elemental_blessing`, `defeat`, `dormant`.
- **9 Attack clips + 15 hàm Datapack thực thi trực tiếp trong Fire Trial Stage 3** (`datapack/.../function/spirit_realm/trials/flame_sentinel/`):

| # | Đòn tấn công | Clips Blockbench | Telegraph → Thực thi (Datapack 26.3) | Hitbox & Cách né công bằng | VFX Zero-Shader (`<=60` hạt/tick) |
|---|---|---|---|---|---|
| **01** | **Flame Cleave** | `flame_cleave`, `core_attack_flash` | `cleave_prep` (`16t = 0.8s`) → `cleave_exec` / `cleave_hit` | Quạt ngang `130°`, tầm `4.8b` phía trước mặt (`4.5` dmg) — **an toàn sau lưng** | Cung lửa `flame` + tia `lava` + âm `attack.sweep` |
| **02** | **Blazing Spear** | `blazing_spear_charge`, `blazing_spear_release` | `spear_prep` (`20t = 1.0s`) → `spear_launch` → `spear_step` (`8 × 2b = 16b`) | Đường đạn `marker` hẹp `r=1.25b` bay độc lập (`4.0` dmg) — **né ngang** | Cầu nạp `end_rod` + mũi thương lửa bay theo `^ ^ ^2` |
| **03** | **Inferno Slam** | `inferno_slam_prepare`, `inferno_slam_impact` | `slam_prep` (`24t = 1.2s`) → `slam_impact` / `slam_hit` | Vòng tròn xung kích mặt đất `r=5.2b` (`5.0` dmg) — **lùi `>5.5b`** | Vòng cảnh báo `dust` đỏ-cam 8 điểm + nổ `flame`/`lava` |
| **04** | **Ring of Cinders** | `ring_of_cinders_charge`, `ring_of_cinders_release` | `ring_prep` (`22t = 1.1s`) → `ring_pulse_1/2/3` (`10t`/nhịp) | Vành khuyên mở rộng `3.0..4.8` → `5.2..7.0` → `7.4..9.2b` (`4.0–4.5` dmg) — **vùng an toàn tâm `<2.8b`** | 4 nút lửa góc + 3 vòng lửa mở rộng + nổ rìa `lava` |
| **05** | **Eternal Inferno** *(Ultimate)* | `eternal_inferno_charge`, `eternal_inferno_cast`, `core_overload` | `inferno_prep` (`34t = 1.7s`) → `inferno_warn` → `inferno_impact` | 4 vùng thiên thạch rơi `r=2.8b` (`5.5` dmg, 1 khóa vị trí cũ của người chơi + 3 rải đấu trường) | Quá tải lõi `end_rod` + 4 cột trời cảnh báo `dust`/`flame` + nổ `explosion` |

---

## 5. Lưu Ý Xuất Blockbench & Giới Hạn Render Vanilla Zero-Shader

1. **Xuất Blockbench / GeckoLib / Bedrock:** Dùng trực tiếp `flame_sentinel.bbmodel` (định dạng Bedrock Per-Face UV `256×256`), `flame_sentinel.geo.json`, và `flame_sentinel.animation.json`. Mọi xương đều có tên duy nhất (không trùng tên giữa tay trái/phải hay 4 cánh lưng).
2. **Giới hạn Vanilla Client 26.3 (`Zero-Shader`):**
   - Vanilla Client không tự nạp shader phát sáng từ file `_e.png`; vì vậy bản Resource Pack (`resourcepack/.../models/spirit/flame_sentinel.json`) chỉ đóng gói **duy nhất `flame_sentinel.png` albedo** (0 shader) và dùng `brightness: {sky:15, block:15}` trên `item_display` để toàn bộ mắt, lõi ngực và lửa rực rỡ ổn định ở mọi điều kiện ánh sáng.
   - Giới hạn JSON item Vanilla chỉ hỗ trợ xoay đơn trục góc `±22.5° / ±45°` trong không gian `[-16, 32]`; script xuất tự động thu gọn đồng tỷ lệ toàn mô hình `88u → 44u` và làm tròn góc về trục chính, trong khi `.bbmodel` / `.geo.json` giữ nguyên 100% góc nghiêng 3 trục và hoạt ảnh xương đầy đủ.
   - Toàn bộ marker kỹ năng (`tag=tm.fs_vfx`) được khóa kiểm tra sự tồn tại của `tm.guardian_fire` và tự động dọn sạch trong `cleanup_nearby.mcfunction` khi kết thúc hoặc reset Thử Thách.
