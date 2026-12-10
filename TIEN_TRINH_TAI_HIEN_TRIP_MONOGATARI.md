# TIẾN TRÌNH TÁI HIỆN MODPACK — TRIP MONOGATARI (PAPER 26.3)

> **Kiến trúc đã chốt:**
> - **Nền tảng:** Paper **26.3** (Java 25 LTS) · **100% Client Vanilla 26.3** (tự nhận Resource Pack gộp).
> - **The End:** **`Nullscape 2.0.1+26.3` + `Stellarity 6.0.1`** kèm **bản vá tương thích `Stellarity × Nullscape` 26.3** *(bỏ `Tru.e Ending` để tránh đè Rồng Ender)*.
> - **Kiến trúc lai:**
>   1. **Datapack 26.3 có sẵn trên mạng** cho Worldgen, Công trình, Nông nghiệp/Nấu ăn, QoL chặt cây/rụng lá *(không làm lại từ đầu)*.
>   2. **Datapack + Resource Pack lõi `trip_monogatari` (26.3)** cho cơ chế độc quyền, 12 Mắt Ender, `SOL: Carrot`, Câu cá Biome/Dung nham, Kỹ năng vũ khí zero-tick, Bàn tế triệu hồi/chế tạo, Nhiệm vụ & Menu `dialog`.
>   3. **`MythicMobs 5.14.0` + `BetterModel` (Paper 26.3)** cho **20 Boss 3D** (đã chốt đủ 20 `.bbmodel`).
>   4. **`Oraxen 1.221.0`** + **Java Plugin `TripMonogatariCore`** cho Vũ khí/Trang bị 3D (tận dụng `ServerPack.zip`), Scaling Boss/Đấu trường/Instanced Loot, Khoang Phụ kiện (`Curios`), và module Sinh tồn chuyên sâu.
> - **Nguyên tắc làm việc:** Làm **từng bước một (Bước 1 → Bước 8)**, kiểm chứng sạch lỗi sau mỗi bước rồi mới chuyển bước kế tiếp.

---

## TỔNG QUAN 8 BƯỚC THỰC HIỆN

