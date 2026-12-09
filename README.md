<div align="center">

# 🌿 Trip Monogatari — Paper 26.3 Vanilla-Client RPG

**Tái hiện trọn vẹn modpack sinh tồn – phiêu lưu *Trip Monogatari* trên PaperMC 26.3 cho người chơi vào bằng 100% Minecraft Vanilla Client (không cần cài mod!)**

[![PaperMC](https://img.shields.io/badge/PaperMC-26.3%20(Java%2025)-1e88e5?style=for-the-badge)](https://papermc.io/)
[![Vanilla Client](https://img.shields.io/badge/Client-100%25%20Vanilla%2026.3-22c55e?style=for-the-badge)](#)
[![Bosses](https://img.shields.io/badge/3D%20Bosses-20%20Models%20(BetterModel)-a855f7?style=for-the-badge)](inventory/HE_THONG_20_BOSS_STEP4.md)
[![Wiki](https://img.shields.io/badge/B%C3%A1ch%20Khoa%20Wiki-GitHub%20Pages-f59e0b?style=for-the-badge)](https://locgg1712.github.io/Trip-Monogatari/)

**[📖 Mở Trang Wiki Bách Khoa Toàn Thư](https://locgg1712.github.io/Trip-Monogatari/)** · **[🧭 Lộ Trình Người Chơi A–Z](inventory/LO_TRINH_NGUOI_CHOI_TU_A_DEN_Z.md)** · **[🚀 Hướng Dẫn Cài Đặt Server 4 Bước](INSTALL_PAPER_26_3.md)** · **[🗺️ Lộ Trình 8/8 Bước](TIEN_TRINH_TAI_HIEN_TRIP_MONOGATARI.md)**

</div>

---

## ✨ Điểm Nổi Bật Của Dự Án

**Trip Monogatari (Paper 26.3)** sử dụng **kiến trúc lai tối ưu 20 TPS**: tận dụng tối đa các Datapack chính chủ chuẩn MC 26.3 trên Modrinth cho thế giới/công trình/nông nghiệp, kết hợp **Datapack + Unified Resource Pack lõi (`trip_monogatari`)**, **20 Boss 3D (`MythicMobs 5.14` + `BetterModel 3.8`)**, và **Java Plugin `TripMonogatariCore`** cho các cơ chế RPG chuyên sâu.

| Trụ cột nội dung | Chi tiết đã hoàn thiện (Chuẩn MC 26.3) |
|---|---|
| **🌍 Thế giới & Công trình (25 Datapacks)** | `Terralith` (Overworld), `Incendium` (Nether), **`Stellarity 6.0.1 × Nullscape 2.0.1`** *(kèm bản vá cầu nối gộp đủ **28 biome The End** không lỗi đảo Rồng)*, `Dungeons & Taverns` + 8 gói Overhaul, `Towns & Towers`, `Tidal Towns`, `Hopo` (3 gói), `Structory` + `Towers`, `Explorify`, `Katter's Structures`, `Timber`. |
| **👁️ 16 Mắt Ender 3D × Hoạt Ảnh Stellarity** | Chuẩn 1:1 **End Remastered** (Art gốc + 3 dạng hiển thị: 2D GUI, Khối Đá Mắt 3D lắp khung, Khối Cầu Mắt 3D cầm tay & bay xoay). Lắp trực tiếp **bất kỳ 12/16 Mắt khác nhau** vào 12 khung Stronghold để kích hoạt hoạt ảnh mở cổng 170 tick của `Stellarity` với đúng 12 Mắt 3D bạn chọn bay xoay quanh cổng! |
| **🐉 20 Boss 3D & Bàn Tế Triệu Hồi** | **20 file `.bbmodel`** đạt chuẩn `0 lỗi / 0 cảnh báo` (`BetterModel 3.8`) + **22 Mob / 84 Skills** (`MythicMobs 5.14` Free-safe): Telegraph báo chiêu, 3 Phase theo % HP, BossBar, chống cheese, 6 Nghi thức Triệu hồi 3 giây qua `/trigger tm_dialog`. |
| **⚔️ 24 Thần Binh Boss 3D & 16 Cổ Vật** | Tích hợp 119 mẫu 3D từ `Blades of Majestica` + Cung/Khiên/Trượng/Đinh ba 3D, **24 kỹ năng cốt truyện độc bản chuẩn Stellarity** (21 `_technical` enchantments + 3 Khiên phản đòn Zero-Tick — 0 polling TPS), **20 công thức Bàn Tế Rèn** và **16 Cổ Vật** (6 Mũ 3D đội được + 10 Phụ kiện `/trip curios`). |
| **🎣 Ẩm Thực (`SOL: Carrot`) & Câu Cá 3 Chiều** | `Crop & Kettle v1.4` (200+ món ăn & trạm bếp) + **40 món `SOL: Carrot`** zero-tick (+10 Tim tối đa) + **16 loài Cá Art gốc** (`Aquaculture 2` Overworld + `Nether Depths` Câu Dung Nham với `lava_fishing_rod`) + giữ nguyên 100% **Void Fishing của Stellarity** ở The End. |
| **⚙️ Java Plugin `TripMonogatariCore`** | Chặn lắp mắt Ender vanilla, chặn craft item custom thành đồ thường, **Dynamic Boss Scaling (`N = 1..10`) + Bảng Xếp Hạng Top 3 & Instanced Loot**, **GUI 6 Ô Phụ Kiện `/trip curios`** chống dupe (SQLite bất đồng bộ), **Waystones**, **Mộ Giữ Đồ (`Corpse`)**, **Nhiệt Độ & Khát Nước**. |
| **📖 5 Chương Nhiệm Vụ & Sổ Tay `dialog` 26.3** | Gom gọn 32 chương FTB Quests gốc thành **21 Advancements (5 Chương)** có thưởng EXP + Menu Sổ Tay native 26.3 (`/trigger tm_dialog`). |

---

## 🖼️ Xem Trước Hình Ảnh Thực Tế (Model 3D & Pixel-Art)

<p align="center">
  <img src="models/previews/preview_bosses_custom_v4.png" width="48%" alt="6 World/Dungeon Boss V4" />
  <img src="models/previews/preview_bosses_group_c.png" width="48%" alt="4 Gravestone Dungeon Bosses" />
</p>
<p align="center">
  <img src="models/previews/preview_bosses_group_c2.png" width="48%" alt="4 Vanilla-MC Mini-Bosses" />
  <img src="models/previews/preview_12_ender_eyes.png" width="48%" alt="16 Mắt Ender 3D End Remastered" />
</p>
<p align="center">
  <img src="models/previews/preview_step6_fishing.png" width="75%" alt="16 Loài Cá & 4 Cần Câu Nâng Cấp" />
</p>

---

## 📂 Cấu Trúc Dự Án

```text
Trip Monogatari/
├── datapack/trip_monogatari/          # Datapack lõi chuẩn MC 26.3 (249 JSON, 192 .mcfunction)
├── resourcepack/trip_monogatari/      # Resource Pack lõi 26.3 (210 item defs, 265 models, 393 PNGs)
├── models/bosses/                     # 20 file .bbmodel gốc & bảng xem trước (models/previews/)
├── plugin-config/
│   ├── BetterModel/models/            # 20 file trip_*.bbmodel đã chuẩn hóa animation cho BetterModel 3.8
│   └── MythicMobs/                    # 22 Mob, 84 Skills, 20 DropTables (MythicMobs 5.14 Free)
├── plugin-source/TripMonogatariCore/  # Mã nguồn Java Plugin Paper 26.3 (JDK 25 / Gradle / SQLite)
├── wiki/                              # Trang Bách Khoa Toàn Thư tương tác (GitHub Pages)
├── tools/                             # Script tải Modrinth 26.3, dựng hệ thống & đóng gói dist/
├── tests/validate.py                  # Kiểm thử tự động 3 lớp (dp_lint 26.3 + RP + BetterModel + MythicMobs)
├── inventory/                         # Tài liệu kiểm kê & thông số chi tiết từng bước
├── INSTALL_PAPER_26_3.md              # Hướng dẫn cài đặt server Paper 26.3 trong 4 bước
└── TIEN_TRINH_TAI_HIEN_TRIP_MONOGATARI.md
```

---

## 🚀 Tự Tái Tạo & Đóng Gói Bản Phát Hành (`dist/`)

Repository giữ gọn nhẹ (~34 MB, không chứa `.jar` bản quyền hay `.zip` bên thứ 3). Bạn chỉ cần chạy 3 lệnh để tải đủ 25 Datapack/RP chính chủ Modrinth 26.3, đóng gói `dist/` và kiểm thử `0 lỗi`:

```powershell
# 1. Tải toàn bộ Datapack 26.3 + Crop & Kettle RP + Stellarity + BetterModel 3.8 + Blades of Majestica
python tools/download_modrinth_26_3.py
python tools/download_blades_of_majestica.py

# 2. Tạo bản vá tương thích Stellarity × Nullscape 26.3 & đóng gói bộ phát hành dist/
python tools/build_step1_compat.py
python tools/build_step8_quests_and_release.py

# 3. Kiểm thử toàn bộ dự án (DP 26.3 + RP + BetterModel + MythicMobs)
python tests/validate.py
```

Sau đó làm theo **[INSTALL_PAPER_26_3.md](INSTALL_PAPER_26_3.md)** để cài lên Paper 26.3!

---

## 🎮 Lệnh Nhanh Trong Game

| Lệnh / Phím | Chức năng |
|---|---|
| `/trigger tm_dialog` | Mở **Sổ Tay & Bảng Điều Khiển 26.3** (Nhiệm vụ, 16 Mắt Ender, Triệu hồi Boss, Bàn Tế Rèn, SOL & Câu cá) |
| Phím **`L`** | Mở cây **5 Chương Nhiệm Vụ (`Trip Monogatari`)** & tiến độ **16 Mắt Ender 3D** |
| `/trip` hoặc `/curios` | Mở **GUI 6 Ô Phụ Kiện & Cổ Vật** (lưu SQLite, chống dupe) |
| `/trip waystone [tên]` | Xem & dịch chuyển tới **Waystone** *(Shift + Chuột phải Lodestone để lưu)* |
| `/trip grave` | Nhận lại đồ & 75% EXP từ **Mộ Giữ Đồ** gần nhất |

---

## 🌐 Triển Khai Trang Wiki (GitHub Pages)

Trang Wiki tĩnh nằm trong thư mục `wiki/` và đã có sẵn workflow tự động [`.github/workflows/deploy-wiki.yml`](.github/workflows/deploy-wiki.yml):
1. Vào **GitHub Repo → Settings → Pages → Source** chọn **GitHub Actions**.
2. Mỗi lần push lên `main` có thay đổi trong `wiki/`, trang Wiki tự động cập nhật tại:
   **`https://locgg1712.github.io/Trip-Monogatari/`**
