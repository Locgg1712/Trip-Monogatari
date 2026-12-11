# HƯỚNG DẪN CÀI ĐẶT & VẬN HÀNH SERVER — TRIP MONOGATARI (PAPER 26.3)

> **Phiên bản đích:** **Paper 26.3 (Java 25 LTS)** · **Client Vanilla 26.3 sạch (không cần cài mod!)**  
> **Thư mục phát hành trọn gói:** [`dist/`](file:///c:/Users/Admin/Downloads/Trip%20Monogatari/dist/)

---

## 1. Cài đặt Server trong 4 Bước Nhanh

### Bước A — Cài Plugins (`plugins/`)
1. Chép toàn bộ 10 plugin `.jar` từ [`server-plugins/`](file:///c:/Users/Admin/Downloads/Trip%20Monogatari/server-plugins/) vào `plugins/`:
   - `MythicMobs-5.14.0.jar`, `bettermodel-3.8.0-paper.jar`, `GravesX-2026.4.9.3.jar`, `oraxen-1.221.0.jar`, `EssentialsX-2.22.0.jar`, `PlaceholderAPI-2.12.3.jar`, `VaultUnlocked-2.20.3.jar`, `multiverse-core-5.8.2.jar`, `Chunky-Paper-1.5.66.jar`, `SkinsRestorer.jar`.
2. Build Java Plugin [`plugin-source/TripMonogatariCore/`](file:///c:/Users/Admin/Downloads/Trip%20Monogatari/plugin-source/TripMonogatariCore/README.md) trên JDK 25 (`gradle build`) rồi chép `TripMonogatariCore-1.0.0.jar` vào `plugins/`.
3. Chép cấu hình từ `dist/plugin-config/BetterModel/` → `plugins/BetterModel/`, `dist/plugin-config/MythicMobs/` → `plugins/MythicMobs/`, và `dist/plugin-config/GravesX/` → `plugins/GravesX/`.

### Bước B — Cài Bộ Datapack 26.3 (`world/datapacks/`)
- Chép toàn bộ **27 file `.zip`** trong `dist/datapacks/` vào `<world>/datapacks/` **(tạo world MỚI để Terralith + Incendium + Stellarity × Nullscape + Dungeons & Taverns sinh địa hình sạch 100%!)**.
- Thứ tự ưu tiên đã được đảm bảo tự động nhờ tiền tố tên file:
  1. 25 Datapack Modrinth 26.3 (`Terralith`, `Incendium`, `Nullscape`, `Stellarity`, `Dungeons & Taverns` + 9 Overhauls gồm cả `Stronghold`, `Towns & Towers`, `Tidal Towns`, `Hopo` x3, `Structory` + `Towers`, `Explorify`, `Katters Structures`, `Crop & Kettle`, `Timber`)
  2. `zzz_trip_stellarity_nullscape_compat_26_3.zip` *(cầu nối gộp 28 biome The End + material rules + recipes)*
  3. `zzzz_trip_monogatari_26_3.zip` *(lõi Trip Monogatari: 16 Mắt Ender 3D × Stellarity, 24 Phần Thưởng Boss V2, 16 Cổ Vật, 40 món SOL sưu tầm EXP, 28 Loài Cá 3 Chiều & VFX Câu Dung Nham, 4 Tab Thành Tựu 92 mốc / 10 Chương — kết hợp TripMonogatariCore cho 8 Tộc × 9 Nguyên Tố V0.2 & 6 Ô Curios mở trần HP/DMG)*

### Bước C — Cài Unified Resource Pack 26.3 (`server.properties` hoặc Oraxen)
Đã đóng gói sẵn **2 phiên bản RP thống nhất** (gộp `Crop & Kettle RP` + `Stellarity RP` + `Trip Monogatari RP`, không xung đột `font/default.json`):

| Phiên bản | File | Số file / Dung lượng | SHA-1 (dán vào `server.properties`) |
|---|---|---|---|
| **Bản Đầy Đủ (Native 26.3)** | `dist/resourcepacks/trip_monogatari_unified_rp_26_3.zip` | `4354` files · `19.29 MB` | `e38545bd7620b681692497024835d3331ab7bb83` |
| **Bản 0-Shader (Vulkan / Oraxen Safe)** | `dist/resourcepacks/trip_monogatari_unified_rp_26_3_noshaders.zip` | `4350` files · `19.28 MB` | `b90c5f6307e0fff2e27a8a8b31dab0f8c57115cf` |

> **Gợi ý:** Nếu gộp qua Oraxen (`pack.import.exclude: ['**/shaders/**']`) hoặc gặp cảnh báo shader trên client, dùng ngay bản **`_noshaders.zip`** để đảm bảo client 26.3 tải pack sạch 100%!

### Bước D — Khởi Động & Nạp Model
1. Khởi động Paper 26.3 → chạy `/bm reload` (nạp 22 model `.bbmodel` của BetterModel: 19 Boss + 3 Chị Em Phù Thủy riêng biệt) → `/mm reload` (nạp 22 Boss & 129 Skills).
2. Dùng `Chunky` pre-gen bán kính `2000–3000` block Overworld để chạy mượt 20 TPS cho tổ đội.

---

## 2. Lệnh Kiểm Thử Nhanh Trong Game (Admin QA Checklist)
- **Mở Sổ Tay & Cấu hình (Native 26.3 Dialog):** `/trigger tm_dialog`
- **Xem Cây 4 Tab Thành Tựu (92 mốc / 10 Chương):** Nhấn phím **`L`** → tab **`Trip Monogatari`**
- **Mở Khoang 6 Ô Phụ Kiện Curios & Bia Mộ GravesX:** `/trip` (`/trip curios`) · `/graves` (`/trip grave`)
- **Tộc & Nguyên Tố (8 Tộc × 9 Nguyên Tố — V0.2):** `/trip character` (chọn Tộc / Thức Tỉnh Nguyên Tố) · `/trip skill` hoặc **`Shift + F`** (thi triển 1 kỹ năng Nguyên Tố) · Admin override có audit log: `/trip admin race <player> <RACE>` · `/trip admin element <player> <ELEMENT>`
- **Test 16 Mắt Ender 3D × Cổng Stellarity:** `/loot give @s loot trip_monogatari:item/eye/all_16_bundle` → chuột phải 12 viên khác nhau vào 12 khung Stronghold!
- **Test 20 Boss 3D & Scaling V1 (`HP = Base × (1 + a×(N-1)^b)`):** `/mm mobs spawn TRIP_BOSS_VOID_WORM` · `/mm mobs spawn TRIP_BOSS_WITCH_KAIDAIA` · `/mm mobs spawn TRIP_BOSS_TREMORZILLA`
- **Test Phần Thưởng Boss V2 & Cổ Vật:** `/loot give @s loot trip_monogatari:item/weapon/lux_sunbreak_greatsword` · `/loot give @s loot trip_monogatari:item/weapon/astral_void_blade` · `/loot give @s loot trip_monogatari:item/artifact/random_artifact`
- **Test Câu Dung Nham & SOL (40 món tùy chọn — giữ nguyên Crop & Kettle v1.4):** `/loot give @s loot trip_monogatari:item/rods/lava_fishing_rod` · `/loot give @s loot trip_monogatari:fishing/nether_lava`
- **Kiểm tra tĩnh & biên dịch plugin:** `python tests/validate.py` và chạy `gradle test build` trên máy có **JDK 25** trong `plugin-source/TripMonogatariCore/`.