| Bước | Tên giai đoạn | Nguồn / Công cụ | Đầu ra chính | Trạng thái |
|---|---|---|---|---|
| **Bước 1** | Bộ Datapack & Plugin Nền Có Sẵn 26.3 | `[TẢI SẴN MODRINTH]` + Vá tương thích | Thư mục `external-packs/datapacks-26.3/` (25 DP), `resourcepacks-26.3/` (2 RP), `bettermodel-3.8.0-paper.jar`, `zzz_trip_stellarity_nullscape_compat_26_3.zip`, `LOAD_ORDER_AND_AUDIT_26_3.md` | ✅ Hoàn tất |
| **Bước 2** | Khung Dự Án & Datapack/RP Lõi `trip_monogatari` | `[TỰ DỰNG]` (`Blades of Majestica` + trích lọc `ServerPack`) | `datapack/trip_monogatari/`, `resourcepack/trip_monogatari/` (142 item defs, 193 models, 337 PNGs, 0 shader cũ), `plugin-config/`, `tests/validate.py` **0 errors / 0 warnings**, đã dọn `ServerPack.zip` | ✅ Hoàn tất |
| **Bước 3** | Hệ thống **12 Mắt Ender** (`End Remastered`) | `[TỰ DỰNG]` (Datapack 26.3 + RP pixel-art) | 12 Mắt Ender pixel-art 16×16, khóa chế tạo mắt vanilla, zero-conflict chest/mob discovery (Vanilla + DnT + Hopo + Incendium), tự cấp Bản Đồ Stronghold ở mốc 6/12, Nghi thức Mở Cổng End & Menu `dialog` — **0 errors / 0 warnings** | ✅ Hoàn tất |
| **Bước 4** | Hệ thống **20 Boss 3D** (`MythicMobs` + `BetterModel`) | `[TỰ DỰNG]` (20 `.bbmodel` đã chốt) | 20 `.bbmodel` chuẩn hóa cho `BetterModel 3.8`, **22 Mob** + **84 Skills** (Telegraph + 3 Phase) + **20 DropTables** (`MythicMobs 5.14`), 20 Chiến lợi phẩm + 6 Vật phẩm & Nghi thức Triệu hồi 3 giây — **0 errors** | ✅ Hoàn tất |
| **Bước 5** | **Vũ khí 3D, Trang bị Boss & Cổ vật** (`Artifacts`/`Relics`) | `[TẬN DỤNG Blades of Majestica + TỰ DỰNG]` | **24 Vũ khí/Khiên/Cung/Đinh ba 3D** + **12 nội tại Zero-Tick `_technical` Enchantments** + **20 công thức Bàn Tế Rèn** + **16 Cổ vật (6 Mũ 3D + 10 Phụ kiện)** + gắn drop 25% vào 20 Boss & 100% Mimic — **0 errors** | ✅ Hoàn tất |
| **Bước 6** | **Ăn Đa Dạng (`SOL: Carrot`) & Câu Cá Biome/Dung Nham** | `[BỔ SUNG TRÊN Crop & Kettle]` | **40 món `SOL: Carrot`** zero-tick (+10 Tim tối đa) + **16 Loài Cá Art gốc** (`Aquaculture 2` + `Nether Depths`) + **4 Cần Câu** (`fishing_rod/cast`) + **Câu Dung Nham Nether** — **0 errors** | ✅ Hoàn tất |
| **Bước 7** | **Java Plugin `TripMonogatariCore`** (Paper 26.3) | `[TỰ DỰNG JAVA]` (JDK 25 / Gradle) | Hoàn tất toàn bộ mã nguồn `plugin-source/TripMonogatariCore/` (9 lớp Java + SQLite bất đồng bộ + 6-ô Curios GUI chống dupe + End Portal Vanilla Guard + Craft Guard + Dynamic Boss Scaling & Top-3 Instanced Loot + Waystones + Corpse Graves + Thirst/Temp HUD + JUnit 5 — **7/7 core unit assertions PASS**) | ✅ Hoàn tất |
| **Bước 8** | **Hệ thống Nhiệm vụ (5 Chương + `dialog` 26.3) & Nghiệm thu** | `[TỰ DỰNG + QA]` | **21 Advancements (5 Chương)** + Dialog Quest Book + đóng gói **`dist/`** (26 Datapack `.zip`, 2 bản Unified RP `19.25 MB` kèm SHA-1) + `INSTALL_PAPER_26_3.md` — `validate.py` **0 errors** | ✅ Hoàn tất |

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
| **Sinh tồn QoL** | `Timber Datapack` + `Fast Leaf Decay` (MD22) | `v8.1.1` / `26.3` | `TreeChop`, `FastLeafDecay` |
| **Model Engine Boss** | `BetterModel` (Plugin Paper 26.3 — MIT) | Modrinth `26.3` | Engine đọc trực tiếp 20 `.bbmodel` cho `MythicMobs` |

**Nghiệm thu Bước 1:** Đủ file `.zip`/`.jar` bản `26.3`, kiểm tra không xung đột `dimension`/`noise_settings`, có bản vá `Stellarity × Nullscape` 26.3 sạch lỗi, ghi rõ thứ tự nạp (`load order`).

---

