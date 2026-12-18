# HƯỚNG DẪN CÀI ĐẶT & VẬN HÀNH SERVER — TRIP MONOGATARI (PAPER 26.3 · DATAPACK-FIRST)

> **Phiên bản đích:** **Paper 26.3 (Java 25 LTS)** · **Client Vanilla 26.3 sạch (Zero-Shader · không cần cài mod!)**  
> **Kiến trúc:** **Datapack-First (Phase 5 Minimal Kernel)** — toàn bộ gameplay chuẩn Vanilla 26.3 chạy trong Datapack `trip_monogatari`; `TripMonogatariCore` chỉ chạy các ngoại lệ kỹ thuật đã chứng minh (`.ai/PLUGIN_EXCEPTION_REGISTER.md`).  
> **Tài liệu chân lý số liệu:** [`STATUS.md`](STATUS.md) · **Thư mục phát hành trọn gói:** `dist/`

---

## 1. Yêu Cầu Hạ Tầng & Bảo Mật Vận Hành
- **Máy chủ đích:** PaperMC **26.3**, **JDK 25 LTS**, khuyến nghị **6–8 GB RAM** cho `27` datapack + `22` model BetterModel (`Chunky` pre-gen `2000–3000` block Overworld).
- **Trạng thái Build Plugin:** Các file trong `server-plugins/` (`GravesX-2026.4.9.3.jar`, `MythicMobs`, `BetterModel`...) đã sẵn sàng; [`TripMonogatariCore`](plugin-source/TripMonogatariCore/README.md) (Phase 5 Minimal Kernel) biên dịch sạch & pass JUnit 5 trên **JDK 25 + Paper `26.3.build.220-stable`** (`gradle test build` → `build/libs/TripMonogatariCore-1.0.0.jar`).
- **Bảo mật & Giám sát khuyến nghị:** Cài thêm **`LuckPerms`** (phân quyền lệnh/admin) và **`spark`** (đo TPS/CPU). Nếu bật `online-mode=false` thì **bắt buộc** cài lớp đăng nhập (**`AuthMeReloaded`** hoặc `nLogin`).
- **Phát hành Resource Pack:** Đưa file RP duy nhất lên link tải HTTPS tĩnh (hoặc local host) và khai báo `resource-pack`, `resource-pack-sha1`, `require-resource-pack=true` trong `server.properties` (**không dùng Oraxen**).

---

## 2. Cài đặt Server trong 4 Bước Nhanh

### Bước A — Cài Plugins (`plugins/`)
1. Chép **9 plugin nền** từ `server-plugins/` vào `plugins/`:
   - **Boss Model/AI rollback (`#boss_backend = 0`, xem `STATUS.md`):** `MythicMobs-5.14.0.jar`, `bettermodel-3.8.0-paper.jar`
   - **Bia Mộ 3D ngoài phạm vi chuyển đổi:** `GravesX-2026.4.9.3.jar` *(đã bật `death.entity: true` & `death.environmental: true` trong `grave.yml`)*
   - **Hạ tầng vận hành:** `EssentialsX-2.22.0.jar`, `PlaceholderAPI-2.12.3.jar`, `VaultUnlocked-2.20.3.jar`, `multiverse-core-5.8.2.jar`, `Chunky-Paper-1.5.66.jar`, `SkinsRestorer.jar`
   - **KHÔNG chép `oraxen-1.221.0.jar`** *(không sử dụng — `STATUS.md` D2)*.
2. Build Java Plugin [`plugin-source/TripMonogatariCore/`](plugin-source/TripMonogatariCore/README.md) trên JDK 25 (`gradle test build`) rồi chép `TripMonogatariCore-1.0.0.jar` vào `plugins/` *(mọi module đã chuyển sang Datapack đều tắt mặc định trong `config.yml`, chỉ giữ nhân ngoại lệ tối thiểu + cờ rollback)*.
3. Chép cấu hình từ `dist/plugin-config/BetterModel/` → `plugins/BetterModel/`, `dist/plugin-config/MythicMobs/` → `plugins/MythicMobs/`, và `dist/plugin-config/GravesX/` → `plugins/GravesX/`.

