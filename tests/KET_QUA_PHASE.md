# Kết quả test nhanh V4 · Paper 26.3 build 220

Paper chạy Core trên sân phẳng riêng có gói loot thử. Tài khoản test kết nối qua giao thức Minecraft, Survival, Sức mạnh II và Kháng cự V. Gọi boss theo nhóm bằng lệnh, tắt AI vanilla, đặt máu 45% rồi 25% cho nhóm ba pha và gọi core_1s. Đọc cả tag và điểm pha. Hạ máu còn 2 rồi dùng damage player_attack by test. Log ghi đủ 22 lần hạ và không còn thực thể boss.

GameTest riêng kích hoạt 55 chiêu chính và CovenStar. Kiểm tra chu kỳ ra chiêu và hồi phục, chiêu gọi chị em kiểm tra theo đoạn mở màn. Chưa đánh giá AI tự chọn chiêu, hình ảnh client, sát thương thực lên người chơi hay đường tới sân tự nhiên.

| Boss | Pha đã xác nhận sau pha đầu | Chiêu qua GameTest |
|---|---|---|
| `blazing_devil` | 2, 3 | DevilHellfireTrident, DevilInfernoDive, DevilBrimstoneNova |
| `blighted_marrow` | 2, 3 | MarrowPlagueNova, MarrowBlightCleave, MarrowPestilenceStorm |
| `fair_challenger` | 2 | ChallengerRoyalCleave, ChallengerJudgmentThrust |
| `farseer` | 2 | FarseerPsychicBeam, FarseerMindShatter |
| `forsaken` | 2, 3 | ForsakenSonicScreech, ForsakenShadowPounce, ForsakenAbyssalDarkness |
| `grimgar_bugbear` | 2, 3 | GrimgarEarthquakeSmash, GrimgarFrenzyCleave, GrimgarWarlordRampage |
| `hullbreaker` | 2, 3 | HullbreakerAbyssalLunge, HullbreakerMaelstrom, HullbreakerDepthCrush |
| `luxtructosaurus` | 2, 3 | LuxVolcanicEruption, LuxMeteorStomp, LuxExtinctionCataclysm |
| `magnetron` | 2 | MagnetronMagneticPull, MagnetronPolarityBeam |
| `master_samurai` | 2, 3 | ShogunIaidoDash, ShogunParryCounter, ShogunCrimsonStorm |
| `mega_knight` | 2, 3 | MegaLeapSlam, MegaIronCharge, MegaQuakeCombo |
| `mimic` | 2 | MimicTongueLash, MimicLeapingChomp |
| `morbex_feared` | 2, 3 | MorbexDreadBarrage, MorbexVoidRitual, MorbexSoulHarvest |
| `redstone_golem` | 2, 3 | RedstoneSlam, RedstoneMineField, RedstoneOverload |
| `royal_guard` | 2 | GuardSpearThrust, GuardPhalanxWall |
| `the_immortal` | 2, 3 | ImmortalBurrowAmbush, ImmortalSoulBite, ImmortalUndyingSurge |
| `tremorzilla` | 2, 3 | TremorAtomicBreath, TremorTailQuake, TremorNuclearMeltdown |
| `void_worm` | 2, 3 | VoidWormBeam, VoidWormCoilCrush, VoidWormRiftCollapse |
| `warped_mosco` | 2, 3 | MoscoPounceSlam, MoscoHemolymphSpray, MoscoBloodFrenzy |
| `witch_kaidaia` | 2 | WitchSummonSisters, CovenStar |
| `witch_malificaia` | 2 | WitchHexPotion |
| `witch_sylvanaia` | 2 | WitchCovenRitual |

## Kiểm tra AI và thưởng khi trở lại sân · Paper 26.3 build 220

QACombat kết nối qua giao thức Minecraft vào máy chủ nội bộ, Core và gói thử thay loot bên ngoài. Sân đá 31 × 31 ở Y=249. Chạy Survival có Strength II và Resistance V. Gọi từng boss cách 4 khối, giữ AI hoạt động. Định kỳ đưa người chơi về tâm sân. Đặt máu 45% rồi 25%, chờ bộ đếm tự chuyển pha. Hạ còn 2 HP rồi dùng damage 100 player_attack by QACombat. Bay lên 60 khối bằng lệnh ở Creative rồi về Survival. Đếm cúp bằng clear với số lượng 0, kiểm tra XpTotal, lõi và marker trước và sau khi trở lại.

- [x] B01 Mimic giữ 220 HP trước khi chỉnh máu. 99 và 55 HP đều ghi nhận pha 2. AI chọn Tongue Lash và Leaping Chomp (v4.mode 1 và 4), có hồi phục (3). Cúp 1 → 2 → 2, XP 940 → 1640 → 1640. Không còn lõi hay marker. Ngoài 450 XP của Mimic, thành tựu arsenal/a_first_weapon lúc 17:25:02 cấp thêm 250 XP.
- Lượt đầu ở chunk chưa tải không tính là sân đá. Paper báo không đặt được sàn, boss rơi xuống Y=242,46 và tài khoản bị ngắt do lơ lửng. Lượt đó đã nhận một cúp và 940 XP gồm 450 cơ bản, 160 từ a_first_artifact, 180 từ b_mimic và 150 từ ch6_first_eye. Đã kiểm tra thời điểm thành tựu trong dữ liệu người chơi và mức thưởng của ZIP.
- [x] B16 Blazing Devil giữ 920 HP, ghi nhận pha 2 ở 414 và pha 3 ở 230. AI chọn Hellfire Trident (1), Inferno Dive (4), Brimstone Nova (2), có hồi phục (3). Cúp 0 → 1 → 1, XP 1640 → 3080 → 3080. Hai thành tựu a_tier3_weapon và b_blazing_devil cấp 450 và 540 XP lúc 17:27:03, cộng với 450 XP của boss. Không còn lõi hay marker.
- Trong log, Test failed sau khi đếm cúp nghĩa là điều kiện tồn tại marker không thỏa, đúng như mong đợi. Pha đầu chưa có điểm tm.boss_phase. Xác nhận chọn chiêu bằng v4.mode và v4.prev, chưa đo sát thương từng đòn. Rời sân theo chiều cao không kiểm tra dỡ chunk hay hồi tự nhiên.
