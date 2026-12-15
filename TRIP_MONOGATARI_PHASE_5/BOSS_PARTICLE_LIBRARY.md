# BOSS PARTICLE LIBRARY
## Presets · Naming · Composition · Reuse Rules

**Status:** `BUILD_VERIFIED` · **Target:** Minecraft Java 26.3 (`Zero-Shader`)

## 1. Naming Convention (Đang áp dụng trong `datapack/trip_monogatari`)

- Shared primitives: `trip_monogatari:vfx/shared/<family>/<variant>` (`11` hàm macro/chuẩn).
- Boss-specific signatures: `trip_monogatari:vfx/<boss_id>/<stage_or_move>` (`73` hàm + `44` hàm aura Phase 2/3).

## 2. Shared Primitives Catalog (`vfx/shared/*`)

| Preset ID | Family | Macro Params | Budget / Call | Temp Entities | Status |
|---|---|---|---:|---:|---|
| `tm:vfx/shared/ring/telegraph` | `RING` | `{r,y,rgb,scale}` | `32` pts | `0` | `BUILD_VERIFIED` |
| `tm:vfx/shared/donut/safe_core` | `DONUT` | `{r_in,r_out,rgb_out}` | `56` pts | `0` | `BUILD_VERIFIED` |
| `tm:vfx/shared/line/beam_charge` | `LINE` | `{y,rgb,accent}` | `38` pts | `0` | `BUILD_VERIFIED` |
| `tm:vfx/shared/cone/sweep_warn` | `CONE` | `{r,y,rgb}` | `32` pts | `0` | `BUILD_VERIFIED` |
| `tm:vfx/shared/spiral/charge` | `SPIRAL` | `{y,rgb,accent}` | `36` pts | `0` | `BUILD_VERIFIED` |
| `tm:vfx/shared/burst/impact` | `BURST` | `{y,rgb,accent}` | `46` pts | `0` | `BUILD_VERIFIED` |
| `tm:vfx/shared/vortex/pull` | `VORTEX` | `{y,rgb,accent}` | `40` pts | `0` | `BUILD_VERIFIED` |
| `tm:vfx/shared/ground/hazard` | `GROUND_ZONE` | `{r,rgb,accent}` | `38` pts | `0` | `BUILD_VERIFIED` |
| `tm:vfx/shared/column/eruption` | `COLUMN` | `{rgb,accent}` | `45` pts | `0` | `BUILD_VERIFIED` |
| `tm:vfx/shared/phase/burst` | `PHASE_BURST` | `{y,rgb,core_rgb,accent}` | `68` pts | `0` | `BUILD_VERIFIED` |
| `tm:vfx/shared/recovery/cue` | `RECOVERY` | `none` | `38` pts | `0` | `BUILD_VERIFIED` |

## 3. Boss-Specific VFX Preset Worksheet (`vfx/<boss_id>/*`)

