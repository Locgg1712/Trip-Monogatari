# PHASE 5 INTEGRATION TEST PLAN
## Paper 26.3 · Datapack · MythicMobs 5.14 · BetterModel 3.8 · TripMonogatariCore

**Status:** `BUILD_VERIFIED` *(Layers 1–2 Static + Unit Test PASS; Layers 3–7 chờ chạy live trên Paper 26.3)*

## 1. Baseline Build & Test Environment Record (Offline Verified)

- **Target Paper API:** `io.papermc.paper:paper-api:26.3.build.220-stable`
- **Java Runtime (Build):** OpenJDK `25.0.5.1 LTS` (`Temurin-25`) · Gradle `9.9.3`
- **TripMonogatariCore JAR:** `plugin-source/TripMonogatariCore/build/libs/TripMonogatariCore-1.0.0.jar` (`8/8` JUnit 5 suites · `43/43` tests PASS)
- **Datapack Archive:** `dist/datapacks/zzzz_trip_monogatari_26_3.zip` (`dp_lint --target 26.3`: `0` errors)
- **Unified RP (Zero-Shader):** `dist/resourcepacks/trip_monogatari_unified_rp_26_3.zip` (`0` shaders)
- **Live Server Build / Paper exact commit:** *Pending M7 live test run*

## 2. Test Layer Status

| Layer | Phạm vi | Trạng thái | Bằng chứng |
|---|---|---|---|
| **1. Static validation** | JSON, mcfunction, YAML, 147 skill IDs, VFX budget `<=80`, hitbox parity, Zero-Shader | `BUILD_VERIFIED` | `tests/validate.py` (`0` errors, `0` warnings) + `tools/audit_phase5_bosses.py` |
| **2. Unit test** | BossMechanicsEngine, Scaling, Contribution, Backpack, Phase5KernelConfig | `BUILD_VERIFIED` | `gradle clean test build` (`43/43` PASS) |
| **3. Server load test** | Paper 26.3 startup, `/datapack list`, `/bm reload`, `/mm reload`, `/trip status` | `PROPOSED` *(Pending M7)* | Chờ log khởi động server thật |
| **4. Integration test** | Prototype 3 (`Mimic`, `Magnetron`, `Tremorzilla`) + 17 Boss còn lại | `PROPOSED` *(Pending M7)* | Chờ kiểm thử trực tiếp |
| **5. Live gameplay** | Né Telegraph, Safe Donut, Parry/Interrupt, Recovery, Co-op 1P/2P/4P | `PROPOSED` *(Pending M7)* | Chờ video/log playtest |
| **6. Performance** | `spark` MSPT/TPS + Client FPS + leak check 10 lượt liên tiếp | `PROPOSED` *(Pending M7)* | Điền vào `BOSS_VFX_PERFORMANCE_BUDGET.md` |
| **7. Regression & Rollback** | DropTables co-op, Scaling V1, Fatigue UTC, rollback từ `phase5_boss_baseline_backup/` | `PROPOSED` *(Pending M7)* | Chờ nghiệm thu M8 |

## 3. Lệnh Kiểm Thử Nhanh Cho Prototype 3 (Chạy Trên Paper 26.3)

```mcfunction
# Bật debug trace của Phase 5 Boss Engine (chỉ hiện cho tag tm.admin)
/tag @s add tm.admin
/function trip_monogatari:boss_engine/debug_toggle

# Prototype 1: Mimic (test 100-deg cone telegraph, leaping chomp stagger x1.50, <50% decoys, onDeath cleanup)
/mm mobs spawn TRIP_BOSS_MIMIC

# Prototype 2: Magnetron (test core y=3.91 vortex/beam charge, <50% 2 pylons, recovery cue)
/mm mobs spawn TRIP_BOSS_MAGNETRON

# Prototype 3: Tremorzilla (test nuclear_core y=7.19 breath, 135-deg tail cone, Meltdown safe donut r=5..7 & outer r=15.5, Phase 2/3 one-shot & aura)
/mm mobs spawn TRIP_BOSS_TREMORZILLA

# Kiểm tra sạch 0 entity rò rỉ sau khi hạ Boss:
/execute if entity @e[type=minecraft:marker,tag=tm.vfx_ctrl] run say LEAK_DETECTED
```

## 4. Functional & Release Gate Checklist (F-01 → F-15)

- [ ] `F-01`–`F-04`: Spawn, target acquisition, cooldown & rotation chuẩn trên Paper 26.3.
- [ ] `F-05`–`F-07`: Telegraph khớp hitbox 100%, Impact đúng nhịp, Counterplay phản hồi chính xác.
- [ ] `F-08`–`F-09`: Phase transition one-shot (`tm.p2_done`/`tm.p3_done`), không skip/soft-lock.
- [ ] `F-10`–`F-11`: Boss death (`cleanup_boss`) & despawn/unload (`tick_ctrl` watchdog) = `0` entity tồn dư.
- [ ] `F-12`–`F-15`: Late join sync, multiplayer 4P không nhân đôi damage/loot, restart an toàn, regression sạch.
- [ ] **Release Gate:** Chỉ nâng sang `RELEASE_READY` khi 0 Critical/High defects + có bằng chứng live M7–M8.
