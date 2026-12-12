# HƯỚNG DẪN CÀI ĐẶT & VẬN HÀNH SERVER — TRIP MONOGATARI (PAPER 26.3)

> **Phiên bản đích:** **Paper 26.3 (Java 25 LTS)** · **Client Vanilla 26.3 sạch (Zero-Shader · không cần cài mod!)**  
> **Tài liệu chân lý số liệu:** [`STATUS.md`](file:///c:/Users/Admin/Downloads/Trip%20Monogatari/STATUS.md) · **Thư mục phát hành trọn gói:** [`dist/`](file:///c:/Users/Admin/Downloads/Trip%20Monogatari/dist/)

---

## 1. Yêu Cầu Hạ Tầng & Bảo Mật Vận Hành
- **Máy chủ đích:** PaperMC **26.3**, **JDK 25 LTS**, khuyến nghị **6–8 GB RAM** cho `27` datapack + `22` model BetterModel (`Chunky` pre-gen `2000–3000` block Overworld).
- **Lưu ý build thực tế:** Các file trong `server-plugins/` (`GravesX-2026.4.9.3.jar`, `MythicMobs`, `BetterModel`...) đã sẵn sàng; riêng [`TripMonogatariCore`](file:///c:/Users/Admin/Downloads/Trip%20Monogatari/plugin-source/TripMonogatariCore/README.md) ở trạng thái **`IMPLEMENTED`** và cần biên dịch `gradle test build` trên máy có **JDK 25** để xuất `TripMonogatariCore-1.0.0.jar` *(máy phát triển hiện chỉ có JDK 17 nên chưa đóng gói sẵn `.jar` trong `dist/`)*. 
- **Bảo mật & Giám sát khuyến nghị:** Cài thêm **`LuckPerms`** (phân quyền lệnh/admin) và **`spark`** (đo TPS/CPU). Nếu bật `online-mode=false` thì **bắt buộc** cài lớp đăng nhập (**`AuthMeReloaded`** hoặc `nLogin`).
- **Phát hành Resource Pack:** Đưa file RP duy nhất lên link tải HTTPS tĩnh (hoặc local host) và khai báo `resource-pack`, `resource-pack-sha1`, `require-resource-pack=true` trong `server.properties` (**không cần Oraxen**).

---

## 2. Cài đặt Server trong 4 Bước Nhanh

### Bước A — Cài Plugins (`plugins/`)
1. Chép **9 plugin nền** từ [`server-plugins/`](file:///c:/Users/Admin/Downloads/Trip%20Monogatari/server-plugins/) vào `plugins/`:
   - `MythicMobs-5.14.0.jar`, `bettermodel-3.8.0-paper.jar`, `GravesX-2026.4.9.3.jar`, `EssentialsX-2.22.0.jar`, `PlaceholderAPI-2.12.3.jar`, `VaultUnlocked-2.20.3.jar`, `multiverse-core-5.8.2.jar`, `Chunky-Paper-1.5.66.jar`, `SkinsRestorer.jar` *(lưu ý: `oraxen-1.221.0.jar` nằm sẵn trong kho công cụ nhưng **không bắt buộc / không sử dụng** — toàn bộ item & RP chạy trực tiếp bằng Datapack + Unified RP)*.
2. Build Java Plugin [`plugin-source/TripMonogatariCore/`](file:///c:/Users/Admin/Downloads/Trip%20Monogatari/plugin-source/TripMonogatariCore/README.md) trên JDK 25 (`gradle test build`) rồi chép `TripMonogatariCore-1.0.0.jar` vào `plugins/`.
3. Chép cấu hình từ `dist/plugin-config/BetterModel/` → `plugins/BetterModel/`, `dist/plugin-config/MythicMobs/` → `plugins/MythicMobs/`, và `dist/plugin-config/GravesX/` → `plugins/GravesX/`.

### Bước B — Cài Bộ Datapack 26.3 (`world/datapacks/`)
- Chép toàn bộ **27 file `.zip`** trong `dist/datapacks/` vào `<world>/datapacks/` **(tạo world MỚI để Terralith + Incendium + Stellarity × Nullscape + Dungeons & Taverns sinh địa hình sạch 100%!)**.
- Thứ tự ưu tiên đã được đảm bảo tự động nhờ tiền tố tên file:
  1. **25 Datapack Modrinth 26.3** (`Terralith`, `Incendium`, `Nullscape`, `Stellarity`, `Dungeons & Taverns` + **9 gói DnT Overhauls** gồm cả `Stronghold`, `Towns & Towers`, `Tidal Towns`, `Hopo` ×3, `Structory` + `Towers`, `Explorify`, `Katters Structures`, `Crop & Kettle v1.4`, `Timber v8.1.1`)
  2. **`zzz_trip_stellarity_nullscape_compat_26_3.zip`** *(cầu nối gộp 28 biome The End + material rules + recipes)*
  3. **`zzzz_trip_monogatari_26_3.zip`** *(lõi Trip Monogatari tích hợp sẵn `Fast Leaf Decay`: 16 Mắt Ender 3D × Stellarity, 24 Phần Thưởng Boss V2, 16 Cổ Vật, 40 món SOL sưu tầm EXP, 28 Loài Cá 3 Chiều & VFX Câu Dung Nham, 4 Tab Thành Tựu 92 mốc / 10 Chương — kết hợp `TripMonogatariCore` cho 8 Tộc × 9 Nguyên Tố V0.2 & 6 Ô Curios mở trần HP/DMG)*

### Bước C — Cài Unified Resource Pack 26.3 Duy Nhất (`Zero-Shader`)
Chỉ phát hành **1 bản RP thống nhất duy nhất** (gộp `Crop & Kettle RP` + `Stellarity RP` + `Trip Monogatari RP`, đã lọc bỏ **100% thư mục `shaders/`** để không có bất kỳ shader nào trên Vanilla Client 26.3):

| File phát hành duy nhất | Số file / Dung lượng | SHA-1 (dán vào `server.properties`) |
|---|---|---|
| `dist/resourcepacks/trip_monogatari_unified_rp_26_3.zip` | `4410` files · `19.53 MB` | `06ad53c1b73821e452cfa09a51f29d58c60596ab` |

### Bước D — Khởi Động & Nạp Model
1. Khởi động Paper 26.3 → chạy `/bm reload` (nạp 22 model `.bbmodel` của BetterModel: 19 Boss + 3 Chị Em Phù Thủy riêng biệt) → `/mm reload` (nạp 22 Mob, 129 MythicMobs Skill entries / 55 chiêu Boss hiển thị & 20 DropTables).
2. Dùng `Chunky` pre-gen bán kính `2000–3000` block Overworld để chạy mượt 20 TPS cho tổ đội.

---

## 3. Lệnh Kiểm Thử Nhanh Trong Game (Admin QA Checklist)
- **Mở Sổ Tay & Cấu hình (Native 26.3 Dialog):** `/trigger tm_dialog`
- **Xem Cây 4 Tab Thành Tựu (92 mốc / 10 Chương):** Nhấn phím **`L`** → tab **`Trip Monogatari`**
- **Mở Khoang 6 Ô Phụ Kiện Curios & Bia Mộ GravesX:** `/trip` (`/trip curios`) · `/graves` (`/trip grave`)
- **Tộc & Nguyên Tố (8 Tộc × 9 Nguyên Tố — V0.2):** `/trip character` (chọn Tộc / Thức Tỉnh Nguyên Tố) · `/trip skill` hoặc **`Shift + F`** (thi triển 1 kỹ năng Nguyên Tố) · Admin override có audit log: `/trip admin race <player> <RACE>` · `/trip admin element <player> <ELEMENT>`
- **Test 16 Mắt Ender 3D × Cổng Stellarity:** `/loot give @s loot trip_monogatari:item/eye/all_16_bundle` → chuột phải 12 viên khác nhau vào 12 khung Stronghold!
- **Test 20 Boss 3D & Scaling V1 (`HP = Base × (1 + a×(N-1)^b)`):** `/mm mobs spawn TRIP_BOSS_VOID_WORM` · `/mm mobs spawn TRIP_BOSS_WITCH_KAIDAIA` · `/mm mobs spawn TRIP_BOSS_TREMORZILLA`
- **Test Phần Thưởng Boss V2 & Cổ Vật:** `/loot give @s loot trip_monogatari:item/weapon/lux_sunbreak_greatsword` · `/loot give @s loot trip_monogatari:item/weapon/astral_void_blade` · `/loot give @s loot trip_monogatari:item/artifact/random_artifact`
- **Test Câu Dung Nham & SOL (40 món sưu tầm EXP — giữ nguyên Crop & Kettle v1.4):** `/loot give @s loot trip_monogatari:item/rods/lava_fishing_rod` · `/loot give @s loot trip_monogatari:fishing/nether_lava`
- **Kiểm tra tĩnh & biên dịch plugin:** `python tests/validate.py` và chạy `gradle test build` trên máy có **JDK 25** trong `plugin-source/TripMonogatariCore/`.
