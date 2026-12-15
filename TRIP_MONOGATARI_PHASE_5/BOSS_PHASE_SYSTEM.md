# BOSS PHASE SYSTEM
## Phase State · Transition · Rotation

**Status:** `BUILD_VERIFIED` *(Implemented in `boss_engine/{phase_enter,phase_commit,tick_1s}` + `BossMechanicsEngine.java`)*

## 1. Kiến trúc State Machine (Đang chạy)

```text
COMBAT_P1 (tm.boss_phase = 1)
  ├─ HP Gate <65% (Dungeon/Raid/World) hoặc <50%/<60% (Mini)
  │    └─ BossMechanicsEngine clamps burst HP -> one-shot token `tm.p2_done`
  │         └─ boss_engine/phase_enter {boss:<id>,phase:2} -> Resistance IV 2.5s + Unique Phase 2 VFX + `tm.phase.2`
  ├─ Ultimate Unlock <45% HP (Dungeon/Raid/World)
  ├─ HP Gate <35% (Dungeon/Raid/World)
  │    └─ BossMechanicsEngine clamps burst HP -> one-shot token `tm.p3_done`
  │         └─ boss_engine/phase_enter {boss:<id>,phase:3} -> Speed II + Strength I 30s + Unique Phase 3 VFX + `tm.phase.3`
  └─ DEFEATED (`~onDeath`) -> TripBossDeathAnnounce -> boss_engine/cleanup_boss + remove Adds
```

## 2. Chống Skip, Chống Lặp & Đồng Bộ Multiplayer

- **Anti-Skip (Burst HP Clamp):** `BossMechanicsEngine` (Java Minimal Kernel, `BossMechanicsEngineTest` 14/14 PASS) kẹp sát thương đồng bộ tại `65% / 45% / 35%` (Mini `50%`) và bảo vệ Phylactery The Immortal ở `20%` để một đòn burst lớn không thể bỏ qua Phase.
- **One-Shot Transition Token:** `boss_engine/phase_enter` kiểm tra `unless entity @s[tag=tm.p$(phase)_done]` trước khi commit — đảm bảo không bao giờ phát lặp hiệu ứng chuyển Phase dù có reconnect hay nhiều hit cùng tick.
- **Encounter-Scoped Late-Joiner Sync:** Trạng thái Phase lưu trực tiếp trên thực thể Boss (`tm.boss_phase`, `tm.phase.2`, `tm.phase.3`, `tm.bid.<boss>`). Vòng `boss_engine/tick_1s` (20t) tự động phát aura đặc trưng Phase 2 (`14` pts/s) hoặc Phase 3 (`18` pts/s) nên người chơi vào trễ nhận diện được Phase ngay lập tức.

## 3. Phase Worksheet Đầy Đủ — 20 Boss Encounter (22 Models)

