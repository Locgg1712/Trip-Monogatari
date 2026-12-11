# 📐 Thư Mục Đặc Tả & Kiểm Toán Thiết Kế (`specs/`)

> **Nguồn sự thật duy nhất (Single Source of Truth):** [`../STATUS.md`](../STATUS.md) — mọi số liệu, quy tắc cân bằng, quyết định kiến trúc & trạng thái cuối cùng đều đối chiếu theo `STATUS.md`.  
> **Quy ước 7 trạng thái:** `PROPOSED` · `APPROVED` · `IMPLEMENTING` · `IMPLEMENTED` *(đã có mã/cấu hình, chưa TESTED)* · `TESTING` · `TESTED` · `REJECTED` *(kèm `SUPERSEDED` cho bản nháp cũ)*.

| Tài liệu | Chủ đề & Ghi chú đối chiếu | Trạng thái |
|---|---|---|
| [TRIP_MONOGATARI_GAMEPLAY_UPDATE_V2_1.md](TRIP_MONOGATARI_GAMEPLAY_UPDATE_V2_1.md) | Định hướng 4 nhánh gameplay song song (Combat, Lifestyle, Exploration, Collection; giữ nguyên `Crop & Kettle v1.4`, 28 cá) — mục cộng máu SOL cũ đã **`SUPERSEDED`** (bỏ cộng máu, chỉ giữ EXP) | `IMPLEMENTED` *(chờ `TESTING`)* |
| [TRIP_MONOGATARI_GAMEPLAY_REWORK_V1.md](TRIP_MONOGATARI_GAMEPLAY_REWORK_V1.md) | Diminishing-Return Boss Scaling, Đóng góp đa vai trò chống abuse, kiểm toán 32 chương — mục cộng máu SOL & giữ trần Curios HP/DMG đã **`SUPERSEDED`** theo `STATUS.md` | `IMPLEMENTED` *(chờ `TESTING`)* |
| [TRIP_MONOGATARI_RACE_ELEMENT_SYSTEM_V0_2.md](TRIP_MONOGATARI_RACE_ELEMENT_SYSTEM_V0_2.md) | **8 Tộc × 9 Nguyên Tố (72 kết hợp)** — đã tách trùng lặp Tộc, trả lời toàn bộ câu hỏi mở & viết đủ Java/SQLite/GUI trong `TripMonogatariCore` | `IMPLEMENTED` *(chờ `TESTING`)* |
| [TRIP_MONOGATARI_REWORK_VU_KHI_VA_CAN_BANG_V2_STELLARITY.md](TRIP_MONOGATARI_REWORK_VU_KHI_VA_CAN_BANG_V2_STELLARITY.md) | 24 Phần Thưởng Boss V2 theo `Stellarity 6.0.1` — đã mở trần HP/DMG Curios (`0.0`) & chốt bảng 24 món trong `STATUS.md` (`A5`) | `IMPLEMENTED` |
| [MEGA_KNIGHT_REWARD_CONVERSION.md](MEGA_KNIGHT_REWARD_CONVERSION.md) | Chuyển đổi phần thưởng Mega Knight → **Bao Tay Thiết Kỵ** (`ironclad_counter_gauntlets`, Curios `HANDS`) | `IMPLEMENTED` *(chờ `TESTING`)* |
| [TRIP_MONOGATARI_ASSET_IMAGE_AUDIT_V2.md](TRIP_MONOGATARI_ASSET_IMAGE_AUDIT_V2.md) | Kiểm toán 9 asset P0 (đã thay hết), Aegir chốt giữ Vũ khí T4, Mega Knight chốt chuyển sang Bao Tay Thiết Kỵ | `IMPLEMENTED` |
| [TRIP_MONOGATARI_CHI_TIET_CHIEU_THUC_BOSS.md](TRIP_MONOGATARI_CHI_TIET_CHIEU_THUC_BOSS.md) | Đặc tả **55 chiêu người chơi nhìn thấy** tương ứng **129 MythicMobs Skill entries** (Oraxen không bắt buộc) | `IMPLEMENTED` |
| [BOSS_SYSTEM_SPECIFICATION.md](BOSS_SYSTEM_SPECIFICATION.md) | Kiến trúc nền tảng ban đầu — nhiều mục nháp (`TripBossCore`, `Tru.e Ending`, 7 boss ngoài 20, scale tuyến tính, Phase 3 `30%`, Oraxen) đã **`SUPERSEDED` / `REJECTED`** theo `STATUS.md` | `SUPERSEDED / Tài liệu gốc` |
| [KAIDAIA_WITCH_SISTERS_PRODUCTION_GUIDE.md](KAIDAIA_WITCH_SISTERS_PRODUCTION_GUIDE.md) | Quy trình dựng **Tam Tỷ Phù Thủy** (Workflow A `256×256` BetterModel 3.8, Option 1A `glow_`). Các mục Shader `entity.fsh`, text shader, Iris `_s.png`, GeckoLib `_mer.png` đã **`REJECTED`** | `IMPLEMENTED` *(Zero-Shader)* |
| [HUONG_DAN_CHUYEN_MOD_TONG_QUAT.md](HUONG_DAN_CHUYEN_MOD_TONG_QUAT.md) | Cẩm nang quy trình chuyển mod Forge → Paper 26.3 *(đã chốt nhánh Plugin BetterModel+MythicMobs thay cho Animated Java; bỏ Oraxen)* | Tài liệu nền |
