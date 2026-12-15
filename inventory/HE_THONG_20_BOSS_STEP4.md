# 🐉 BÁCH KHOA 20 BOSS 3D — SỨC MẠNH, KỸ NĂNG, 3 PHASE & RƠI ĐỒ (`Paper 26.3`)

> **Kiến trúc kỹ thuật:** **22 model `.bbmodel` 256×256 chuẩn QA 93–98/100** trong `plugin-config/BetterModel/models/trip_*.bbmodel` (19 Boss + **3 chị em Phù Thủy riêng biệt** `Kaidaia`, `Malificaia`, `Sylvanaia`) + **32 cấu hình Mob MythicMobs** (`22` Boss + `9` Add `TRIP_ADD_*` + `1` Dummy `TRIP_DUMMY`) + **147 Skills MythicMobs 5.14** trọn bộ **Combat Redesign V3 (20/20 Boss)** + **14 Thủ Hộ Công Trình (Zero-Tick)** + **6 Bàn Tế Triệu Hồi Cố Định (không chế tạo được · 0 dòng lệnh!)** + **Đấu Trường La Mã Cổ Đại Tremorzilla 51×23×37** (`trip_monogatari:tremorzilla_arena`, Jigsaw 2 mảnh West+East; nguồn schematic: [Arena - Roman style](https://www.planetminecraft.com/project/arena-roman-style-survival-friendly/)) + **12 trang `Biên Niên Sử 20 Boss`**.  
> Tài liệu liên quan: [Combat Redesign V3 (20/20 Boss)](../specs/TRIP_MONOGATARI_BOSS_COMBAT_REDESIGN_V3.md) · [Đặc tả nền Chiêu thức & Telegraph VFX](../specs/TRIP_MONOGATARI_CHI_TIET_CHIEU_THUC_BOSS.md) · [Lộ trình người chơi từ A–Z](LO_TRINH_NGUOI_CHOI_TU_A_DEN_Z.md) · [Bách khoa 24 Phần Thưởng Boss V2 & 16 Cổ Vật](VU_KHI_VA_CO_VAT_STEP5.md)

---

## ⚙️ 1. Cơ Chế Chung Của Toàn Bộ Hệ Thống Boss

### A. Kháng Môi Trường & Chống "Đánh Lỗi / Cheese"
Tất cả 20 Boss 3D đều có:
- **Miễn nhiễm hoàn toàn (`0%` sát thương):** Rơi từ trên cao (`FALL`), kẹt tường (`SUFFOCATION`), ép đông (`CRAMMING`), chết đuối (`DROWNING`), không cháy nắng (`PreventSunburn`), không tự biến mất (`Despawn: false`).
- **Giảm `65%` sát thương nổ** (`BLOCK_EXPLOSION` & `ENTITY_EXPLOSION` chỉ còn `0.35×` — không thể dùng giường/TNT cheese).
- **Nhóm Boss Miễn Nhiễm Lửa/Dung Nham hoàn toàn (`FIRE / FIRE_TICK / LAVA / HOT_FLOOR = 0`):** `Redstone Golem`, `Void Worm`, `Warped Mosco`, `Tremorzilla`, `Luxtructosaurus`, `Blazing Devil`.

### B. Hệ Thống 3 Phase Chiến Đấu (Áp dụng cho 14 Boss lớn: Raid, Dungeon & World Boss)
- **Giai đoạn 1 (`100% → 65% HP`):** Đánh thường kết hợp luân phiên **2 Kỹ năng Chủ lực** (mỗi kỹ năng có vòng cảnh báo Telegraph **`0.8 giây` / `16 tick`** dưới chân Boss trước khi gây sát thương + **Làm chậm `Slowness II` 2 giây** + hất văng nhẹ `v=0.7, vy=0.35`).
- **Giai đoạn 2 (`< 65% HP` — Kích hoạt 1 lần):** Boss gầm lớn, vẽ vòng `end_rod` bán kính `6 block`, **hất văng người chơi trong `7 block`** (`v=1.2, vy=0.5`) và tự nhận **Kháng Sát Thương IV (`Resistance IV`) trong `2.5 giây`**!
- **Giai đoạn 3 — CUỒNG NỘ (`< 35% HP` — Kích hoạt 1 lần):** Boss gầm tiếng Wither, vẽ vòng `soul_fire_flame` bán kính `8 block`, **hất văng cực mạnh trong `8 block`** (`v=1.6, vy=0.65`), tự buff **Tốc Độ II (`Speed II`) + Sức Mạnh I (`Strength I`) suốt `30 giây`**!
- **Tuyệt Kỹ Cuối (Mở khóa từ `< 45% HP`):** Boss kích hoạt **Kỹ năng Thứ 3 (Ultimate)** cực mạnh với vòng lửa cảnh báo kéo dài **`1.4 giây` (`28 tick`)**, sát thương `22 → 38`, **Làm chậm `Slowness II` 4 giây** và hất văng dữ dội (`v=1.4, vy=0.65`).

### C. Cơ Chế Party Scaling V1 Theo Số Người (1 → 10 Người Trong Bán Kính `48 block`)
Được tính tự động bởi plugin Java `TripMonogatariCore` (`BossScalingCalculator` & `BossContributionTracker`):
- **Máu Boss đường cong giảm dần (Rework V1):** `HP_final = HP_base × (1 + a × (min(N, 10) - 1)^b)` *(dùng high-water mark số người và giữ nguyên % máu hiện tại để Boss không tự hồi hay tụt HP bất công giữa trận)*.
  - `MINI_BOSS`: `a = 0.35`, `b = 0.70` · `k_dmg = +6%` / người
  - `DUNGEON_BOSS`: `a = 0.50`, `b = 0.72` · `k_dmg = +8%` / người
  - `RAID_BOSS`: `a = 0.55`, `b = 0.72` · `k_dmg = +8%` / người
  - `WORLD_BOSS`: `a = 0.65`, `b = 0.75` · `k_dmg = +8%` / người
- **Trần Sát Thương:** Chỉ cộng tối đa `6` người thêm (**tối đa `+48%` DMG** cho Boss lớn, `+36%` cho Mini-Boss) để tránh tình trạng 1-shot.
- **Đóng Góp Đa Vai Trò & BXH Tổ Đội:** Tính tổng điểm từ **Sát thương thực + Hồi máu thực (`0.65×`, chống overheal & tự gây sát thương trong `4s`) + Chống chịu/Đỡ đòn (`0.55×`, có trần)** — người chơi đạt `>= 10%` tổng điểm (và `>= 25đ`) được vinh danh & nhận thưởng tổ đội.

| Hạng Boss (Ví dụ HP gốc) | 1 Người | 2 Người | 4 Người | 6 Người | 10 Người (Tối đa) |
|---|---|---|---|---|---|
| **Mini-Boss** *(VD: Magnetron `460 HP`)* | `460 HP` (`1.00×` DMG) | `621 HP` (`1.06×`) | `807 HP` (`1.18×`) | `957 HP` (`1.30×`) | `1.209 HP` (`1.36×` Trần) |
| **Raid Boss** *(VD: Shogun `1.150 HP`)* | `1.150 HP` (`1.00×` DMG) | `1.783 HP` (`1.08×`) | `2.545 HP` (`1.24×`) | `3.166 HP` (`1.40×`) | `4.228 HP` (`1.48×` Trần) |
| **World Boss** *(VD: Void Worm `2.600 HP`)* | `2.600 HP` (`1.00×` DMG) | `4.290 HP` (`1.08×`) | `6.453 HP` (`1.24×`) | `8.248 HP` (`1.40×`) | `11.381 HP` (`1.48×` Trần) |
| **Apex World Boss** *(Luxtructosaurus `3.200 HP`)* | `3.200 HP` (`1.00×` DMG) | `5.280 HP` (`1.08×`) | `7.942 HP` (`1.24×`) | `10.151 HP` (`1.40×`) | `14.007 HP` (`1.48×` Trần) |

### D. Cơ Chế Combat Redesign V3 (Trọn Bộ `20/20` Boss — `IMPLEMENTED`)
Tích hợp đồng bộ giữa `MythicMobs 5.14`, `BossMechanicsEngine` / `BossMechanicsListener` và `boss-mechanics.yml`:
- **Phase Gate & Chuyển Pha (`65% / 45% / 35%`, Mini-Boss `50%`):** Chặn sát thương vượt ngưỡng tức thì, khóa miễn thương chuyển pha `2.5s` để cơ chế chữ ký kịp xuất hiện.
- **Recovery / Parry / Interrupt Window (`/trip admin <recover|parry|interrupt>`):** Sau chiêu lớn/Ultimate hoặc phá thế đỡ (`Fair Challenger`, `Shogun`), phá Đèn Dụ (`Hullbreaker`), dụ nhảy hụt (`Mimic`) hay phá trụ/túi huyết (`Redstone Golem`, `Warped Mosco`, `Luxtructosaurus`), Boss mở cửa sổ nhận thêm `+15% → +50%` sát thương trong `1.2s–8.0s`.
- **Donut Vùng An Toàn & Kéo Bounded:** Các Ultimate diện rộng (`Tremorzilla`, Tam Tỷ Phù Thủy, `Redstone Golem`, `The Immortal`, `Blazing Devil`, `Blighted Marrow`, `The Forsaken`, `Hullbreaker`, `Void Worm`, `Luxtructosaurus`) đều có vòng/khe an toàn rõ ràng và giới hạn lực hút `v <= 3.5`.
- **World Boss Solo Factor (`N = 1`):** Giảm còn **`×0.75 HP` & `×0.85 DMG`** cho người chơi solo World Boss T3–T5, giữ nguyên 100% phần thưởng.
- **Boss Fatigue 24h & Rank Bàn Tế I–III:** Đánh lặp quá 2 lần/24h giảm EXP (`50%`) và quá 4 lần giảm Trophy (`50%`); dùng Trophy dư tại `/trip rank` nâng vũ khí/pháp khí/di vật Boss tối đa Rank III (`+4% DMG`/cấp).

---

## 📊 2. Bảng Xếp Hạng Nhanh Toàn Bộ 20 Boss 3D (Theo Độ Khó)

| # | Boss | Hạng / Tier | HP | Đánh thường | Giáp | Tốc / KB | Rơi Mắt 100% | Vũ khí rơi trực tiếp (`25%`) |
|---|---|---|---|---|---|---|---|---|
| 1 | **Mimic** | Mini (T1) | `220` | `10` | `8` | `0.33 / 60%` | `rogue_eye` | Đoản Kiếm Răng Vàng Mimic **+ 100% Cổ Vật!** |
| 2 | **Royal Guard** | Mini (T2) | `320` | `10` | `10` | `0.28 / 80%` | — | Đại Khiên Hoàng Gia Tyr |
| 3 | **Tam Tỷ Phù Thủy (Kaidaia)** | Mini (T2) | `320` *(+2×260)* | `10` | `6` | `0.30 / 65%` | `witch_eye` | Quyền Trượng Tam Tỷ Phù Thủy |
| 4 | **Fair Challenger** | Mini (T2) | `360` | `11` | `10` | `0.32 / 70%` | `cold_eye` | Ấn Tín Đấu Trường Sa Ngã *(Curio Ring)* |
| 5 | **Farseer** | Mini (T3) | `420` | `12` | `8` | `0.34 / 70%` | `cryptic_eye` | Nhãn Cầu Tiên Tri Farseer *(Curio Necklace)* |
| 6 | **Magnetron** | Mini (T3) | `460` | `13` | `14` | `0.26 / 90%` | `lost_eye` | Lôi Búa Từ Trường Mjolnir |
| 7 | **The Immortal** | Dungeon (T2) | `620` | `12` | `8` | `0.30 / 75%` | `undead_eye` | Lõi Linh Hồn Bất Tử *(Curio Belt)* |
| 8 | **Mega Knight** | Raid (T2) | `680` | `13` | `12` | `0.28 / 85%` | `corrupted_eye` | Bao Tay Thiết Kỵ *(Curio Hands — Phản công)* |
| 9 | **Grimgar** | Dungeon (T2) | `680` | `14` | `10` | `0.30 / 85%` | `evil_eye` | Chiến Phủ Cuồng Nộ Grimgar |
| 10 | **Morbex** | Dungeon (T3) | `820` | `15` | `10` | `0.32 / 80%` | `undead_eye` | Ấn Ký Gặt Hồn Morbex *(Curio Ring)* |
| 11 | **Blighted Marrow** | Dungeon (T3) | `860` | `14` | `12` | `0.31 / 85%` | `undead_eye` | Chuông Ôn Dịch Blighted *(Pháp Khí 12s CD)* |
| 12 | **Redstone Golem** 🔥 | Raid (T2) | `900` | `14` | `10` | `0.25 / 90%` | `corrupted_eye` | Chiến Búa Lõi Redstone |
| 13 | **Blazing Devil** 🔥 | Dungeon (T3) | `920` | `15` | `12` | `0.33 / 85%` | `nether_eye` | Đại Rìu Ác Quỷ Địa Ngục |
| 14 | **Shogun — Kiếm Thánh** | Raid (T3) | `1.150` | `16` | `12` | `0.35 / 80%` | `magical_eye` | Yêu Đao Muramasa Của Shogun |
| 15 | **The Forsaken** | Dungeon (T4) | `1.350` | `19` | `14` | `0.36 / 95%` | `wither_eye` | Lưỡi Hái Hắc Ám The Forsaken |
| 16 | **Warped Mosco** 🔥 | World (T3) | `1.450` | `16` | `11` | `0.34 / 90%` | `cursed_eye` | Găng Tay Huyết Tương Mosco |
| 17 | **Hullbreaker** | World (T4) | `2.200` | `18` | `14` | `0.34 / 95%` | `guardian_eye` | Lõi Thủy Triều Vực Thẳm (`25%`) + Đinh Ba Aegir (`20%`) |
| 18 | **Tremorzilla** 🔥 | World (T4) | `2.500` | `22` | `16` | `0.28 / 100%` | `exotic_eye` | Lõi Phản Ứng Sơ Khai Tremor *(Pháp Khí 14s CD)* |
| 19 | **Void Worm** 🔥 | World (T4) | `2.600` | `20` | `14` | `0.36 / 100%` | — | Cầu Dẫn Khe Nứt Void *(Pháp Khí 10s CD)* |
| 20 | **Luxtructosaurus** 🔥 | World (T5) | **`3.200`** | **`24`** | **`18`** | `0.30 / 100%` | `nether_eye` | **Đại Kiếm Nhật Thực Sunbreak (`25%`) + Thánh Ấn Hộ Mệnh (`20%`)** |

*(🔥 = Miễn nhiễm hoàn toàn Lửa & Dung Nham. Tất cả 20 Boss đều rơi `450 EXP` + `100%` Chiến Lợi Phẩm Boss để rèn chắc chắn Vũ Khí tại Bàn Tế Rèn!)*

---

## ⚔️ 3. Chi Tiết Sức Mạnh & Bộ Kỹ Năng Từng Boss

### NHÓM I — 6 MINI-BOSS (TIER 1–3 · Không có Phase 3, tập trung vào 2 kỹ năng đặc trưng)

#### 1. Mimic (`TRIP_BOSS_MIMIC` · Tier 1)
- **Chỉ số:** `220 HP` · `10 DMG` · `8 Giáp` · Tốc `0.33` · Kháng đẩy lùi `60%`
- **Nơi gặp:** Hầm ngục, Đền Rừng & Hầm Mỏ.
- **Kỹ năng:**
  - **Quất Lưỡi (`MimicTongueLash`)** *(Chu kỳ `5.5s`)*: Telegraph `0.8s` → quất AoE **`6 block`**, gây **`12` sát thương** + Slowness II `2s` + hất văng.
  - **Nhảy Vồ Ngoạm (`MimicLeapingChomp`)** *(Chu kỳ `8.5s`)*: Telegraph `0.8s` → táp AoE **`5 block`**, gây **`15` sát thương** + Slowness II `2s`.
- **Phần thưởng nổi bật:** `100%` **Cổ Vật ngẫu nhiên (`random_artifact`)**, `100%` **Mắt Rừng Rậm (`rogue_eye`)**, `100%` Trophy, `25%` **Đoản Kiếm Răng Vàng Mimic**.

#### 2. Royal Guard (`TRIP_BOSS_ROYAL_GUARD` · Tier 2)
- **Chỉ số:** `320 HP` · `10 DMG` · `10 Giáp` · Tốc `0.28` · Kháng đẩy lùi `80%`
- **Nơi gặp:** Pháo đài & Dinh thự Illager.
- **Kỹ năng:**
  - **Đâm Thương Hoàng Gia (`GuardSpearThrust`)** *(Chu kỳ `6.5s`)*: Telegraph `0.8s` → **`13` sát thương** trong `5 block` + Slowness II `2s`.
  - **Tường Khiên Phalanx (`GuardPhalanxWall`)** *(Chu kỳ `11s`)*: Telegraph `0.8s` → húc khiên **`10` sát thương** trong `5 block` + hất văng & Slowness II `2s`.
- **Phần thưởng:** `100%` Trophy, `25%` **Đại Khiên Hoàng Gia Tyr**.

#### 3. Tam Tỷ Phù Thủy — Witch Sisters (`TRIP_BOSS_WITCH_KAIDAIA` · Tier 2)
- **Chỉ số:** Chị cả **Kaidaia** `320 HP` (`10 DMG`, `6 Giáp`) + **ngay khi xuất hiện tự triệu hồi 2 chị em đồng minh**:
  - **Malificaia** (`260 HP`, `10 DMG`, `5 Giáp`) — liên tục ném `WitchHexPotion` mỗi `7s`!
  - **Sylvanaia** (`260 HP`, `9 DMG`, `5 Giáp`) — liên tục niệm `WitchCovenRitual` mỗi `9s`!
  - *(Tổng máu cả 3 chị em: **`840 HP`**!)*
- **Nơi gặp / Triệu hồi:** Tìm **Bàn Tế Triệu Hồi cố định** tại Biệt Thự / Vòng Tròn Phù Thủy giữa đầm lầy mù sương → **ném (`Q`) Chén Độc Tam Tỷ** lên mặt bệ *(0 dòng lệnh!)*.
- **Kỹ năng:**
  - **Gọi Tam Tỷ (`WitchSummonSisters`)** *(Ngay lúc xuất hiện)*: Gọi đồng thời `Malificaia` và `Sylvanaia` trong bán kính `3 block`.
  - **Lọ Độc Nguyền (`WitchHexPotion`)** *(Chu kỳ `6.5s`)*: AoE rộng **`12 block`**, gây **`13` sát thương** + Slowness II `2s`.
  - **Nghi Lễ Hắc Ám (`WitchCovenRitual`)** *(Chu kỳ `11s`)*: Nổ hơi rồng AoE **`10 block`**, gây **`15` sát thương** + Slowness II `2s`.
- **Mẹo khắc chế:** Dồn sát thương hạ **Malificaia** và **Sylvanaia** trước để tránh bị chồng 3 vòng AoE cùng lúc.
- **Phần thưởng (từ Kaidaia):** `100%` **Mắt Phù Thủy (`witch_eye`)**, `100%` Trophy, `25%` **Quyền Trượng Tam Tỷ Phù Thủy**.

#### 4. Fair Challenger — Kỵ Sĩ Sa Ngã (`TRIP_BOSS_FAIR_CHALLENGER` · Tier 2)
- **Chỉ số:** `360 HP` · `11 DMG` · `10 Giáp` · Tốc `0.32` · Kháng đẩy lùi `70%`
- **Nơi gặp:** Tàn tích Hoàng gia / Tháp Tuyết.
- **Kỹ năng:**
  - **Trảm Vương Quyền (`ChallengerRoyalCleave`)** *(Chu kỳ `6.5s`)*: AoE `5 block`, **`14` sát thương** + Slowness II `2s`.
  - **Đâm Phán Quyết (`ChallengerJudgmentThrust`)** *(Chu kỳ `10s`)*: AoE `6 block`, **`17` sát thương** + hất văng & Slowness II `2s`.
- **Phần thưởng:** `100%` **Mắt Băng Giá (`cold_eye`)**, `100%` Trophy, `25%` **Ấn Tín Đấu Trường Sa Ngã** *(Di vật Curios `RING`/Tay Phụ)*.

#### 5. Farseer — Nhà Tiên Tri Hư Không (`TRIP_BOSS_FARSEER` · Tier 3)
- **Chỉ số:** `420 HP` · `12 DMG` · `8 Giáp` · Tốc `0.34` *(rất nhanh)* · Kháng đẩy lùi `70%`
- **Nơi gặp:** Vùng biên giới, Tháp Cổ & The End.
- **Kỹ năng:**
  - **Tia Tâm Linh (`FarseerPsychicBeam`)** *(Chu kỳ `7s`)*: Tầm cực xa **`14 block`**, gây **`16` sát thương** + Slowness II `2s`.
  - **Nghiền Nát Tâm Trí (`FarseerMindShatter`)** *(Chu kỳ `11s`)*: AoE **`9 block`**, gây **`15` sát thương** + Slowness II `2s`.
- **Phần thưởng:** `100%` **Mắt Cổ Ngữ (`cryptic_eye`)**, `100%` Trophy, `25%` **Nhãn Cầu Tiên Tri Farseer** *(Di vật Curios `NECKLACE`/Tay Phụ)*.

#### 6. Magnetron — Khổng Lồ Từ Trường (`TRIP_BOSS_MAGNETRON` · Tier 3)
- **Chỉ số:** `460 HP` · `13 DMG` · **`14 Giáp`** *(rất trâu)* · Tốc `0.26` · Kháng đẩy lùi `90%`
- **Nơi gặp:** Hầm Mỏ Sâu (Hopo Mineshaft) & Hang Từ.
- **Kỹ năng:**
  - **Lực Hút Từ Trường (`MagnetronMagneticPull`)** *(Chu kỳ `7.5s`)*: AoE **`10 block`**, gây **`14` sát thương** điện + Slowness II `2s`.
  - **Tia Phân Cực Sấm Sét (`MagnetronPolarityBeam`)** *(Chu kỳ `11s`)*: AoE **`12 block`**, gây **`18` sát thương** + Slowness II `2s`.
- **Phần thưởng:** `100%` **Mắt Mỏ Cổ (`lost_eye`)**, `100%` Trophy, `25%` **Lôi Búa Từ Trường Mjolnir**.

---

### NHÓM II — 3 RAID BOSS (TIER 2–3 · Có đủ 3 Phase + Tuyệt Kỹ `<45% HP`)

#### 7. Mega Knight (`TRIP_BOSS_MEGA_KNIGHT` · Raid Tier 2)
- **Chỉ số:** `680 HP` · `13 DMG` · `12 Giáp` · Tốc `0.28` · Kháng đẩy lùi `85%`
- **Nơi gặp:** Raid Làng / Pillager Outpost Overhaul.
- **Bộ 3 Kỹ năng:**
  - **Nhảy Đập Chùy (`MegaLeapSlam`)** *(Chu kỳ `8.5s`)*: AoE `6 block`, **`18` sát thương** + Slowness II `2s`.
  - **Xung Phong Thiết Giáp (`MegaIronCharge`)** *(Chu kỳ `12s`)*: AoE `5 block`, **`16` sát thương** + hất văng.
  - **💥 Tuyệt Kỹ `<45% HP` — Liên Hoàn Địa Chấn (`MegaQuakeCombo`)** *(Chu kỳ `24s`, Telegraph `1.4s`)*: AoE **`10 block`**, **`24` sát thương** + Slowness II `4s` + hất văng mạnh.
- **Phần thưởng:** `100%` **Mắt Tha Hóa (`corrupted_eye`)**, `100%` Trophy, `25%` **Bao Tay Thiết Kỵ** *(Curio Hands — chịu đòn tích 3 Chấn Lực & phản chấn `10s CD`)*.

#### 8. Redstone Golem 🔥 (`TRIP_BOSS_REDSTONE_GOLEM` · Raid Tier 2)
- **Chỉ số:** `900 HP` · `14 DMG` · `10 Giáp` · Tốc `0.25` · Kháng đẩy lùi `90%` · **Miễn nhiễm Lửa/Lava**
- **Nơi gặp:** Đợt cuối Raid Làng / Pháo đài Illager.
- **Bộ 3 Kỹ năng:**
  - **Đập Đất Lõi Redstone (`RedstoneSlam`)** *(Chu kỳ `8s`)*: AoE `6 block`, **`16` sát thương** + tia dung nham.
  - **Bãi Mìn Redstone (`RedstoneMineField`)** *(Chu kỳ `13s`)*: AoE **`9 block`**, **`18` sát thương**.
  - **💥 Tuyệt Kỹ `<45% HP` — Quá Tải Lõi Lò (`RedstoneOverload`)** *(Chu kỳ `26s`, Telegraph `1.4s`)*: Sóng âm nổ AoE **`12 block`**, **`26` sát thương** + hất văng cực mạnh!
- **Phần thưởng:** `100%` **Mắt Tha Hóa (`corrupted_eye`)**, `100%` Trophy, `25%` **Chiến Búa Lõi Redstone**.

#### 9. Shogun — Kiếm Thánh (`TRIP_BOSS_SHOGUN` · Raid Tier 3)
- **Chỉ số:** `1.150 HP` · `16 DMG` · `12 Giáp` · **Tốc `0.35`** *(cực cơ động)* · Kháng đẩy lùi `80%`
- **Nơi gặp:** Đợt cuối Raid / Woodland Mansion Overhaul.
- **Bộ 3 Kỹ năng:**
  - **Lướt Cư Hợp (`ShogunIaidoDash`)** *(Chu kỳ `7.5s`)*: AoE `6 block`, **`20` sát thương**.
  - **Phản Đòn Kiếm Thánh (`ShogunParryCounter`)** *(Chu kỳ `11s`)*: AoE `5 block`, **`18` sát thương**.
  - **💥 Tuyệt Kỹ `<45% HP` — Huyết Phong Bão Kiếm (`ShogunCrimsonStorm`)** *(Chu kỳ `24s`, Telegraph `1.4s`)*: AoE **`11 block`**, **`28` sát thương** + Slowness II `4s`.
- **Phần thưởng:** `100%` **Mắt Huyền Thuật (`magical_eye`)**, `100%` Trophy, `25%` **Yêu Đao Muramasa Của Shogun**.

---

### NHÓM III — 6 DUNGEON BOSS (TIER 2–4 · Có đủ 3 Phase + Tuyệt Kỹ `<45% HP`)

#### 10. The Immortal (`TRIP_BOSS_THE_IMMORTAL` · Dungeon Tier 2)
- **Chỉ số:** `620 HP` · `12 DMG` · `8 Giáp` · Tốc `0.30` · Kháng đẩy lùi `75%`
- **Nơi gặp:** Hầm mộ Undead & Dungeons & Taverns.
- **Bộ 3 Kỹ năng:**
  - **Độn Thổ Tập Kích (`ImmortalBurrowAmbush`)** *(Chu kỳ `8.5s`)*: AoE `6 block`, **`15` sát thương**.
  - **Cắn Xé Linh Hồn (`ImmortalSoulBite`)** *(Chu kỳ `11.5s`)*: AoE `5 block`, **`17` sát thương**.
  - **💥 Tuyệt Kỹ `<45% HP` — Sóng Bất Tử (`ImmortalUndyingSurge`)** *(Chu kỳ `23s`, Telegraph `1.4s`)*: AoE **`10 block`**, **`22` sát thương**.
- **Phần thưởng:** `100%` **Mắt Bất Tử (`undead_eye`)**, `100%` Trophy, `25%` **Lõi Linh Hồn Bất Tử** *(Di vật Curios `BELT`/Tay Phụ)*.

#### 11. Grimgar — Chiến Tướng Bugbear (`TRIP_BOSS_GRIMGAR` · Dungeon Tier 2)
- **Chỉ số:** `680 HP` · `14 DMG` · `10 Giáp` · Tốc `0.30` · Kháng đẩy lùi `85%`
- **Nơi gặp:** Hầm ngục Rừng & Dungeons & Taverns.
- **Bộ 3 Kỹ năng:**
  - **Chùy Nghiền Địa Chấn (`GrimgarEarthquakeSmash`)** *(Chu kỳ `7.5s`)*: AoE `7 block`, **`18` sát thương**.
  - **Bổ Rìu Cuồng Nộ (`GrimgarFrenzyCleave`)** *(Chu kỳ `10s`)*: AoE `6 block`, **`16` sát thương**.
  - **💥 Tuyệt Kỹ `<45% HP` — Chiến Tướng Càn Quét (`GrimgarWarlordRampage`)** *(Chu kỳ `22s`, Telegraph `1.4s`)*: AoE **`10 block`**, **`24` sát thương**.
- **Phần thưởng:** `100%` **Mắt Tham Lam (`evil_eye`)**, `100%` Trophy, `25%` **Chiến Phủ Cuồng Nộ Grimgar**.

#### 12. Morbex — Kẻ Gieo Kinh Hoàng (`TRIP_BOSS_MORBEX` · Dungeon Tier 3)
- **Chỉ số:** `820 HP` · `15 DMG` · `10 Giáp` · Tốc `0.32` · Kháng đẩy lùi `80%`
- **Nơi gặp:** Tháp Phù Thủy / Structory Towers / Dungeon.
- **Bộ 3 Kỹ năng:**
  - **Loạt Đạn Kinh Hoàng (`MorbexDreadBarrage`)** *(Chu kỳ `7.5s`)*: Tầm xa **`14 block`**, **`18` sát thương**.
  - **Nghi Lễ Hư Không (`MorbexVoidRitual`)** *(Chu kỳ `11.5s`)*: AoE **`9 block`**, **`20` sát thương**.
  - **💥 Tuyệt Kỹ `<45% HP` — Gặt Hái Linh Hồn (`MorbexSoulHarvest`)** *(Chu kỳ `23s`, Telegraph `1.4s`)*: AoE **`13 block`**, **`26` sát thương**.
- **Phần thưởng:** `100%` **Mắt Bất Tử (`undead_eye`)**, `100%` Trophy, `25%` **Ấn Ký Gặt Hồn Morbex** *(Di vật Curios `RING`/Tay Phụ)*.

#### 13. Blighted Marrow — Xương Cốt Dịch Bệnh (`TRIP_BOSS_BLIGHTED_MARROW` · Dungeon Tier 3)
- **Chỉ số:** `860 HP` · `14 DMG` · `12 Giáp` · Tốc `0.31` · Kháng đẩy lùi `85%`
- **Nơi gặp:** Hầm Mộ Cổ & Stronghold.
- **Bộ 3 Kỹ năng:**
  - **Bùng Nổ Dịch Bệnh (`MarrowPlagueNova`)** *(Chu kỳ `8s`)*: AoE `8 block`, **`17` sát thương**.
  - **Chém Mục Rữa (`MarrowBlightCleave`)** *(Chu kỳ `10.5s`)*: AoE `6 block`, **`18` sát thương**.
  - **💥 Tuyệt Kỹ `<45% HP` — Bão Ôn Dịch (`MarrowPestilenceStorm`)** *(Chu kỳ `23s`, Telegraph `1.4s`)*: AoE **`12 block`**, **`25` sát thương**.
- **Phần thưởng:** `100%` **Mắt Bất Tử (`undead_eye`)**, `100%` Trophy, `25%` **Chuông Ôn Dịch Blighted** *(Pháp Khí Chuột Phải `12s CD`)*.

#### 14. Blazing Devil — Ác Quỷ Địa Ngục 🔥 (`TRIP_BOSS_BLAZING_DEVIL` · Dungeon Tier 3)
- **Chỉ số:** `920 HP` · `15 DMG` · `12 Giáp` · Tốc `0.33` · Kháng đẩy lùi `85%` · **Miễn nhiễm Lửa/Lava**
- **Nơi gặp:** Pháo đài Nether (DnT / Incendium).
- **Bộ 3 Kỹ năng:**
  - **Đinh Ba Địa Ngục (`DevilHellfireTrident`)** *(Chu kỳ `7.5s`)*: Tầm xa **`12 block`**, **`19` sát thương**.
  - **Lao Xuống Hỏa Ngục (`DevilInfernoDive`)** *(Chu kỳ `11s`)*: AoE `8 block`, **`20` sát thương**.
  - **💥 Tuyệt Kỹ `<45% HP` — Tân Tinh Lưu Huỳnh (`DevilBrimstoneNova`)** *(Chu kỳ `23s`, Telegraph `1.4s`)*: AoE **`13 block`**, **`27` sát thương**.
- **Phần thưởng:** `100%` **Mắt Địa Ngục (`nether_eye`)**, `100%` Trophy, `25%` **Đại Rìu Ác Quỷ Địa Ngục**.

#### 15. The Forsaken — Kẻ Bị Ruồng Bỏ (`TRIP_BOSS_THE_FORSAKEN` · Dungeon Tier 4)
- **Chỉ số:** **`1.350 HP`** · **`19 DMG`** · **`14 Giáp`** · **Tốc `0.36`** *(nhanh nhất game!)* · Kháng đẩy lùi `95%`
- **Nơi gặp:** Ancient City Overhaul / Hang Bóng Tối Deep Dark.
- **Bộ 3 Kỹ năng:**
  - **Tiếng Thét Sóng Âm (`ForsakenSonicScreech`)** *(Chu kỳ `8s`)*: Tầm cực xa **`15 block`**, **`24` sát thương**!
  - **Vồ Bóng Tối (`ForsakenShadowPounce`)** *(Chu kỳ `10.5s`)*: AoE `8 block`, **`22` sát thương**.
  - **💥 Tuyệt Kỹ `<45% HP` — Bóng Tối Vực Thẳm (`ForsakenAbyssalDarkness`)** *(Chu kỳ `24s`, Telegraph `1.4s`)*: AoE **`14 block`**, **`30` sát thương**!
- **Phần thưởng:** `100%` **Mắt Hắc Ám (`wither_eye`)**, `100%` Trophy, `25%` **Lưỡi Hái Hắc Ám The Forsaken**.

---

### NHÓM IV — 5 WORLD BOSS TỐI THƯỢNG (TIER 3–5 · Triệu Hồi Nghi Thức & Party Scaling `+60% HP/người`)

#### 16. Warped Mosco — Quái Vật Huyết Tương 🔥 (`TRIP_BOSS_WARPED_MOSCO` · World Tier 3)
- **Chỉ số:** `1.450 HP` · `16 DMG` · `11 Giáp` · Tốc `0.34` · Kháng đẩy lùi `90%` · **Miễn nhiễm Lửa/Lava**
- **Cách triệu hồi:** Chế **Bọc Huyết Tương Biến Dị / Túi Máu Warped** (`4 Nấm Warped + 4 Nấm Crimson + 1 Que Quỷ Lửa`) → tìm **Bàn Tế Triệu Hồi** tại Tiền Đồn / Tháp Nấm Xanh Warped ở **The Nether** rồi **ném (`Q`) lên mặt bệ** *(0 dòng lệnh!)*.
- **Bộ 3 Kỹ năng:**
  - **Vồ Đập Trọng Lực (`MoscoPounceSlam`)** *(Chu kỳ `7.5s`)*: AoE `7 block`, **`20` sát thương**.
  - **Phun Tia Huyết Tương (`MoscoHemolymphSpray`)** *(Chu kỳ `11s`)*: Tầm **`12 block`**, **`18` sát thương**.
  - **💥 Tuyệt Kỹ `<45% HP` — Cuồng Huyết (`MoscoBloodFrenzy`)** *(Chu kỳ `23s`, Telegraph `1.4s`)*: AoE **`11 block`**, **`28` sát thương**.
- **Phần thưởng:** `100%` **Mắt Nguyền Rủa (`cursed_eye`)**, `100%` Trophy, `25%` **Găng Tay Huyết Tương Mosco** *(đòn 3 `6s CD` hồi `4 HP`)*.

#### 17. Hullbreaker — Cự Thú Vực Thẳm (`TRIP_BOSS_HULLBREAKER` · World Tier 4)
- **Chỉ số:** `2.200 HP` · `18 DMG` · `14 Giáp` · Tốc `0.34` · Kháng đẩy lùi `95%`
- **Cách triệu hồi:** Chế **Ngọc Trai / Chuông Vực Thẳm** (`4 Mảnh Prismarine + 4 Vỏ Ốc + 1 Trái Tim Đại Dương`) → lặn tìm **Bàn Tế Triệu Hồi** tại Đền Đinh Ba / Thành Phố Biển Sâu ở **Đại Dương Sâu** rồi **ném (`Q`) lên mặt bệ** *(0 dòng lệnh!)*.
- **Bộ 3 Kỹ năng:**
  - **Lao Vực Sâu (`HullbreakerAbyssalLunge`)** *(Chu kỳ `8s`)*: AoE **`12 block`**, **`22` sát thương**.
  - **Xoáy Nước Khổng Lồ (`HullbreakerMaelstrom`)** *(Chu kỳ `11s`)*: AoE `10 block`, **`20` sát thương**.
  - **💥 Tuyệt Kỹ `<45% HP` — Áp Suất Hủy Diệt (`HullbreakerDepthCrush`)** *(Chu kỳ `25s`, Telegraph `1.4s`)*: AoE **`14 block`**, **`30` sát thương**.
- **Phần thưởng:** `100%` **Mắt Biển Sâu (`guardian_eye`)**, `100%` Trophy, `25%` **Lõi Thủy Triều Vực Thẳm** *(Di vật Curios `NECKLACE`/Tay Phụ)* + **`20%` Đinh Ba Hải Thần Aegir (3D)**!

#### 18. Tremorzilla — Quái Thú Hạt Nhân 🔥 (`TRIP_BOSS_TREMORZILLA` · World Tier 4)
- **Chỉ số:** `2.500 HP` · `22 DMG` · **`16 Giáp`** · Tốc `0.28` · **Kháng đẩy lùi `100%`** · **Miễn nhiễm Lửa/Lava**
- **Cách triệu hồi:** Chế **Lõi Hạt Nhân / Thanh Nhiên Liệu Uranium** (`4 Ngọc Lục Bảo + 4 Bụi Đá Sáng + 1 Khối Kim Cương`) → tìm **Đấu Trường La Mã Cổ Đại Tremorzilla 51×23×37** *(đấu trường đá nhiều tầng treo cờ đỏ ngoài trời ở Badlands / Núi Đá)* rồi **ném (`Q`) lên bệ đá tím chính giữa sàn cát** *(0 dòng lệnh!)*.
- **Bộ 3 Kỹ năng:**
  - **Hơi Thở Nguyên Tử (`TremorAtomicBreath`)** *(Chu kỳ `9s`)*: Tầm siêu xa **`18 block`** *(xa nhất game!)*, **`28` sát thương**!
  - **Quất Đuôi Địa Chấn (`TremorTailQuake`)** *(Chu kỳ `12s`)*: AoE `10 block`, **`24` sát thương**.
  - **💥 Tuyệt Kỹ `<45% HP` — Tan Chảy Lò Phản Ứng (`TremorNuclearMeltdown`)** *(Chu kỳ `27s`, Telegraph `1.4s`)*: AoE **`15 block`**, **`36` sát thương**!
- **Phần thưởng:** `100%` **Mắt Kỳ Dị (`exotic_eye`)**, `100%` Trophy, `25%` **Lõi Phản Ứng Sơ Khai Tremor** *(Pháp Khí Chuột Phải `14s CD`)*.

#### 19. Void Worm — Cự Xà Hư Vô 🔥 (`TRIP_BOSS_VOID_WORM` · World Tier 4)
- **Chỉ số:** `2.600 HP` · `20 DMG` · `14 Giáp` · **Tốc `0.36`** · **Kháng đẩy lùi `100%`** · **Miễn nhiễm Lửa/Lava** · BossBar `96 block`
- **Cách triệu hồi:** Chế **Ấu Trùng Hư Không** (`4 Ngọc Ender + 4 Quả Điệp Khúc Nổ + 1 Sao Địa Ngục`) → tìm **Bàn Tế Triệu Hồi** tại Xương Rồng Hư Vô / Vết Nứt Nullscape / Lâu Đài End ở **đảo ngoài The End** rồi **ném (`Q`) lên mặt bệ** *(0 dòng lệnh!)*.
- **Bộ 3 Kỹ năng:**
  - **Chùm Tia Hư Vô (`VoidWormBeam`)** *(Chu kỳ `8.5s`)*: Tầm **`16 block`**, **`26` sát thương**.
  - **Siết Chặt Vòng Xà (`VoidWormCoilCrush`)** *(Chu kỳ `11.5s`)*: AoE `9 block`, **`24` sát thương**.
  - **💥 Tuyệt Kỹ `<45% HP` — Sụp Đổ Không Gian (`VoidWormRiftCollapse`)** *(Chu kỳ `25s`, Telegraph `1.4s`)*: AoE **`15 block`**, **`34` sát thương**!
- **Phần thưởng:** `100%` Trophy *(Hàm Răng Cự Xà Hư Vô — mốc Chương V.2)*, `25%` **Cầu Dẫn Khe Nứt Void** *(Pháp Khí Chuột Phải `10s CD`)* *(cùng cơ hội rơi/rèn **Thần Cung Hỗ Trợ Freya**)*.

#### 20. Luxtructosaurus — Bạo Chúa Dung Nham 🔥 (`TRIP_BOSS_LUXTRUCTOSAURUS` · Apex World Tier 5)
- **Chỉ số:** **`3.200 HP`** · **`24 DMG`** · **`18 Giáp`** *(trâu & mạnh nhất toàn server!)* · Tốc `0.30` · **Kháng đẩy lùi `100%`** · **Miễn nhiễm Lửa/Lava**
- **Cách triệu hồi:** Chế **Hổ Phách Cổ Đại** (`4 Khối Magma + 4 Khối Xương + 1 Thỏi Netherite`) → tìm **Bàn Tế Triệu Hồi** tại Bàn Tế Địa Ngục / Thành Cấm Địa / Lò Nether (**The Nether**) rồi **ném (`Q`) lên mặt bệ** *(0 dòng lệnh!)*.
- **Bộ 3 Kỹ năng:**
  - **Núi Lửa Phun Trào (`LuxVolcanicEruption`)** *(Chu kỳ `8.5s`)*: AoE **`12 block`**, **`28` sát thương**.
  - **Giẫm Thiên Thạch (`LuxMeteorStomp`)** *(Chu kỳ `12s`)*: AoE `10 block`, **`26` sát thương**.
  - **💥 Tuyệt Kỹ `<45% HP` — Đại Họa Diệt Chủng (`LuxExtinctionCataclysm`)** *(Chu kỳ `27s`, Telegraph `1.4s`)*: AoE cực đại **`16 block`**, **`38` sát thương** *(đòn đau nhất game!)* + Slowness II `4s` + hất văng dữ dội!
- **Mẹo khắc chế:** Giáp `18` giảm phần lớn sát thương thường → Hãy tận dụng đòn 4 Nhất Kích Cư Hợp (`+4.5` Xuyên Giáp, `4s CD`) của **Yêu Đao Muramasa**, sát thương Phép burst từ **Lõi Phản Ứng Tremor** hoặc vũ khí Endgame của `Stellarity` / `Incendium`, kết hợp ăn **Obsidianfish** (`Kháng Sát Thương`) và **Blazefish** (`Kháng Lửa`)!
- **Phần thưởng:** `100%` **Mắt Địa Ngục (`nether_eye`)**, `100%` Trophy *(Mảnh Kiến Tạo Địa Chấn — mốc Chương V.3)*, `25%` **Đại Kiếm Nhật Thực Sunbreak (Tier 5)** + **`20%` Thánh Ấn Hộ Mệnh (3D)** *(Pháp Khí Chuột Phải `12s CD`)*.

---

## 🕯️ 4. Bảng Công Thức 6 Vật Phẩm Triệu Hồi (Nghi Thức 3 Giây)

> **100% KHÔNG CẦN DÒNG LỆNH:** Chế tạo Di Vật trên Bàn Chế Tạo → đọc gợi ý trong **Biên Niên Sử 20 Boss** *(tự tặng lúc mới vào game, chế lại `1 Sách + 1 La Bàn`)* để tìm đúng Đền / Đấu Trường → **ném (`Q`) Di Vật lên mặt Bàn Tế Triệu Hồi cố định** → sét đánh & nghi thức 3 giây → Boss hiện thân!

| Vật Phẩm Triệu Hồi | Boss Gọi Ra | Công Thức 3×3 (4 Góc / 4 Cạnh / Tâm) |
|---|---|---|
| **Chén Độc Tam Tỷ** (`coven_chalice_summon`) | **Tam Tỷ Phù Thủy** (3 chị em) | `4 Mảnh Thạch Anh Tím` · `4 Bụi Đá Sáng` · `1 Mắt Nhện Lên Men` |
| **Bọc Huyết Tương Biến Dị** (`hemolymph_sac`) | **Warped Mosco** *(Nether)* | `4 Nấm Warped` · `4 Nấm Crimson` · `1 Que Quỷ Lửa` |
| **Chuông Vực Thẳm** (`abyssal_pearl_summon`) | **Hullbreaker** *(Đại Dương)* | `4 Mảnh Prismarine` · `4 Vỏ Ốc Nautilus` · `1 Trái Tim Đại Dương` |
| **Thanh Nhiên Liệu Uranium** (`nuclear_core_summon`) | **Tremorzilla** | `4 Ngọc Lục Bảo` · `4 Bụi Đá Sáng` · `1 Khối Kim Cương` |
| **Trùng Hư Vô Bí Ẩn** (`mysterious_worm`) | **Void Worm** *(The End)* | `4 Ngọc Ender` · `4 Quả Điệp Khúc Nổ` · `1 Sao Địa Ngục` |
| **Hổ Phách Cổ Đại** (`amber_curiosity_summon`) | **Luxtructosaurus** *(Tier 5)* | `4 Khối Magma` · `4 Khối Xương` · `1 Thỏi Netherite` |

---

## 🛠️ Lệnh Kiểm Thử Nhanh Cho Admin
- Triệu hồi bất kỳ Boss nào: `/mm mobs spawn TRIP_BOSS_LUXTRUCTOSAURUS` *(thay ID trong bảng mục 2)*
- Lấy vật phẩm triệu hồi: `/loot give @s loot trip_monogatari:item/summon/mysterious_worm`
- Nạp lại sau khi sửa config: `/bm reload` → `/mm reload`
 