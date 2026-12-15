# BOSS SKILL DEDUPLICATION AUDIT
## Audit 147/147 Skill Entries · Preserve All Visible Moves

**Status:** `BUILD_VERIFIED` *(Audited programmatically via [`tools/audit_phase5_bosses.py`](../tools/audit_phase5_bosses.py))*

## 1. Kết quả kiểm toán tổng hợp (100% từ YAML thực tế)

- **Tổng số MythicMobs Skill entries:** **147** (`trip_boss_common.yml`: 2 · `4a`: 36 · `4b`: 42 · `4c`: 31 · `4d`: 36).
- **Unreferenced / Orphan entries:** **`0`** (100% entry đều có caller từ Mobs hoặc Skills).
- **Unknown entries:** **`0`**.
- **Phân loại đầy đủ 147 entries:**
  - `VISIBLE_MOVE`: **59**
  - `PHASE_CONTROL`: **30**
  - `HELPER`: **24**
  - `PROJECTILE_HELPER`: **16**
  - `VFX_HELPER`: **9**
  - `ADD_SUMMON`: **8**
  - `SIGNATURE_MECHANIC`: **1**

## 2. Bằng chứng Duplicate thực tế

- **Exact duplicates:** **`0`** (không có 2 skill nào trùng hệt 100%).
- **Structural duplicate groups (Helpers):** **`4` nhóm**:
- **Nhóm `STRUCT_GRP_1` (3 entries):** `MegaIronCharge_Hit`, `GuardSpearThrust_Hit`, `GuardPhalanxWall_Hit` — cùng cấu trúc thực thi nhưng khác hệ số `damage`/`throw`/particle riêng của từng Boss → **KHÔNG merge mù quáng**, giữ nguyên ID & tham số.
- **Nhóm `STRUCT_GRP_2` (8 entries):** `ShogunIaidoDash_Hit`, `ShogunBladeLane_Hit`, `VoidWormBeam_Hit`, `TremorAtomicBreath_Hit`, `MorbexDreadBarrage_Hit`, `MagnetronPolarityBeam_Hit`, `FarseerPsychicBeam_Hit`, `WitchPentagram_Hit` — cùng cấu trúc thực thi nhưng khác hệ số `damage`/`throw`/particle riêng của từng Boss → **KHÔNG merge mù quáng**, giữ nguyên ID & tham số.
- **Nhóm `STRUCT_GRP_3` (3 entries):** `HullbreakerAbyssalLunge_Hit`, `LuxVolcanicLane_Hit`, `GrimgarFissure_Hit` — cùng cấu trúc thực thi nhưng khác hệ số `damage`/`throw`/particle riêng của từng Boss → **KHÔNG merge mù quáng**, giữ nguyên ID & tham số.
- **Nhóm `STRUCT_GRP_4` (7 entries):** `VfxLineGold`, `VfxLineCrimson`, `VfxLineIce`, `VfxLineElectric`, `VfxLineVoid`, `VfxLineAtomic`, `VfxLineOcean` — cùng cấu trúc thực thi nhưng khác hệ số `damage`/`throw`/particle riêng của từng Boss → **KHÔNG merge mù quáng**, giữ nguyên ID & tham số.
- **Phase transition template group (`28` entries):** 14 `TripPhase2Shift_*` + 14 `TripPhase3Enrage_*` có cùng khung buff (`Resistance IV 2.5s` / `Speed II + Strength I 30s`) nhưng trước Phase 5 dùng chung ring `end_rod`/`soul_fire_flame` giống hệt nhau. **Giải pháp Phase 5:** giữ nguyên 28 ID để bảo toàn tương thích 100%, đồng thời nối tất cả về `trip_monogatari:boss_engine/phase_enter` để kích hoạt **one-shot token + chữ ký VFX riêng theo từng Boss**.

## 3. Visible Move & Active Encounter Mapping (68 entries)

> Giải thích chênh lệch số `55` trong tài liệu cũ: bản đầu có `55` đòn đánh chính; Wave 1–3 V3 Polish bổ sung thêm các chiêu Add Summon (`MimicSummonDecoys`, `MagnetronSpawnPylons`, `FarseerSummonIllusions`, `RedstoneSpawnPylons`, `ImmortalSummonLanterns`, `MoscoSummonBloodSacs`, `MarrowSpawnPurifyZones`, `MorbexSummonOrbs`), đòn Tam Tỷ riêng (`MalificaiaBloodHex`, `SylvanaiaDeathRitual`, `WitchSisterVengeance`) và `DevilInfernoQuadrant` / `FairChallengerShieldParry`. Toàn bộ được bảo toàn 100%.

