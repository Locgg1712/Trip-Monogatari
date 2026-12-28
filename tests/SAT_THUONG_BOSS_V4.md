# Hoạt ảnh và sát thương boss V4

Đối chiếu mã ở `be62b8d` với Paper 26.3 build 220, Core 1.0.0, độ khó Normal, ngày 28/12/2026. Gói thử có SHA-256 `5cb083b1b4d90ab0316e83e5047c31d3a4d3556648c1feea58a0cd9884b1b1cd`. Đây là phép đo riêng cho đòn trúng, chưa xác nhận toàn bộ trận đấu bằng mắt trên Minecraft.

## Số chiêu thay đổi thế nào?

| Nhóm | Số trận | Bộ chiêu chính |
|---|---:|---|
| Mimic, Royal Guard, Fair Challenger, Farseer, Magnetron | 5 | Mỗi trận 2 đòn. Vào pha 2 vẫn dùng 2 đòn này. |
| Tam Tỷ Phù Thủy | 1 | 1 lần gọi chị em, 2 phép của Malificaia và Sylvanaia. Kaidaia còn dùng CovenStar ngoài danh sách chính. |
| Từ Mega Knight đến Luxtructosaurus | 14 | Mỗi trận 2 kỹ năng và 1 tuyệt chiêu. Shogun có thêm đòn chém thường. |

Có **55 mã chính** gồm 51 đòn trong vòng chọn của đấu trường, 3 chiêu Shogun và 1 lần gọi chị em. Trong 55 mã đó có 54 chiêu gây sát thương. CovenStar và đòn chém thường Shogun nâng tổng số trường hợp đo sát thương trực tiếp lên 56. Các đòn cận chiến vanilla, phản ứng phụ trong plugin và sát thương theo thời gian không tính vào 56.

- AI có thể chọn cả hai đòn cơ bản từ đầu. Tuyệt chiêu ★ yêu cầu điểm `tm.boss_pct` từ 44 trở xuống. Khoảng cách, vật cản, đòn vừa dùng và hồi chiêu có thể trì hoãn đòn đó. Không có quy tắc tự mở chiêu thứ tư ở pha 3. Xem [AI](../tools/v4_ai.py), [Shogun](../tools/build_shogun_trial.py) và [kết quả thử pha](KET_QUA_PHASE.md).
- Một chiêu có thể tạo nhiều đợt đánh. Ví dụ LuxExtinctionCataclysm đặt cụm nổ, ép vòng từ ngoài vào rồi đánh một đường thẳng. Tag trúng đòn theo UID chặn cộng sát thương nhiều lần trong cùng lượt. Không nhân 38 HP với 8 mốc đánh.
- **24/54 chiêu chính gây sát thương** đạt ít nhất 20 HP ngay cả khi mặc đủ Netherite thường. Cả 12 chiêu của Hullbreaker, Tremorzilla, Void Worm và Luxtructosaurus đều đạt ngưỡng này. Ưu tiên kiểm tra khả năng né và trang bị dự kiến ở cấp tương ứng trước khi sửa chỉ số.

## Cách đọc và tái kiểm tra

1. Chạy `python tests/check_v4_ai.py` và `python tests/check_skill_clips.py` sau khi dựng V4. Đã qua kiểm tra 55 mã, chuyển động các xương và liên kết với tư thế trong datapack. Thời lượng lấy từ clip Blockbench. Các mốc va chạm lấy từ [vùng đánh](../tools/v4_patterns.py) và [hàm thi triển](../tools/build_boss_v4.py). Mốc đầu có thể muộn hơn lúc hết báo chiêu do thời gian bay. Một giây danh nghĩa bằng 20 tick. Hồi riêng tính từ khi bắt đầu dùng chiêu.
2. Client giao thức QAHit ở Survival trên sân riêng, dùng Health Boost lên 120 HP, không Kháng cự. Đo khi không giáp và khi mặc đủ Netherite không phù phép (20 giáp, 12 độ cứng). Hồi đầy, cách các lần trúng ít nhất 11 tick. Bỏ các mẫu bắt đầu dưới 120 HP rồi thử lại.
3. Đặt đúng loài thực thể nguồn với NoAI và tag `tm.v4.casting` hoặc `tm.v4.sender` cho Shogun. Xóa tag trúng cũ của mục tiêu, gọi trực tiếp hàm hit của gói ở vị trí người chơi với UID thử riêng. Ghi chênh lệch Health trước và ngay sau. Cách này bỏ qua AI, hướng né và hình học va chạm. Cột hiệu ứng lấy từ lệnh, chưa đo sát thương tích lũy.
4. Riêng Shogun phản đòn, gọi boss thật, giữ cố định hướng nhìn, gắn `tm.v4.guard`, cho người chơi đánh 10 điểm ở khoảng cách 4 khối. Chính diện mất 18 HP hoặc 6,192 HP khi mặc giáp. Sau lưng mất 0 ở cả hai lượt và có tag phá thế. [Core xử lý đòn này](../plugin-source/TripMonogatariCore/src/main/java/com/tripmonogatari/core/boss/BossMechanicsListener.java). Chém thường ngoài 55 mã gây 16 HP mỗi nhát hoặc 5,248 HP có giáp, hai lần chém ở tick 16 và 38.
5. Cần thử tiếp với giáp có Bảo vệ, trang bị RPG, tín hiệu báo đòn khi đứng sát boss và lúc có nhiều người. Video xem trước chỉ dựng chuyển động xương từ model.