### Bước B — Cài Bộ Datapack 26.3 (`world/datapacks/`)
- Chép toàn bộ **31 file `.zip`** trong `dist/datapacks/` vào `<world>/datapacks/` **(tạo world MỚI để Terralith + Incendium + Stellarity × Nullscape + Dungeons & Taverns sinh địa hình sạch 100%!)**.
- Thứ tự ưu tiên đã được đảm bảo tự động nhờ tiền tố tên file:
  1. **25 Datapack Modrinth 26.3** (`Terralith`, `Incendium`, `Nullscape`, `Stellarity`, `Dungeons & Taverns` + **9 gói DnT Overhauls** gồm cả `Stronghold`, `Towns & Towers`, `Tidal Towns`, `Hopo` ×3, `Structory` + `Towers`, `Explorify`, `Katters Structures`, `Crop & Kettle v1.4`, `Timber v8.1.1`)
  2. **`zzz_trip_stellarity_nullscape_compat_26_3.zip`** *(cầu nối gộp 28 biome The End + material rules + recipes)*
  3. **`zzzz_trip_monogatari_26_3.zip`** *(lõi Trip Monogatari Datapack-First: 16 Mắt Ender 3D + EndPortalGuard, Thirst/Temp + Unified ActionBar HUD, Waystones 16 điểm, WHQ Bàn Tế Rèn 3D & Combat, Curios 6 Ô + Ironclad Counter, 8 Tộc × 9 Nguyên Tố + Ấn Thức Tỉnh, 20 Boss DropTables + Dynamic HP Scaling V1 + Rank Bàn Tế I–III + Ôn Dịch + TRIP_DUMMY, 24 Phần Thưởng Boss V2, 16 Cổ Vật, 40 món SOL, 28 Loài Cá, 4 Tab Thành Tựu 92 mốc & `Fast Leaf Decay`)*

### Bước C — Cài Unified Resource Pack 26.3 Duy Nhất (`Zero-Shader`)
Chỉ phát hành **1 bản RP thống nhất duy nhất** (gộp `Crop & Kettle RP` + `Stellarity RP` + `Trip Monogatari RP`, đã lọc bỏ **100% thư mục `shaders/`** để không có bất kỳ shader nào trên Vanilla Client 26.3):

| File phát hành duy nhất | Số file / Dung lượng | SHA-1 (dán vào `server.properties`) |
|---|---|---|
| `dist/resourcepacks/trip_monogatari_unified_rp_26_3.zip` | `9461` files · `21.64 MB` | `8dc66400bc668cd70a3dc61b5b3a3f01d7662537` |

### Bước D — Khởi Động & Nạp Model
1. Khởi động Paper 26.3 → kiểm tra log khởi động `[Java Kernel Active]` vs `[Datapack-Owned]` của `TripMonogatariCore` và kiểm tra `/trip status`.
2. Chạy `/bm reload` (nạp 22 model `.bbmodel` của BetterModel: 19 Boss + 3 Chị Em Phù Thủy riêng biệt) → `/mm reload` (nạp 32 Mob [22 Boss + 9 Add + 1 Dummy], 147 MythicMobs Skill entries V3 & 20 DropTables ủy quyền Datapack).
3. Dùng `Chunky` pre-gen bán kính `2000–3000` block Overworld để chạy mượt 20 TPS cho tổ đội.

---

## 3. Lệnh Kiểm Thử Nhanh Trong Game (Phase 6 Live QA Checklist)
- **Mở Sổ Tay Datapack-First (Native 26.3 Dialog):** `/trigger tm_dialog`
- **Kiểm tra phân tách Plugin vs Datapack:** `/trip status`
- **Xem Cây 4 Tab Thành Tựu (92 mốc / 10 Chương):** Nhấn phím **`L`** → tab **`Trip Monogatari`**
- **6 Ô Phụ Kiện Curios (Datapack Dialog):** `/trigger tm_curios set 1`
- **8 Tộc × 9 Nguyên Tố (Datapack Dialog & Ấn Thức Tỉnh):** `/trigger tm_char set 1` · thi triển kỹ năng bằng chuột phải **Ấn Thức Tỉnh Nguyên Tố** hoặc `/trigger tm_skill`
- **Waystones 16 Điểm (Datapack Dialog):** `/trigger tm_waystone set 999` hoặc dùng La Bàn chuột phải lên Lodestone
- **Rank Bàn Tế I–III & Hình Nhân Đo DPS (Datapack):** `/trigger tm_rank set 1` · `/trigger tm_dummy set 1` (`set 2` để dọn)
- **Ba Lô 6 Bậc (`9 → 180` Ô · Plugin Kernel) & Bia Mộ GravesX:** `/trip backpack` (`Shift + Chuột Phải` Ba Lô) · `/graves` (`/trip grave`)
- **Test 16 Mắt Ender 3D & EndPortalGuard:** `/loot give @s loot trip_monogatari:item/eye/all_16_bundle` → thử chuột phải Mắt Ender thường lên khung (phải bị chặn & hoàn trả), sau đó lắp 12 Mắt 3D khác nhau!
- **Test 20 Boss 3D, Scaling V1 & Datapack DropTables:** `/mm mobs spawn TRIP_BOSS_VOID_WORM` · `/mm mobs spawn TRIP_BOSS_WITCH_KAIDAIA` · `/mm mobs spawn TRIP_BOSS_TREMORZILLA`
- **Test WHQ Bàn Tế Rèn 3D & Nhân Bản Template:** Ném Đồ Netherite gốc + Template + Core lên Bàn Tế Rèn 3D (hoặc 1 Template + 1 Catalyst + 7 Kim Cương → 2 Template)
- **Kiểm tra tĩnh & biên dịch plugin:** `python tests/validate.py` và `gradle test build` (JDK 25) trong `plugin-source/TripMonogatariCore/`.
