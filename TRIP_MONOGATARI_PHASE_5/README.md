# Trip Monogatari — Phase 5 Documentation Pack

**Bộ tài liệu:** Boss Engine Datapack-First Migration  
**Phiên bản:** 1.1 (Audited & Populated from Ground Truth)  
**Trạng thái:** `BUILD_VERIFIED` *(Static audit, Datapack Boss Engine & VFX Library implemented, validated & JAR compiled; chờ `INTEGRATION_TESTED` & `LIVE_TESTED` trên Paper 26.3)*  
**Nền tảng mục tiêu:** Minecraft Java 26.3 · Paper 26.3 (`26.3.build.220-stable`) · Java 25 LTS  
**Client:** 100% Vanilla · Unified Resource Pack · Zero-Shader

## Danh mục tài liệu

| File | Mục đích | Trạng thái |
|---|---|---|
| [`PHASE_5_ROADMAP.md`](PHASE_5_ROADMAP.md) | Phạm vi, thứ tự triển khai, milestone M0–M8 và tiêu chí hoàn thành | `IMPLEMENTED` (M0–M6) |
| [`BOSS_SKILL_DEDUPLICATION_AUDIT.md`](BOSS_SKILL_DEDUPLICATION_AUDIT.md) | Kiểm toán thực tế **147/147** MythicMobs Skill entries, call graph & duplicate evidence | `BUILD_VERIFIED` |
| [`BOSS_SKILL_FRAMEWORK.md`](BOSS_SKILL_FRAMEWORK.md) | Schema kỹ năng, shared engines (`boss_engine/*`), hitbox & counterplay | `IMPLEMENTED` |
| [`BOSS_PHASE_SYSTEM.md`](BOSS_PHASE_SYSTEM.md) | Phase state machine một lần (`tm.p2_done`/`tm.p3_done`), transition & worksheet 20 Boss | `IMPLEMENTED` |
| [`BOSS_PARTICLE_VFX_FRAMEWORK.md`](BOSS_PARTICLE_VFX_FRAMEWORK.md) | Chuẩn VFX Zero-Shader MC 26.3, origin đo từ 22 `.bbmodel` & pipeline 6 bước | `IMPLEMENTED` |
| [`BOSS_PARTICLE_LIBRARY.md`](BOSS_PARTICLE_LIBRARY.md) | Thư viện `11` preset dùng chung (`vfx/shared/*`) + `73` hàm VFX riêng 22 model | `BUILD_VERIFIED` |
| [`BOSS_VFX_PERFORMANCE_BUDGET.md`](BOSS_VFX_PERFORMANCE_BUDGET.md) | Ngân sách tĩnh đã xác minh (`<=80` pts/emission, `<=6` entity) & khung đo live | `IMPLEMENTED` (chờ live MSPT) |
| [`BOSS_20_SKILL_VFX_MATRIX.md`](BOSS_20_SKILL_VFX_MATRIX.md) | Ma trận đầy đủ **20 Encounter / 22 Model**, anchor đo từ `.bbmodel`, Phase & Signature | `BUILD_VERIFIED` |
| [`PHASE_5_INTEGRATION_TEST_PLAN.md`](PHASE_5_INTEGRATION_TEST_PLAN.md) | Test plan, kết quả static/unit đã chạy & kịch bản live Prototype 3 + 20 Boss | `IMPLEMENTED` (chờ server thật) |

## Baseline đã xác minh từ mã nguồn (`tools/audit_phase5_bosses.py`)

- **20 Boss Encounter** = **22 Boss Mob/Model** (19 Boss đơn thể + 3 Chị Em Phù Thủy `Kaidaia`, `Malificaia`, `Sylvanaia`) + **9 Add** + **1 `TRIP_DUMMY`** = **32 MythicMobs Mobs**.
- **147 MythicMobs Skill entries** (`0` unreferenced, `0` `UNKNOWN`):
  - `VISIBLE_MOVE`: **59** *(55 đòn tấn công lõi + các chiêu V3 mở rộng)*
  - `PHASE_CONTROL`: **30**
  - `HELPER`: **24** (`22` `*_Locked` + `2` Add explosion helpers: `MimicDecoyExplode`, `LuxMeteorExplode`)
  - `PROJECTILE_HELPER`: **16** (`*_Hit`)
  - `VFX_HELPER`: **9** (`VfxLine*`)
  - `ADD_SUMMON`: **8**
  - `SIGNATURE_MECHANIC`: **1** (`WitchSisterVengeance`)
- **Duplicate evidence thực tế:** **`0` exact duplicate**, **`4` nhóm structural duplicate** (`21` helper + `28` `TripPhase2Shift_*`/`TripPhase3Enrage_*` đã được chuẩn hóa gọi về `trip_monogatari:boss_engine/phase_enter`).
- **Tự động sửa lỗi & chuẩn hóa đã xác minh trong YAML:** `0` vòng particle vượt `>80` (đã kẹp `8` vị trí vượt `84–96` trong `4b.yml` xuống tối đa `80`), sửa `4` chiêu lệch Telegraph-vs-Hitbox (`ImmortalBurrowAmbush_Locked`, `ForsakenShadowPounce_Locked`, `RedstoneMineField`, `TremorNuclearMeltdown`), nối **`31`** cổng chuyển Phase một lần, **`29`** cửa sổ Recovery, **`31`** VFX đo từ bone của Prototype 3, và **`1`** cổng dọn dẹp tức thì khi Boss chết.