Hai cột HP ghi lượng máu **mất mỗi lần trúng**. 2 HP bằng 1 tim. Số lẻ trong bảng dùng dấu chấm. Dấu gạch ngang biểu thị không áp dụng hoặc không có lệnh hiệu ứng trực tiếp.

### Mimic — Mini T1

| Kỹ năng | Clip (s) | Tick có thể trúng | Hồi (s) | Loại | Mất HP không giáp | Mất HP Netherite | Hiệu ứng trực tiếp |
|---|---:|---|---:|---|---:|---:|---|
| Quất Lưỡi (`MimicTongueLash`) | 1.8 | 16, 18, 20, 22 | 5.5 | mob_attack | 12 | 3.552 | slowness 2 (3s) |
| Nhảy Vồ Ngoạm (`MimicLeapingChomp`) | 1.9 | 24 | 8.5 | mob_attack | 15 | 4.8 | slowness 2 (3s) |

### Royal Guard — Mini T2

| Kỹ năng | Clip (s) | Tick có thể trúng | Hồi (s) | Loại | Mất HP không giáp | Mất HP Netherite | Hiệu ứng trực tiếp |
|---|---:|---|---:|---|---:|---:|---|
| Đâm Thương Hoàng Gia (`GuardSpearThrust`) | 1.5 | 16 | 6.5 | mob_attack | 13 | 3.952 | slowness 2 (3s) |
| Tường Khiên Phalanx (`GuardPhalanxWall`) | 1.8 | 16, 18, 20, 22 | 11 | mob_attack | 10 | 2.8 | slowness 2 (3s) |

### Tam Tỷ Phù Thủy — Mini T2

| Kỹ năng | Clip (s) | Tick có thể trúng | Hồi (s) | Loại | Mất HP không giáp | Mất HP Netherite | Hiệu ứng trực tiếp |
|---|---:|---|---:|---|---:|---:|---|
| Gọi Tam Tỷ (`WitchSummonSisters`) | 1.8 | Mở màn | — | Gọi chị em | — | — | Không gây sát thương |
| Lọ Độc Nguyền (`WitchHexPotion`) | 2.9 | 26, 34, 44 | 6.5 | magic | 13 | 13 | poison 1 (4s) |
| Nghi Lễ Hắc Ám (`WitchCovenRitual`) | 1.9 | 16, 24 | 11 | magic | 15 | 15 | slowness 3 (4s) |
| CovenStar | 1.9 | 16, 18, 20, 22, 24 | 10.5 | magic | 12 | 12 | weakness 1 (5s) |

### Fair Challenger — Mini T2

| Kỹ năng | Clip (s) | Tick có thể trúng | Hồi (s) | Loại | Mất HP không giáp | Mất HP Netherite | Hiệu ứng trực tiếp |
|---|---:|---|---:|---|---:|---:|---|
| Trảm Vương Quyền (`ChallengerRoyalCleave`) | 1.5 | 16 | 6.5 | mob_attack | 14 | 4.368 | glowing 1 (8s) |
| Đâm Phán Quyết (`ChallengerJudgmentThrust`) | 1.7 | 16, 18, 20 | 10 | mob_attack | 17 | 5.712 | glowing 1 (8s) |

### Farseer — Mini T3

