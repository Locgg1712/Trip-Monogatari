# BOSS SKILL FRAMEWORK
## Shared Engines · Boss-Specific Skills

**Status:** `BUILD_VERIFIED` *(Implemented in Datapack `trip_monogatari:boss_engine/*` + `vfx/*`, integrated with MythicMobs 5.14 & TripMonogatariCore)*

## 1. Design Principles (Enforced)

- **Shared engine, distinct encounter behavior:** Dùng chung `boss_engine/*` và `vfx/shared/*` cho lifecycle/cleanup/phase/recovery, nhưng từng Boss giữ nguyên bộ kỹ năng, timing, hitbox và bảng màu/anchor đo từ `.bbmodel`.
- **Damage decoupled from Particle:** 100% damage tính qua hitbox hình học (`@PlayersInRadius`, `@PlayersNearOrigin`, `@EIC{...;target=players}`, `@PlayersInRing`, `projectile{hR,vR}`) hoặc nhân đồng bộ Java (`BossMechanicsListener`) — particle chỉ dùng để báo hiệu.
- **Zero-leak lifecycle:** `IDLE -> SELECT -> VALIDATE -> CAST -> TELEGRAPH -> EXECUTE -> IMPACT -> RECOVERY -> CLEANUP -> IDLE`, có watchdog tự dọn khi Boss chết/despawn/unload.

## 2. Shared Engine Implementations (MC 26.3)

| Engine | Implementation thực tế | Input | Output |
|---|---|---|---|
| `TELEGRAPH_ENGINE` | `vfx/shared/{ring/telegraph,donut/safe_core,cone/sweep_warn,line/beam_charge}` + `vfx/<boss>/*` | Shape, radius, anchor `y`, RGB | Warning visual khớp 100% hitbox (`<=80` pts) |
| `PROJECTILE_ENGINE` | MythicMobs `projectile{v,hR,vR,mr,onTick,onHit}` + `boss_vfx/*` 3D display | Origin, yaw, range, TTL | Quỹ đạo + va chạm tách khỏi VFX |
| `AOE_ENGINE` | MythicMobs `@PlayersInRadius` / `@PlayersInRing` / `@EIC{...;target=players}` / `@PlayersNearOrigin` | Shape, radius/min/max/angle | Hitbox query đồng bộ |
| `SUMMON_ENGINE` | MythicMobs `summon` + `remove @MIR{r=40..48;t=TRIP_ADD_*} ~onDeath` | Add ID, cap, radius | Add lifecycle có dọn khi Boss chết |
| `PHASE_ENGINE` | `trip_monogatari:boss_engine/phase_enter` & `phase_commit` + `BossMechanicsEngine` clamp | `{boss, phase}` + HP gate | One-shot token (`tm.p2_done`/`tm.p3_done`), tag sync, Phase VFX |
| `COUNTER_ENGINE` | `BossMechanicsListener` (`parry`, `interrupt`, shield backstab) + Datapack Purify/Add stagger | Player action / Add kill | Stagger / Interrupt / Parry window |
| `RECOVERY_ENGINE` | `trip_monogatari:boss_engine/recovery_cue` + `trip admin recover <uuid> <ticks> <mult>` | Duration + multiplier | Xóa telegraph cũ + mở cửa sổ nhận thêm sát thương |
| `CLEANUP_ENGINE` | `trip_monogatari:boss_engine/cleanup_boss` + `boss_vfx/tick_ctrl` orphan watchdog | Boss death / TTL<=0 / orphan | Xóa sạch 100% marker & display entity tạm |
| `DEBUG_ENGINE` | `trip_monogatari:boss_engine/debug_toggle` (`#debug tm.boss_dbg`) | Admin command | In log Phase/Recovery/Cleanup tới `@a[tag=tm.admin]` |

## 3. Telegraph-vs-Hitbox Audit Fixes Applied in Phase 5

| Skill | Lỗi phát hiện trước Phase 5 | Đã sửa |
|---|---|---|
| `ImmortalBurrowAmbush_Locked` | Ring telegraph `r=4.5` nhỏ hơn hitbox `r=6` | Đồng bộ telegraph ring -> `r=6` |
| `ForsakenShadowPounce_Locked` | Ring telegraph `r=6.5` nhỏ hơn hitbox `r=8` | Đồng bộ telegraph ring -> `r=8` |
| `RedstoneMineField` | Flash ring thứ 2 `r=6` nhỏ hơn hitbox `r=9` | Đồng bộ flash ring -> `r=9` |
| `TremorNuclearMeltdown` | Ring ngoài `r=15` (`points=88`) lệch hitbox `max=15.5`, chỉ vẽ 1 vòng `r=6` | Đồng bộ ring ngoài `r=15.5` (`points=76`) + vẽ đủ 2 biên vùng an toàn Donut `r=5.0` & `r=7.0` (`vfx/tremorzilla/meltdown_safe_donut`) |

## 4. Definition of Done

- [x] Shared engines triển khai đầy đủ trong Datapack `trip_monogatari`.
- [x] Lifecycle có nhánh `CLEANUP_ENGINE` onDeath + orphan watchdog.
- [x] Hitbox tách hoàn toàn khỏi VFX và khớp bán kính 100%.
- [x] Counterplay được mô tả cho 20/20 Boss trong `BOSS_20_SKILL_VFX_MATRIX.md`.
- [x] Có chế độ debug (`function trip_monogatari:boss_engine/debug_toggle`).
- [x] Đạt static validation (`tests/validate.py`) & unit test (`43/43` JUnit 5 PASS).
- [ ] Xác minh live gameplay trên Paper 26.3 (GĐ6 / M7).
