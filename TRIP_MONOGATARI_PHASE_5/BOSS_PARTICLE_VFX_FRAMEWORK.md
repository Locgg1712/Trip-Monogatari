# BOSS PARTICLE & VFX FRAMEWORK
## Visual Language · Telegraph · Execution · Impact

**Status:** `BUILD_VERIFIED` · **Client Target:** 100% Vanilla MC 26.3 · Zero-Shader

## 1. Chuẩn kỹ thuật MC 26.3 đã áp dụng

- Toàn bộ particle dùng cú pháp nguyên bản MC 26.3: `particle minecraft:dust{color:[R,G,B],scale:S} ... force @a[distance=..48]` (viewer-scoped, không cần shader hay mod client).
- Mọi lời gọi từ MythicMobs sang Datapack bắt buộc dùng `execute at <caster.uuid> ...` để chạy chính xác tại cả **Overworld, Nether và The End**.
- **Tách hoàn toàn Damage và VFX:** Telegraph khớp chính xác bán kính/góc của hitbox; Recovery (`boss_engine/recovery_cue`) xóa ngay telegraph cũ để tránh nhầm lẫn.

## 2. Bản Sắc Hình Ảnh 20 Boss (22 Models — Đo trực tiếp từ `.bbmodel`)

| Boss | Model (Chiều cao) | Palette đo từ Texture (`Primary / Secondary / Core`) | Bone Anchor đo thực tế | Ngôn ngữ Motif |
|---|---|---|---|---|
| **Mimic** | `trip_mimic` (`H=2.78b`) | `#906030` / `#601020` / `#F59E0B` | `tongue_1 / h_eye_central` (`y=1.6`) | Mảnh gỗ, lưỡi đỏ thẫm, bụi rương & cửa sổ choáng hở sườn (x1.50) |
| **Magnetron** | `trip_magnetron` (`H=6.4b`) | `#3B82F6` / `#F0C050` / `#60A5FA` | `magnetic_core_unstable` (`y=3.9`) | Cực từ vàng-lam, vòng điện hút vào lõi, tia phân cực & 2 Trụ Từ Trường |
| **Tremorzilla** | `trip_tremorzilla` (`H=12.0b`) | `#20D0F0` / `#4ADE80` / `#1080F0` | `nuclear_core / chest` (`y=7.2`) | Lò hạt nhân lam-lục, bụi địa chấn, vòng an toàn Donut (r=5–7b) & tia nguyên tử |
| **Fair Challenger** | `trip_fair_challenger` (`H=5.06b`) | `#D0B030` / `#B02030` / `#6AE4FF` | `arm_R_scepter / h_head_mask` (`y=3.3`) | Đấu tay đôi vương quyền vàng-đỏ-lam, vệt đâm chính xác & thế đỡ khiên parry |
| **Farseer** | `trip_farseer` (`H=5.8b`) | `#D0A010` / `#A855F7` / `#F0C050` | `staff_crystal_gyro / floating_eyes_orbit` (`y=4.5`) | Con mắt quỹ đạo vàng kim, tia tâm linh tím & 2 Ảo Ảnh đa chiều |
| **Tam Tỷ Phù Thủy — Kaidaia (Trưởng Tỷ)** | `trip_witch_kaidaia` (`H=4.1b`) | `#503080` / `#C06030` / `#C084FC` | `ri_chaos_staff` (`y=1.4`) | Hỗn mang tím-hổ phách, trận đồ Ngũ Mang Tinh tâm an toàn r<=2.5b |
| **Tam Tỷ Phù Thủy — Malificaia (Nhị Tỷ)** | `trip_witch_malificaia` (`H=4.28b`) | `#A01030` / `#D03040` / `#601020` | `li_blood_staff` (`y=1.6`) | Huyết nguyền đỏ thẫm, vòng xoáy trượng máu tay trái & độc nguyền |
| **Tam Tỷ Phù Thủy — Sylvanaia (Tam Tỷ)** | `trip_witch_sylvanaia` (`H=4.8b`) | `#402060` / `#8030E0` / `#22D3EE` | `ri_death_staff` (`y=1.7`) | Tử nghi tím lam, vòng tử thần r<=2.5b an toàn & trượng tử linh |
| **Royal Guard** | `trip_royal_guard` (`H=5.4b`) | `#D0A030` / `#902030` / `#FDE047` | `royal_emblem_core` (`y=3.0`) | Huy hiệu hoàng gia vàng-đỏ, tia lửa va chạm khiên & đội hình thương |
| **Redstone Golem** | `trip_redstone_golem` (`H=6.5b`) | `#FF2222` / `#B07030` / `#FF8800` | `reactor_core` (`y=4.0`) | Lõi lò Redstone đỏ-hổ phách, bãi mìn xung nhịp & 4 trụ năng lượng |
| **Mega Knight** | `trip_mega_knight` (`H=6.47b`) | `#D09020` / `#901010` / `#F59E0B` | `chest_core` (`y=3.9`) | Giáp nặng vàng-đỏ thẫm, sóng chấn địa 3 nhịp & tia va chạm thiết giáp |
| **Shogun (Master Samurai)** | `trip_master_samurai` (`H=4.66b`) | `#D09030` / `#701010` / `#FDE047` | `forearm_right / head` (`y=2.4`) | Kiếm khí đỏ-vàng sắc nét, 6 thanh Katana 3D bay theo 6 làn ho=0..300° |
| **The Immortal** | `trip_the_immortal` (`H=6.81b`) | `#2DD4BF` / `#502080` / `#D0A030` | `vfx_core / soul_core` (`y=3.6`) | Linh hồn ngọc-tím, 3 Đèn Phylactery & Sóng Bất Tử tâm an toàn r<=2.4b |
| **Blazing Devil** | `trip_blazing_devil` (`H=5.22b`) | `#F97316` / `#B06040` / `#FACC15` | `chest_core` (`y=3.0`) | Hỏa ngục cam-vàng, Đinh Ba 3D bay, Phân Khu Hỏa Ngục & Brimstone Donut |
| **Grimgar** | `trip_grimgar_bugbear` (`H=6.81b`) | `#604090` / `#701020` / `#EF4444` | `abyssal_core_glow` (`y=4.0`) | Lõi vực thẳm tím-huyết, đòn nặng địa chấn 3 đợt & khe nứt thẳng |
| **Blighted Marrow** | `trip_blighted_marrow` (`H=6.5b`) | `#9030F0` / `#D0A0F0` / `#84CC16` | `soul_core_glow` (`y=3.1`) | Lõi linh cốt tím-độc bào tử, vùng thanh tẩy Purify Beacon & bão ôn dịch Donut |
| **Morbex** | `trip_morbex_feared` (`H=6.64b`) | `#50F000` / `#603070` / `#90F020` | `ri_plague_scythe / h_head_skull` (`y=2.3`) | Xanh độc phát quang & tím hắc ám (đo từ trip_morbex_feared.bbmodel), lưỡi hái 3D & 3 Quả Cầu Hồn |
| **Void Worm** | `trip_void_worm` (`H=3.06b`) | `#9050F0` / `#402060` / `#C084FC` | `mouth_interior / head` (`y=1.5`) | Khe nứt hư không tím-chàm, mảnh vỡ rift hút vào tâm & vòng cuộn hở 70° |
| **Warped Mosco** | `trip_warped_mosco` (`H=3.05b`) | `#207080` / `#600020` / `#14B8A6` | `head / head_capsule` (`y=1.8`) | Nấm xanh lam Warped pha huyết tương đỏ sẫm, vòi hút máu & 4 Túi Huyết |
| **The Forsaken** | `trip_forsaken` (`H=6.0b`) | `#06B6D4` / `#C09030` / `#E0B050` | `void_core / jaw` (`y=3.4`) | Sculk lam-vàng cổ đại, sóng âm định hướng & Donut Vực Thẳm r<=3.0b (không mù Darkness) |
| **Hullbreaker** | `trip_hullbreaker` (`H=6.23b`) | `#40E0F0` / `#803030` / `#0EA5E9` | `head / upper_jaw` (`y=2.4`) | Áp suất biển sâu lam phát quang-san hô đỏ, xoáy hút cap v=3.5 & Đèn Dụ ngắt cast |
| **Luxtructosaurus** | `trip_luxtructosaurus` (`H=7.02b`) | `#F05000` / `#904020` / `#FACC15` | `chest / head` (`y=3.0`) | Khe giáp magma cam rực, 5 làn dung nham ho=0..288°, 3 Thiên Thạch 3D & Cataclysm 3 đợt |

## 3. Pipeline 6 Giai Đoạn

1. **CAST / WIND-UP:** Hạt phát từ bone đo thực tế (`vfx/<boss>/cast_signature`, `vfx/magnetron/beam_charge` tại `y=3.91`, `vfx/tremorzilla/breath_core_charge` tại `y=7.19`).
2. **TELEGRAPH:** Vẽ đúng hình học hitbox (`ring/telegraph`, `donut/safe_core`, `mimic/tongue_cone_warn` 100°, `tremorzilla/tail_cone_warn` 135°, `tremorzilla/meltdown_safe_donut` `r=5.0 & 7.0`).
3. **EXECUTION:** Trail bám projectile/vũ khí 3D (`boss_vfx/*` + `VfxLine*`).
4. **IMPACT:** Core flash + radial burst đồng bộ đúng tick gây damage (`vfx/shared/burst/impact`, `vfx/mimic/leap_impact`).
5. **RECOVERY:** Xóa ngay `tm.vfx_telegraph` cũ + phát `vfx/shared/recovery/cue` vàng-ngọc (20 hạt).
6. **CLEANUP:** `boss_engine/cleanup_boss` onDeath + orphan watchdog trong `boss_vfx/tick_ctrl` (0 entity rò rỉ).