| Kỹ năng | Clip (s) | Tick có thể trúng | Hồi (s) | Loại | Mất HP không giáp | Mất HP Netherite | Hiệu ứng trực tiếp |
|---|---:|---|---:|---|---:|---:|---|
| Tia Tâm Linh (`FarseerPsychicBeam`) | 1.5 | 16 | 7 | magic | 16 | 16 | weakness 1 (4s) |
| Nghiền Nát Tâm Trí (`FarseerMindShatter`) | 1.9 | 16, 18, 20, 22, 24 | 11 | magic | 15 | 15 | weakness 1 (4s) |

### Magnetron — Mini T3

| Kỹ năng | Clip (s) | Tick có thể trúng | Hồi (s) | Loại | Mất HP không giáp | Mất HP Netherite | Hiệu ứng trực tiếp |
|---|---:|---|---:|---|---:|---:|---|
| Lực Hút Từ Trường (`MagnetronMagneticPull`) | 1.9 | 16, 18, 20, 22, 24 | 7.5 | magic | 14 | 14 | mining_fatigue 1 (4s) |
| Tia Phân Cực Sấm Sét (`MagnetronPolarityBeam`) | 1.7 | 16, 20 | 11 | magic | 18 | 18 | mining_fatigue 1 (4s) |

### Mega Knight — Raid T2

| Kỹ năng | Clip (s) | Tick có thể trúng | Hồi (s) | Loại | Mất HP không giáp | Mất HP Netherite | Hiệu ứng trực tiếp |
|---|---:|---|---:|---|---:|---:|---|
| Nhảy Đập Chùy (`MegaLeapSlam`) | 2.2 | 24, 30 | 8.5 | mob_attack | 18 | 6.192 | slowness 2 (3s) |
| Xung Phong Thiết Giáp (`MegaIronCharge`) | 1.8 | 16, 18, 22 | 12 | mob_attack | 16 | 5.248 | slowness 2 (3s) |
| Liên Hoàn Địa Chấn (`MegaQuakeCombo`) ★ | 3.5 | 28, 32, 38, 48, 52, 56 | 24 | mob_attack | 24 | 9.408 | slowness 2 (3s) |

### Redstone Golem — Raid T2

| Kỹ năng | Clip (s) | Tick có thể trúng | Hồi (s) | Loại | Mất HP không giáp | Mất HP Netherite | Hiệu ứng trực tiếp |
|---|---:|---|---:|---|---:|---:|---|
| Đập Đất Lõi Redstone (`RedstoneSlam`) | 1.8 | 16, 18, 20, 22 | 8 | magic | 16 | 16 | slowness 2 (3s) |
| Bãi Mìn Redstone (`RedstoneMineField`) | 2.5 | 22, 26, 28, 30, 32, 34, 36 | 13 | magic | 18 | 18 | slowness 2 (3s) |
| Quá Tải Lõi Lò (`RedstoneOverload`) ★ | 2.9 | 28, 32, 36, 40, 44 | 26 | magic | 26 | 26 | slowness 2 (3s) |

### Shogun — Raid T3

| Kỹ năng | Clip (s) | Tick có thể trúng | Hồi (s) | Loại | Mất HP không giáp | Mất HP Netherite | Hiệu ứng trực tiếp |
|---|---:|---|---:|---|---:|---:|---|
| Lướt Cư Hợp (`ShogunIaidoDash`) | 1.2 | 16–21 | 7.5 | mob_attack | 20 | 7.2 | — |
| Phản Đòn Kiếm Thánh (`ShogunParryCounter`) | 2.0 | 16–39 | 11 | Phản đòn | 18 | 6.192 | Đánh sau lưng phá đỡ |
| Huyết Phong Bão Kiếm (`ShogunCrimsonStorm`) ★ | 3.1 | 28–43, 48–58 | 24 | mob_attack | 28 | 11.872 | weakness 1 (3s) |

### The Immortal — Dungeon T2

| Kỹ năng | Clip (s) | Tick có thể trúng | Hồi (s) | Loại | Mất HP không giáp | Mất HP Netherite | Hiệu ứng trực tiếp |
|---|---:|---|---:|---|---:|---:|---|
| Độn Thổ Tập Kích (`ImmortalBurrowAmbush`) | 2.0 | 26 | 8.5 | magic | 15 | 15 | slowness 2 (2s) |
| Cắn Xé Linh Hồn (`ImmortalSoulBite`) | 1.7 | 16, 20 | 11.5 | magic | 17 | 17 | wither 2 (4s) |
| Sóng Bất Tử (`ImmortalUndyingSurge`) ★ | 2.4 | 28, 30, 32, 34 | 23 | magic | 22 | 22 | wither 2 (4s) |

