# HƯỚNG DẪN CÀI ĐẶT & VẬN HÀNH SERVER — TRIP MONOGATARI (PAPER 26.3 · DATAPACK-FIRST)

> **Phiên bản đích:** **Paper 26.3 (Java 25 LTS)** · **Client Vanilla 26.3 sạch (Zero-Shader · không cần cài mod!)**  
> **Kiến trúc:** **Datapack-First (Phase 5 Minimal Kernel)** — toàn bộ gameplay chuẩn Vanilla 26.3 chạy trong Datapack `trip_monogatari`; `TripMonogatariCore` chỉ chạy các ngoại lệ kỹ thuật đã chứng minh (`.ai/PLUGIN_EXCEPTION_REGISTER.md`).  
> **Tài liệu chân lý số liệu:** [`STATUS.md`](STATUS.md) · **Thư mục phát hành trọn gói:** `dist/`

---

## 1. Yêu Cầu Hạ Tầng & Bảo Mật Vận Hành
- **Máy chủ đích:** PaperMC **26.3**, **JDK 25 LTS**, khuyến nghị **6–8 GB RAM** cho `31` datapack + `22` Boss 3D Datapack (`Chunky` pre-gen `2000–3000` block Overworld).
- **Trạng thái Build Plugin:** **Đã gỡ vĩnh viễn `MythicMobs`, `BetterModel` và `Oraxen`** — toàn bộ 20 Boss (22 rig 3D `item_display` + 32 hitbox `interaction`) chạy **100% Datapack Boss Engine**. Các file trong `server-plugins/` (`GravesX`, `packetevents`, `InteractiveChat`, hạ tầng) đã sẵn sàng; [`TripMonogatariCore`](plugin-source/TripMonogatariCore/README.md) & [`TripMonogatariTestSuite`](plugin-source/TripMonogatariTestSuite/README.md) biên dịch sạch trên **JDK 25 + Paper 26.3**.
- **Bảo mật & Giám sát khuyến nghị:** Cài thêm **`LuckPerms`** (phân quyền lệnh/admin) và **`spark`** (đo TPS/CPU). Nếu bật `online-mode=false` thì **bắt buộc** cài lớp đăng nhập (**`AuthMeReloaded`** hoặc `nLogin`).
- **Phát hành Resource Pack:** Đưa file RP duy nhất lên link tải HTTPS tĩnh (hoặc local host) và khai báo `resource-pack`, `resource-pack-sha1`, `require-resource-pack=true` trong `server.properties` (**không dùng Oraxen, không dùng BetterModel, Zero-Shader**).

---

## 2. Cài đặt Server trong 4 Bước Nhanh

### Bước A — Cài Plugins (`plugins/`)
1. Chép **9 plugin nền** từ `server-plugins/` vào `plugins/`:
   - **Bia Mộ 3D ngoài phạm vi chuyển đổi:** `GravesX-2026.4.9.3.jar` *(đã bật `death.entity: true` & `death.environmental: true` trong `grave.yml`)*
   - **Chat Showcase:** `packetevents-spigot-2.15.1.jar`, `InteractiveChat-2026.1.3.0.jar`
   - **Hạ tầng vận hành:** `EssentialsX-2.22.0.jar`, `PlaceholderAPI-2.12.3.jar`, `VaultUnlocked-2.20.3.jar`, `multiverse-core-5.8.2.jar`, `Chunky-Paper-1.5.66.jar`, `SkinsRestorer.jar`
   - **KHÔNG cần `MythicMobs`, `BetterModel` hay `Oraxen`** *(đã gỡ vĩnh viễn — 22 Boss chạy 100% Datapack)*.
2. Build Java Plugin [`plugin-source/TripMonogatariCore/`](plugin-source/TripMonogatariCore/README.md) trên JDK 25 (`gradle test build`) rồi chép `TripMonogatariCore-1.0.0.jar` vào `plugins/` *(chỉ giữ Minimal Kernel ngoại lệ kỹ thuật: Curios 6 ô kéo-thả, Ba Lô 9→180 ô, CustomItemCraftGuard, Boss Phase Gate/Pre-Damage/Hitbox Bridge, Spirit SQLite v5, `-10%` Soul Decay heal hook)*.
3. Chép cấu hình từ `dist/plugin-config/GravesX/` → `plugins/GravesX/`.

