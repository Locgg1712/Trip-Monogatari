# BOSS VFX PERFORMANCE BUDGET
## Particle · Entity · Task · TPS/MSPT · Client FPS

**Status:** `BUILD_VERIFIED` *(Static ceilings verified across 100% YAML & mcfunctions; live MSPT/TPS/FPS pending Paper 26.3 benchmark)*

## 1. Static Budget Audit Results (Verified Automatically by `tests/validate.py`)

| Hạng mục ngân sách | Ngưỡng trần thiết kế | Kết quả đo tĩnh hiện tại | Trạng thái |
|---|---:|---:|---|
| Max particles / emission (MythicMobs YAML) | `<= 80` | **`80`** *(đã kẹp `8` chỗ vượt 84–96 trong `4b.yml`, còn `0` lỗi vượt ngưỡng)* | `BUILD_VERIFIED` |
| Max particles / call (Datapack `vfx/shared/*`) | `<= 80` | **`68`** (`phase/burst`) | `BUILD_VERIFIED` |
| Max particles / call (Datapack `vfx/<boss>/*`) | `<= 80` | **`76`** (`phase_3`) | `BUILD_VERIFIED` |
| Boss Phase Aura cadence & cost | Staggered `20t` | **`14` pts/s (P2) · `18` pts/s (P3)**, chỉ chạy trên Boss đang ở P2/P3 | `BUILD_VERIFIED` |
| Max concurrent 3D VFX display entities / Boss | `<= 6` | **`1–6`** *(Magnetron `5` mảnh sắt @ 72° + `1` vòng discharge = `6`, có TTL + `cleanup_boss` onDeath + orphan watchdog)* | `BUILD_VERIFIED` |
| Viewer scope | Chỉ viewer trong arena | **`@a[distance=..64]`** (Aura `..56`) | `BUILD_VERIFIED` |
| Per-tick global entity scans added | `0` | **`0`** (chỉ 1 vòng staggered 20t giới hạn `@a distance=..48`, dedup đa người chơi) | `BUILD_VERIFIED` |

## 2. Live Benchmark Worksheet (Chờ Chạy Thực Tế Trên Paper 26.3 — M7)

> Không bịa số liệu trước khi chạy `spark profiler` trên server Paper 26.3 thật. Cột `Static Peak Pts (Single / Same-Tick)` ghi trung thực cả đỉnh 1 lệnh phát (`<=80`) lẫn tổng hạt cộng dồn trong cùng 1 tick.

| Encounter | Players | Static Peak Pts (Single / Same-Tick) | Static Peak VFX Entities | Active Tasks | Avg/Peak MSPT | TPS | Client FPS | Result |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Mimic (Prototype 1) | 1 | `36 / 50` (Leap impact) | `2` (`mimic_tongue` / `telegraph_ring`) | 1 shared loop | Pending live | Pending live | Pending live | Pending M7 |
| Mimic (Prototype 1) | 4 | `36 / 50` | `2` | 1 shared loop | Pending live | Pending live | Pending live | Pending M7 |
| Magnetron (Prototype 2) | 1 | `64 / 86` (Pull tick 0) | `6` (`5` shards @ 72° + `1` discharge ring) | 1 shared loop | Pending live | Pending live | Pending live | Pending M7 |
| Magnetron (Prototype 2) | 4 | `64 / 86` | `6` (<28t TTL + onDeath cleanup) | 1 shared loop | Pending live | Pending live | Pending live | Pending M7 |
| Tremorzilla (Prototype 3) | 1 | `76 / 168` (Meltdown Stage 2 lock: `76` outer + `56` sphere + `36` safe donut) | `2` (`heaven_beam_charge` / `telegraph_ring`) | 1 shared loop | Pending live | Pending live | Pending live | Pending M7 |
| Tremorzilla (Prototype 3) | 4 | `76 / 168` | `2` | 1 shared loop | Pending live | Pending live | Pending live | Pending M7 |

## 3. Stress Test Scenarios (M7 Live Protocol)

1. Solo (1P) và Party (4P) đủ rotation cho Mimic, Magnetron, Tremorzilla.
2. Giết Boss ngay giữa lúc đang cast Telegraph/3D VFX → xác nhận `boss_engine/cleanup_boss` dọn về `0` entity trong cùng tick.
3. Despawn / unload chunk giữa lúc chạy `boss_vfx/*` → xác nhận watchdog `boss_vfx/tick_ctrl` tự dọn sạch.
4. Chạy 10 lượt liên tiếp + `/spark profiler` kiểm tra rò rỉ entity/task.