### Grimgar — Dungeon T2

| Kỹ năng | Clip (s) | Tick có thể trúng | Hồi (s) | Loại | Mất HP không giáp | Mất HP Netherite | Hiệu ứng trực tiếp |
|---|---:|---|---:|---|---:|---:|---|
| Chùy Nghiền Địa Chấn (`GrimgarEarthquakeSmash`) | 2.0 | 16, 18, 20, 22, 24, 26 | 7.5 | mob_attack | 18 | 6.192 | slowness 2 (3s) |
| Bổ Rìu Cuồng Nộ (`GrimgarFrenzyCleave`) | 1.9 | 16, 24 | 10 | mob_attack | 16 | 5.248 | slowness 2 (3s) |
| Chiến Tướng Càn Quét (`GrimgarWarlordRampage`) ★ | 2.9 | 28, 34, 36, 44 | 22 | mob_attack | 24 | 9.408 | slowness 2 (3s) |

### Morbex — Dungeon T3

| Kỹ năng | Clip (s) | Tick có thể trúng | Hồi (s) | Loại | Mất HP không giáp | Mất HP Netherite | Hiệu ứng trực tiếp |
|---|---:|---|---:|---|---:|---:|---|
| Loạt Đạn Kinh Hoàng (`MorbexDreadBarrage`) | 2.2 | 16, 18, 20, 22, 24, 26, 28, 30 | 7.5 | magic | 18 | 18 | wither 1 (4s) |
| Nghi Lễ Hư Không (`MorbexVoidRitual`) | 2.1 | 22, 28 | 11.5 | magic | 20 | 20 | wither 1 (4s) |
| Gặt Hái Linh Hồn (`MorbexSoulHarvest`) ★ | 2.7 | 28, 32, 36, 40 | 23 | magic | 26 | 26 | wither 1 (4s) |

### Blighted Marrow — Dungeon T3

| Kỹ năng | Clip (s) | Tick có thể trúng | Hồi (s) | Loại | Mất HP không giáp | Mất HP Netherite | Hiệu ứng trực tiếp |
|---|---:|---|---:|---|---:|---:|---|
| Bùng Nổ Dịch Bệnh (`MarrowPlagueNova`) | 1.8 | 16, 18, 20, 22 | 8 | magic | 17 | 17 | poison 2 (5s) |
| Chém Mục Rữa (`MarrowBlightCleave`) | 1.9 | 16, 24 | 10.5 | magic | 18 | 18 | poison 2 (5s) |
| Bão Ôn Dịch (`MarrowPestilenceStorm`) ★ | 2.9 | 28, 36, 44 | 23 | magic | 25 | 25 | poison 2 (5s) |

### Blazing Devil — Dungeon T3

| Kỹ năng | Clip (s) | Tick có thể trúng | Hồi (s) | Loại | Mất HP không giáp | Mất HP Netherite | Hiệu ứng trực tiếp |
|---|---:|---|---:|---|---:|---:|---|
| Đinh Ba Địa Ngục (`DevilHellfireTrident`) | 2.0 | 18, 20, 22, 24, 26 | 7.5 | magic | 19 | 19 | weakness 1 (3s) |
| Lao Xuống Hỏa Ngục (`DevilInfernoDive`) | 2.3 | 26, 32 | 11 | magic | 20 | 20 | weakness 1 (3s) |
| Tân Tinh Lưu Huỳnh (`DevilBrimstoneNova`) ★ | 2.5 | 28, 30, 32, 34, 36 | 23 | magic | 27 | 27 | weakness 1 (3s) |

### The Forsaken — Dungeon T4

| Kỹ năng | Clip (s) | Tick có thể trúng | Hồi (s) | Loại | Mất HP không giáp | Mất HP Netherite | Hiệu ứng trực tiếp |
|---|---:|---|---:|---|---:|---:|---|
| Tiếng Thét Sóng Âm (`ForsakenSonicScreech`) | 2.1 | 16, 18, 20, 22, 24, 26, 28 | 8 | sonic_boom | 24 | 24 | blindness 1 (2s) |
| Vồ Bóng Tối (`ForsakenShadowPounce`) | 2.0 | 22, 26 | 10.5 | sonic_boom | 22 | 22 | blindness 1 (2s) |
| Bóng Tối Vực Thẳm (`ForsakenAbyssalDarkness`) ★ | 2.8 | 28, 34, 36, 38, 40, 42 | 24 | sonic_boom | 30 | 30 | darkness 1 (4s) |