### Bước B — Cài Bộ Datapack 26.3 (`world/datapacks/`)
- Chép toàn bộ **31 file `.zip`** trong `dist/datapacks/` vào `<world>/datapacks/` **(tạo world MỚI để Terralith + Incendium + Stellarity × Nullscape + Dungeons & Taverns sinh địa hình sạch 100%!)**.
- Thứ tự ưu tiên đã được đảm bảo tự động nhờ tiền tố tên file:
  1. **29 Datapack Modrinth 26.3** (`Terralith`, `Incendium`, `Nullscape`, `Stellarity`, `Dungeons & Taverns` + **9 gói DnT Overhauls**, `Towns & Towers`, `Tidal Towns`, `Hopo` ×3, `Structory` + `Towers`, `Explorify`, `Katters Structures`, `Crop & Kettle v1.4`, `Timber v8.1.1`, `Banner Bedsheets`, `Banner Flags`, `Gardener's Dream`, `Mine Treasure`)
  2. **`zzz_trip_stellarity_nullscape_compat_26_3.zip`** *(cầu nối gộp 28 biome The End + material rules + recipes)*
  3. **`zzzz_trip_monogatari_26_3.zip`** *(lõi Trip Monogatari Datapack-First: **100% Datapack Boss Engine 22 rig 3D + 32 hitboxes**, WHQ V2 3 bộ giáp 2/4 & 4/4 + 11 vũ khí/công cụ, Four Elements V3.0 Spirit Realm + 8 Heroic Rigs + 20 Trial Stages + Skill HUD, 5 Chức Nghiệp, Câu Cá V2 40 loài, 16 Mắt Ender 3D + EndPortalGuard, Thirst/Temp + Unified ActionBar HUD, Waystones 16 điểm, 26 phù phép chuẩn MC 26.3, 4 Tab Thành Tựu 92 mốc & `Fast Leaf Decay`)*

### Bước C — Cài Unified Resource Pack 26.3 Duy Nhất (`Zero-Shader`)
Chỉ phát hành **1 bản RP thống nhất duy nhất** (gộp `Crop & Kettle RP` + `Stellarity RP` + `Trip Monogatari RP`, đã lọc bỏ **100% `shaders/`** và **gỡ `BetterModel-build.zip`**):

| File phát hành duy nhất | Số file / Dung lượng | SHA-1 (dán vào `server.properties`) |
|---|---|---|
| `dist/resourcepacks/trip_monogatari_unified_rp_26_3.zip` | `5730` files · `20.43 MB` | `e43aed8ac944d90f0600fbbda5d52cc62003db36` |

### Bước D — Khởi Động & Kiểm Chứng Nhanh
1. Khởi động Paper 26.3 → kiểm tra log khởi động `[Java Kernel Active]` vs `[Datapack-Owned]` của `TripMonogatariCore` và kiểm tra `/trip status`.
2. Không cần `/bm reload` hay `/mm reload` — toàn bộ 22 Boss 3D & 8 Linh Thể/Hộ Vệ nạp thẳng cùng Datapack + Unified RP.
3. Dùng `Chunky` pre-gen bán kính `2000–3000` block Overworld để chạy mượt 20 TPS cho tổ đội.

---

## 3. Lệnh Kiểm Thử Nhanh Trong Game (Phase 6 Live QA Checklist)
- **Mở Sổ Tay Datapack-First (Native 26.3 Dialog):** `/menu` (hoặc `/trigger tm_dialog`)
- **Kiểm tra phân tách Plugin vs Datapack:** `/trip status`
- **Xem Cây 4 Tab Thành Tựu (92 mốc / 10 Chương):** Nhấn phím **`L`** → tab **`Trip Monogatari`**
- **6 Ô Phụ Kiện Curios (Hộp Cổ Vật):** Chuột phải vật phẩm `Hộp Cổ Vật` (`curios_pouch`)
- **Tứ Nguyên Tố V3.0 & Skill HUD:** `/trigger tm_spirit` · `/trigger tm_skill_cfg`
- **Waystones 16 Điểm (Khối vật lý):** Chuột phải trực tiếp lên `Lodestone` (Dialog 26.3)
- **Rank Bàn Tế I–III & Hình Nhân Đo DPS (Datapack):** `/trigger tm_rank set 1` · `/trigger tm_dummy set 1` (`set 2` để dọn)
- **Ba Lô 6 Bậc (`9 → 180` Ô · Plugin Kernel) & Bia Mộ GravesX:** Chuột phải / `Shift + Chuột Phải` Ba Lô · `/graves` (`/trip grave`)
- **Test 16 Mắt Ender 3D & EndPortalGuard:** `/loot give @s loot trip_monogatari:item/eye/all_16_bundle` → thử chuột phải Mắt Ender thường lên khung (phải bị chặn & hoàn trả), sau đó lắp 12 Mắt 3D khác nhau!
- **Test 20 Boss 3D (100% Datapack):** `/tmtest spawn void_worm` · `/tmtest spawn witch_sister` · `/tmtest spawn tremorzilla` · `/tmtest clean`
- **Test WHQ V2 Bàn Tế Rèn 3D & Nhân Bản Template:** Ném Đồ Netherite gốc + Template + Core lên Bàn Tế Rèn 3D (hoặc 1 Template + 1 Catalyst + 7 Kim Cương → 2 Template)
- **Kiểm tra tĩnh & biên dịch plugin:** `python tests/validate.py` và `gradle test build` (JDK 25) trong `plugin-source/TripMonogatariCore/` & `TripMonogatariTestSuite/`.