| Boss Owner | Visible Move / Trigger | Source Skill Chain | Phase | Action | Status |
|---|---|---|---|---|---|
| `TRIP_BOSS_FAIR_CHALLENGER` | `ChallengerJudgmentThrust` | `ChallengerJudgmentThrust -> ChallengerJudgmentThrust_Locked` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_FAIR_CHALLENGER` | `ChallengerRoyalCleave` | `ChallengerRoyalCleave` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_BLAZING_DEVIL` | `DevilBrimstoneNova` | `DevilBrimstoneNova` | All / <45% Ult | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_BLAZING_DEVIL` | `DevilHellfireTrident` | `DevilHellfireTrident -> DevilHellfireTrident_Locked` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_BLAZING_DEVIL` | `DevilInfernoDive` | `DevilInfernoDive -> DevilInfernoDive_Locked` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_BLAZING_DEVIL` | `DevilInfernoQuadrant` | `DevilInfernoQuadrant` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_FAIR_CHALLENGER` | `FairChallengerShieldParry` | `FairChallengerShieldParry` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_FARSEER` | `FarseerMindShatter` | `FarseerMindShatter` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_FARSEER` | `FarseerPsychicBeam` | `FarseerPsychicBeam -> FarseerPsychicBeam_Locked` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_FARSEER` | `FarseerSummonIllusions` | `FarseerSummonIllusions` | <50%/<60% Add | `ADD_SUMMON` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_THE_FORSAKEN` | `ForsakenAbyssalDarkness` | `ForsakenAbyssalDarkness` | All / <45% Ult | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_THE_FORSAKEN` | `ForsakenShadowPounce` | `ForsakenShadowPounce -> ForsakenShadowPounce_Locked` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_THE_FORSAKEN` | `ForsakenSonicScreech` | `ForsakenSonicScreech` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_GRIMGAR` | `GrimgarEarthquakeSmash` | `GrimgarEarthquakeSmash -> GrimgarEarthquakeSmash_Locked` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_GRIMGAR` | `GrimgarFrenzyCleave` | `GrimgarFrenzyCleave` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_GRIMGAR` | `GrimgarWarlordRampage` | `GrimgarWarlordRampage` | All / <45% Ult | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_ROYAL_GUARD` | `GuardPhalanxWall` | `GuardPhalanxWall -> GuardPhalanxWall_Locked` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_ROYAL_GUARD` | `GuardShieldSpin360` | `GuardShieldSpin360` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_ROYAL_GUARD` | `GuardSpearThrust` | `GuardSpearThrust -> GuardSpearThrust_Locked` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_HULLBREAKER` | `HullbreakerAbyssalLunge` | `HullbreakerAbyssalLunge -> HullbreakerAbyssalLunge_Locked` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_HULLBREAKER` | `HullbreakerDepthCrush` | `HullbreakerDepthCrush` | All / <45% Ult | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_HULLBREAKER` | `HullbreakerMaelstrom` | `HullbreakerMaelstrom` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_THE_IMMORTAL` | `ImmortalBurrowAmbush` | `ImmortalBurrowAmbush -> ImmortalBurrowAmbush_Locked` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_THE_IMMORTAL` | `ImmortalSoulBite` | `ImmortalSoulBite` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_THE_IMMORTAL` | `ImmortalSummonLanterns` | `ImmortalSummonLanterns` | <50%/<60% Add | `ADD_SUMMON` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_THE_IMMORTAL` | `ImmortalUndyingSurge` | `ImmortalUndyingSurge` | All / <45% Ult | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_LUXTRUCTOSAURUS` | `LuxExtinctionCataclysm` | `LuxExtinctionCataclysm` | All / <45% Ult | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_LUXTRUCTOSAURUS` | `LuxMeteorStomp` | `LuxMeteorStomp -> LuxMeteorStomp_Locked` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_LUXTRUCTOSAURUS` | `LuxVolcanicEruption` | `LuxVolcanicEruption -> LuxVolcanicLane_Hit -> VfxLineFlame` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_MAGNETRON` | `MagnetronMagneticPull` | `MagnetronMagneticPull` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_MAGNETRON` | `MagnetronPolarityBeam` | `MagnetronPolarityBeam -> MagnetronPolarityBeam_Locked` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_MAGNETRON` | `MagnetronSpawnPylons` | `MagnetronSpawnPylons` | <50%/<60% Add | `ADD_SUMMON` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_WITCH_MALIFICAIA` | `MalificaiaBloodHex` | `MalificaiaBloodHex -> WitchHexPotion_Locked` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_BLIGHTED_MARROW` | `MarrowBlightCleave` | `MarrowBlightCleave` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_BLIGHTED_MARROW` | `MarrowPestilenceStorm` | `MarrowPestilenceStorm` | All / <45% Ult | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_BLIGHTED_MARROW` | `MarrowPlagueNova` | `MarrowPlagueNova` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_BLIGHTED_MARROW` | `MarrowSpawnPurifyZones` | `MarrowSpawnPurifyZones` | <50%/<60% Add | `ADD_SUMMON` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_MEGA_KNIGHT` | `MegaIronCharge` | `MegaIronCharge -> MegaIronCharge_Locked` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_MEGA_KNIGHT` | `MegaLeapSlam` | `MegaLeapSlam -> MegaLeapSlam_Locked` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_MEGA_KNIGHT` | `MegaQuakeCombo` | `MegaQuakeCombo` | All / <45% Ult | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_MIMIC` | `MimicLeapingChomp` | `MimicLeapingChomp -> MimicLeapingChomp_Locked` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_MIMIC` | `MimicSummonDecoys` | `MimicSummonDecoys` | <50%/<60% Add | `ADD_SUMMON` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_MIMIC` | `MimicTongueLash` | `MimicTongueLash` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_MORBEX` | `MorbexDreadBarrage` | `MorbexDreadBarrage -> MorbexDreadBarrage_Locked` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_MORBEX` | `MorbexSoulHarvest` | `MorbexSoulHarvest` | All / <45% Ult | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_MORBEX` | `MorbexSummonOrbs` | `MorbexSummonOrbs` | <50%/<60% Add | `ADD_SUMMON` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_MORBEX` | `MorbexVoidRitual` | `MorbexVoidRitual -> MorbexVoidRitual_Locked` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_WARPED_MOSCO` | `MoscoBloodFrenzy` | `MoscoBloodFrenzy` | All / <45% Ult | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_WARPED_MOSCO` | `MoscoHemolymphSpray` | `MoscoHemolymphSpray` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_WARPED_MOSCO` | `MoscoPounceSlam` | `MoscoPounceSlam -> MoscoPounceSlam_Locked` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_WARPED_MOSCO` | `MoscoSummonBloodSacs` | `MoscoSummonBloodSacs` | <50%/<60% Add | `ADD_SUMMON` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_REDSTONE_GOLEM` | `RedstoneMineField` | `RedstoneMineField` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_REDSTONE_GOLEM` | `RedstoneOverload` | `RedstoneOverload` | All / <45% Ult | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_REDSTONE_GOLEM` | `RedstoneSlam` | `RedstoneSlam` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_REDSTONE_GOLEM` | `RedstoneSpawnPylons` | `RedstoneSpawnPylons` | <50%/<60% Add | `ADD_SUMMON` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_SHOGUN` | `ShogunCrimsonStorm` | `ShogunCrimsonStorm -> ShogunBladeLane_Hit -> VfxLineCrimson` | All / <45% Ult | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_SHOGUN` | `ShogunIaidoDash` | `ShogunIaidoDash -> ShogunIaidoDash_Locked` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_SHOGUN` | `ShogunParryCounter` | `ShogunParryCounter` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_WITCH_SYLVANAIA` | `SylvanaiaDeathRitual` | `SylvanaiaDeathRitual` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_TREMORZILLA` | `TremorAtomicBreath` | `TremorAtomicBreath -> TremorAtomicBreath_Locked` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_TREMORZILLA` | `TremorNuclearMeltdown` | `TremorNuclearMeltdown` | All / <45% Ult | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_TREMORZILLA` | `TremorTailQuake` | `TremorTailQuake` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_VOID_WORM` | `VoidWormBeam` | `VoidWormBeam -> VoidWormBeam_Locked` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_VOID_WORM` | `VoidWormCoilCrush` | `VoidWormCoilCrush` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_VOID_WORM` | `VoidWormRiftCollapse` | `VoidWormRiftCollapse` | All / <45% Ult | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_WITCH_KAIDAIA` | `WitchCovenRitual` | `WitchCovenRitual -> VfxLineVoid -> WitchPentagram_Hit` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_WITCH_KAIDAIA` | `WitchHexPotion` | `WitchHexPotion -> WitchHexPotion_Locked` | P1–P3 | `VISIBLE_MOVE` (Keep) | `BUILD_VERIFIED` |
| `TRIP_BOSS_WITCH_KAIDAIA, TRIP_BOSS_WITCH_MALIFICAIA, TRIP_BOSS_WITCH_SYLVANAIA` | `WitchSisterVengeance` | `WitchSisterVengeance` | P1–P3 | `SIGNATURE_MECHANIC` (Keep) | `BUILD_VERIFIED` |

## 4. Full Audit Worksheet — Toàn Bộ 147 Skill Entries

