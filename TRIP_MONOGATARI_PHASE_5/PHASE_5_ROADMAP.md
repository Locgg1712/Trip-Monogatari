# PHASE 5 ROADMAP
## Boss Engine Datapack-First Migration

**Status:** `BUILD_VERIFIED` *(M0–M6 hoàn tất ở mức code/config/static/unit; M7–M8 chờ live Paper 26.3)* · **Target:** Paper 26.3 / Java 25 LTS

## 1. Mục tiêu

Chuẩn hóa hệ thống Boss Combat để 20 Boss Encounter (`22` model `.bbmodel`) có trải nghiệm chiến đấu khác biệt, có Phase một lần chống lặp, Telegraph khớp 100% hitbox, cửa sổ Recovery rõ ràng và ngôn ngữ Particle/VFX riêng đo trực tiếp từ bone & texture của từng `.bbmodel`.

## 2. Phạm vi & Ranh giới đã giữ nguyên

- **Đã hoàn tất (M0–M6):** Audit 147/147 Skill entries, bảo toàn 100% visible moves & damage/loot/tier, xây dựng Datapack `boss_engine/*` + `vfx/shared/*` + `vfx/<boss_id>/*` cho toàn bộ 20 Encounter (`22` model), sửa lỗi vượt budget `>80` và lệch Telegraph-Hitbox, nối Prototype 3 (`Mimic`, `Magnetron`, `Tremorzilla`) + toàn bộ 20 Boss.
- **Không phá bỏ sớm:** Giữ nguyên `MythicMobs 5.14` + `BetterModel 3.8` (`STATUS.md` D4) và toàn bộ mã rollback cho tới khi đạt M7–M8 live acceptance; giữ nguyên `GravesX` (`NOT_IN_MIGRATION_SCOPE`).

## 3. Trạng thái Milestones (M0–M8)

| Milestone | Nội dung | Trạng thái thực tế | Bằng chứng xác thực |
|---|---|---|---|
| **M0** | Baseline freeze & rollback backup | `BUILD_VERIFIED` | Snapshot `scratch/phase5_boss_baseline_backup/` (MythicMobs + `boss_vfx` + `boss_system`) |
| **M1** | Audit 147 Skill entries & 22 `.bbmodel` | `BUILD_VERIFIED` | [`tools/audit_phase5_bosses.py`](../tools/audit_phase5_bosses.py) & [`BOSS_SKILL_DEDUPLICATION_AUDIT.md`](BOSS_SKILL_DEDUPLICATION_AUDIT.md) |
| **M2** | Skill & Phase Framework (`boss_engine/*`) | `BUILD_VERIFIED` | `boss_engine/{init,phase_enter,phase_commit,tick_1s,recovery_cue,cleanup_boss,debug_toggle}` |
| **M3** | VFX Library & Performance Budget | `BUILD_VERIFIED` | `vfx/shared/*` (11 primitive) + `boss_vfx/tick_ctrl` orphan watchdog + 0 vòng `>80` pts |
| **M4** | Prototype 3 (`Mimic`, `Magnetron`, `Tremorzilla`) | `IMPLEMENTED` | `vfx/{mimic,magnetron,tremorzilla}/*` đo từ `.bbmodel` & nối trực tiếp vào MythicMobs Skills |
| **M5** | Static/Build Integration Prototype 3 | `BUILD_VERIFIED` | `tests/validate.py` (`0` errors) + `gradle clean test build` (`43/43` JUnit 5 PASS) |
| **M6** | Expansion toàn bộ 20 Boss (22 Model) | `BUILD_VERIFIED` | `vfx/<boss_id>/{phase_2,phase_3,aura_p2,aura_p3,cast_signature}` + 32 phase hooks + recovery hooks |
| **M7** | Live server/client test & benchmark | `PROPOSED` *(Chờ server thật)* | Chạy kịch bản [`PHASE_5_INTEGRATION_TEST_PLAN.md`](PHASE_5_INTEGRATION_TEST_PLAN.md) trên Paper 26.3 |
| **M8** | Release acceptance | `PROPOSED` *(Chờ M7)* | Chỉ nâng `RELEASE_READY` sau khi M7 đạt 0 Critical/High defects & rollback live xác minh |

## 4. Definition of Done Tracker

- [x] 147/147 MythicMobs Skill entries được phân loại (`0` `UNKNOWN`, `0` unreferenced).
- [x] Toàn bộ visible moves có mapping, owner & call graph đầy đủ.
- [x] Duplicate được xác nhận bằng bằng chứng YAML (`0` exact, `4` nhóm structural helper + `28` phase transition templates).
- [x] Skill/Phase/VFX framework đã triển khai thực tế trong Datapack `trip_monogatari`.
- [x] 20/20 Boss Encounter (`22` model) có signature mechanic, palette & anchor đo từ `.bbmodel`.
- [x] Đã sửa toàn bộ 4 điểm lệch Telegraph-vs-Hitbox phát hiện trong audit.
- [x] Cleanup tức thì khi Boss chết (`TripBossDeathAnnounce` -> `boss_engine/cleanup_boss`) + orphan watchdog trong `boss_vfx/tick_ctrl`.
- [ ] Benchmark MSPT/TPS/Client FPS thực tế trên Paper 26.3 (M7).
- [ ] Live gameplay & rollback acceptance trên Paper 26.3 (M8).
