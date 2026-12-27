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

## AI tự chọn chiêu trên Paper · QARaid

18 trận, 20 boss do ba phù thủy cùng sân. Giữ AI, dùng client giao thức ở Survival có hiệu ứng bảo vệ. Sàn đá 31 × 31, trần máu Paper 1024. Lệnh gọi boss cách 4 khối. Lấy máu thực khi gọi làm mốc, đặt 45% và 25%, lấy mẫu v4.mode, v4.prev và tm.boss_phase. Đặt 2 HP rồi gây sát thương player_attack. Đếm cúp và XP, chuyển Creative lên cao 60 khối rồi về Survival kiểm tra lại. Chỉ dọn túi tài khoản thử sau khi đo xong. Với Grimgar, công cụ đọc log bị ngắt ở ký tự UTF-8, tiếp tục trên cùng boss ở 306 HP.

Cả 18 trận có đúng một cúp mỗi trận, kể cả trận ba chị em. Khi quay lại, số cúp và XP không đổi, không còn lõi và marker. Hai dòng Test failed sau đếm cúp là hai phép kiểm tra sự tồn tại của lõi và marker. Cột XP thành tựu tính theo dữ liệu người chơi và giá trị rewards.experience trong ZIP.

| Boss | XP trước | Sau hạ | Trở lại | XP thành tựu | XP còn lại |
|---|---:|---:|---:|---:|---:|
| blighted_marrow | 0 | 1780 | 1780 | 1330 | 450 |
| fair_challenger | 1780 | 2490 | 2490 | 260 | 450 |
| farseer | 2490 | 3700 | 3700 | 760 | 450 |
| forsaken | 3700 | 5000 | 5000 | 850 | 450 |
| grimgar_bugbear | 5000 | 5830 | 5830 | 380 | 450 |
| hullbreaker | 5830 | 9030 | 9030 | 2750 | 450 |
| luxtructosaurus | 9030 | 11080 | 11080 | 1600 | 450 |
| magnetron | 11080 | 11890 | 11890 | 360 | 450 |
| master_samurai | 11890 | 12990 | 12990 | 650 | 450 |
| mega_knight | 12990 | 13820 | 13820 | 380 | 450 |
| morbex_feared | 13820 | 14730 | 14730 | 460 | 450 |
| redstone_golem | 14730 | 15660 | 15660 | 480 | 450 |
| royal_guard | 15660 | 16330 | 16330 | 220 | 450 |
| the_immortal | 16330 | 17140 | 17140 | 360 | 450 |
| tremorzilla | 17140 | 18970 | 18970 | 1380 | 450 |
| void_worm | 18970 | 20620 | 20620 | 1200 | 450 |
| warped_mosco | 20620 | 23870 | 23870 | 2800 | 450 |
| witch_kaidaia | 23870 | 24640 | 24640 | 320 | 450 |

- [x] Pha 2 ghi nhận ở cả 20 boss, pha 3 ở 14 boss. Không tính giá trị trống khi mới gọi là điểm pha 1.
- [x] Ghi nhận cả ba phù thủy, mỗi chị em có v4.mode 1, tương ứng Coven Star, Hex Potion và Coven Ritual. Chỉ gọi Kaidaia. Hai chị em còn lại xuất hiện trong trận.
- [x] Lượt bổ sung ghi nhận Shogun lướt lúc 17:44:08 khi dịch người chơi cách khoảng 5 khối, Mega Knight chọn Quake Combo lúc 17:45:13 ở 170 HP, Redstone Golem chọn Slam lúc 17:45:55 khi đứng gần. Shogun dùng mã riêng 1 chém, 2 lướt, 3 đỡ, 4 bão, 5 nghỉ. Sau khi ghi nhận lướt đã đưa cả boss và người chơi về sân. Tài khoản bị ngắt do lơ lửng sau đòn kết liễu và đã vào lại. Không đưa ba lượt bổ sung vào bảng thưởng trên.
- [x] Gộp hai trận QACombat trước và loạt này, đã quan sát lựa chọn chiêu của cả 22 boss. Đối chiếu v4.mode với các hàm begin của từng boss và v4/active của Shogun. Trạng thái chọn chiêu không chứng minh chiêu đã trúng hay gây đúng sát thương.
- [ ] Chưa xác nhận toàn bộ hiệu ứng bằng mắt, sát thương khi không có Resistance, chia thưởng tổ đội hay việc dỡ và tải lại chunk trong khi đánh.

## Mimic · hai người và dỡ chunk · Paper 26.3 build 220

Hai client giao thức, Survival khi đánh, damage player_attack luân phiên. Sân đá Y=250. Để dỡ chunk, chuyển cả hai sang Creative và đưa về 8 200 8. Chờ cả hai lệnh execute if loaded tại 307 250 308 và 301 250 302 cùng hai phép tìm lõi và marker đều thất bại. Đưa về sân và trả lại Survival. Ghi nhận ba lần dỡ thành công.

- [x] UID 140 giữ đúng một lõi và marker cùng mã. Máu 186,304 → 251,4996 khi trần từ 220 lên 297 cho hai người, giữ nguyên tỷ lệ. Lượt sát thương đầu còn 41,974514 HP nên phải đánh thêm. QARaid kết liễu.
- [x] QARaid từ 0 lên 1 cúp, XP 25990 → 27530 (450 cơ bản và 1090 thành tựu). QACombat từ 2 lên 3 cúp, XP 3080 → 3840 (450 cơ bản, 160 thành tựu, 150 thưởng tổ đội). Sau dỡ và tải lại không có lõi, marker, cúp hay XP mới.
- [x] UID 141 ở mức 297 HP. Lệnh kill lần đầu bị chặn ở 149 HP. Trước dỡ, sau tải và sau thêm 6 giây đều 149/297, tm.boss_scaled_n và tm.boss_peak cùng bằng 2. Lần kill tiếp theo Core ghi Boss removed without reward. Không có cúp hay XP mới.
- [ ] Rủi ro nhận thưởng khi đứng gần. Chỉ QARaid đánh. QACombat ở 317 250 317 vẫn từ 3 lên 4 cúp, XP 3840 → 4290. Khi đứng trên bục cao hơn sân 54 khối, QACombat giữ 4 cúp và 4290 XP. QARaid mỗi trận nhận 1 cúp và 450 XP. Bục thử đã được dọn.
- 20/20 hàm boss_system/drops trong ZIP cấp loot cho Survival trong 48 khối. Đây là phần thưởng cơ bản tách khỏi thưởng đóng góp. Chỉ kiểm chứng tình huống đứng gần trên Mimic. Chưa thay đổi quy tắc vì có thể ảnh hưởng người chơi hỗ trợ. Nếu giới hạn thưởng, cần kiểm tra cả sát thương, hồi máu và đỡ đòn.