| Preset ID | Boss | Stage | Measured Origin | Budget / Call | Status |
|---|---|---|---|---:|---|
| `tm:vfx/mimic/phase_2` | Mimic | `PHASE_2` | `tongue_1 / h_eye_central (y=1.5)` | `68` pts | `BUILD_VERIFIED` |
| `tm:vfx/mimic/phase_3` | Mimic | `PHASE_3` | `tongue_1 / h_eye_central (y=1.5)` | `76` pts | `BUILD_VERIFIED` |
| `tm:vfx/mimic/cast_signature` | Mimic | `CAST` | `tongue_1 / h_eye_central (y=1.6)` | `54` pts | `BUILD_VERIFIED` |
| `tm:vfx/magnetron/phase_2` | Magnetron | `PHASE_2` | `magnetic_core_unstable (y=3.9)` | `68` pts | `BUILD_VERIFIED` |
| `tm:vfx/magnetron/phase_3` | Magnetron | `PHASE_3` | `magnetic_core_unstable (y=3.9)` | `76` pts | `BUILD_VERIFIED` |
| `tm:vfx/magnetron/cast_signature` | Magnetron | `CAST` | `magnetic_core_unstable (y=3.9)` | `54` pts | `BUILD_VERIFIED` |
| `tm:vfx/tremorzilla/phase_2` | Tremorzilla | `PHASE_2` | `nuclear_core / chest (y=7.0)` | `68` pts | `BUILD_VERIFIED` |
| `tm:vfx/tremorzilla/phase_3` | Tremorzilla | `PHASE_3` | `nuclear_core / chest (y=7.0)` | `76` pts | `BUILD_VERIFIED` |
| `tm:vfx/tremorzilla/cast_signature` | Tremorzilla | `CAST` | `nuclear_core / chest (y=7.2)` | `54` pts | `BUILD_VERIFIED` |
| `tm:vfx/fair_challenger/phase_2` | Fair Challenger | `PHASE_2` | `arm_R_scepter / h_head_mask (y=3.3)` | `68` pts | `BUILD_VERIFIED` |
| `tm:vfx/fair_challenger/phase_3` | Fair Challenger | `PHASE_3` | `arm_R_scepter / h_head_mask (y=3.3)` | `76` pts | `BUILD_VERIFIED` |
| `tm:vfx/fair_challenger/cast_signature` | Fair Challenger | `CAST` | `arm_R_scepter / h_head_mask (y=3.3)` | `54` pts | `BUILD_VERIFIED` |
| `tm:vfx/farseer/phase_2` | Farseer | `PHASE_2` | `staff_crystal_gyro / floating_eyes_orbit (y=4.5)` | `68` pts | `BUILD_VERIFIED` |
| `tm:vfx/farseer/phase_3` | Farseer | `PHASE_3` | `staff_crystal_gyro / floating_eyes_orbit (y=4.5)` | `76` pts | `BUILD_VERIFIED` |
| `tm:vfx/farseer/cast_signature` | Farseer | `CAST` | `staff_crystal_gyro / floating_eyes_orbit (y=4.5)` | `54` pts | `BUILD_VERIFIED` |
| `tm:vfx/witch_kaidaia/phase_2` | Tam Tỷ Phù Thủy — Kaidaia (Trưởng Tỷ) | `PHASE_2` | `ri_chaos_staff (y=2.0)` | `68` pts | `BUILD_VERIFIED` |
| `tm:vfx/witch_kaidaia/phase_3` | Tam Tỷ Phù Thủy — Kaidaia (Trưởng Tỷ) | `PHASE_3` | `ri_chaos_staff (y=2.0)` | `76` pts | `BUILD_VERIFIED` |
| `tm:vfx/witch_kaidaia/cast_signature` | Tam Tỷ Phù Thủy — Kaidaia (Trưởng Tỷ) | `CAST` | `ri_chaos_staff (y=1.4)` | `54` pts | `BUILD_VERIFIED` |
| `tm:vfx/witch_malificaia/phase_2` | Tam Tỷ Phù Thủy — Malificaia (Nhị Tỷ) | `PHASE_2` | `li_blood_staff (y=2.2)` | `68` pts | `BUILD_VERIFIED` |
| `tm:vfx/witch_malificaia/phase_3` | Tam Tỷ Phù Thủy — Malificaia (Nhị Tỷ) | `PHASE_3` | `li_blood_staff (y=2.2)` | `76` pts | `BUILD_VERIFIED` |
| `tm:vfx/witch_malificaia/cast_signature` | Tam Tỷ Phù Thủy — Malificaia (Nhị Tỷ) | `CAST` | `li_blood_staff (y=1.6)` | `54` pts | `BUILD_VERIFIED` |
| `tm:vfx/witch_sylvanaia/phase_2` | Tam Tỷ Phù Thủy — Sylvanaia (Tam Tỷ) | `PHASE_2` | `ri_death_staff (y=2.4)` | `68` pts | `BUILD_VERIFIED` |
| `tm:vfx/witch_sylvanaia/phase_3` | Tam Tỷ Phù Thủy — Sylvanaia (Tam Tỷ) | `PHASE_3` | `ri_death_staff (y=2.4)` | `76` pts | `BUILD_VERIFIED` |
| `tm:vfx/witch_sylvanaia/cast_signature` | Tam Tỷ Phù Thủy — Sylvanaia (Tam Tỷ) | `CAST` | `ri_death_staff (y=1.7)` | `54` pts | `BUILD_VERIFIED` |
| `tm:vfx/royal_guard/phase_2` | Royal Guard | `PHASE_2` | `royal_emblem_core (y=3.0)` | `68` pts | `BUILD_VERIFIED` |
| `tm:vfx/royal_guard/phase_3` | Royal Guard | `PHASE_3` | `royal_emblem_core (y=3.0)` | `76` pts | `BUILD_VERIFIED` |
| `tm:vfx/royal_guard/cast_signature` | Royal Guard | `CAST` | `royal_emblem_core (y=3.0)` | `54` pts | `BUILD_VERIFIED` |
| `tm:vfx/redstone_golem/phase_2` | Redstone Golem | `PHASE_2` | `reactor_core (y=4.0)` | `68` pts | `BUILD_VERIFIED` |
| `tm:vfx/redstone_golem/phase_3` | Redstone Golem | `PHASE_3` | `reactor_core (y=4.0)` | `76` pts | `BUILD_VERIFIED` |
| `tm:vfx/redstone_golem/cast_signature` | Redstone Golem | `CAST` | `reactor_core (y=4.0)` | `54` pts | `BUILD_VERIFIED` |
| `tm:vfx/mega_knight/phase_2` | Mega Knight | `PHASE_2` | `chest_core (y=3.9)` | `68` pts | `BUILD_VERIFIED` |
| `tm:vfx/mega_knight/phase_3` | Mega Knight | `PHASE_3` | `chest_core (y=3.9)` | `76` pts | `BUILD_VERIFIED` |
| `tm:vfx/mega_knight/cast_signature` | Mega Knight | `CAST` | `chest_core (y=3.9)` | `54` pts | `BUILD_VERIFIED` |
| `tm:vfx/master_samurai/phase_2` | Shogun (Master Samurai) | `PHASE_2` | `forearm_right / head (y=3.0)` | `68` pts | `BUILD_VERIFIED` |
| `tm:vfx/master_samurai/phase_3` | Shogun (Master Samurai) | `PHASE_3` | `forearm_right / head (y=3.0)` | `76` pts | `BUILD_VERIFIED` |
| `tm:vfx/master_samurai/cast_signature` | Shogun (Master Samurai) | `CAST` | `forearm_right / head (y=2.4)` | `54` pts | `BUILD_VERIFIED` |
| `tm:vfx/the_immortal/phase_2` | The Immortal | `PHASE_2` | `vfx_core / soul_core (y=3.6)` | `68` pts | `BUILD_VERIFIED` |
| `tm:vfx/the_immortal/phase_3` | The Immortal | `PHASE_3` | `vfx_core / soul_core (y=3.6)` | `76` pts | `BUILD_VERIFIED` |
| `tm:vfx/the_immortal/cast_signature` | The Immortal | `CAST` | `vfx_core / soul_core (y=3.6)` | `54` pts | `BUILD_VERIFIED` |
| `tm:vfx/blazing_devil/phase_2` | Blazing Devil | `PHASE_2` | `chest_core (y=3.0)` | `68` pts | `BUILD_VERIFIED` |
| `tm:vfx/blazing_devil/phase_3` | Blazing Devil | `PHASE_3` | `chest_core (y=3.0)` | `76` pts | `BUILD_VERIFIED` |
| `tm:vfx/blazing_devil/cast_signature` | Blazing Devil | `CAST` | `chest_core (y=3.0)` | `54` pts | `BUILD_VERIFIED` |
| `tm:vfx/grimgar_bugbear/phase_2` | Grimgar | `PHASE_2` | `abyssal_core_glow (y=4.0)` | `68` pts | `BUILD_VERIFIED` |
| `tm:vfx/grimgar_bugbear/phase_3` | Grimgar | `PHASE_3` | `abyssal_core_glow (y=4.0)` | `76` pts | `BUILD_VERIFIED` |
| `tm:vfx/grimgar_bugbear/cast_signature` | Grimgar | `CAST` | `abyssal_core_glow (y=4.0)` | `54` pts | `BUILD_VERIFIED` |
| `tm:vfx/blighted_marrow/phase_2` | Blighted Marrow | `PHASE_2` | `soul_core_glow (y=3.1)` | `68` pts | `BUILD_VERIFIED` |
| `tm:vfx/blighted_marrow/phase_3` | Blighted Marrow | `PHASE_3` | `soul_core_glow (y=3.1)` | `76` pts | `BUILD_VERIFIED` |
| `tm:vfx/blighted_marrow/cast_signature` | Blighted Marrow | `CAST` | `soul_core_glow (y=3.1)` | `54` pts | `BUILD_VERIFIED` |
| `tm:vfx/morbex_feared/phase_2` | Morbex | `PHASE_2` | `ri_plague_scythe / h_head_skull (y=3.5)` | `68` pts | `BUILD_VERIFIED` |
| `tm:vfx/morbex_feared/phase_3` | Morbex | `PHASE_3` | `ri_plague_scythe / h_head_skull (y=3.5)` | `76` pts | `BUILD_VERIFIED` |
| `tm:vfx/morbex_feared/cast_signature` | Morbex | `CAST` | `ri_plague_scythe / h_head_skull (y=2.3)` | `54` pts | `BUILD_VERIFIED` |
| `tm:vfx/void_worm/phase_2` | Void Worm | `PHASE_2` | `mouth_interior / head (y=1.5)` | `68` pts | `BUILD_VERIFIED` |
| `tm:vfx/void_worm/phase_3` | Void Worm | `PHASE_3` | `mouth_interior / head (y=1.5)` | `76` pts | `BUILD_VERIFIED` |
| `tm:vfx/void_worm/cast_signature` | Void Worm | `CAST` | `mouth_interior / head (y=1.5)` | `54` pts | `BUILD_VERIFIED` |
| `tm:vfx/warped_mosco/phase_2` | Warped Mosco | `PHASE_2` | `head / head_capsule (y=1.8)` | `68` pts | `BUILD_VERIFIED` |
| `tm:vfx/warped_mosco/phase_3` | Warped Mosco | `PHASE_3` | `head / head_capsule (y=1.8)` | `76` pts | `BUILD_VERIFIED` |
| `tm:vfx/warped_mosco/cast_signature` | Warped Mosco | `CAST` | `head / head_capsule (y=1.8)` | `54` pts | `BUILD_VERIFIED` |
| `tm:vfx/forsaken/phase_2` | The Forsaken | `PHASE_2` | `void_core / jaw (y=3.4)` | `68` pts | `BUILD_VERIFIED` |
| `tm:vfx/forsaken/phase_3` | The Forsaken | `PHASE_3` | `void_core / jaw (y=3.4)` | `76` pts | `BUILD_VERIFIED` |
| `tm:vfx/forsaken/cast_signature` | The Forsaken | `CAST` | `void_core / jaw (y=3.4)` | `54` pts | `BUILD_VERIFIED` |
| `tm:vfx/hullbreaker/phase_2` | Hullbreaker | `PHASE_2` | `head / upper_jaw (y=2.4)` | `68` pts | `BUILD_VERIFIED` |
| `tm:vfx/hullbreaker/phase_3` | Hullbreaker | `PHASE_3` | `head / upper_jaw (y=2.4)` | `76` pts | `BUILD_VERIFIED` |
| `tm:vfx/hullbreaker/cast_signature` | Hullbreaker | `CAST` | `head / upper_jaw (y=2.4)` | `54` pts | `BUILD_VERIFIED` |
| `tm:vfx/luxtructosaurus/phase_2` | Luxtructosaurus | `PHASE_2` | `chest / head (y=3.0)` | `68` pts | `BUILD_VERIFIED` |
| `tm:vfx/luxtructosaurus/phase_3` | Luxtructosaurus | `PHASE_3` | `chest / head (y=3.0)` | `76` pts | `BUILD_VERIFIED` |
| `tm:vfx/luxtructosaurus/cast_signature` | Luxtructosaurus | `CAST` | `chest / head (y=3.0)` | `54` pts | `BUILD_VERIFIED` |
| `tm:vfx/mimic/tongue_cone_warn` | Mimic | `TELEGRAPH` | `tongue_1 (y=1.55)` | `50` pts | `BUILD_VERIFIED` |
| `tm:vfx/mimic/leap_impact` | Mimic | `IMPACT` | `ground origin (y=0.5)` | `52` pts | `BUILD_VERIFIED` |
| `tm:vfx/magnetron/pull_vortex` | Magnetron | `CAST` | `magnetic_core_unstable (y=3.91)` | `52` pts | `BUILD_VERIFIED` |
| `tm:vfx/magnetron/beam_charge` | Magnetron | `CAST` | `magnetic_core_unstable (y=3.91)` | `44` pts | `BUILD_VERIFIED` |
| `tm:vfx/tremorzilla/breath_core_charge` | Tremorzilla | `CAST` | `nuclear_core (y=7.19)` | `48` pts | `BUILD_VERIFIED` |
| `tm:vfx/tremorzilla/tail_cone_warn` | Tremorzilla | `TELEGRAPH` | `tail sweep arc (r=10, 135 deg)` | `46` pts | `BUILD_VERIFIED` |
| `tm:vfx/tremorzilla/meltdown_safe_donut` | Tremorzilla | `TELEGRAPH` | `safe donut bounds (r=5.0 & r=7.0)` | `56` pts | `BUILD_VERIFIED` |

*(Ngoài bảng trên, mỗi trong 22 model đều có thêm `tm:vfx/<boss_id>/aura_p2` [`14` pts/s] và `tm:vfx/<boss_id>/aura_p3` [`18` pts/s] chạy qua vòng staggered 20t `boss_engine/tick_1s`, kèm helper `tm:boss_engine/vfx_showcase`.)*

## 4. Validation Checklist

- [x] 100% particle types & `dust{color:[R,G,B],scale:S}` đúng cú pháp MC 26.3 (`dp_lint` 0 errors).
- [x] Mọi preset đều `<= 76` hạt/lần phát (luôn tuân thủ ngưỡng trần `<= 80` hạt).
- [x] 100% viewer-scoped (`@a[distance=..56]` / `..64`) và `0` entity tồn dư.
- [ ] Xác minh góc nhìn first-person/third-person và đo FPS client thực tế trên Paper 26.3 (M7).