| Entry ID | File | Classification | Called by | Trigger | Mechanic | VFX | Duplicate candidate | Decision | Evidence |
|---|---|---|---|---|---|---|---|---|---|
| `ChallengerJudgmentThrust` | `trip_boss_skills_4d.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_FAIR_CHALLENGER` | `~onTimer:200` | `actionmessage,skill,sound` | `none` | `None` | KEEP | trip_boss_skills_4d.yml · lines=4 · calls=ChallengerJudgmentThrust_Locked |
| `ChallengerJudgmentThrust_Hit` | `trip_boss_skills_4d.yml` | `PROJECTILE_HELPER` | `SKILL:ChallengerJudgmentThrust_Locked` | `sub-skill` | `dmg=17` | `none` | `None` | KEEP | trip_boss_skills_4d.yml · lines=1 |
| `ChallengerJudgmentThrust_Locked` | `trip_boss_skills_4d.yml` | `HELPER` | `SKILL:ChallengerJudgmentThrust` | `sub-skill` | `projectile` | `1 MM fx` | `None` | KEEP | trip_boss_skills_4d.yml · lines=5 · calls=ChallengerJudgmentThrust_Hit,VfxLineIce |
| `ChallengerRoyalCleave` | `trip_boss_skills_4d.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_FAIR_CHALLENGER` | `~onTimer:130` | `dmg=14` | `trip_monogatari:vfx/fair_challenger/cast_signature` | `None` | KEEP | trip_boss_skills_4d.yml · lines=10 |
| `DevilBrimstoneNova` | `trip_boss_skills_4c.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_BLAZING_DEVIL` | `~onTimer:460` | `dmg=27` | `trip_monogatari:boss_engine/recovery_cue, trip_monogatari:vfx/blazing_devil/cast_signature` | `None` | KEEP | trip_boss_skills_4c.yml · lines=20 |
| `DevilHellfireTrident` | `trip_boss_skills_4c.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_BLAZING_DEVIL` | `~onTimer:150` | `actionmessage,skill,sound` | `none` | `None` | KEEP | trip_boss_skills_4c.yml · lines=4 · calls=DevilHellfireTrident_Locked |
| `DevilHellfireTrident_Hit` | `trip_boss_skills_4c.yml` | `PROJECTILE_HELPER` | `SKILL:DevilHellfireTrident_Locked` | `sub-skill` | `dmg=19` | `1 MM fx` | `None` | KEEP | trip_boss_skills_4c.yml · lines=2 |
| `DevilHellfireTrident_Locked` | `trip_boss_skills_4c.yml` | `HELPER` | `SKILL:DevilHellfireTrident` | `sub-skill` | `projectile` | `trip_monogatari:boss_vfx/devil_trident` | `None` | KEEP | trip_boss_skills_4c.yml · lines=5 · calls=DevilHellfireTrident_Hit,VfxLineFlame |
| `DevilInfernoDive` | `trip_boss_skills_4c.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_BLAZING_DEVIL` | `~onTimer:220` | `actionmessage,skill,sound` | `none` | `None` | KEEP | trip_boss_skills_4c.yml · lines=4 · calls=DevilInfernoDive_Locked |
| `DevilInfernoDive_Locked` | `trip_boss_skills_4c.yml` | `HELPER` | `SKILL:DevilInfernoDive` | `sub-skill` | `dmg=20` | `4 MM fx` | `None` | KEEP | trip_boss_skills_4c.yml · lines=11 |
| `DevilInfernoQuadrant` | `trip_boss_skills_4c.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_BLAZING_DEVIL` | `~onTimer:240` | `dmg=14` | `3 MM fx` | `None` | KEEP | trip_boss_skills_4c.yml · lines=9 |
| `FairChallengerShieldParry` | `trip_boss_skills_4d.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_FAIR_CHALLENGER` | `~onTimer:260` | `dmg=12` | `2 MM fx` | `None` | KEEP | trip_boss_skills_4d.yml · lines=9 |
| `FarseerMindShatter` | `trip_boss_skills_4d.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_FARSEER` | `~onTimer:220` | `dmg=15` | `trip_monogatari:boss_engine/recovery_cue` | `None` | KEEP | trip_boss_skills_4d.yml · lines=15 |
| `FarseerPsychicBeam` | `trip_boss_skills_4d.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_FARSEER` | `~onTimer:140` | `actionmessage,command,skill` | `trip_monogatari:vfx/farseer/cast_signature` | `None` | KEEP | trip_boss_skills_4d.yml · lines=5 · calls=FarseerPsychicBeam_Locked |
| `FarseerPsychicBeam_Hit` | `trip_boss_skills_4d.yml` | `PROJECTILE_HELPER` | `SKILL:FarseerPsychicBeam_Locked` | `sub-skill` | `dmg=16` | `1 MM fx` | `STRUCT_GRP_2 (8 entries)` | KEEP (distinct dmg/throw params) | trip_boss_skills_4d.yml · lines=2 |
| `FarseerPsychicBeam_Locked` | `trip_boss_skills_4d.yml` | `HELPER` | `SKILL:FarseerPsychicBeam` | `sub-skill` | `projectile` | `2 MM fx` | `None` | KEEP | trip_boss_skills_4d.yml · lines=5 · calls=FarseerPsychicBeam_Hit,VfxLineVoid |
| `FarseerSummonIllusions` | `trip_boss_skills_4d.yml` | `ADD_SUMMON` | `MOB:TRIP_BOSS_FARSEER` | `~onDamaged` | `summon=TRIP_ADD_FARSEER_ILLUSION` | `trip_monogatari:boss_engine/phase_enter` | `None` | KEEP | trip_boss_skills_4d.yml · lines=6 |
| `ForsakenAbyssalDarkness` | `trip_boss_skills_4b.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_THE_FORSAKEN` | `~onTimer:480` | `dmg=30` | `trip_monogatari:boss_engine/recovery_cue` | `None` | KEEP | trip_boss_skills_4b.yml · lines=19 |
| `ForsakenShadowPounce` | `trip_boss_skills_4b.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_THE_FORSAKEN` | `~onTimer:210` | `actionmessage,skill,sound` | `none` | `None` | KEEP | trip_boss_skills_4b.yml · lines=4 · calls=ForsakenShadowPounce_Locked |
| `ForsakenShadowPounce_Locked` | `trip_boss_skills_4b.yml` | `HELPER` | `SKILL:ForsakenShadowPounce` | `sub-skill` | `dmg=22` | `4 MM fx` | `None` | KEEP | trip_boss_skills_4b.yml · lines=10 |
| `ForsakenSonicScreech` | `trip_boss_skills_4b.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_THE_FORSAKEN` | `~onTimer:160` | `dmg=24` | `trip_monogatari:boss_engine/recovery_cue, trip_monogatari:vfx/forsaken/cast_signature` | `None` | KEEP | trip_boss_skills_4b.yml · lines=15 |
| `GrimgarEarthquakeSmash` | `trip_boss_skills_4c.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_GRIMGAR` | `~onTimer:150` | `actionmessage,skill,sound` | `none` | `None` | KEEP | trip_boss_skills_4c.yml · lines=4 · calls=GrimgarEarthquakeSmash_Locked |
| `GrimgarEarthquakeSmash_Locked` | `trip_boss_skills_4c.yml` | `HELPER` | `SKILL:GrimgarEarthquakeSmash` | `sub-skill` | `projectile` | `trip_monogatari:boss_engine/recovery_cue` | `None` | KEEP | trip_boss_skills_4c.yml · lines=8 · calls=GrimgarFissure_Hit,VfxLineAmber |
| `GrimgarFissure_Hit` | `trip_boss_skills_4c.yml` | `PROJECTILE_HELPER` | `SKILL:GrimgarEarthquakeSmash_Locked` | `sub-skill` | `dmg=18` | `1 MM fx` | `STRUCT_GRP_3 (3 entries)` | KEEP (distinct dmg/throw params) | trip_boss_skills_4c.yml · lines=3 |
| `GrimgarFrenzyCleave` | `trip_boss_skills_4c.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_GRIMGAR` | `~onTimer:200` | `dmg=8,8` | `trip_monogatari:vfx/grimgar_bugbear/cast_signature` | `None` | KEEP | trip_boss_skills_4c.yml · lines=13 |
| `GrimgarWarlordRampage` | `trip_boss_skills_4c.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_GRIMGAR` | `~onTimer:440` | `dmg=6,6,12` | `trip_monogatari:boss_engine/recovery_cue` | `None` | KEEP | trip_boss_skills_4c.yml · lines=26 |
| `GuardPhalanxWall` | `trip_boss_skills_4a.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_ROYAL_GUARD` | `~onTimer:220` | `actionmessage,potion,skill` | `none` | `None` | KEEP | trip_boss_skills_4a.yml · lines=5 · calls=GuardPhalanxWall_Locked |
| `GuardPhalanxWall_Hit` | `trip_boss_skills_4a.yml` | `PROJECTILE_HELPER` | `SKILL:GuardPhalanxWall_Locked` | `sub-skill` | `dmg=10` | `none` | `STRUCT_GRP_1 (3 entries)` | KEEP (distinct dmg/throw params) | trip_boss_skills_4a.yml · lines=2 |
| `GuardPhalanxWall_Locked` | `trip_boss_skills_4a.yml` | `HELPER` | `SKILL:GuardPhalanxWall` | `sub-skill` | `projectile` | `1 MM fx` | `None` | KEEP | trip_boss_skills_4a.yml · lines=5 · calls=GuardPhalanxWall_Hit,VfxLineGold |
| `GuardShieldSpin360` | `trip_boss_skills_4a.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_ROYAL_GUARD` | `~onTimer:240` | `dmg=14` | `trip_monogatari:boss_engine/recovery_cue, trip_monogatari:vfx/royal_guard/cast_signature` | `None` | KEEP | trip_boss_skills_4a.yml · lines=15 |
| `GuardSpearThrust` | `trip_boss_skills_4a.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_ROYAL_GUARD` | `~onTimer:130` | `actionmessage,skill,sound` | `none` | `None` | KEEP | trip_boss_skills_4a.yml · lines=4 · calls=GuardSpearThrust_Locked |
| `GuardSpearThrust_Hit` | `trip_boss_skills_4a.yml` | `PROJECTILE_HELPER` | `SKILL:GuardSpearThrust_Locked` | `sub-skill` | `dmg=13` | `none` | `STRUCT_GRP_1 (3 entries)` | KEEP (distinct dmg/throw params) | trip_boss_skills_4a.yml · lines=2 |
| `GuardSpearThrust_Locked` | `trip_boss_skills_4a.yml` | `HELPER` | `SKILL:GuardSpearThrust` | `sub-skill` | `projectile` | `1 MM fx` | `None` | KEEP | trip_boss_skills_4a.yml · lines=4 · calls=GuardSpearThrust_Hit,VfxLineGold |
| `HullbreakerAbyssalLunge` | `trip_boss_skills_4b.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_HULLBREAKER` | `~onTimer:160` | `actionmessage,skill,sound` | `none` | `None` | KEEP | trip_boss_skills_4b.yml · lines=4 · calls=HullbreakerAbyssalLunge_Locked |
| `HullbreakerAbyssalLunge_Hit` | `trip_boss_skills_4b.yml` | `PROJECTILE_HELPER` | `SKILL:HullbreakerAbyssalLunge_Locked` | `sub-skill` | `dmg=22` | `1 MM fx` | `STRUCT_GRP_3 (3 entries)` | KEEP (distinct dmg/throw params) | trip_boss_skills_4b.yml · lines=3 |
| `HullbreakerAbyssalLunge_Locked` | `trip_boss_skills_4b.yml` | `HELPER` | `SKILL:HullbreakerAbyssalLunge` | `sub-skill` | `projectile` | `2 MM fx` | `None` | KEEP | trip_boss_skills_4b.yml · lines=7 · calls=HullbreakerAbyssalLunge_Hit,VfxLineOcean |
| `HullbreakerDepthCrush` | `trip_boss_skills_4b.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_HULLBREAKER` | `~onTimer:500` | `dmg=30` | `trip_monogatari:boss_engine/recovery_cue` | `None` | KEEP | trip_boss_skills_4b.yml · lines=19 |
| `HullbreakerMaelstrom` | `trip_boss_skills_4b.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_HULLBREAKER` | `~onTimer:220` | `dmg=20` | `trip_monogatari:vfx/hullbreaker/cast_signature` | `None` | KEEP | trip_boss_skills_4b.yml · lines=13 |
| `ImmortalBurrowAmbush` | `trip_boss_skills_4a.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_THE_IMMORTAL` | `~onTimer:170` | `actionmessage,effect:particles,skill` | `1 MM fx` | `None` | KEEP | trip_boss_skills_4a.yml · lines=5 · calls=ImmortalBurrowAmbush_Locked |
| `ImmortalBurrowAmbush_Locked` | `trip_boss_skills_4a.yml` | `HELPER` | `SKILL:ImmortalBurrowAmbush` | `sub-skill` | `dmg=15` | `4 MM fx` | `None` | KEEP | trip_boss_skills_4a.yml · lines=9 |
| `ImmortalSoulBite` | `trip_boss_skills_4a.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_THE_IMMORTAL` | `~onTimer:230` | `dmg=17` | `trip_monogatari:vfx/the_immortal/cast_signature` | `None` | KEEP | trip_boss_skills_4a.yml · lines=10 |
| `ImmortalSummonLanterns` | `trip_boss_skills_4a.yml` | `ADD_SUMMON` | `MOB:TRIP_BOSS_THE_IMMORTAL` | `~onDamaged` | `summon=TRIP_ADD_SOUL_LANTERN` | `1 MM fx` | `None` | KEEP | trip_boss_skills_4a.yml · lines=5 |
| `ImmortalUndyingSurge` | `trip_boss_skills_4a.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_THE_IMMORTAL` | `~onTimer:460` | `dmg=22` | `trip_monogatari:boss_engine/recovery_cue` | `None` | KEEP | trip_boss_skills_4a.yml · lines=19 |
| `LuxExtinctionCataclysm` | `trip_boss_skills_4b.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_LUXTRUCTOSAURUS` | `~onTimer:540` | `dmg=12,12,14` | `trip_monogatari:boss_engine/recovery_cue` | `None` | KEEP | trip_boss_skills_4b.yml · lines=30 |
| `LuxMeteorExplode` | `trip_boss_skills_4b.yml` | `HELPER` | `MOB:TRIP_ADD_LUX_METEOR` | `~onTimer:115` | `dmg=14` | `1 MM fx` | `None` | KEEP | trip_boss_skills_4b.yml · lines=4 |
| `LuxMeteorStomp` | `trip_boss_skills_4b.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_LUXTRUCTOSAURUS` | `~onTimer:240` | `actionmessage,skill,sound` | `none` | `None` | KEEP | trip_boss_skills_4b.yml · lines=4 · calls=LuxMeteorStomp_Locked |
| `LuxMeteorStomp_Locked` | `trip_boss_skills_4b.yml` | `HELPER` | `SKILL:LuxMeteorStomp` | `sub-skill` | `dmg=26; summon=TRIP_ADD_LUX_METEOR` | `trip_monogatari:boss_vfx/lux_meteor_drop` | `None` | KEEP | trip_boss_skills_4b.yml · lines=12 |
| `LuxVolcanicEruption` | `trip_boss_skills_4b.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_LUXTRUCTOSAURUS` | `~onTimer:170` | `projectile` | `trip_monogatari:boss_engine/recovery_cue, trip_monogatari:vfx/luxtructosaurus/cast_signature` | `None` | KEEP | trip_boss_skills_4b.yml · lines=18 · calls=LuxVolcanicLane_Hit,VfxLineFlame |
| `LuxVolcanicLane_Hit` | `trip_boss_skills_4b.yml` | `PROJECTILE_HELPER` | `SKILL:LuxVolcanicEruption` | `sub-skill` | `dmg=24` | `1 MM fx` | `STRUCT_GRP_3 (3 entries)` | KEEP (distinct dmg/throw params) | trip_boss_skills_4b.yml · lines=3 |
| `MagnetronMagneticPull` | `trip_boss_skills_4d.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_MAGNETRON` | `~onTimer:150` | `dmg=14` | `trip_monogatari:boss_engine/recovery_cue, trip_monogatari:boss_vfx/discharge_pulse, trip_monogatari:boss_vfx/magnetron_shards, trip_monogatari:vfx/magnetron/pull_vortex` | `None` | KEEP | trip_boss_skills_4d.yml · lines=20 |
| `MagnetronPolarityBeam` | `trip_boss_skills_4d.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_MAGNETRON` | `~onTimer:220` | `actionmessage,skill,sound` | `none` | `None` | KEEP | trip_boss_skills_4d.yml · lines=5 · calls=MagnetronPolarityBeam_Locked |
| `MagnetronPolarityBeam_Hit` | `trip_boss_skills_4d.yml` | `PROJECTILE_HELPER` | `SKILL:MagnetronPolarityBeam_Locked` | `sub-skill` | `dmg=18` | `1 MM fx` | `STRUCT_GRP_2 (8 entries)` | KEEP (distinct dmg/throw params) | trip_boss_skills_4d.yml · lines=2 |
| `MagnetronPolarityBeam_Locked` | `trip_boss_skills_4d.yml` | `HELPER` | `SKILL:MagnetronPolarityBeam` | `sub-skill` | `projectile` | `trip_monogatari:boss_engine/recovery_cue, trip_monogatari:vfx/magnetron/beam_charge` | `None` | KEEP | trip_boss_skills_4d.yml · lines=11 · calls=MagnetronPolarityBeam_Hit,VfxLineElectric |
| `MagnetronSpawnPylons` | `trip_boss_skills_4d.yml` | `ADD_SUMMON` | `MOB:TRIP_BOSS_MAGNETRON` | `~onDamaged` | `summon=TRIP_ADD_MAGNETRON_PYLON` | `trip_monogatari:boss_engine/phase_enter` | `None` | KEEP | trip_boss_skills_4d.yml · lines=6 |
| `MalificaiaBloodHex` | `trip_boss_skills_4d.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_WITCH_MALIFICAIA` | `~onTimer:130` | `actionmessage,command,skill` | `trip_monogatari:vfx/witch_malificaia/cast_signature` | `None` | KEEP | trip_boss_skills_4d.yml · lines=5 · calls=WitchHexPotion_Locked |
| `MarrowBlightCleave` | `trip_boss_skills_4c.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_BLIGHTED_MARROW` | `~onTimer:210` | `dmg=18` | `3 MM fx` | `None` | KEEP | trip_boss_skills_4c.yml · lines=9 |
| `MarrowPestilenceStorm` | `trip_boss_skills_4c.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_BLIGHTED_MARROW` | `~onTimer:460` | `dmg=25; summon=TRIP_ADD_PURIFY_BEACON` | `trip_monogatari:boss_engine/recovery_cue` | `None` | KEEP | trip_boss_skills_4c.yml · lines=19 |
| `MarrowPlagueNova` | `trip_boss_skills_4c.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_BLIGHTED_MARROW` | `~onTimer:160` | `dmg=17` | `trip_monogatari:vfx/blighted_marrow/cast_signature` | `None` | KEEP | trip_boss_skills_4c.yml · lines=11 |
| `MarrowSpawnPurifyZones` | `trip_boss_skills_4c.yml` | `ADD_SUMMON` | `MOB:TRIP_BOSS_BLIGHTED_MARROW` | `~onDamaged` | `summon=TRIP_ADD_PURIFY_BEACON` | `none` | `None` | KEEP | trip_boss_skills_4c.yml · lines=3 |
| `MegaIronCharge` | `trip_boss_skills_4a.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_MEGA_KNIGHT` | `~onTimer:240` | `actionmessage,skill,sound` | `none` | `None` | KEEP | trip_boss_skills_4a.yml · lines=4 · calls=MegaIronCharge_Locked |
| `MegaIronCharge_Hit` | `trip_boss_skills_4a.yml` | `PROJECTILE_HELPER` | `SKILL:MegaIronCharge_Locked` | `sub-skill` | `dmg=16` | `none` | `STRUCT_GRP_1 (3 entries)` | KEEP (distinct dmg/throw params) | trip_boss_skills_4a.yml · lines=2 |
| `MegaIronCharge_Locked` | `trip_boss_skills_4a.yml` | `HELPER` | `SKILL:MegaIronCharge` | `sub-skill` | `projectile` | `trip_monogatari:boss_engine/recovery_cue` | `None` | KEEP | trip_boss_skills_4a.yml · lines=11 · calls=MegaIronCharge_Hit,VfxLineAmber |
| `MegaLeapSlam` | `trip_boss_skills_4a.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_MEGA_KNIGHT` | `~onTimer:170` | `actionmessage,command,skill` | `trip_monogatari:vfx/mega_knight/cast_signature` | `None` | KEEP | trip_boss_skills_4a.yml · lines=5 · calls=MegaLeapSlam_Locked |
| `MegaLeapSlam_Locked` | `trip_boss_skills_4a.yml` | `HELPER` | `SKILL:MegaLeapSlam` | `sub-skill` | `dmg=18` | `5 MM fx` | `None` | KEEP | trip_boss_skills_4a.yml · lines=11 |
| `MegaQuakeCombo` | `trip_boss_skills_4a.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_MEGA_KNIGHT` | `~onTimer:480` | `dmg=6,6,12` | `trip_monogatari:boss_engine/recovery_cue` | `None` | KEEP | trip_boss_skills_4a.yml · lines=26 |
| `MimicDecoyExplode` | `trip_boss_skills_4d.yml` | `HELPER` | `MOB:TRIP_ADD_MIMIC_DECOY` | `~onDeath` | `dmg=6` | `1 MM fx` | `None` | KEEP | trip_boss_skills_4d.yml · lines=3 |
| `MimicLeapingChomp` | `trip_boss_skills_4d.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_MIMIC` | `~onTimer:170` | `actionmessage,skill,sound` | `none` | `None` | KEEP | trip_boss_skills_4d.yml · lines=5 · calls=MimicLeapingChomp_Locked |
| `MimicLeapingChomp_Locked` | `trip_boss_skills_4d.yml` | `HELPER` | `SKILL:MimicLeapingChomp` | `sub-skill` | `dmg=15` | `trip_monogatari:boss_engine/recovery_cue, trip_monogatari:boss_vfx/telegraph_ring, trip_monogatari:vfx/mimic/leap_impact` | `None` | KEEP | trip_boss_skills_4d.yml · lines=17 |
| `MimicSummonDecoys` | `trip_boss_skills_4d.yml` | `ADD_SUMMON` | `MOB:TRIP_BOSS_MIMIC` | `~onDamaged` | `summon=TRIP_ADD_MIMIC_DECOY` | `trip_monogatari:boss_engine/phase_enter` | `None` | KEEP | trip_boss_skills_4d.yml · lines=6 |
| `MimicTongueLash` | `trip_boss_skills_4d.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_MIMIC` | `~onTimer:110` | `dmg=12` | `trip_monogatari:boss_vfx/mimic_tongue, trip_monogatari:vfx/mimic/tongue_cone_warn` | `None` | KEEP | trip_boss_skills_4d.yml · lines=12 |
| `MorbexDreadBarrage` | `trip_boss_skills_4c.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_MORBEX` | `~onTimer:150` | `actionmessage,skill,sound` | `none` | `None` | KEEP | trip_boss_skills_4c.yml · lines=4 · calls=MorbexDreadBarrage_Locked |
| `MorbexDreadBarrage_Hit` | `trip_boss_skills_4c.yml` | `PROJECTILE_HELPER` | `SKILL:MorbexDreadBarrage_Locked` | `sub-skill` | `dmg=18` | `1 MM fx` | `STRUCT_GRP_2 (8 entries)` | KEEP (distinct dmg/throw params) | trip_boss_skills_4c.yml · lines=2 |
| `MorbexDreadBarrage_Locked` | `trip_boss_skills_4c.yml` | `HELPER` | `SKILL:MorbexDreadBarrage` | `sub-skill` | `projectile` | `1 MM fx` | `None` | KEEP | trip_boss_skills_4c.yml · lines=6 · calls=MorbexDreadBarrage_Hit,VfxLineVoid |
| `MorbexSoulHarvest` | `trip_boss_skills_4c.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_MORBEX` | `~onTimer:460` | `dmg=26` | `trip_monogatari:boss_engine/recovery_cue, trip_monogatari:boss_vfx/morbex_scythe_sweep, trip_monogatari:vfx/morbex_feared/cast_signature` | `None` | KEEP | trip_boss_skills_4c.yml · lines=18 |
| `MorbexSummonOrbs` | `trip_boss_skills_4c.yml` | `ADD_SUMMON` | `MOB:TRIP_BOSS_MORBEX` | `~onDamaged, ~onSpawn` | `summon=TRIP_ADD_MORBEX_ORB` | `1 MM fx` | `None` | KEEP | trip_boss_skills_4c.yml · lines=4 |
| `MorbexVoidRitual` | `trip_boss_skills_4c.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_MORBEX` | `~onTimer:230` | `actionmessage,skill,sound` | `none` | `None` | KEEP | trip_boss_skills_4c.yml · lines=4 · calls=MorbexVoidRitual_Locked |
| `MorbexVoidRitual_Locked` | `trip_boss_skills_4c.yml` | `HELPER` | `SKILL:MorbexVoidRitual` | `sub-skill` | `dmg=20` | `4 MM fx` | `None` | KEEP | trip_boss_skills_4c.yml · lines=8 |
| `MoscoBloodFrenzy` | `trip_boss_skills_4b.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_WARPED_MOSCO` | `~onTimer:460` | `dmg=28` | `trip_monogatari:boss_engine/recovery_cue` | `None` | KEEP | trip_boss_skills_4b.yml · lines=19 |
| `MoscoHemolymphSpray` | `trip_boss_skills_4b.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_WARPED_MOSCO` | `~onTimer:220` | `dmg=18` | `trip_monogatari:boss_engine/recovery_cue, trip_monogatari:vfx/warped_mosco/cast_signature` | `None` | KEEP | trip_boss_skills_4b.yml · lines=16 |
| `MoscoPounceSlam` | `trip_boss_skills_4b.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_WARPED_MOSCO` | `~onTimer:150` | `actionmessage,skill,sound` | `none` | `None` | KEEP | trip_boss_skills_4b.yml · lines=4 · calls=MoscoPounceSlam_Locked |
| `MoscoPounceSlam_Locked` | `trip_boss_skills_4b.yml` | `HELPER` | `SKILL:MoscoPounceSlam` | `sub-skill` | `dmg=20` | `5 MM fx` | `None` | KEEP | trip_boss_skills_4b.yml · lines=11 |
| `MoscoSummonBloodSacs` | `trip_boss_skills_4b.yml` | `ADD_SUMMON` | `MOB:TRIP_BOSS_WARPED_MOSCO` | `~onDamaged` | `summon=TRIP_ADD_BLOOD_SAC` | `none` | `None` | KEEP | trip_boss_skills_4b.yml · lines=3 |
| `RedstoneMineField` | `trip_boss_skills_4a.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_REDSTONE_GOLEM` | `~onTimer:260` | `dmg=18` | `trip_monogatari:boss_vfx/redstone_mines` | `None` | KEEP | trip_boss_skills_4a.yml · lines=15 |
| `RedstoneOverload` | `trip_boss_skills_4a.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_REDSTONE_GOLEM` | `~onTimer:520` | `dmg=26` | `trip_monogatari:boss_engine/recovery_cue` | `None` | KEEP | trip_boss_skills_4a.yml · lines=22 |
| `RedstoneSlam` | `trip_boss_skills_4a.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_REDSTONE_GOLEM` | `~onTimer:160` | `dmg=16` | `trip_monogatari:vfx/redstone_golem/cast_signature` | `None` | KEEP | trip_boss_skills_4a.yml · lines=14 |
| `RedstoneSpawnPylons` | `trip_boss_skills_4a.yml` | `ADD_SUMMON` | `MOB:TRIP_BOSS_REDSTONE_GOLEM` | `~onDamaged` | `summon=TRIP_ADD_REDSTONE_PYLON` | `1 MM fx` | `None` | KEEP | trip_boss_skills_4a.yml · lines=5 |
| `ShogunBladeLane_Hit` | `trip_boss_skills_4a.yml` | `PROJECTILE_HELPER` | `SKILL:ShogunCrimsonStorm` | `sub-skill` | `dmg=12` | `1 MM fx` | `STRUCT_GRP_2 (8 entries)` | KEEP (distinct dmg/throw params) | trip_boss_skills_4a.yml · lines=2 |
| `ShogunCrimsonStorm` | `trip_boss_skills_4a.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_SHOGUN` | `~onTimer:480` | `dmg=16; projectile` | `trip_monogatari:boss_engine/recovery_cue, trip_monogatari:boss_vfx/shogun_storm_blades` | `None` | KEEP | trip_boss_skills_4a.yml · lines=28 · calls=ShogunBladeLane_Hit,VfxLineCrimson |
| `ShogunIaidoDash` | `trip_boss_skills_4a.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_SHOGUN` | `~onTimer:150` | `actionmessage,skill,sound` | `none` | `None` | KEEP | trip_boss_skills_4a.yml · lines=4 · calls=ShogunIaidoDash_Locked |
| `ShogunIaidoDash_Hit` | `trip_boss_skills_4a.yml` | `PROJECTILE_HELPER` | `SKILL:ShogunIaidoDash_Locked` | `sub-skill` | `dmg=20` | `1 MM fx` | `STRUCT_GRP_2 (8 entries)` | KEEP (distinct dmg/throw params) | trip_boss_skills_4a.yml · lines=2 |
| `ShogunIaidoDash_Locked` | `trip_boss_skills_4a.yml` | `HELPER` | `SKILL:ShogunIaidoDash` | `sub-skill` | `projectile` | `2 MM fx` | `None` | KEEP | trip_boss_skills_4a.yml · lines=6 · calls=ShogunIaidoDash_Hit,VfxLineGold |
| `ShogunParryCounter` | `trip_boss_skills_4a.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_SHOGUN` | `~onTimer:220` | `dmg=18` | `trip_monogatari:vfx/master_samurai/cast_signature` | `None` | KEEP | trip_boss_skills_4a.yml · lines=13 |
| `SylvanaiaDeathRitual` | `trip_boss_skills_4d.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_WITCH_SYLVANAIA` | `~onTimer:220` | `dmg=15` | `trip_monogatari:boss_engine/recovery_cue, trip_monogatari:vfx/witch_sylvanaia/cast_signature` | `None` | KEEP | trip_boss_skills_4d.yml · lines=18 |
| `TremorAtomicBreath` | `trip_boss_skills_4b.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_TREMORZILLA` | `~onTimer:180` | `actionmessage,command,skill` | `trip_monogatari:boss_vfx/heaven_beam_charge, trip_monogatari:vfx/tremorzilla/breath_core_charge` | `None` | KEEP | trip_boss_skills_4b.yml · lines=7 · calls=TremorAtomicBreath_Locked |
| `TremorAtomicBreath_Hit` | `trip_boss_skills_4b.yml` | `PROJECTILE_HELPER` | `SKILL:TremorAtomicBreath_Locked` | `sub-skill` | `dmg=28` | `1 MM fx` | `STRUCT_GRP_2 (8 entries)` | KEEP (distinct dmg/throw params) | trip_boss_skills_4b.yml · lines=2 |
| `TremorAtomicBreath_Locked` | `trip_boss_skills_4b.yml` | `HELPER` | `SKILL:TremorAtomicBreath` | `sub-skill` | `projectile` | `trip_monogatari:boss_engine/recovery_cue` | `None` | KEEP | trip_boss_skills_4b.yml · lines=13 · calls=TremorAtomicBreath_Hit,VfxLineAtomic |
| `TremorNuclearMeltdown` | `trip_boss_skills_4b.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_TREMORZILLA` | `~onTimer:540` | `dmg=36,36` | `trip_monogatari:boss_engine/recovery_cue, trip_monogatari:boss_vfx/telegraph_ring, trip_monogatari:vfx/tremorzilla/meltdown_safe_donut` | `None` | KEEP | trip_boss_skills_4b.yml · lines=32 |
| `TremorTailQuake` | `trip_boss_skills_4b.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_TREMORZILLA` | `~onTimer:240` | `dmg=24` | `trip_monogatari:boss_engine/recovery_cue, trip_monogatari:vfx/tremorzilla/tail_cone_warn` | `None` | KEEP | trip_boss_skills_4b.yml · lines=17 |
| `TripBossDeathAnnounce` | `trip_boss_common.yml` | `PHASE_CONTROL` | `MOB:TRIP_BOSS_BLAZING_DEVIL, MOB:TRIP_BOSS_BLIGHTED_MARROW, MOB:TRIP_BOSS_FAIR_CHALLENGER (+17)` | `~onDeath` | `command,effect:particles,effect:particlesphere` | `trip_monogatari:boss_engine/cleanup_boss` | `None` | KEEP | trip_boss_common.yml · lines=6 |
| `TripPhase2Shift_blazing_devil` | `trip_boss_skills_4c.yml` | `PHASE_CONTROL` | `MOB:TRIP_BOSS_BLAZING_DEVIL` | `~onDamaged` | `command,effect:particlering,effect:particlesphere` | `trip_monogatari:boss_engine/phase_enter` | `PHASE_TEMPLATE` | REFACTOR (wired -> boss_engine/phase_enter) | trip_boss_skills_4c.yml · lines=8 |
| `TripPhase2Shift_blighted_marrow` | `trip_boss_skills_4c.yml` | `PHASE_CONTROL` | `MOB:TRIP_BOSS_BLIGHTED_MARROW` | `~onDamaged` | `command,effect:particlering,effect:particlesphere` | `trip_monogatari:boss_engine/phase_enter` | `PHASE_TEMPLATE` | REFACTOR (wired -> boss_engine/phase_enter) | trip_boss_skills_4c.yml · lines=8 |
| `TripPhase2Shift_forsaken` | `trip_boss_skills_4b.yml` | `PHASE_CONTROL` | `MOB:TRIP_BOSS_THE_FORSAKEN` | `~onDamaged` | `command,effect:particlering,effect:particlesphere` | `trip_monogatari:boss_engine/phase_enter` | `PHASE_TEMPLATE` | REFACTOR (wired -> boss_engine/phase_enter) | trip_boss_skills_4b.yml · lines=8 |
| `TripPhase2Shift_grimgar_bugbear` | `trip_boss_skills_4c.yml` | `PHASE_CONTROL` | `MOB:TRIP_BOSS_GRIMGAR` | `~onDamaged` | `command,effect:particlering,effect:particlesphere` | `trip_monogatari:boss_engine/phase_enter` | `PHASE_TEMPLATE` | REFACTOR (wired -> boss_engine/phase_enter) | trip_boss_skills_4c.yml · lines=8 |
| `TripPhase2Shift_hullbreaker` | `trip_boss_skills_4b.yml` | `PHASE_CONTROL` | `MOB:TRIP_BOSS_HULLBREAKER` | `~onDamaged` | `command,effect:particlering,effect:particlesphere` | `trip_monogatari:boss_engine/phase_enter` | `PHASE_TEMPLATE` | REFACTOR (wired -> boss_engine/phase_enter) | trip_boss_skills_4b.yml · lines=8 |
| `TripPhase2Shift_luxtructosaurus` | `trip_boss_skills_4b.yml` | `PHASE_CONTROL` | `MOB:TRIP_BOSS_LUXTRUCTOSAURUS` | `~onDamaged` | `command,effect:particlering,effect:particlesphere` | `trip_monogatari:boss_engine/phase_enter` | `PHASE_TEMPLATE` | REFACTOR (wired -> boss_engine/phase_enter) | trip_boss_skills_4b.yml · lines=8 |
| `TripPhase2Shift_master_samurai` | `trip_boss_skills_4a.yml` | `PHASE_CONTROL` | `MOB:TRIP_BOSS_SHOGUN` | `~onDamaged` | `command,effect:particlering,effect:particlesphere` | `trip_monogatari:boss_engine/phase_enter` | `PHASE_TEMPLATE` | REFACTOR (wired -> boss_engine/phase_enter) | trip_boss_skills_4a.yml · lines=8 |
| `TripPhase2Shift_mega_knight` | `trip_boss_skills_4a.yml` | `PHASE_CONTROL` | `MOB:TRIP_BOSS_MEGA_KNIGHT` | `~onDamaged` | `command,effect:particlering,effect:particlesphere` | `trip_monogatari:boss_engine/phase_enter` | `PHASE_TEMPLATE` | REFACTOR (wired -> boss_engine/phase_enter) | trip_boss_skills_4a.yml · lines=8 |
| `TripPhase2Shift_morbex_feared` | `trip_boss_skills_4c.yml` | `PHASE_CONTROL` | `MOB:TRIP_BOSS_MORBEX` | `~onDamaged` | `command,effect:particlering,effect:particlesphere` | `trip_monogatari:boss_engine/phase_enter` | `PHASE_TEMPLATE` | REFACTOR (wired -> boss_engine/phase_enter) | trip_boss_skills_4c.yml · lines=8 |
| `TripPhase2Shift_redstone_golem` | `trip_boss_skills_4a.yml` | `PHASE_CONTROL` | `MOB:TRIP_BOSS_REDSTONE_GOLEM` | `~onDamaged` | `command,effect:particlering,effect:particlesphere` | `trip_monogatari:boss_engine/phase_enter` | `PHASE_TEMPLATE` | REFACTOR (wired -> boss_engine/phase_enter) | trip_boss_skills_4a.yml · lines=8 |
| `TripPhase2Shift_the_immortal` | `trip_boss_skills_4a.yml` | `PHASE_CONTROL` | `MOB:TRIP_BOSS_THE_IMMORTAL` | `~onDamaged` | `command,effect:particlering,effect:particlesphere` | `trip_monogatari:boss_engine/phase_enter` | `PHASE_TEMPLATE` | REFACTOR (wired -> boss_engine/phase_enter) | trip_boss_skills_4a.yml · lines=8 |
| `TripPhase2Shift_tremorzilla` | `trip_boss_skills_4b.yml` | `PHASE_CONTROL` | `MOB:TRIP_BOSS_TREMORZILLA` | `~onDamaged` | `command,effect:particlering,effect:particlesphere` | `trip_monogatari:boss_engine/phase_enter` | `PHASE_TEMPLATE` | REFACTOR (wired -> boss_engine/phase_enter) | trip_boss_skills_4b.yml · lines=8 |
| `TripPhase2Shift_void_worm` | `trip_boss_skills_4b.yml` | `PHASE_CONTROL` | `MOB:TRIP_BOSS_VOID_WORM` | `~onDamaged` | `command,effect:particlering,effect:particlesphere` | `trip_monogatari:boss_engine/phase_enter` | `PHASE_TEMPLATE` | REFACTOR (wired -> boss_engine/phase_enter) | trip_boss_skills_4b.yml · lines=8 |
| `TripPhase2Shift_warped_mosco` | `trip_boss_skills_4b.yml` | `PHASE_CONTROL` | `MOB:TRIP_BOSS_WARPED_MOSCO` | `~onDamaged` | `command,effect:particlering,effect:particlesphere` | `trip_monogatari:boss_engine/phase_enter` | `PHASE_TEMPLATE` | REFACTOR (wired -> boss_engine/phase_enter) | trip_boss_skills_4b.yml · lines=8 |
| `TripPhase3Enrage_blazing_devil` | `trip_boss_skills_4c.yml` | `PHASE_CONTROL` | `MOB:TRIP_BOSS_BLAZING_DEVIL` | `~onDamaged` | `command,effect:particlering,effect:particlesphere` | `trip_monogatari:boss_engine/phase_enter` | `PHASE_TEMPLATE` | REFACTOR (wired -> boss_engine/phase_enter) | trip_boss_skills_4c.yml · lines=9 |
| `TripPhase3Enrage_blighted_marrow` | `trip_boss_skills_4c.yml` | `PHASE_CONTROL` | `MOB:TRIP_BOSS_BLIGHTED_MARROW` | `~onDamaged` | `command,effect:particlering,effect:particlesphere` | `trip_monogatari:boss_engine/phase_enter` | `PHASE_TEMPLATE` | REFACTOR (wired -> boss_engine/phase_enter) | trip_boss_skills_4c.yml · lines=9 |
| `TripPhase3Enrage_forsaken` | `trip_boss_skills_4b.yml` | `PHASE_CONTROL` | `MOB:TRIP_BOSS_THE_FORSAKEN` | `~onDamaged` | `command,effect:particlering,effect:particlesphere` | `trip_monogatari:boss_engine/phase_enter` | `PHASE_TEMPLATE` | REFACTOR (wired -> boss_engine/phase_enter) | trip_boss_skills_4b.yml · lines=9 |
| `TripPhase3Enrage_grimgar_bugbear` | `trip_boss_skills_4c.yml` | `PHASE_CONTROL` | `MOB:TRIP_BOSS_GRIMGAR` | `~onDamaged` | `command,effect:particlering,effect:particlesphere` | `trip_monogatari:boss_engine/phase_enter` | `PHASE_TEMPLATE` | REFACTOR (wired -> boss_engine/phase_enter) | trip_boss_skills_4c.yml · lines=9 |
| `TripPhase3Enrage_hullbreaker` | `trip_boss_skills_4b.yml` | `PHASE_CONTROL` | `MOB:TRIP_BOSS_HULLBREAKER` | `~onDamaged` | `command,effect:particlering,effect:particlesphere` | `trip_monogatari:boss_engine/phase_enter` | `PHASE_TEMPLATE` | REFACTOR (wired -> boss_engine/phase_enter) | trip_boss_skills_4b.yml · lines=9 |
| `TripPhase3Enrage_luxtructosaurus` | `trip_boss_skills_4b.yml` | `PHASE_CONTROL` | `MOB:TRIP_BOSS_LUXTRUCTOSAURUS` | `~onDamaged` | `command,effect:particlering,effect:particlesphere` | `trip_monogatari:boss_engine/phase_enter` | `PHASE_TEMPLATE` | REFACTOR (wired -> boss_engine/phase_enter) | trip_boss_skills_4b.yml · lines=9 |
| `TripPhase3Enrage_master_samurai` | `trip_boss_skills_4a.yml` | `PHASE_CONTROL` | `MOB:TRIP_BOSS_SHOGUN` | `~onDamaged` | `command,effect:particlering,effect:particlesphere` | `trip_monogatari:boss_engine/phase_enter` | `PHASE_TEMPLATE` | REFACTOR (wired -> boss_engine/phase_enter) | trip_boss_skills_4a.yml · lines=9 |
| `TripPhase3Enrage_mega_knight` | `trip_boss_skills_4a.yml` | `PHASE_CONTROL` | `MOB:TRIP_BOSS_MEGA_KNIGHT` | `~onDamaged` | `command,effect:particlering,effect:particlesphere` | `trip_monogatari:boss_engine/phase_enter` | `PHASE_TEMPLATE` | REFACTOR (wired -> boss_engine/phase_enter) | trip_boss_skills_4a.yml · lines=9 |
| `TripPhase3Enrage_morbex_feared` | `trip_boss_skills_4c.yml` | `PHASE_CONTROL` | `MOB:TRIP_BOSS_MORBEX` | `~onDamaged` | `command,effect:particlering,effect:particlesphere` | `trip_monogatari:boss_engine/phase_enter` | `PHASE_TEMPLATE` | REFACTOR (wired -> boss_engine/phase_enter) | trip_boss_skills_4c.yml · lines=9 |
| `TripPhase3Enrage_redstone_golem` | `trip_boss_skills_4a.yml` | `PHASE_CONTROL` | `MOB:TRIP_BOSS_REDSTONE_GOLEM` | `~onDamaged` | `command,effect:particlering,effect:particlesphere` | `trip_monogatari:boss_engine/phase_enter` | `PHASE_TEMPLATE` | REFACTOR (wired -> boss_engine/phase_enter) | trip_boss_skills_4a.yml · lines=9 |
| `TripPhase3Enrage_the_immortal` | `trip_boss_skills_4a.yml` | `PHASE_CONTROL` | `MOB:TRIP_BOSS_THE_IMMORTAL` | `~onDamaged` | `command,effect:particlering,effect:particlesphere` | `trip_monogatari:boss_engine/phase_enter` | `PHASE_TEMPLATE` | REFACTOR (wired -> boss_engine/phase_enter) | trip_boss_skills_4a.yml · lines=9 |
| `TripPhase3Enrage_tremorzilla` | `trip_boss_skills_4b.yml` | `PHASE_CONTROL` | `MOB:TRIP_BOSS_TREMORZILLA` | `~onDamaged` | `command,effect:particlering,effect:particlesphere` | `trip_monogatari:boss_engine/phase_enter` | `PHASE_TEMPLATE` | REFACTOR (wired -> boss_engine/phase_enter) | trip_boss_skills_4b.yml · lines=9 |
| `TripPhase3Enrage_void_worm` | `trip_boss_skills_4b.yml` | `PHASE_CONTROL` | `MOB:TRIP_BOSS_VOID_WORM` | `~onDamaged` | `command,effect:particlering,effect:particlesphere` | `trip_monogatari:boss_engine/phase_enter` | `PHASE_TEMPLATE` | REFACTOR (wired -> boss_engine/phase_enter) | trip_boss_skills_4b.yml · lines=9 |
| `TripPhase3Enrage_warped_mosco` | `trip_boss_skills_4b.yml` | `PHASE_CONTROL` | `MOB:TRIP_BOSS_WARPED_MOSCO` | `~onDamaged` | `command,effect:particlering,effect:particlesphere` | `trip_monogatari:boss_engine/phase_enter` | `PHASE_TEMPLATE` | REFACTOR (wired -> boss_engine/phase_enter) | trip_boss_skills_4b.yml · lines=9 |
| `VfxLineAmber` | `trip_boss_skills_4d.yml` | `VFX_HELPER` | `SKILL:GrimgarEarthquakeSmash_Locked, SKILL:MegaIronCharge_Locked` | `sub-skill` | `effect:particles` | `1 MM fx` | `None` | KEEP (compatible MM onTick; DP mirror in vfx/shared) | trip_boss_skills_4d.yml · lines=1 |
| `VfxLineAtomic` | `trip_boss_skills_4d.yml` | `VFX_HELPER` | `SKILL:TremorAtomicBreath_Locked` | `sub-skill` | `effect:particles` | `2 MM fx` | `STRUCT_GRP_4 (7 entries)` | KEEP (compatible MM onTick; DP mirror in vfx/shared) | trip_boss_skills_4d.yml · lines=2 |
| `VfxLineCrimson` | `trip_boss_skills_4d.yml` | `VFX_HELPER` | `SKILL:ShogunCrimsonStorm` | `sub-skill` | `effect:particles` | `2 MM fx` | `STRUCT_GRP_4 (7 entries)` | KEEP (compatible MM onTick; DP mirror in vfx/shared) | trip_boss_skills_4d.yml · lines=2 |
| `VfxLineElectric` | `trip_boss_skills_4d.yml` | `VFX_HELPER` | `SKILL:MagnetronPolarityBeam_Locked` | `sub-skill` | `effect:particles` | `2 MM fx` | `STRUCT_GRP_4 (7 entries)` | KEEP (compatible MM onTick; DP mirror in vfx/shared) | trip_boss_skills_4d.yml · lines=2 |
| `VfxLineFlame` | `trip_boss_skills_4d.yml` | `VFX_HELPER` | `SKILL:DevilHellfireTrident_Locked, SKILL:LuxVolcanicEruption` | `sub-skill` | `effect:particles` | `2 MM fx` | `None` | KEEP (compatible MM onTick; DP mirror in vfx/shared) | trip_boss_skills_4d.yml · lines=2 |
| `VfxLineGold` | `trip_boss_skills_4d.yml` | `VFX_HELPER` | `SKILL:GuardPhalanxWall_Locked, SKILL:GuardSpearThrust_Locked, SKILL:ShogunIaidoDash_Locked` | `sub-skill` | `effect:particles` | `2 MM fx` | `STRUCT_GRP_4 (7 entries)` | KEEP (compatible MM onTick; DP mirror in vfx/shared) | trip_boss_skills_4d.yml · lines=2 |
| `VfxLineIce` | `trip_boss_skills_4d.yml` | `VFX_HELPER` | `SKILL:ChallengerJudgmentThrust_Locked` | `sub-skill` | `effect:particles` | `2 MM fx` | `STRUCT_GRP_4 (7 entries)` | KEEP (compatible MM onTick; DP mirror in vfx/shared) | trip_boss_skills_4d.yml · lines=2 |
| `VfxLineOcean` | `trip_boss_skills_4d.yml` | `VFX_HELPER` | `SKILL:HullbreakerAbyssalLunge_Locked` | `sub-skill` | `effect:particles` | `2 MM fx` | `STRUCT_GRP_4 (7 entries)` | KEEP (compatible MM onTick; DP mirror in vfx/shared) | trip_boss_skills_4d.yml · lines=2 |
| `VfxLineVoid` | `trip_boss_skills_4d.yml` | `VFX_HELPER` | `SKILL:FarseerPsychicBeam_Locked, SKILL:MorbexDreadBarrage_Locked, SKILL:VoidWormBeam_Locked (+1)` | `sub-skill` | `effect:particles` | `2 MM fx` | `STRUCT_GRP_4 (7 entries)` | KEEP (compatible MM onTick; DP mirror in vfx/shared) | trip_boss_skills_4d.yml · lines=2 |
| `VoidWormBeam` | `trip_boss_skills_4b.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_VOID_WORM` | `~onTimer:170` | `actionmessage,skill,sound` | `none` | `None` | KEEP | trip_boss_skills_4b.yml · lines=4 · calls=VoidWormBeam_Locked |
| `VoidWormBeam_Hit` | `trip_boss_skills_4b.yml` | `PROJECTILE_HELPER` | `SKILL:VoidWormBeam_Locked` | `sub-skill` | `dmg=26` | `1 MM fx` | `STRUCT_GRP_2 (8 entries)` | KEEP (distinct dmg/throw params) | trip_boss_skills_4b.yml · lines=2 |
| `VoidWormBeam_Locked` | `trip_boss_skills_4b.yml` | `HELPER` | `SKILL:VoidWormBeam` | `sub-skill` | `projectile` | `2 MM fx` | `None` | KEEP | trip_boss_skills_4b.yml · lines=5 · calls=VfxLineVoid,VoidWormBeam_Hit |
| `VoidWormCoilCrush` | `trip_boss_skills_4b.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_VOID_WORM` | `~onTimer:230` | `dmg=24` | `trip_monogatari:boss_engine/recovery_cue, trip_monogatari:vfx/void_worm/cast_signature` | `None` | KEEP | trip_boss_skills_4b.yml · lines=16 |
| `VoidWormRiftCollapse` | `trip_boss_skills_4b.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_VOID_WORM` | `~onTimer:500` | `dmg=34` | `trip_monogatari:boss_engine/recovery_cue, trip_monogatari:boss_vfx/void_rift_shards` | `None` | KEEP | trip_boss_skills_4b.yml · lines=22 |
| `WitchCovenRitual` | `trip_boss_skills_4d.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_WITCH_KAIDAIA` | `~onTimer:220` | `dmg=15; projectile` | `trip_monogatari:boss_engine/recovery_cue, trip_monogatari:vfx/witch_kaidaia/cast_signature` | `None` | KEEP | trip_boss_skills_4d.yml · lines=23 · calls=VfxLineVoid,WitchPentagram_Hit |
| `WitchHexPotion` | `trip_boss_skills_4d.yml` | `VISIBLE_MOVE` | `MOB:TRIP_BOSS_WITCH_KAIDAIA` | `~onTimer:130` | `actionmessage,skill,sound` | `none` | `None` | KEEP | trip_boss_skills_4d.yml · lines=4 · calls=WitchHexPotion_Locked |
| `WitchHexPotion_Locked` | `trip_boss_skills_4d.yml` | `HELPER` | `SKILL:MalificaiaBloodHex, SKILL:WitchHexPotion` | `sub-skill` | `dmg=13` | `trip_monogatari:boss_vfx/witch_potion_drop` | `None` | KEEP | trip_boss_skills_4d.yml · lines=9 |
| `WitchPentagram_Hit` | `trip_boss_skills_4d.yml` | `PROJECTILE_HELPER` | `SKILL:WitchCovenRitual` | `sub-skill` | `dmg=8` | `1 MM fx` | `STRUCT_GRP_2 (8 entries)` | KEEP (distinct dmg/throw params) | trip_boss_skills_4d.yml · lines=2 |
| `WitchSisterVengeance` | `trip_boss_skills_4d.yml` | `SIGNATURE_MECHANIC` | `MOB:TRIP_BOSS_WITCH_KAIDAIA, MOB:TRIP_BOSS_WITCH_MALIFICAIA, MOB:TRIP_BOSS_WITCH_SYLVANAIA` | `~onDeath` | `actionmessage,command,effect:particles` | `trip_monogatari:vfx/witch_kaidaia/phase_2` | `None` | KEEP | trip_boss_skills_4d.yml · lines=10 |
| `WitchSummonSisters` | `trip_boss_common.yml` | `PHASE_CONTROL` | `MOB:TRIP_BOSS_WITCH_KAIDAIA` | `~onSpawn` | `summon=TRIP_BOSS_WITCH_MALIFICAIA,TRIP_BOSS_WITCH_SYLVANAIA` | `4 MM fx` | `None` | KEEP | trip_boss_common.yml · lines=11 |

## 5. Acceptance Checklist

- [x] Toàn bộ 5 file YAML trong `plugin-config/MythicMobs/Skills/` được kiểm tra tự động.
- [x] 147/147 entries có classification (`0` `UNKNOWN`, `0` unreferenced).
- [x] Call graph helper hoàn chỉnh (không xóa helper nào còn caller).
- [x] Toàn bộ visible moves được ánh xạ & bảo toàn.
- [x] Duplicate có bằng chứng YAML cụ thể; phân biệt rõ structural duplicate vs mechanic overlap.
- [x] Toàn bộ signature mechanics của 20 Boss được bảo toàn.