### Warped Mosco — World T3

| Kỹ năng | Clip (s) | Tick có thể trúng | Hồi (s) | Loại | Mất HP không giáp | Mất HP Netherite | Hiệu ứng trực tiếp |
|---|---:|---|---:|---|---:|---:|---|
| Vồ Đập Trọng Lực (`MoscoPounceSlam`) | 2.1 | 24, 28 | 7.5 | magic | 20 | 20 | wither 2 (4s) |
| Phun Tia Huyết Tương (`MoscoHemolymphSpray`) | 2.3 | 16, 18, 20, 22, 24, 26, 28, 30, 32 | 11 | magic | 18 | 18 | wither 2 (4s) |
| Cuồng Huyết (`MoscoBloodFrenzy`) ★ | 2.6 | 28, 30, 32, 34, 36, 38 | 23 | magic | 28 | 28 | wither 2 (4s) |

### Hullbreaker — World T4

| Kỹ năng | Clip (s) | Tick có thể trúng | Hồi (s) | Loại | Mất HP không giáp | Mất HP Netherite | Hiệu ứng trực tiếp |
|---|---:|---|---:|---|---:|---:|---|
| Lao Vực Sâu (`HullbreakerAbyssalLunge`) | 2.0 | 16, 18, 20, 22, 24, 26 | 8 | magic | 22 | 22 | slowness 3 (4s) |
| Xoáy Nước Khổng Lồ (`HullbreakerMaelstrom`) | 2.3 | 16, 20, 24, 28, 32 | 11 | magic | 20 | 20 | slowness 3 (4s) |
| Áp Suất Hủy Diệt (`HullbreakerDepthCrush`) ★ | 3.0 | 28, 34, 38, 42, 46 | 25 | magic | 30 | 30 | weakness 2 (4s) |

### Tremorzilla — World T4

| Kỹ năng | Clip (s) | Tick có thể trúng | Hồi (s) | Loại | Mất HP không giáp | Mất HP Netherite | Hiệu ứng trực tiếp |
|---|---:|---|---:|---|---:|---:|---|
| Hơi Thở Nguyên Tử (`TremorAtomicBreath`) | 1.9 | 16, 20, 24 | 9 | magic | 28 | 28 | wither 2 (4s) |
| Quất Đuôi Địa Chấn (`TremorTailQuake`) | 2.2 | 16, 20, 24, 28, 30 | 12 | magic | 24 | 24 | wither 2 (4s) |
| Tan Chảy Lò Phản Ứng (`TremorNuclearMeltdown`) ★ | 2.4 | 28, 30, 32, 34 | 27 | magic | 36 | 36 | wither 2 (4s) |

### Void Worm — World T4

| Kỹ năng | Clip (s) | Tick có thể trúng | Hồi (s) | Loại | Mất HP không giáp | Mất HP Netherite | Hiệu ứng trực tiếp |
|---|---:|---|---:|---|---:|---:|---|
| Chùm Tia Hư Vô (`VoidWormBeam`) | 1.5 | 16 | 8.5 | magic | 26 | 26 | levitation 2 (1s) |
| Siết Chặt Vòng Xà (`VoidWormCoilCrush`) | 2.1 | 16, 22, 28 | 11.5 | magic | 24 | 24 | levitation 2 (1s) |
| Sụp Đổ Không Gian (`VoidWormRiftCollapse`) ★ | 3.2 | 28, 32, 36, 40, 44, 50 | 25 | magic | 34 | 34 | levitation 2 (1s) |

### Luxtructosaurus — Apex World T5

| Kỹ năng | Clip (s) | Tick có thể trúng | Hồi (s) | Loại | Mất HP không giáp | Mất HP Netherite | Hiệu ứng trực tiếp |
|---|---:|---|---:|---|---:|---:|---|
| Núi Lửa Phun Trào (`LuxVolcanicEruption`) | 2.6 | 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38 | 8.5 | magic | 28 | 28 | weakness 1 (4s) |
| Giẫm Thiên Thạch (`LuxMeteorStomp`) | 2.4 | 28, 34 | 12 | magic | 26 | 26 | weakness 1 (4s) |
| Đại Họa Diệt Chủng (`LuxExtinctionCataclysm`) ★ | 3.6 | 28, 34, 38, 42, 46, 50, 54, 58 | 27 | magic | 38 | 38 | weakness 1 (4s) |
