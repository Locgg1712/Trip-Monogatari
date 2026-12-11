# TripMonogatariCore — Paper 26.3 RPG Companion Plugin

> **Cấu hình:** `config.yml` (`schema-version: 2`) · **CSDL:** SQLite WAL (`schema_version = 2` với `curios_slots`, `waystones`, `graves`, `player_profiles`, `profile_audit_log`).

## Build & Kiểm Thử (Yêu cầu JDK 25 LTS cho Paper 26.3)
```powershell
cd plugin-source\TripMonogatariCore
gradle test build
# Xuất file tại: build\libs\TripMonogatariCore-1.0.0.jar
```
Sau khi build, chép `TripMonogatariCore-1.0.0.jar` vào thư mục `plugins/` của server Paper 26.3 cùng **9 plugin nền** (`MythicMobs-5.14.0.jar`, `bettermodel-3.8.0-paper.jar`, `GravesX-2026.4.9.3.jar`, `PlaceholderAPI`, `VaultUnlocked`, `EssentialsX`, `Multiverse-Core`, `Chunky`, `SkinsRestorer`; khuyến nghị cài thêm `LuckPerms`, `spark`, và `AuthMeReloaded` nếu `online-mode=false` — **không cần Oraxen**).

## Tính Năng Chính
- **Boss Companion V1:** Scaling đường cong giảm dần $HP_{\text{final}} = HP_{\text{base}} \times (1 + a \times (\min(N, 10) - 1)^b)$ (`high-water mark`), đo **đóng góp đa vai trò chống abuse** (Sát thương thực + Hồi máu thực chống overheal/tự gây damage + Chống chịu/Khiên).
- **Hệ Thống 8 Tộc × 9 Nguyên Tố (V0.2):** Lưu SQLite theo UUID, **1 kỹ năng chủ động / Nguyên Tố** (không Ultimate / cây kỹ năng / cấp), kiểm tra `rayTraceBlocks` & giới hạn Boss/PvP.
- **Khoang Phụ Kiện 6 Ô Curios (`/trip curios`):** Chống dupe, chặn trinket Stellarity, **mở trần không giới hạn `max-health` & `attack-damage`** (`0.0` trong `config.yml`), giữ trần Armor/Speed/Luck/Reach, và kích hoạt kỹ năng phản chấn **Bao Tay Thiết Kỵ**.
- **Sinh Tồn & Bảo Vệ:** Chặn gắn mắt Ender thường lên cổng End, chặn craft nhầm nguyên liệu custom, Waystones (`16` điểm, `45s` CD), ủy quyền Bia Mộ 3D cho **GravesX**, và HUD Nhiệt độ/Độ khát + Cooldown Nguyên Tố gọn trên ActionBar.

## Lệnh Trong Game (`/trip` · alias `/tm`, `/curios`)
- `/trip` hoặc `/trip curios` — Mở **GUI 6 Ô Phụ Kiện & Cổ Vật**.
- `/trip character` *(hoặc `/trip race`, `/trip element`)* — Mở **Hồ Sơ Nhân Vật** chọn `1/8` Tộc & Thức Tỉnh ngẫu nhiên `1/9` Nguyên Tố (`/trip awaken`).
- `/trip skill` *(hoặc **`Shift + F`**)* — Thi triển Kỹ Năng Nguyên Tố duy nhất.
- `/trip waystone [tên]` — Xem danh sách hoặc dịch chuyển tới **Waystone** *(Shift + Chuột phải vào khối Lodestone để lưu)*.
- `/trip grave` — Chuyển tiếp tới GUI **Bia Mộ 3D GravesX** (`/graves`) *(hoặc nhận lại từ Mộ SQLite dự phòng nếu gỡ GravesX)*.
- `/trip status` / `/trip reload` — Xem trạng thái Boss đang theo dõi & tải lại `config.yml`.
- `/trip admin <race|element> <player> <VALUE>` — Ghi đè Tộc/Nguyên Tố có ghi audit log (yêu cầu quyền `tripmonogatari.admin`).
