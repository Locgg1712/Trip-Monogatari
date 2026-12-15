# TIẾN TRÌNH TÁI HIỆN MODPACK — TRIP MONOGATARI (PAPER 26.3)

> **Kiến trúc đã chốt:**
> - **Nền tảng:** Paper **26.3** (Java 25 LTS) · **100% Client Vanilla 26.3 · Zero-Shader** (tự nhận 1 bản Unified Resource Pack duy nhất không chứa shader).
> - **Nguồn sự thật số liệu:** [`STATUS.md`](STATUS.md) — đồng bộ mọi con số, quy tắc cân bằng & trạng thái dự án.
> - **The End:** **`Nullscape 2.0.1+26.3` + `Stellarity 6.0.1`** kèm **bản vá tương thích `Stellarity × Nullscape` 26.3** *(bỏ `Tru.e Ending` để tránh đè Rồng Ender)*.
> - **Kiến trúc lai:**
>   1. **Datapack 26.3 có sẵn trên mạng** cho Worldgen, Công trình, Nông nghiệp/Nấu ăn, QoL chặt cây *(không làm lại từ đầu)*.
> - **Datapack + Resource Pack lõi `trip_monogatari` (26.3)** cho cơ chế độc quyền, **16 Mắt Ender 3D × Stellarity**, `SOL: Carrot` (sưu tầm EXP), **28 Loài Cá 3 Chiều & VFX Câu Dung Nham**, **24 Phần Thưởng Boss V2** & **16 Cổ Vật** zero-tick, Bàn Tế triệu hồi/rèn 3D, **4 Tab Nhiệm vụ (92 mốc / 10 Chương)** & Menu `dialog`.
> - **`MythicMobs 5.14.0` + `BetterModel 3.8.0` (Paper 26.3)** cho **20 Boss Encounter** (**22 model `.bbmodel` QA 93–98/100**, **32 Mob MythicMobs** [22 Boss + 9 Add + 1 Dummy], tách riêng 3 chị em Phù Thủy + **147 Skill entries V3 trọn bộ `20/20` Boss** — chốt bỏ `Animated Java`).
> - **`GravesX 2026.4.9.3` + Java Plugin `TripMonogatariCore`** *(Oraxen không dùng)* cho Dynamic Boss Scaling V1 / Đóng góp đa vai trò, 8 Tộc × 9 Nguyên Tố V0.2, Khoang Phụ kiện 6 ô Curios (**mở trần không giới hạn Máu tối đa & Sát thương** sau khi bỏ cộng máu SOL), Bia Mộ 3D `GravesX`, Waystones và Nhiệt Độ/Độ Khát.
> - **Nguyên tắc làm việc:** Làm **từng bước một (Bước 1 → Bước 8)**, kiểm chứng sạch lỗi sau mỗi bước rồi mới chuyển bước kế tiếp.

---

## TỔNG QUAN 8 BƯỚC THỰC HIỆN

