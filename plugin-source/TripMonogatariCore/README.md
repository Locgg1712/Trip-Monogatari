# TripMonogatariCore — Paper 26.3 RPG Companion Plugin

## Build (Yêu cầu JDK 25 LTS cho Paper 26.3)
```powershell
cd plugin-source\TripMonogatariCore
gradle build
# Xuất file tại: build\libs\TripMonogatariCore-1.0.0.jar
```
Sau khi build, chép `TripMonogatariCore-1.0.0.jar` vào thư mục `plugins/` của server Paper 26.3 (cùng với `MythicMobs-5.14.0.jar`, `bettermodel-3.8.0-paper.jar`, `GravesX-2026.4.9.3.jar`, `oraxen-1.221.0.jar`, `PlaceholderAPI`, `VaultUnlocked`, `EssentialsX`, `Multiverse-Core`, `Chunky`, `SkinsRestorer`).

## Lệnh trong game
- `/trip` hoặc `/curios` — Mở **GUI 6 Ô Phụ Kiện & Cổ Vật** (lưu SQLite bất đồng bộ, chống dupe, áp trần chỉ số).
- `/trip waystone [tên]` — Xem danh sách hoặc dịch chuyển tới **Waystone** *(Shift + Chuột phải vào khối Lodestone để lưu Waystone mới)*.
- `/trip grave` — Chuyển tiếp tới GUI **Bia Mộ 3D GravesX** (`/graves`) *(hoặc nhận lại từ Mộ SQLite dự phòng nếu gỡ GravesX)*.
- `/trip status` / `/trip reload` — Xem trạng thái Boss đang theo dõi & tải lại `config.yml`.
