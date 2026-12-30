# Kiểm tra model và hoạt ảnh

**V5 · 26/74 chiêu đợt 3–4 có chuyển động riêng.** [Mimic 001–003, Royal Guard 004–006, Tam Tỷ Phù Thủy 007–010, Fair Challenger 011–014, Forsaken 063–068 và Warped Mosco 069–074](CASTS.md) đã qua kiểm tra hình học, thời điểm tiếp xúc và dọn hiệu ứng trên Paper 26.3. Còn chờ kiểm tra trong client.

[Kiểm tra Paper sau khi tích hợp 74 hiệu ứng đợt 3–4](CASTS.md#kiểm-tra-máy-chủ-paper-263-build-220)

**IMPLEMENTED · đã kiểm tra ngoại tuyến.** Mốc đối chiếu là `be884ac`. Bản thử V4 dùng nguồn trong [models/bosses](../../models/bosses). Bảy mẫu Lux V5 nằm riêng trong [models/vfx/lux](../../models/vfx/lux) và chưa tham gia trận đánh. Lần sửa này giữ nguyên ID, nhịp gây sát thương và AI.

## V4 · Tiếp đất

Bộ quét ban đầu ghi nhận 22 chiêu trên cạn có điểm thấp nhất dưới −0,5 đơn vị Blockbench. Sau khi chỉnh, cả 51 chiêu áp dụng kiểm tra mặt đất đều đạt ngưỡng này ở 20 mẫu/giây. Sai số cho phép là 1/32 khối. Ba chiêu bơi của Hullbreaker và `ImmortalBurrowAmbush` được phép đi qua mặt phẳng nền. Cả 55 chiêu đều được kiểm tra biến đổi xương.

| Mốc | Y thấp nhất trước | Sau | Thay đổi |
|---|---:|---:|---|
| MarrowPlagueNova t10 | −18,85 | +0,17 | Giảm độ cúi của thân, chuyển lực sang cổ và đuôi |
| MarrowBlightCleave t16 | −16,47 | −0,41 | Giữ hông gần ngang khi vặn thân, đặt lại chân trụ |
| TremorNuclearMeltdown t24 | −8,36 | 0,00 | Giảm góc gập cộng dồn trên tám đốt đuôi |

![So sánh cùng tick với đường ngang ở Y bằng 0](ground.png)

- [x] Chỉnh chân, móng, cánh, vũ khí, vạt áo hoặc đuôi của 12 boss. Tách tên xương chân và cánh Warped Mosco, thêm tiền tố đốt cho giáp Void Worm. Giữ UUID xương.
- [x] Kiểm tra cấu trúc và ảnh nhúng của 22 boss, 8 tinh linh và 8 động vật. Trình kiểm tra một atlas chỉ nhận bản sao trong bộ nhớ sau khi xác nhận các mặt không tham chiếu ảnh phụ.
- [x] Dựng bản thử 22 rig, 375 bộ phận, kiểm tra 55 clip, liên kết pose, hồi chiêu, AI, atlas và nguồn chuẩn. Bộ kiểm tra dự án qua, dp_lint còn ba cảnh báo ngoài phần sửa ở hai lệnh chuyển chiều trong `enter_realm` và advancement `give_starter_book`.
- [ ] Thử trên Paper 26.3 và client vanilla. Bắt đầu với các mốc ở bảng trên, tiếp đến kiểm tra đổi pha, ngắt chiêu, góc nhìn thấp, nền dốc và độ lệch khi nội suy giữa hai lần cập nhật. Bản dựng local chỉ có tài nguyên Trip.

## V5 · Đạo cụ Lux

Cả 7 mẫu qua kiểm tra hình học Java của profile display. Sáu cảnh báo khoảng cách trục xoay còn lại nằm ở `corona`, `rune`, `wave` của hai mẫu, `rim` và `clock`. Những bộ phận này bao quanh tâm rỗng nên gốc đặt ở tâm. Vòng, dấu cộng, khe sóng, mảnh lửa và tinh thể rời có thể được công cụ báo là các cụm tách biệt. Xem [tỉ lệ gốc và mốc thời gian](MODEL.md) trước khi ghép.

![Bảy mẫu Lux cùng hai boss đổi tên xương, khung đầu dùng màu đất sét](props.png)

Tự đánh giá bản dựng không hạt ở góc xiên đạt 7/10 về độ dễ đọc và 7/10 về tạo hình. Có thể nhận ra khe và dấu tâm, nhưng cần kiểm tra góc nhìn sát đất, nền tuyết, độ tương phản khi tắt hạt và nhịp cảnh báo trong game. Chưa có đánh giá độc lập từ người chơi.

## V5 · Bản thử Luxtructosaurus (8 chiêu · 7 đạo cụ Zero-Shader)

**IMPLEMENTED · đã kiểm tra ngoại tuyến.** Gói thử tách biệt nằm trong `out/boss_v5_lux/` (không sửa `datapack/`, `resourcepack/`, `dist/` hay file nguồn `models/bosses/luxtructosaurus.bbmodel`).

- **Biên dịch:** `18` bộ phận thân Lux (`luxtructosaurus_v5.bbmodel`), `7` đạo cụ VFX (`v5_lux_atlas.png` `64×64` RGBA, Zero-Shader), **`718` hàm** `dp_boss/v5/lux/*`, dialog điều khiển `dialog/v5_lux_control.json` (`force/*` cho 8 chiêu + `luxmeteorstomp_dual`, `mode_auto`/`mode_manual`, `debug_on`/`debug_off`, `spawn_shelter`, `abort`).
- **Cơ chế chiến đấu cốt lõi (`DEV.md`):**
  - `LuxMeteorStomp`: khóa điểm `P`, đo trần `≥ 10.2b` (từ chối trước telegraph nếu thấp), parabol động `H = 8/12/15`, vòng `lux_warning` `×4` (`3.5b`), `12 HP` tâm / `7 HP` vành / `0` sau đá nguội, bản P3 `dual` trễ `12t` chung giới hạn `1` hit/người/lượt.
  - `LuxVolcanicEruption`: 3 miệng phun riêng (`t12/24/36`, `animate_local` theo đồng hồ từng miệng, xóa cục bộ `distance=..3`), phun `t32/44/56` (`10 HP`), nguội thành tối đa `3` đá `lux_shelter` (`240t`, giữ `tm.v5.shelter_hold`, tan `12t` sau khi hết khóa).
  - `LuxExtinctionCataclysm`: chốt khe `50°` (`lux_uplift`, khi có đá) hoặc `70°` (`lux_uplift_wide`, khi thiếu đá) qua `mark_safe_50`/`mark_safe_70` chừa tâm `r ≤ 2` nguy hiểm; quét liên tục `t40..54` (`5 HP`, nâng nếu đủ trần hoặc làm chậm nếu trần thấp), `slow_falling` gỡ riêng sau khi chạm đất, luồng nhiệt `t68` (`9 HP` loại trừ với sóng nâng ⇒ tối đa `9 HP`/người).
  - Chiêu 4–8 (`LuxBasaltJaw`, `LuxTailKiln`, `LuxAshLung`, `LuxObsidianRain`, `LuxHeartFracture` kèm nút khóa `tm.v5.heart_lock` phá trước `t32` để hủy đợt 2) đã nối đúng `contact_tick`, `cooldown_s`, `damage_cap_hp`.
- **Kiểm định ngoại tuyến (`tests/check_boss_v5_lux.py`):**
  - Khớp `8/8` mục `boss_studio/v5/skills.json`.
  - Monte Carlo AI (`30` lượt × `5` nhóm máu × `1`/`3` người): **`8/8` ID đều tới được**, `10/10` cặp chạy có đa dạng ngẫu nhiên, giữ cổng pha khi hồi máu, chặn U/CC liền kề và `air_lock`, từ chối 100% thiên thạch khi trần `< 10.2b`.
  - Bất biến hình học, 8/8 clip thân tiếp đất ở 20 TPS (`LuxMeteorStomp` thấp nhất `−0.017`, `LuxHeartFracture` `0.000`, 6 clip còn lại `0.000`), 7/7 đạo cụ đúng biên `[-16, 32]`, và `dp_lint.py --target 26.3` **`0` lỗi, `0` cảnh báo mới** trong `dp_boss/v5/`.
- **Kiểm tra thị giác ngoại tuyến (không hạt, 320px, sau khi sửa ngược dấu trục `X` trên rig `-Z` + chống đuôi `tail_base` ở Cataclysm):**

![Ba dáng trụ Lux V5 sau khi chỉnh dấu trục X và chống đuôi ở Y >= 0](lux_v5_poses.png)

  - **Readability:** **`8/10`** — phân biệt rõ 3 dáng ngay khi tắt tiếng/hạt (Núi Lửa cúi thấp về trước; Thiên Thạch nhấc chân phải + ngẩng cổ nhìn trời; Đại Họa dựng thẳng người mở ngực + đuôi chống sàn + gục đầu hồi phục).
  - **Art:** **`7/10`** — giữ nhịp sống lưng bazan nóng chảy và lộ rõ lõi ngực; điểm trừ còn lại: miệng `lower_jaw` hơi kín ở góc 3/4 và 7 đạo cụ mới render riêng ở `props.png`, chưa ghép chung trong game.
- **Còn chờ kiểm chứng thật (`TESTED`):**
  - [ ] Chạy trực tiếp trên Paper 26.3 + Vanilla Client 26.3 (1 người, tổ đội, trần thấp, hủy lượt, dỡ chunk, 2 Lux cạnh nhau, sát thương sau giáp, MSPT/`spark` và góc nhìn sát đất).
  - [ ] Xác minh `check_entity_atlas.py` trên bản `boss_v4_unified.zip` / `boss_v5_lux_unified.zip` đầy đủ (bản `--local` giữ 4 ảnh cũ có dấu cách/chữ hoa trong `textures/item/bom/`).

## V5 · Đợt 2 — World Boss Titans (`Void Worm`, `Tremorzilla`, `Hullbreaker` · 4/20 boss · 26/100 chiêu)

**IMPLEMENTED · đã kiểm tra ngoại tuyến.** Gói thử hợp nhất nằm trong `out/boss_v5_world/` (lớp trên `v4` + `Lux V5`, không sửa `datapack/`, `resourcepack/`, `dist/`, `models/bosses/` hay `tools/build_boss_v4.py`).

- **Biên dịch:** `18` bộ phận `void_worm` (`419` hàm), `17` bộ phận `tremorzilla` (`407` hàm), `17` bộ phận `hullbreaker` (`417` hàm) + `lux` (`718` hàm) = **`1961` hàm** `dp_boss/v5/*`; **`16` đạo cụ Zero-Shader** (`7` Lux + `9` mới, atlas `64×64` RGBA riêng `v5_<boss>_atlas.png`, cô lập chủ sở hữu bằng `tm.v5.wprop.{boss_id}`); 4 dialog điều khiển `dialog/v5_{lux,void_worm,tremorzilla,hullbreaker}_control.json`.
- **Sửa lỗi kiểm toán chung (áp dụng cho cả Lux và 3 World Boss):**
  1. Hàm `_at()` trước đây chỉ gắn `execute if score @s v5.time matches <tick>` vào dòng 1 của `hit_cmd()` đa dòng, khiến dòng `hit_apply` chạy mỗi tick từ `t=0` (10 vị trí ở Lux, 19 vị trí ở Wave 2). Đã bọc từng dòng và thêm kiểm tra hồi quy trong cả `check_boss_v5_lux.py` lẫn `check_boss_v5_world.py`.
  2. `tick_timers` trừ hết `v5.wait` trong lúc tung chiêu nên `rest` thoát ngay lập tức; đã thêm `v5.rec_t` vào `v5_ai.py`, lưu `m.recovery_t` khi `begin` và nạp lại `v5.wait = @s v5.rec_t` khi vào `rest` (đồng thời sửa phạt hụt `VoidTwinGate` thành `v5.rec_t 48`).
  3. `TremorReactor` dịch chuyển cầu theo hướng mặt boss (`positioned ^ ^1.5 ^<d>`) thay vì hướng nam mặc định (`yaw=0`).
  4. `HullbreakerBreach` đo trần `at @s` để chạy đúng cả khi ép chiêu thủ công không có `tm.v5.target`.
  5. Tách thẻ khe an toàn `tm.v5.in_gap.{boss_id}` cho `VoidWormCoilCrush`, `HullbreakerDepthCrush` và `HullbreakerWreck` nhằm tránh xung đột khi nhiều boss cạnh nhau.
- **Kiểm định ngoại tuyến (`tests/check_boss_v5_world.py`):**
  - Khớp `26/26` mục `boss_studio/v5/skills.json` qua 4 boss.
  - Monte Carlo AI (`30` lượt × `5` nhóm máu × `1`/`3` người): `void_worm` `6/6` (`10/10` đa dạng), `tremorzilla` `6/6` (`9/10`), `hullbreaker` `6/6` (`9/10`); từ chối **`30/30`** `HullbreakerBreach` khi `ceiling_clear < 6.0`.
  - Clip thân ở 20 TPS: `void_worm` `6/6` (`min_y=6.000`), `tremorzilla` `6/6` (`min_y=0.000`), `hullbreaker` `6/6` hữu hạn (`min_y=-60.706`, bơi dưới mặt phẳng nền).
  - Đạo cụ VFX: **`9/9`** file `.bbmodel` đạt `bbmodel_studio.py validate --tier vfx --target display --vfx` (`0` lỗi), biên `[-16, 32]`, góc xoay Java hợp lệ, UV `[0, 16]`, đường dẫn chữ thường MC 26.3, không shader.
  - `dp_lint.py --target 26.3`: **`0` lỗi, `0` cảnh báo mới** trong `dp_boss/v5/`.
- **Kiểm tra thị giác ngoại tuyến (360px, góc `iso`, không hạt, không shader):**

![Chín đạo cụ VFX Zero-Shader đợt 2: Void Worm, Tremorzilla, Hullbreaker](world_v5_props.png)

![Chín dáng trụ V5 đợt 2 sau khi chỉnh dấu cánh tay Tremorzilla, góc ngẩng Meltdown và biên độ cuộn Void Worm](world_v5_poses.png)

  - **Readability:** **`8.5/10`** — **Silent-Playback: PASS**, **Over-Correction: PASS**. `Void Worm` phân biệt rõ `Coil Crush` (cuộn vòng tròn), `Twin Gate` (lượn chữ S lao thẳng), `Rift Collapse` (vồng cao dựng đầu). `Tremorzilla` đã hạ tổng góc ngẩng `Meltdown` về `+21°` tự nhiên, dang rộng 2 tay đúng dấu (`+Z` trái / `-Z` phải), tách rõ với `Atomic Breath` và `Tail Quake`. `Hullbreaker` tách hẳn 3 trục: lao ngang (`Abyssal Lunge`), phóng vút lên trời (`Breach Leap`), chúi mũi xuống đáy (`Depth Crush`).
  - **Art:** **`7.5/10`** — 9 đạo cụ rõ khối và đúng bảng màu từng boss (tím/lục lam Void Worm, bazan/lục lam/xanh phản ứng Tremorzilla, xanh biển/tảo sáng/gỗ đắm Hullbreaker); điểm trừ còn lại: dáng `TremorAtomicBreath` hơi gọn ở góc `iso` và chưa có ảnh ghép boss + đạo cụ trực tiếp trong game.
- **Còn chờ kiểm chứng thật (`TESTED`):**
  - [ ] Thử trực tiếp `out/boss_v5_world/` trên Paper 26.3 + Vanilla Client 26.3 (1 người, tổ đội, trần thấp, đa boss cùng khu vực, phạt hụt `VoidTwinGate`, MSPT/`spark`, nội suy 2t và góc nhìn sát đất).

## V5 · Đợt 3 — Dev-Only: 2 Apex 6-chiêu & 8 Dungeon Lords 5-chiêu (`14/20` boss · `78/100` chiêu)

**IMPLEMENTED · đã kiểm tra ngoại tuyến (chỉ Phần 1 Dev chiến đấu).** Gói thử hợp nhất nằm trong `out/boss_v5_dev/` (lớp trên `v4` + `Lux V5` + `World Bosses V5`). **Không tạo/sửa file `.bbmodel` hay tài nguyên RP** — giữ nguyên 9 đạo cụ Wave 2 làm placeholder chờ bên dựng hình; toàn bộ 10 boss đợt 3 tái dùng pose V4 qua cầu nối `v4.time` và mở **`156` hook** `dp_boss/v5/<boss_id>/hook/<move_key>/{begin,tick,clear}` chờ gắn VFX/clip.

- **Phạm vi (`10` boss · `52` chiêu):** `forsaken` (`6`), `warped_mosco` (`6`), `mega_knight` (`5`), `redstone_golem` (`5`), `master_samurai` (`5`), `the_immortal` (`5`), `grimgar_bugbear` (`5`), `morbex_feared` (`5`), `blighted_marrow` (`5`), `blazing_devil` (`5`).
- **Tách luồng Shogun (`master_samurai`) không chạy trùng:** `dp_boss/tick.mcfunction` thêm `tag=!tm.v5.master_samurai` vào lời gọi `v4/tick`, còn `dp_boss/sync_core.mcfunction` rẽ nhánh `tag=tm.v5.master_samurai` sang `v5/master_samurai/tick` (tái dùng `tag=tm.v4.part` và `dp_boss/v4/pose/*`).
- **Kiểm định ngoại tuyến (`tests/check_boss_v5_dev.py`):**
  - Khớp `78/78` chiêu trong `boss_studio/v5/skills.json` qua `14` boss.
  - Monte Carlo AI (`30` lượt × `5` mức máu × `1`/`3` người): **`10/10` boss đạt `100%` ID** (`8/10`–`10/10` đa dạng), giữ cổng pha khi hồi máu, chặn U/CC liền kề; từ chối **`30/30`** khi trần thấp cho `MegaLeapSlam` (`<6.0`), `DevilInfernoDive` (`<5.0`), `MoscoLarva` (`<5.0`).
  - Gói ZIP + `dp_lint.py --target 26.3`: **`2762` hàm** `dp_boss/v5/*`, **`156` Part 2 hooks**, `14` dialog điều khiển, `0` dòng `hit_apply` thiếu cổng tick, `0` khoảng trắng kép, `0` lỗi, `0` cảnh báo mới trong `dp_boss/v5/`.
  - Kiểm tra cơ chế đặc trưng: `MegaIronCharge` (húc tường → `v5.rec_t 30`), `RedstoneMineField` (3 mìn cảm biến 60t), `ShogunParryCounter` (kiểm `HurtTime > 0`, 1 lần phản đòn), hồi máu qua `Health float 1` (`ImmortalSoulBite`, `MorbexSoulHarvest`, `MoscoBloodFrenzy`, `MoscoSiphon` 3 nhịp), vòng rỗng tâm (`MoscoPounceSlam`, `MoscoRotor`), `DevilBrimstoneNova` sóng xoay `+30°` và `ForsakenBell` chuông thật/giả.
- **Còn chờ kiểm chứng thật (`TESTED`):**
  - [ ] Thử trực tiếp `out/boss_v5_dev/` trên Paper 26.3 + Vanilla Client 26.3 (bao gồm chuyển đổi `Shogun` V4 → V5 không chạy trùng, cơ chế `HurtTime` đỡ đòn, mìn `RedstoneMineField`, hút máu `MoscoSiphon`, và ghép model/VFX khi bên dựng giao đủ hook Phần 2).

## V5 · Đợt 4 — Hoàn tất Phần 1 Dev (`20/20` boss · `100/100` chiêu)

**IMPLEMENTED · đã kiểm tra ngoại tuyến (chỉ Phần 1 Dev chiến đấu).** Gói `out/boss_v5_dev/` nay chứa đủ **`20/20` boss · `100/100` chiêu** (`4` boss Wave 1–2 + `16` boss Dev-only Wave 3–4). **Không tạo/sửa file `.bbmodel` hay RP** trong Wave 3–4; toàn bộ `16` boss Dev-only tái dùng pose V4 qua cầu nối `v4.time` và mở **`222` hook Phần 2** (`74 × 3` tại `dp_boss/v5/<boss_id>/hook/<move_key>/{begin,tick,clear}.mcfunction`).

- **6 boss mới đợt 4 (`22` chiêu):** `mimic` (`3`), `royal_guard` (`3`), `witch_kaidaia` (`4`, gồm `WitchSummonSisters` mở màn 1 lần), `fair_challenger` (`4`), `farseer` (`4`), `magnetron` (`4`).
- **Sửa lỗi AI bổ sung trong đợt 4:**
  1. Hỗ trợ `unlock="0"` qua `V5State.intro_done` và `tm.v5.intro_done` (`ai/select` + `ai/check_1`): đảm bảo `WitchSummonSisters` luôn chạy đúng 1 lần ở lượt 1 rồi khóa vĩnh viễn; đồng thời gỡ lời gọi `dp_boss/v4/arena/witch_kaidaia/witchsummonsisters` chạy đúp khỏi `spawn/witch_kaidaia.mcfunction` và thêm điều kiện `unless entity` ở `t18`/`t32`.
  2. Chỉ gán `v5.cd{ult_slot} 200` và kiểm lặp `ult_slot` khi boss thực sự có chiêu `unlock="U"`, tránh khóa nhầm chiêu slot `3` ở các boss 3–4 chiêu.
- **Kiểm định ngoại tuyến (`tests/check_boss_v5_dev.py`):**
  - Khớp **`100/100`** chiêu trong `boss_studio/v5/skills.json` qua đủ **`20/20`** boss.
  - Monte Carlo AI (`30` lượt × `5` nhóm máu × `1`/`3` người): **`16/16` boss Dev-only đạt `100%` ID** (`8/10`–`10/10` đa dạng), `WitchSummonSisters` mở 1 lần lượt 1 và khóa ở các lượt sau (`phase_0_locked`), từ chối **`30/30`** khi trần thấp cho `MegaLeapSlam`, `DevilInfernoDive`, `MoscoLarva`.
  - Gói ZIP + `dp_lint.py --target 26.3`: **`3159` hàm** `dp_boss/v5/*`, **`222` Part 2 hooks**, **`20` dialog điều khiển**, `0` lỗi `hit_apply` thiếu cổng tick, `0` khoảng trắng kép, `0` lỗi, `0` cảnh báo mới trong `dp_boss/v5/`.
  - Kiểm tra cơ chế đặc trưng đợt 4: `MimicLeapingChomp` phạt hụt `v5.rec_t 24`, `WitchHexPotion` (`minecraft:poison`), `WitchCovenRitual` (`distance=2.0..4.8` rỗng tâm), `ChallengerDuel` (`tm.v5.in_gap.fair_challenger`), `MagnetronScrap` (`distance=3.0..5.0`), `MagnetronRail` (`matches 28` & `matches 40`).
- **Còn chờ kiểm chứng thật (`TESTED`):**
  - [ ] Thử trực tiếp `out/boss_v5_dev/` trên **Paper 26.3 + Vanilla Client 26.3** (đủ 20/20 boss, đặc biệt `WitchSummonSisters` `t18`/`t32`, `Shogun` không chạy trùng V4, phạt hụt `Mimic`/`VoidTwinGate`/`MegaIronCharge`, đa boss cùng khu vực, sát thương sau giáp, MSPT/`spark`).
  - [ ] Gắn VFX/clip từ bên dựng hình vào `222` hook Phần 2 (và thay 9 `.bbmodel` placeholder Đợt 2 khi hoàn thiện).

## Công cụ và cách chạy lại

Nguồn [MythicExpansion tại dba9156](https://github.com/Locgg1712/MythicExpansion/tree/dba9156c988348cc42566a184b34373155b78569/.agents/skills) trên nhánh `feat/mc-art-direction-skill-and-env`. Ba skill trong `.agents/skills` gồm `minecraft-rpg-3d-modeling`, `mc-combat-vfx-art-direction` và `mc-classpack-recreation`. Cài trong phạm vi repo. Máy chủ MCP được kiểm tra qua stdio cục bộ, không yêu cầu plugin trên Paper.

Từ gốc repo, dùng Python 3.12 trong môi trường ảo. Dùng `requirements.txt` nếu chỉ cần kiểm tra file và bỏ qua bước MCP.

```sh
studio=.agents/skills/minecraft-rpg-3d-modeling
python -m pip install -r "$studio/requirements-mcp.txt"
(cd "$studio/scripts" && python -m unittest test_router test_pipeline)
python "$studio/scripts/test_mcp.py"
python boss_studio/v5/build_props.py
python boss_studio/v5/build_world_props.py
python tests/check_art_models.py
python tools/build_boss_v4.py --local
python tests/check_skill_clips.py --local
python tests/check_v4_ai.py
python tests/check_boss_studio.py
python tools/build_boss_v5_lux.py --local
python tests/check_boss_v5_lux.py
python tools/build_boss_v5_world.py --local
python tests/check_boss_v5_world.py
python tools/build_boss_v5_dev.py --local
python tests/check_boss_v5_dev.py
python tests/check_spirit_models.py
python tests/check_entity_atlas.py
python tests/validate.py
```