| Bước | Tên giai đoạn | Nguồn / Công cụ | Đầu ra chính | Trạng thái |
|---|---|---|---|---|
| **Bước 1** | Bộ Datapack & Plugin Nền Có Sẵn 26.3 | `[TẢI SẴN MODRINTH]` + Vá tương thích | Thư mục `external-packs/datapacks-26.3/` (29 DP gồm `DnT` + 9 Overhauls + 4 gói Issue #1 `banner-bedsheets`, `banner-flags`, `gardeners-dream`, `a_mine-treasure-1.6.5`), `resourcepacks-26.3/` (2 RP + `BetterModel-build.zip`), `bettermodel-3.8.0-paper.jar`, `GravesX-2026.4.9.3.jar`, `zzz_trip_stellarity_nullscape_compat_26_3.zip`, `LOAD_ORDER_AND_AUDIT_26_3.md` | ✅ Hoàn tất |
| **Bước 2** | Khung Dự Án & Datapack/RP Lõi `trip_monogatari` | `[TỰ DỰNG]` (`Blades of Majestica`) | `datapack/trip_monogatari/` (478 JSON, 668 `.mcfunction`, chuẩn `[MC26.3-SCHEMA]`), `resourcepack/trip_monogatari/` (664 JSON: 300 item defs, 358 models, 491 PNGs chuẩn gồm 26 icon Trophy/Summon pixel-art riêng, 0 shader), `plugin-config/`, `tests/validate.py` **0 errors** | ✅ Hoàn tất |
| **Bước 3** | Hệ thống **16 Mắt Ender 3D** (`End Remastered`) | `[TỰ DỰNG]` (Datapack 26.3 + RP 3D) | **16 Mắt Ender 3D** (2D GUI + Khối Đá lắp khung + Khối Cầu bay xoay), khóa chế tạo mắt vanilla, zero-conflict chest/mob discovery, tự cấp Bản Đồ Stronghold ở mốc 6/16, Nghi thức Mở Cổng Stellarity 170-tick (`12/16` mắt bất kỳ) — **0 errors** | ✅ Hoàn tất |
| **Bước 4** | Hệ thống **20 Boss 3D** (`MythicMobs` + `BetterModel`) | `[TỰ DỰNG]` (**22 `.bbmodel` QA 93–98/100**) | **22 `.bbmodel`** (19 Boss + 3 Chị Em Phù Thủy riêng `Kaidaia`/`Malificaia`/`Sylvanaia`), **32 Mob** (`22` Boss + `9` Add + `TRIP_DUMMY`) + **147 Skills V3** + **20 DropTables**, Đấu Trường La Mã `51×23×37`, **14 Thủ Hộ Công Trình + 6 Bàn Tế Triệu Hồi Cố Định** — **0 errors** | ✅ Hoàn tất |
| **Bước 5** | **24 Phần Thưởng Boss V2 & 16 Cổ Vật** (`Blades of Majestica`) | `[REWORK V2]` (Cân bằng cùng `Stellarity 6.0.1`) | **24 Phần Thưởng Boss V2** (`12` Vũ khí [10 cận chiến + Cung Freya + Đinh Ba Aegir] + `2` Khiên + `4` Pháp Khí `use_cooldown` + `6` Di Vật Curios gồm **Bao Tay Thiết Kỵ** & `Lõi Thủy Triều`), Bàn Tế Rèn 3D (giữ 100% Phù Phép) + Thần Binh Cổ Thư + 16 Cổ Vật — **0 errors** | ✅ Hoàn tất |
| **Bước 6** | **Sưu Tầm Ẩm Thực (`SOL: Carrot`) & 28 Loài Cá 3 Chiều** | `[BỔ SUNG TRÊN Crop & Kettle + Stellarity]` | **40 món `SOL: Carrot`** zero-tick *(đã bỏ cộng máu, giữ làm bộ sưu tập thưởng EXP kỷ niệm)* + **28 Loài Cá 3 Chiều** (10 Overworld + 6 Nether Lava có **VFX bọt lửa & sóng nổ 360°** + 12 The End Void Stellarity) + **5 Cần Câu** — **0 errors** | ✅ Hoàn tất |
| **Bước 7** | **Java Minimal Kernel `TripMonogatariCore` + QA `TripMonogatariTestSuite` & `GravesX`** | `[JAVA JDK 25 + GravesX Modrinth]` | `TripMonogatariCore` Minimal Kernel (49/49 JUnit 5 PASS: `BossSpawnBridgeTask`, Phase Gate/Pre-Damage/UTC Fatigue, `BackpackManager` 9→180 ô, `CustomItemCraftGuard`, lệnh ngắn `/menu`, `/char`, `/curios`, `/ws`, `/bp`, `/quest`) + **`TripMonogatariTestSuite`** (22/22 JUnit 5 PASS: dò & TP tới đúng Đền/Công trình thật cho 20 Boss + VFX showcase) + **`GravesX 2026.4.9.3`** | ✅ `IMPLEMENTED` |
| **Bước 8** | **4 Tab Thành Tựu (92 mốc / 10 Chương), Wiki & Phát hành** | `[TỰ DỰNG + QA + GITHUB PAGES]` | **4 Tab Thành Tựu (92 mốc / 10 Chương)** + Dialog `tm_dialog` (4 nhánh V2.1) + **Wiki GitHub Pages 12 trang** + đóng gói **`dist/`** (`31` Datapack `.zip`, **1 bản Unified RP Zero-Shader duy nhất đã gộp BetterModel 22 Boss 3D** kèm SHA-1 `2bed4e7373028974d8d7ec84b38aa6c52d64b6d6`) + `INSTALL_PAPER_26_3.md` — `validate.py` **0 errors** | ✅ `IMPLEMENTED` |

---

## CHI TIẾT TỪNG BƯỚC

### Bước 1 — Tải Bộ Datapack & Plugin Nền Có Sẵn (ĐÃ XÁC THỰC BẢN 26.3 TRÊN MODRINTH)
*Thay thế hàng loạt mod Worldgen, Công trình, Nông nghiệp & QoL mà không cần tự code lại:*

| Nhóm | Gói tải sẵn (Modrinth 26.3) | Phiên bản 26.3 đã xác thực | Thay thế cho các mod gốc |
|---|---|---|---|
| **Overworld** | `Terralith` | `2.6.5+26.3` | `WWOO`, `Biomes O' Plenty`, `ReTerraForged`, `Better Trees` |
| **Nether** | `Incendium` | `5.5.4+26.3` | `Better Nether` |
| **The End** | `Stellarity` + `Nullscape` + **Bản vá tương thích** | `6.0.1` + `2.0.1+26.3` | `Better End` + `Tru.e Ending` (dùng Rồng & thế giới của Stellarity + địa hình Nullscape) |
| **Công trình chính** | `Dungeons and Taverns` + 9 gói Overhaul (`Ancient City`, `Pillager Outpost`, `Stronghold`, `Nether Fortress`, `Desert Temple`, `Jungle Temple`, `Ocean Monument`, `Swamp Hut`, `Woodland Mansion`) | `6.2.0` + `v2.2–v4` | `YUNG's` (8 mod), `Dungeons & Taverns`, `IDAS` |
| **Làng & Tháp** | `Towns and Towers` + `Tidal Towns` + `Structory` + `Structory: Towers` + `Explorify` + `Katter's Structures` | `26.3` / `2.0` / `1.3.18+26.3` / `1.0.19+26.3` / `v1.6.6` / `2.9` | `Towns & Towers`, `SkyVillages`, `Wabi-Sabi`, `TaxVillageArchitect` |
| **Hầm mỏ & Cổng vỡ** | `Hopo Better Ruined Portals` + `Hopo Better Mineshaft` + `Hopo Better Underwater Ruins` | `1.5.2` / `1.3.8` / `1.2.9` | `Hopo`, `Better Mineshafts` |
| **Nông nghiệp & Bếp** | `Crop & Kettle` (DP + RP) | `v1.4` | `Farmer's Delight` + 10 addon + chuỗi `Let's Do` |
| **Sinh tồn QoL** | `Timber` (Modrinth 26.3) + `Fast Leaf Decay` *(tích hợp sẵn trong lõi `trip_monogatari`)* | `v8.1.1` / `core` | `TreeChop`, `FastLeafDecay` |
| **Model Engine & Bia Mộ** | `BetterModel 3.8.0` (MIT) + `GravesX 2026.4.9.3` (Modrinth) | Paper `26.3` | Engine đọc trực tiếp **22 `.bbmodel`** cho `MythicMobs` + Bia Mộ 3D kèm Hologram & La bàn khi chết |

**Nghiệm thu Bước 1:** Đủ file `.zip`/`.jar` bản `26.3`, kiểm tra không xung đột `dimension`/`noise_settings`, có bản vá `Stellarity × Nullscape` 26.3 sạch lỗi, ghi rõ thứ tự nạp (`load order`).

---

### Bước 2 — Khung Dự Án & Datapack/RP Lõi `trip_monogatari` (26.3)
- Tạo cấu trúc sạch: `datapack/trip_monogatari/`, `resourcepack/trip_monogatari/`, `plugin-config/{BetterModel,GravesX,MythicMobs}/`, `plugin-source/`, `specs/`, `tests/validate.py` *(không dùng Oraxen)*.
- Sinh khung `trip_monogatari` bằng `dp_scaffold.py` chuẩn **MC 26.3** (`min_format`/`max_format`, 3 lớp `init` / `main` / staggered clocks `2t/5t/1s`, combat/VFX engine, chuẩn Smithed).
- Kiểm kê, trích xuất tài nguyên chuẩn hóa từ `Blades of Majestica` & `mod-source/`, loại bỏ toàn bộ gói `ServerPack.zip` dư thừa và toàn bộ core shader OpenGL cũ không hợp lệ trên Paper 26.3 (`503` JSON: `223` item defs, `278` models, `406` PNGs).
- **Nghiệm thu Bước 2:** `dp_lint.py` & `validate.py` chạy **0 ERROR / 0 WARN**.

---

### Bước 3 — Hệ thống 16 Mắt Ender 3D (`End Remastered` — lắp bất kỳ `12/16`)
- Tạo đủ **16 Mắt Ender 3D đặc trưng** (`old_eye`, `rogue_eye`, `cold_eye`, `lost_eye`, `black_eye`, `guardian_eye`, `magical_eye`, `witch_eye`, `undead_eye`, `nether_eye`, `cursed_eye`, `wither_eye`, `corrupted_eye`, `cryptic_eye`, `evil_eye`, `exotic_eye` — tổng **48 model**: 2D GUI + Khối Đá lắp khung + Khối Cầu bay xoay).
- Phân bổ vào rương Công trình (`Dungeons & Taverns`, `Incendium`, `Structory`, `Hopo`), chế tạo (`exotic_eye`), hành động (`enchant`/`trade`) & rơi đảm bảo từ Boss (`Witch Sisters`, `The Forsaken`, `Hullbreaker`, `Shogun`, `The Immortal`, `Tremorzilla`, `Warped Mosco`...).
- Khóa tiến trình mở Cổng End bằng mắt Ender vanilla (`EndPortalGuardListener`) → yêu cầu lắp **bất kỳ 12 trong 16 Mắt 3D khác nhau** để kích hoạt nghi thức `Stellarity` 170-tick (`Bản đồ Stronghold` tự tặng ở mốc `6/16`).
- **Nghiệm thu Bước 3:** Kiểm thử `/loot give`, tab advancement `end_remastered` (`18` mốc) và điều kiện kích hoạt Cổng End.

---

### Bước 4 — Hệ thống 20 Boss 3D (`MythicMobs 5.14` + `BetterModel`)
Triển khai tuần tự 4 nhóm để kiểm soát chất lượng kỹ từng Boss:
1. **Đợt 4A (5 Boss/Elite từ JAR):** `Redstone Golem`, `Mega Knight`, `Master Samurai / Shogun`, `Royal Guard`, `The Immortal`.
2. **Đợt 4B (6 Boss Chủ lực V4):** `Void Worm`, `Warped Mosco`, `The Forsaken`, `Tremorzilla`, `Hullbreaker`, `Luxtructosaurus`.
3. **Đợt 4C (4 Gravestone Dungeon Boss):** `Blazing Devil`, `Grimgar`, `The Blighted Marrow`, `Morbex`.
4. **Đợt 4D (5 Mini-Boss chuẩn MC):** `Fair Challenger`, `Magnetron`, `Farseer`, `Mimic`, `Boss Witch Sisters` (3 chị em *Kaidaia, Malificaia, Sylvanaia*).
- Đóng gói **22 `.bbmodel`** chuẩn tên `trip_<boss_id>.bbmodel` cho `BetterModel 3.8` (tách riêng 3 chị em Phù Thủy `trip_witch_kaidaia`, `trip_witch_malificaia`, `trip_witch_sylvanaia`; chọn nhánh Plugin thay cho `Animated Java`), cấu hình YAML `MythicMobs` (**32 Mob**, **147 Skills V3**, **20 DropTables**), **Đấu Trường La Mã Cổ Đại `51×23×37`** và Datapack **6 Bàn Tế Triệu Hồi Cố Định** cho World Boss.
- **Nghiệm thu Bước 4:** `validate.py` kiểm tra 100% link Mob ↔ Skill ↔ Drop ↔ Model ID, không dùng `Type: PLAYER`, không dùng tên attribute cũ.

---

### Bước 5 — Vũ khí 3D, Trang bị Boss & Cổ vật (Zero-Tick Datapack + Unified RP)
- Gắn 20 Boss với 24 Phần Thưởng Boss V2 độc quyền (tận dụng model từ `Blades of Majestica` + asset trích xuất chuẩn hóa trong `resourcepack/trip_monogatari/` — xem bảng `A5` trong `STATUS.md`).
- Dựng bộ kỹ năng vũ khí bằng **Zero-Tick `_technical` Enchantments & Event Advancements** (đòn đánh chí mạng, bắn tia, hút máu, hiệu ứng nguyên tố, hồi chiêu bằng `use_cooldown`).
- Dựng **Bàn Tế Rèn Thần Binh (World-Space Altar Crafting)** để ghép Vật phẩm nền + Trophy thành Phần Thưởng Boss V2 giữ nguyên 100% Enchantment, kèm **Thần Binh Cổ Thư V2**.
- Dựng bộ **16 Cổ Vật (`Artifacts`: 6 Mũ 3D + 10 Phụ Kiện Curios)** rải vào Mimic & hầm ngục.
- **Nghiệm thu Bước 5:** Kiểm tra toàn bộ `items/*.json`, texture lũy thừa 2, `dp_lint.py` 0 lỗi, bảng cân bằng sát thương theo Tier 1–5.

---

### Bước 6 — Ăn Đa Dạng (`SOL: Carrot`) & Câu Cá Mở Rộng (`Aquaculture` + `Nether Depths`)
- **`SOL: Carrot` (Datapack 26.3 zero-tick):** Theo dõi danh sách 40 món ăn khác nhau người chơi đã thưởng thức (24 Vanilla + 16 loài Cá đặc sản) như một bộ sưu tập Lifestyle/Collection tùy chọn → mỗi 4 món thưởng EXP kỷ niệm (**đã bỏ cơ chế cộng `+2 HP` / `+10 Tim` tối đa**, tự động gỡ modifier `trip_monogatari:sol_hearts` cũ nếu còn).
- **Câu Cá Mở Rộng + Câu Dung Nham Nether:**
  - Loot table câu cá theo nhóm Biome (Sông/Biển/Rừng/Đầm lầy/Băng/Nấm/The End) + bảng cá đặc biệt cho **Câu Dung Nham Nether**.
  - Cần câu nâng cấp (Sắt / Vàng / Kim cương / Netherite / Cần Dung Nham) & Mồi câu với texture chuẩn hóa trong `resourcepack/trip_monogatari/`.
- **Nghiệm thu Bước 6:** Kiểm tra 0-tick TPS (không polling tick cho SOL), test đủ bảng loot từng biome.

---

### Bước 7 — Java Plugin `TripMonogatariCore` (Paper 26.3 / Java 25)
Chỉ viết những tính năng cần API Paper để mượt, chống dupe và dễ bảo trì:
1. **Boss Companion Engine:** Diminishing-Return Scaling (`HP = Base × (1 + a×(N-1)^b)`, high-water mark), Đóng góp đa vai trò chống abuse (DMG + Hồi máu thực anti-overheal + Chống chịu Tank), BXH tổ đội & Instanced Loot.
2. **Item & End Portal Guard:** Chặn dùng item custom làm nguyên liệu craft vanilla và chặn lắp mắt Ender thường vào khung cổng End.
3. **GUI Khoang Phụ kiện (`Curios`):** 6 ô phụ kiện (Mũ, Dây chuyền, Nhẫn, Thắt lưng, Găng tay, Giày) lưu SQLite chống dupe — **đã mở trần không giới hạn Max Health & Attack Damage**, chỉ giữ trần `+6.0 Giáp`, `+20% Tốc chạy`, `+4.0 May Mắn`, `+0.5 Tầm đánh` và chặn đưa trinket Stellarity vào Curios (kèm kỹ năng **Bao Tay Thiết Kỵ**).
4. **Hệ thống 8 Tộc × 9 Nguyên Tố, Ba Lô Cầm Tay 6 Bậc (`9 → 180` Ô) & Combat V3:** Lưu SQLite theo UUID (`schema_version = 4`, `/trip character`, `/trip awaken` rút 3 ứng viên chọn 1, `/trip skill` hoặc `Shift + F`, `BackpackManager` chuột phải mở kho đồ Ba Lô cho phép chứa Hộp Shulker & nâng cấp bọc kín 8 Sắt/Vàng/Kim Cương/Netherite → `9/18/27/45/90` ô [5 giao diện chung] → `3 Sao Nether + Vật phẩm đặc biệt` lên `180` ô / 4 Trang với 11 giao diện riêng), kết hợp **BossMechanicsEngine** xử lý Phase Gate, Recovery/Parry/Interrupt Window, Fatigue 24h, Rank Bàn Tế (`/trip rank`), `TRIP_DUMMY` (`/trip dummy`) và cơ chế chữ ký cho trọn bộ `20/20` Boss.
5. **Module Sinh tồn mở rộng (bật/tắt trong `config.yml`):** Waystones dịch chuyển, ủy quyền Bia Mộ 3D cho **GravesX** *(giữ `CorpseGraveManager` làm fallback nếu tắt GravesX)*, và Nhiệt độ / Khát nước (HUD ActionBar gọn, tích hợp kháng nhiệt Ác Quỷ & cooldown Nguyên Tố).
- **Nghiệm thu Bước 7:** Đủ unit test JUnit 5 (`BossScalingCalculatorTest`, `BossContributionTrackerTest`, `BossMechanicsEngineTest`, `RaceBalanceRulesTest`, `IroncladCounterStateTest`) — chạy tự động bằng JDK 25 trên GitHub Actions (`.github/workflows/build-plugin.yml`) hoặc `gradle test build` tại máy có JDK 25 trước khi playtest trực tiếp trên server Paper 26.3.

---

### Bước 8 — Hệ thống Nhiệm vụ (4 Tab Thành Tựu 92 Mốc + `dialog` 26.3) & Nghiệm thu Toàn diện
- Tổ chức cây tiến trình **Native MC 26.3 (`Phím L`)** gồm **4 Tab Thành Tựu (92 mốc / 10 Chương)** + **Menu Sổ Tay & Cấu hình `data/trip_monogatari/dialog/*.json`** native 26.3 (4 nhánh V2.1), kèm trang **Wiki GitHub Pages 12 trang**.
- Chạy kiểm thử tổng lực: `dp_lint.py`, `validate.py`, đóng gói `dist/` (`27` Datapack `.zip`, **1 bản Unified RP Zero-Shader duy nhất**, `plugin-config/` cho `BetterModel` + `MythicMobs` + `GravesX`) và lập **Hướng dẫn cài đặt Server Paper 26.3 hoàn chỉnh (`INSTALL_PAPER_26_3.md`)**.