| Boss / Mob ID | Base HP | Ngưỡng Phase thực tế (`Mobs/*.yml`) | Transition Hook | Phase VFX Profile | Status |
|---|---:|---|---|---|---|
| **Mimic** (`TRIP_BOSS_MIMIC`) | `220` | P1 (100–50%), P2 (<50%: 2 Mimic Decoys) | `boss_engine/phase_enter {boss:mimic,phase:2/3}` | `tm:vfx/mimic/phase_2` · `phase_3` · `aura_p2/p3` | `BUILD_VERIFIED` (chờ live) |
| **Magnetron** (`TRIP_BOSS_MAGNETRON`) | `460` | P1 (100–50%), P2 (<50%: 2 Magnetic Pylons) | `boss_engine/phase_enter {boss:magnetron,phase:2/3}` | `tm:vfx/magnetron/phase_2` · `phase_3` · `aura_p2/p3` | `BUILD_VERIFIED` (chờ live) |
| **Tremorzilla** (`TRIP_BOSS_TREMORZILLA`) | `2500` | P1 (100–65%), P2 (<65%: Resistance IV 2.5s), Ult (<45%), P3 (<35%: Enrage) | `boss_engine/phase_enter {boss:tremorzilla,phase:2/3}` | `tm:vfx/tremorzilla/phase_2` · `phase_3` · `aura_p2/p3` | `BUILD_VERIFIED` (chờ live) |
| **Fair Challenger** (`TRIP_BOSS_FAIR_CHALLENGER`) | `360` | P1 (100–0%, luân phiên Cleave / Judgment Thrust / Shield Parry) | `boss_engine/phase_enter {boss:fair_challenger,phase:2/3}` | `tm:vfx/fair_challenger/phase_2` · `phase_3` · `aura_p2/p3` | `BUILD_VERIFIED` (chờ live) |
| **Farseer** (`TRIP_BOSS_FARSEER`) | `420` | P1 (100–60%), P2 (<60%: 2 Farseer Illusions) | `boss_engine/phase_enter {boss:farseer,phase:2/3}` | `tm:vfx/farseer/phase_2` · `phase_3` · `aura_p2/p3` | `BUILD_VERIFIED` (chờ live) |
| **Tam Tỷ Phù Thủy — Kaidaia (Trưởng Tỷ)** (`TRIP_BOSS_WITCH_KAIDAIA`) | `320` | P1 (Tam Tỷ tam giác; Vengeance Burst onDeath) | `boss_engine/phase_enter {boss:witch_kaidaia,phase:2/3}` | `tm:vfx/witch_kaidaia/phase_2` · `phase_3` · `aura_p2/p3` | `BUILD_VERIFIED` (chờ live) |
| **Tam Tỷ Phù Thủy — Malificaia (Nhị Tỷ)** (`TRIP_BOSS_WITCH_MALIFICAIA`) | `260` | P1 (Coven add-boss đồng chiến cùng Kaidaia & Sylvanaia) | `boss_engine/phase_enter {boss:witch_malificaia,phase:2/3}` | `tm:vfx/witch_malificaia/phase_2` · `phase_3` · `aura_p2/p3` | `BUILD_VERIFIED` (chờ live) |
| **Tam Tỷ Phù Thủy — Sylvanaia (Tam Tỷ)** (`TRIP_BOSS_WITCH_SYLVANAIA`) | `260` | P1 (Coven add-boss đồng chiến cùng Kaidaia & Malificaia) | `boss_engine/phase_enter {boss:witch_sylvanaia,phase:2/3}` | `tm:vfx/witch_sylvanaia/phase_2` · `phase_3` · `aura_p2/p3` | `BUILD_VERIFIED` (chờ live) |
| **Royal Guard** (`TRIP_BOSS_ROYAL_GUARD`) | `320` | P1 (100–0%, luân phiên Spear Thrust / Phalanx Wall / Shield Spin 360) | `boss_engine/phase_enter {boss:royal_guard,phase:2/3}` | `tm:vfx/royal_guard/phase_2` · `phase_3` · `aura_p2/p3` | `BUILD_VERIFIED` (chờ live) |
| **Redstone Golem** (`TRIP_BOSS_REDSTONE_GOLEM`) | `900` | P1 (100–65%), P2 (<65%), Pylons (<50%), Ult (<45%), P3 (<35%) | `boss_engine/phase_enter {boss:redstone_golem,phase:2/3}` | `tm:vfx/redstone_golem/phase_2` · `phase_3` · `aura_p2/p3` | `BUILD_VERIFIED` (chờ live) |
| **Mega Knight** (`TRIP_BOSS_MEGA_KNIGHT`) | `680` | P1 (100–65%), P2 (<65%), Ult (<45%), P3 (<35%) | `boss_engine/phase_enter {boss:mega_knight,phase:2/3}` | `tm:vfx/mega_knight/phase_2` · `phase_3` · `aura_p2/p3` | `BUILD_VERIFIED` (chờ live) |
| **Shogun (Master Samurai)** (`TRIP_BOSS_SHOGUN`) | `1150` | P1 (100–65%), P2 (<65%), Ult (<45%), P3 (<35%) | `boss_engine/phase_enter {boss:master_samurai,phase:2/3}` | `tm:vfx/master_samurai/phase_2` · `phase_3` · `aura_p2/p3` | `BUILD_VERIFIED` (chờ live) |
| **The Immortal** (`TRIP_BOSS_THE_IMMORTAL`) | `620` | P1 (100–65%), P2 (<65%: +3 Soul Lanterns), Ult (<45%), P3 (<35%) | `boss_engine/phase_enter {boss:the_immortal,phase:2/3}` | `tm:vfx/the_immortal/phase_2` · `phase_3` · `aura_p2/p3` | `BUILD_VERIFIED` (chờ live) |
| **Blazing Devil** (`TRIP_BOSS_BLAZING_DEVIL`) | `920` | P1 (100–65%), P2 (<65%), Ult (<45%), P3 (<35%) | `boss_engine/phase_enter {boss:blazing_devil,phase:2/3}` | `tm:vfx/blazing_devil/phase_2` · `phase_3` · `aura_p2/p3` | `BUILD_VERIFIED` (chờ live) |
| **Grimgar** (`TRIP_BOSS_GRIMGAR`) | `680` | P1 (100–65%), P2 (<65%), Ult (<45%), P3 (<35%) | `boss_engine/phase_enter {boss:grimgar_bugbear,phase:2/3}` | `tm:vfx/grimgar_bugbear/phase_2` · `phase_3` · `aura_p2/p3` | `BUILD_VERIFIED` (chờ live) |
| **Blighted Marrow** (`TRIP_BOSS_BLIGHTED_MARROW`) | `860` | P1 (100–65%), P2 (<65%: +Purify Beacons), Ult (<45%), P3 (<35%) | `boss_engine/phase_enter {boss:blighted_marrow,phase:2/3}` | `tm:vfx/blighted_marrow/phase_2` · `phase_3` · `aura_p2/p3` | `BUILD_VERIFIED` (chờ live) |
| **Morbex** (`TRIP_BOSS_MORBEX`) | `820` | P1 (100–65%), P2 (<65%: +3 Morbex Orbs), Ult (<45%), P3 (<35%) | `boss_engine/phase_enter {boss:morbex_feared,phase:2/3}` | `tm:vfx/morbex_feared/phase_2` · `phase_3` · `aura_p2/p3` | `BUILD_VERIFIED` (chờ live) |
| **Void Worm** (`TRIP_BOSS_VOID_WORM`) | `2600` | P1 (100–65%), P2 (<65%), Ult (<45%), P3 (<35%) | `boss_engine/phase_enter {boss:void_worm,phase:2/3}` | `tm:vfx/void_worm/phase_2` · `phase_3` · `aura_p2/p3` | `BUILD_VERIFIED` (chờ live) |
| **Warped Mosco** (`TRIP_BOSS_WARPED_MOSCO`) | `1450` | P1 (100–65%), P2 (<65%), Blood Sacs (<50%), Ult (<45%), P3 (<35%) | `boss_engine/phase_enter {boss:warped_mosco,phase:2/3}` | `tm:vfx/warped_mosco/phase_2` · `phase_3` · `aura_p2/p3` | `BUILD_VERIFIED` (chờ live) |
| **The Forsaken** (`TRIP_BOSS_THE_FORSAKEN`) | `1350` | P1 (100–65%), P2 (<65%), Ult (<45%), P3 (<35%) | `boss_engine/phase_enter {boss:forsaken,phase:2/3}` | `tm:vfx/forsaken/phase_2` · `phase_3` · `aura_p2/p3` | `BUILD_VERIFIED` (chờ live) |
| **Hullbreaker** (`TRIP_BOSS_HULLBREAKER`) | `2200` | P1 (100–65%), P2 (<65%), Ult (<45%), P3 (<35%) | `boss_engine/phase_enter {boss:hullbreaker,phase:2/3}` | `tm:vfx/hullbreaker/phase_2` · `phase_3` · `aura_p2/p3` | `BUILD_VERIFIED` (chờ live) |
| **Luxtructosaurus** (`TRIP_BOSS_LUXTRUCTOSAURUS`) | `3200` | P1 (100–65%), P2 (<65%), Ult (<45%: Cataclysm 3 đợt), P3 (<35%) | `boss_engine/phase_enter {boss:luxtructosaurus,phase:2/3}` | `tm:vfx/luxtructosaurus/phase_2` · `phase_3` · `aura_p2/p3` | `BUILD_VERIFIED` (chờ live) |

## 4. Acceptance Tracker

- [x] One-shot transition token (`tm.p2_done` / `tm.p3_done`).
- [x] Anti-skip HP clamp unit-tested (`BossMechanicsEngineTest` 14/14 PASS).
- [x] Phase 2 và Phase 3 có VFX + aura khác biệt theo từng Boss (không copy-paste 1 kiểu).
- [x] Cleanup ngay khi Boss chết (`boss_engine/cleanup_boss`) và orphan watchdog (`boss_vfx/tick_ctrl`).
- [ ] Xác minh late-joiner, disconnect/reconnect & party scaling cùng nhau trên Paper 26.3 live.
