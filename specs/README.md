# 📐 Thư Mục Đặc Tả Đang Hoạt Động (`specs/`)

> **Nguồn sự thật duy nhất (Single Source of Truth):** [`../STATUS.md`](../STATUS.md) — mọi số liệu, quy tắc cân bằng, quyết định kiến trúc & trạng thái cuối cùng đều đối chiếu theo `STATUS.md`.  
> **Quy ước 7 trạng thái:** `PROPOSED` · `APPROVED` · `IMPLEMENTING` · `IMPLEMENTED` *(đã có mã/cấu hình, chưa TESTED)* · `TESTING` · `TESTED` · `REJECTED`.  
> *(Các tài liệu nháp cũ, kiểm toán 1 lần và đặc tả đã hoàn tất/thay thế đã được dọn gọn và chốt lại vào [`../STATUS.md`](../STATUS.md).)*

| Tài liệu | Chủ đề & Phạm vi hiện hành | Trạng thái |
|---|---|---|
| [TRIP_MONOGATARI_BOSS_COMBAT_REDESIGN_V3.md](TRIP_MONOGATARI_BOSS_COMBAT_REDESIGN_V3.md) | **Boss & Combat Redesign V3 (Wave 1–3 · `20/20` Boss):** Phase Gate + Recovery/Parry/Interrupt Window (`boss-mechanics.yml`), World Solo Factor (`×0.75 HP / ×0.85 DMG`), Fatigue 24h + Altar Rank I–III, Thức tỉnh 3 ứng viên chọn 1 + `×0.50` Boss Nguyên Tố, `TRIP_DUMMY`, toàn bộ `20/20` Boss đủ cơ chế chữ ký (`32` Mobs, `147` Skills), giữ trần HP/DMG Curios `0.0` | `IMPLEMENTED` *(20/20 Boss · chờ `TESTING`)* |
| [TRIP_MONOGATARI_RACE_ELEMENT_SYSTEM_V0_2.md](TRIP_MONOGATARI_RACE_ELEMENT_SYSTEM_V0_2.md) | **8 Tộc × 9 Nguyên Tố (72 kết hợp)** — đã tách trùng lặp Tộc, cơ chế rút 3 chọn 1 Nguyên Tố, hoàn thiện Java/SQLite/GUI trong `TripMonogatariCore` | `IMPLEMENTED` *(chờ `TESTING`)* |
| [TRIP_MONOGATARI_CHI_TIET_CHIEU_THUC_BOSS.md](TRIP_MONOGATARI_CHI_TIET_CHIEU_THUC_BOSS.md) | Đặc tả nền hoạt ảnh, VFX & pipeline đọc đòn cho `55` chiêu hiển thị — mở rộng thành **`147` MythicMobs Skill entries (Wave 1–3)** ở `plugin-config/MythicMobs/Skills/` | `IMPLEMENTED` |
| [TRIP_MONOGATARI_FOUR_ELEMENTS_SPIRIT_AWAKENING_V1.md](TRIP_MONOGATARI_FOUR_ELEMENTS_SPIRIT_AWAKENING_V1.md) | **Four Elements & Spirit Awakening v1.0 (+ Addenda A, B, C):** Chuyển hệ Nguyên Tố sang **4 nguyên tố (`Fire, Water, Air, Earth`)** mở khóa qua hành trình **Spirit Realm** + 4 Linh Thể + 4 Thử Thách + `Spirit Soul` + **12 kỹ năng Bending Datapack-First** & **Sự kiện Thiên Văn** | `PROPOSED` |