### Bước 2 — Khung Dự Án & Datapack/RP Lõi `trip_monogatari` (26.3)
- Tạo cấu trúc sạch: `datapack/trip_monogatari/`, `resourcepack/trip_monogatari/`, `plugin-config/MythicMobs/`, `plugin-config/Oraxen/`, `plugin-source/`, `tests/validate.py`.
- Sinh khung `trip_monogatari` bằng `dp_scaffold.py` chuẩn **MC 26.3** (`min_format`/`max_format`, 3 lớp `init` / `main` / staggered clocks `2t/5t/1s`, combat/VFX engine, chuẩn Smithed).
- Kiểm kê & lập bảng ánh xạ toàn bộ asset tái sử dụng được từ [`ServerPack.zip`](file:///c:/Users/Admin/Downloads/Trip%20Monogatari/ServerPack.zip) (**164 kiếm, 141 giáo, 73 giáp, 68 rìu, 66 cung, 49 đồ custom, 16 cần câu, 44 font**), loại bỏ toàn bộ shader OpenGL cũ không hợp lệ trên 26.3.
- **Nghiệm thu Bước 2:** `dp_lint.py` & `validate.py` chạy **0 ERROR / 0 WARN**.

---

### Bước 3 — Hệ thống 12 Mắt Ender (`End Remastered`)
- Tạo đủ **12 Mắt Ender đặc trưng** (Old, Rogue, Nether, Cold, Corrupted, Magical, Black, Lost, Wither, Guardian, Witch, Exotic) — mỗi mắt có lore chỉ dẫn nguồn gốc.
- Phân bổ vào rương Công trình (`Dungeons & Taverns`, `Incendium`, `Structory`) + rơi đảm bảo từ các Mini-Boss / Dungeon Boss (`Witch Sisters`, `The Forsaken`, `Hullbreaker`, `Shogun`, `The Immortal`...).
- Khóa tiến trình mở Cổng End bằng mắt Ender vanilla → yêu cầu thu thập đủ 12 Mắt (hoặc kích hoạt nghi thức mở khóa Cổng End tại Stronghold).
- **Nghiệm thu Bước 3:** Kiểm thử `/loot give`, advancement mở khóa từng mắt và điều kiện kích hoạt Cổng End.

---

### Bước 4 — Hệ thống 20 Boss 3D (`MythicMobs 5.14` + `BetterModel`)
Triển khai tuần tự 4 nhóm để kiểm soát chất lượng kỹ từng Boss:
1. **Đợt 4A (5 Boss/Elite từ JAR):** `Redstone Golem`, `Mega Knight`, `Master Samurai / Shogun`, `Royal Guard`, `The Immortal`.
2. **Đợt 4B (6 Boss Chủ lực V4):** `Void Worm`, `Warped Mosco`, `The Forsaken`, `Tremorzilla`, `Hullbreaker`, `Luxtructosaurus`.
3. **Đợt 4C (4 Gravestone Dungeon Boss):** `Blazing Devil`, `Grimgar`, `The Blighted Marrow`, `Morbex`.
4. **Đợt 4D (5 Mini-Boss chuẩn MC):** `Fair Challenger`, `Magnetron`, `Farseer`, `Mimic`, `Boss Witch Sisters` (3 chị em *Kaidaia, Malificaia, Sylvanaia*).
- Đóng gói 20 `.bbmodel` chuẩn tên `trip_<boss_id>.bbmodel` cho `BetterModel`, cấu hình YAML `MythicMobs` (Mobs, Skills 3 Phase + Telegraph + GCD, DropTables), và Datapack **Bàn Tế Triệu Hồi (Summon Altar)** cho World Boss.
- **Nghiệm thu Bước 4:** `validate.py` kiểm tra 100% link Mob ↔ Skill ↔ Drop ↔ Model ID, không dùng `Type: PLAYER`, không dùng tên attribute cũ.

---

### Bước 5 — Vũ khí 3D, Trang bị Boss & Cổ vật (`Oraxen` + Zero-Tick Datapack)
- Gắn 20 Boss với vũ khí/giáp/vật phẩm rơi 3D độc quyền (tận dụng kho 325 model 3D sẵn trong `ServerPack.zip` + 6 vũ khí `models/weapons/imported3d/`).
- Dựng bộ kỹ năng vũ khí bằng **Zero-Tick `_technical` Enchantments & Event Advancements** (đòn đánh chí mạng, bắn tia, hút máu, hiệu ứng nguyên tố, hồi chiêu bằng `use_cooldown`).
- Dựng **Bàn Rèn / Bàn Tế Nâng Cấp (World-Space Altar Crafting)** để ghép nguyên liệu Boss thành Vũ khí Huyền thoại mà giữ nguyên Enchantment.
- Dựng bộ **15–20 Cổ vật (`Artifacts` / `Relics`)** rải vào Mimic & hầm ngục.
- **Nghiệm thu Bước 5:** Kiểm tra toàn bộ `items/*.json`, texture lũy thừa 2, `dp_lint.py` 0 lỗi, bảng cân bằng sát thương theo Tier 1–5.

---

### Bước 6 — Ăn Đa Dạng (`SOL: Carrot`) & Câu Cá Mở Rộng (`Aquaculture` + `Nether Depths`)
- **`SOL: Carrot` (Datapack 26.3 zero-tick):** Theo dõi danh sách món ăn khác nhau người chơi đã ăn (tương thích cả vanilla + `Crop & Kettle` + đặc sản Trip Monogatari) → mỗi mốc cộng `+2 HP` (tối đa `+20 HP` / +10 tim) bằng `attribute modifier` sạch.
- **Câu Cá Mở Rộng + Câu Dung Nham Nether:**
  - Loot table câu cá theo nhóm Biome (Sông/Biển/Rừng/Đầm lầy/Băng/Nấm/The End) + bảng cá đặc biệt cho **Câu Dung Nham Nether**.
  - Cần câu nâng cấp (Sắt / Vàng / Kim cương / Netherite / Cần Dung Nham) & Mồi câu tận dụng bộ texture `rods/` trong `ServerPack.zip`.
- **Nghiệm thu Bước 6:** Kiểm tra 0-tick TPS (không polling tick cho SOL), test đủ bảng loot từng biome.

---

### Bước 7 — Java Plugin `TripMonogatariCore` (Paper 26.3 / Java 25)
Chỉ viết những tính năng cần API Paper để mượt, chống dupe và dễ bảo trì:
1. **Boss Companion Engine:** Dynamic Scaling HP/DMG theo số người (`N = 1..10`), khóa đấu trường chống cheese (chặn phá/đặt block, chặn Ender Pearl xuyên tường), **Instanced Loot** (túi thưởng cá nhân theo % sát thương đóng góp), bảng xếp hạng sát thương & lưu Cooldown hồi sinh bằng SQLite bất đồng bộ.
2. **Item Guard:** Chặn dùng item custom (Oraxen / Datapack) làm nguyên liệu craft đồ vanilla.
3. **GUI Khoang Phụ kiện (`Curios`):** 6 ô phụ kiện (Nhẫn, Dây chuyền, Thắt lưng, Giày, Găng tay, Bùa) lưu SQLite chống dupe + áp trần chỉ số.
4. **Module Sinh tồn mở rộng (bật/tắt trong `config.yml`):** Waystones dịch chuyển, ủy quyền Bia Mộ 3D cho **GravesX** *(giữ `CorpseGraveManager` làm fallback nếu tắt GravesX)*, và Nhiệt độ / Khát nước / 4 Mùa (HUD ActionBar gọn, không spam packet).
- **Nghiệm thu Bước 7:** Gradle build sạch + Unit Test logic scaling/loot/chống dupe pass 100%.

---

### Bước 8 — Hệ thống Nhiệm vụ (5 Chương + `dialog` 26.3) & Nghiệm thu Toàn diện
- Gom 32 chương FTB Quests gốc thành **5 Chương Tiến trình tinh gọn** (Advancement tree + **Menu Sổ Tay & Cấu hình `data/trip_monogatari/dialog/*.json`** native 26.3):
  1. *Chương I — Khởi Đầu & Sinh Tồn*
  2. *Chương II — Nông Nghiệp, Ẩm Thực & Câu Cá*
  3. *Chương III — Trang Bị 3D & Cổ Vật*
  4. *Chương IV — Săn 20 Boss & 12 Mắt Ender*
  5. *Chương V — Chinh Phục The End (`Stellarity × Nullscape` & Endgame)*
- Chạy kiểm thử tổng lực: `dp_lint.py`, `validate.py`, kiểm tra Resource Pack gộp (`ServerPack.zip` + `Stellarity RP` + `Crop & Kettle RP` + `BetterModel` + `trip_monogatari`) và lập **Hướng dẫn cài đặt Server Paper 26.3 hoàn chỉnh (`INSTALL_PAPER_26_3.md`)**.
