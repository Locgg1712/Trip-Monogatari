# TRIP MONOGATARI — BOSS & COMBAT REDESIGN V3

**Trạng thái:** `IMPLEMENTED` *(Wave 1 — `APPROVED`, chưa `TESTED` live trên Paper 26.3 / JDK 25)*
**Nền tảng:** Paper 26.3 · Vanilla client · Zero-Shader · `MythicMobs 5.14 (Free)` + `BetterModel 3.8` + `TripMonogatariCore`
**Phạm vi:** Sửa các vấn đề gameplay đã nêu trong phần nhận xét: nhịp boss đồng nhất, chiêu lớn khó né, HP boss thấp, Nguyên Tố lấn át vũ khí, giai đoạn giữa rỗng, solo, farm boss, thế giới thiếu sức sống.
**Không đổi:** tên boss, `Mob ID`, tên skill trong `plugin-config/MythicMobs/Skills/*.yml`, 20 Boss Encounter / 22 Mob / 22 model, bảng 24 phần thưởng, triết lý 4 nhánh không khóa chéo.

> Tất cả con số dưới đây là **điểm xuất phát để playtest**, không phải số chốt. Chỗ nào ghi `[KIỂM CHỨNG]` nghĩa là chưa chắc MythicMobs Free 5.14 hỗ trợ mechanic đó. Khi đó dùng phương án dự phòng: viết logic trong `TripMonogatariCore`.

---

## 1. Chẩn đoán → giải pháp (tra nhanh)

| # | Vấn đề | Giải pháp | Mục |
|---|---|---|---|
| 1 | Boss nào cũng "2 skill luân phiên + vòng đỏ" | Mỗi boss có **1 cơ chế chữ ký** + archetype nhịp riêng | 2.4, 2.5, 4 |
| 2 | AoE lớn (13–16 block) telegraph 1,4 s không thoát được | Telegraph tính theo bán kính + **vùng an toàn bắt buộc** (donut / hành lang / vật cản) | 2.1 |
| 3 | Đánh xong ultimate người chơi không có cửa phản công | **Recovery window** sau chiêu lớn | 2.2 |
| 4 | Burst giết boss qua phase, cơ chế không kịp xuất hiện | **Phase Gate** (HP floor + chuyển phase có nhiệm vụ) | 2.3 |
| 5 | HP mini-boss thấp, hạ trong vài chục giây | Đặt **TTK mục tiêu**, suy ra HP | 2.6 |
| 6 | Kỹ năng Nguyên Tố lấn át vũ khí | **Ngân sách damage** + hệ số boss | 6 |
| 7 | Nguyên Tố ngẫu nhiên gây ức chế | Thức tỉnh **3 ứng viên, chọn 1** | 6.3 |
| 8 | Giai đoạn giữa (T2–T3) không thấy mạnh lên | **Rank Bàn Tế** (trophy dư thành sức mạnh có trần) | 7.1 |
| 9 | Farm boss vô hạn (triệu hồi chế được, trophy 100%, 450 EXP) | **Fatigue** theo người chơi + cooldown bàn tế | 7.2 |
| 10 | World boss thiên về nhóm, solo khó | Bảng **party size khuyến nghị** + chỉnh hệ số solo | 5 |
| 11 | Lifestyle/Exploration thiếu khoảnh khắc đáng nhớ | Module **thế giới sống** nhẹ | 8 |
| 12 | Curios mở trần, ID asset sai tên, doc lệch nhau | Danh sách việc kỹ thuật | 9 |

---

## 2. Luật chung mới (áp dụng cho mọi boss)

### 2.1. Telegraph theo bán kính + vùng an toàn

Công thức tham khảo (tốc độ chạy `v ≈ 5,6 block/s`, phản xạ `0,35 s`, hệ số `k = 0,6` vì người chơi đa số không đứng sát tâm):

`Telegraph ≥ 0,35 + k × (R − 2) / 5,6`

| Bán kính AoE `R` | Telegraph tối thiểu | Điều kiện kèm theo |
|---|---|---|
| ≤ 6 | 0,8 s | Không cần |
| 7–9 | 1,1 s | Không cần |
| 10–12 | 1,4 s | Nên có hướng đòn rõ (quạt/vành) |
| 13–14 | 1,6 s | **Bắt buộc có vùng an toàn** |
| 15–16 | 1,9 s | **Bắt buộc có vùng an toàn** |

**Vùng an toàn (chọn ít nhất 1 cho mọi AoE `R ≥ 13` và mọi Ultimate):**
- **Donut (in-out):** tâm bán kính `r = 3` không sát thương (người chơi chui sát boss). Hoặc ngược lại, vành ngoài an toàn.
- **Hành lang / quạt:** vòng chia 6–8 múi, 2–3 múi an toàn, tô màu khác nhau.
- **Vật cản (cover):** trụ/đá chặn đòn theo line-of-sight (xem template `COVER`, mục 3).

**Hai pha cảnh báo cho Ultimate:** `0,5 s` vòng mờ (xem trước) → `lock` vòng đậm (không đổi hình) → nổ. Tổng không dưới mức bảng trên.

**Ràng buộc đấu trường:** đường kính arena ≥ `2R + 6`. Tremorzilla (`R = 15`) cần ≥ 36 block; Đấu Trường La Mã `51×37` đạt.

**Ngoại lệ hợp lệ:** chiêu lướt/lao hướng thẳng (Iaido, Charge, Lunge) giữ 0,8 s vì né ngang rất ngắn. Chiều rộng hành lang ≤ 3 block.

### 2.2. Recovery window (cửa sổ phản công)

- Sau mỗi chiêu lớn (`R ≥ 9`): boss đứng yên **1,2 s**, nhận `×1,15` damage.
- Sau Ultimate: **3,0 s**, nhận `×1,25` damage, animation `recover` riêng trong BetterModel (boss thở/lảo đảo, rõ ràng).
- Cửa sổ chỉ hiện khi boss thực sự thi triển xong (không hiện nếu bị ngắt).
- Mục đích: người chơi **được thưởng khi né**, không chỉ "chịu đòn rồi đánh trao đổi".

### 2.3. Phase Gate (chặn burst qua phase)

- Tại ngưỡng `65 %`, `45 %`, `35 %`: HP boss bị **kẹp (floor)** đến khi chuyển phase xong. Damage vượt ngưỡng không làm boss tụt qua mốc.
- Chuyển phase có **nhiệm vụ nhỏ** (xem cơ chế từng boss) hoặc ít nhất `2,5 s` bất tử kèm animation `phase`.
- Ngưỡng giữ theo `STATUS.md` (B4): Phase 2 `< 65 %`, Ultimate mở `< 45 %`, Phase 3 `< 35 %`.
- Triển khai: `TripMonogatariCore` xử lý `EntityDamageEvent` trên entity có tag `TRIP_BOSS` (cách chắc chắn nhất; MythicMobs Free không đảm bảo clamp HP). `[KIỂM CHỨNG]` nếu muốn dùng thuần Mythic.
- Mini-boss: chỉ cần Phase Gate ở `50 %` (họ chỉ có 1–2 phase).

### 2.4. Cơ chế chữ ký bắt buộc

Mỗi boss phải có **đúng 1 cơ chế mà boss khác không có**, thỏa cả 3 điều:
1. Người chơi **nhìn thấy** (model/particle/BossBar/ActionBar).
2. Có **hành động đúng** để đáp lại (không chỉ "chạy ra khỏi vòng").
3. Làm sai chỉ bị **phạt vừa phải**, làm đúng được **thưởng rõ** (recovery dài hơn, boss mất giáp, stagger, v.v.).

Boss không đạt cả 3 điều thì **chưa được tính là hoàn thành** ở bước thiết kế.

### 2.5. Archetype nhịp (để các boss chơi khác nhau)

| Archetype | Nhịp | Cách phá nhịp đơn điệu | Boss |
|---|---|---|---|
| **Duelist** | Nhanh, ít AoE, nhiều lướt/phản đòn | Cửa sổ parry, đọc hướng | Fair Challenger, Shogun, Forsaken |
| **Bruiser** | Chậm, nặng, recovery dài | Dụ đòn vào vật cản | Royal Guard, Mega Knight, Grimgar, Redstone Golem |
| **Caster** | Tầm xa, nhiều projectile/ritual | Che chắn, ưu tiên mục tiêu phụ | Farseer, Morbex, Witch Sisters, Magnetron |
| **Beast** | Lao/vồ/cắn, di chuyển nhiều | Né + bám sau lưng/điểm yếu | Mimic, Immortal, Warped Mosco, Blighted Marrow |
| **Kaiju** | Rất chậm, chiêu cực lớn, thanh trạng thái | Quản lý tài nguyên/thanh nhiệt | Tremorzilla, Luxtructosaurus, Hullbreaker, Void Worm, Blazing Devil |

**Rotation theo "kịch bản" thay vì ngẫu nhiên đều:** mỗi boss có `script` 4–6 chiêu (ví dụ `A → A → B → C → recover`). Có 1 chiêu **"phá kịch bản"** (ngẫu nhiên 15 %) để người chơi không đoán hoàn toàn nhưng vẫn học được nhịp.

### 2.6. TTK mục tiêu và HP

HP hiện tại có thể giữ làm điểm tham chiếu; cần đo bằng người chơi thật. Phương pháp:

`HP đề xuất = TTK_mục_tiêu × DPS_tham_chiếu × uptime ÷ (1 − giảm_giáp)`

| Hạng | TTK mục tiêu (1 người, đồ đúng tier) | Số phase cần xuất hiện |
|---|---|---|
| Mini-Boss | 90–120 s | Cơ chế chữ ký ≥ 2 lần |
| Dungeon | 180–240 s | ≥ 3 lần cơ chế chữ ký + ≥ 1 Ultimate |
| Raid | 210–270 s | ≥ 3 lần + 1 Ultimate |
| World (khuyến nghị 3–4 người) | 300–420 s | Đủ 3 phase + ≥ 2 Ultimate |

**DPS tham chiếu (giả định, phải đo lại):** T1 ≈ 8, T2 ≈ 12, T3 ≈ 16, T4 ≈ 22, T5 ≈ 28; uptime ≈ 0,65.

**Quy trình đo (làm trước khi sửa HP):**
1. Tạo `Training Dummy` (mob miễn nhiễm, bật tag `TRIP_DUMMY`) để đo DPS thực với từng bộ đồ tier.
2. Bấm giờ 5 lần hạ từng boss với 1 người (và 4 người cho World).
3. Ghi TTK trung vị. Nếu thấp hơn mục tiêu: **ưu tiên thêm Phase Gate / phase shield / cơ chế chữ ký**, chỉ tăng HP khi vẫn thiếu. Dự kiến Mini-Boss sẽ cần tăng nhiều nhất (ước tính ×1,5–2).

---

## 3. Thư viện cơ chế (template tái sử dụng)

Mỗi template có tham số cấu hình trong `plugin-config/` hoặc `config.yml` của `TripMonogatariCore`, để không phải sửa 129 skill riêng lẻ.

| Template | Mô tả | Tham số chính | Triển khai gợi ý |
|---|---|---|---|
| `PILLAR` | Trụ/lõi trong arena, phá được | `count`, `hp`, `effect_per_alive`, `respawn` | `block_display` + hitbox mob ẩn (`Type: ARMOR_STAND`/`INTERACTION`); Mythic spawn + signal `~onDeath` |
| `WEAKPOINT` | Bộ phận lộ ra trong cửa sổ | `bone` (`hit_*`), `window`, `mult` | Bone `hit_*` BetterModel + Core nhân damage trong `window` |
| `COVER` | Vật cản chặn đòn theo LOS | `radius`, `hp`, `blocks_projectile` | Trụ ảo; Core kiểm tra `rayTrace` boss→người chơi |
| `MARK` | Đánh dấu 1 người chơi | `count`, `duration`, `swap_on` | Glowing + hologram; Core giữ UUID |
| `ZONE_ROTATE` | Chia arena thành múi, luân phiên nguy hiểm | `sectors`, `period`, `safe_count` | Particle vòng + Core tính góc người chơi |
| `ADD_LIMITED` | Đệ tử giới hạn | `max_alive`, `ttl` | MythicMobs `summon` + cleanup khi boss chết |
| `ARMOR_BREAK` | Giảm giáp tạm thời | `amount`, `duration` | Attribute modifier tạm thời có ID cố định |
| `STAGGER_WINDOW` | Boss choáng có điều kiện | `duration`, `dmg_mult`, `cooldown` | Animation `stagger` + Core nhân damage; **không** áp lên nhiều lần liên tiếp (`cooldown` ≥ 20 s) |
| `RESOURCE_BAR` | Thanh nhiệt/giận/cuồng | `max`, `gain_per_*`, `at_max` | Core giữ giá trị; hiển thị trên BossBar title |
| `PENALTY_ZONE` | Vùng sát thương tick ảo | `dmg_tick`, `tick_period` | Particle + Core tính trong vùng (không đặt block) |

**Nguyên tắc triển khai chung:**
- Logic có trạng thái (mark, thanh tài nguyên, HP floor, vật cản) → `TripMonogatariCore`. Hiệu ứng, projectile, particle, animation → MythicMobs + BetterModel.
- Mọi entity phụ có `ttl` và cleanup khi boss chết/despawn/chunk unload (giữ nguyên quy chuẩn hiện có).
- Giới hạn đồng thời: tối đa 6 entity phụ/boss; 80 particle/lần phát.

---

## 4. Thiết kế lại 20 Boss Encounter

Quy ước: **Sig** = cơ chế chữ ký. **P2/P3** = thay đổi phase. **Skill** liệt kê chỉnh sửa trên các chiêu hiện có (giữ tên và ID). Sát thương gốc giữ nguyên nếu không ghi khác.

### 4.1. Mini-Boss (6)

**1. Mimic** (Beast · T1)
- **Sig:** *Kẹt Nắp.* Nếu `MimicLeapingChomp` trượt (không trúng ai), Mimic kẹt nắp **2,5 s**, lộ lưỡi (`WEAKPOINT ×1,5`). Trúng người thì không kẹt.
- **P2 (`< 50 %`):** Triệu hồi **2 Rương Giả** (`ADD_LIMITED`, 1 hit là vỡ); nếu không phá sau 5 s thì nổ 4 sát thương trong 3 block. Rương thật của boss có hologram nhẹ để phân biệt.
- **Skill:** `MimicTongueLash` giữ 6 block (hình quạt 120°). Telegraph 0,8 s.
- **Phản ứng đúng:** dụ nhảy trượt rồi trừng phạt; phá rương giả nhanh.

**2. Royal Guard** (Bruiser · T2)
- **Sig:** *Khiên Chính Diện.* Damage từ phía trước (±70°) giảm **80 %** khi đang giơ khiên; vòng ra sau lưng hoặc dùng projectile từ phía sau để gây full damage. Mỗi 4 đòn trúng khiên → boss bị đẩy lùi 1 bước (không stagger).
- **Skill:** `GuardPhalanxWall`: telegraph hình chữ nhật 3×5 rõ; sau cú húc vào **cột/vật cản** thì kẹt **2 s** (`STAGGER_WINDOW`). Arena nên có ≥ 2 cột đá.
- **P2 (`< 50 %`):** thêm đòn xoay khiên 360° (R = 3, 0,8 s) để phạt người chơi đứng sau quá lâu.
- **Triển khai:** Core xử lý góc damage (`dot product` hướng nhìn). `[KIỂM CHỨNG]` nếu dùng thuần Mythic `~onDamaged`.

**3. Tam Tỷ Phù Thủy** (Caster · T2)
- **Sig:** *Liên Kết Phù Thủy.* Khi cả 3 còn sống và đứng trong 8 block của nhau: mỗi chị nhận `-35 %` damage. Kéo giãn đội hình (dụ ra xa nhau) hoặc hạ từng người để phá liên kết.
- **Khi một chị chết:** hai chị còn lại `Speed I` 15 s + cast `WitchCovenRitual` ngay tại xác (có telegraph đủ 0,8 s). **Kaidaia chết cuối cùng** thì không có hiệu ứng này (đã hết đồng đội).
- **Skill:** `WitchHexPotion` bán kính 12 → **hình vùng nổ trung tâm R = 5**, độc kéo dài vòng ngoài 7 block chỉ gây DOT nhẹ (tránh AoE phủ kín). `WitchCovenRitual` R = 10 dùng **donut** (tâm r = 2 an toàn).
- **Triển khai:** Core kiểm tra khoảng cách 3 chị em mỗi 20 tick (1 s) và gắn modifier.

**4. Fair Challenger** (Duelist · T2)
- **Sig:** *Đấu Tay Đôi.* Boss **đánh dấu 1 người** (`MARK`) làm đối thủ: nhận `+25 %` damage từ người bị đánh dấu, `-50 %` từ người khác. Người bị đánh dấu nhận `Resistance I` nhẹ (thưởng cho việc đứng ra đối đầu). Dấu **chuyển sang người khác mỗi 20 s** (đồng đội phải thay phiên).
- **Skill:** `ChallengerJudgmentThrust` chốt hướng sau telegraph (đã đúng spec); thêm **cửa sổ parry** 0,25 s: nếu người bị đánh dấu chặn bằng khiên đúng lúc thì boss `STAGGER` 1,5 s.
- **Solo:** giữ nguyên dấu cố định, không chuyển.
- **Liên kết phần thưởng:** hợp với `Ấn Tín Đấu Trường` (solo nhận Resistance I).

**5. Farseer** (Caster · T3)
- **Sig:** *Ảo Ảnh Tiên Tri.* Ở P2 (`< 60 %`), Farseer tạo **2 bản sao ảo**. Chỉ bản thật mới cast chiêu có telegraph; bản sao chỉ lơ lửng và biến mất khi trúng 1 đòn. Bản thật có vầng sáng/viền màu riêng khi cast.
- **Skill:** `FarseerPsychicBeam` hiện **tia ngắm 0,8 s** (đã đúng); thêm tên chiêu kế tiếp hiện trên ActionBar của người bị nhắm (`Tiên Tri` flavor). `FarseerMindShatter` R = 9 dùng donut (tâm r = 2).
- **Phản ứng đúng:** nhận diện bản thật, ưu tiên phá ảo ảnh nhanh để không bị 3 beam cùng lúc.

**6. Magnetron** (Caster · T3)
- **Sig:** *Trụ Từ Trường.* Arena có **2–3 trụ từ** (`COVER`, 150 HP). Đứng sau trụ thì `MagnetronMagneticPull` không kéo được và Polarity Beam bị chặn. Boss nhắm trụ trước để phá (người chơi phải bảo vệ trụ hoặc dùng trụ có hạn).
- **Skill:** `MagnetronMagneticPull` R = 10 → kéo tối đa 4 block, không kéo xuyên tường/hố. `MagnetronPolarityBeam` đường thẳng 12 block, chiều rộng ≤ 2.
- **P2 (`< 50 %`):** trụ bắt đầu **đảo cực** mỗi 15 s: trụ sáng xanh thì hút, đỏ thì đẩy; chỉ trụ xanh là cover.

### 4.2. Raid Boss (3)

**7. Mega Knight** (Bruiser · T2)
- **Sig:** *Giáp Vỡ.* Nếu `MegaIronCharge` đâm vào **cột/tường arena**, Mega Knight choáng **3 s** và giáp `12 → 4` trong 6 s. Phải dụ charge về phía vật cản.
- **Skill:** `MegaLeapSlam` điểm đáp khóa lúc bắt đầu bật (không đuổi theo). `MegaQuakeCombo` (R = 10) chia 3 nhịp rõ: nhịp 1 đập gần (r = 4), nhịp 2 quạt, nhịp 3 vành xung kích r = 10 (có thể nhảy qua).
- **P2:** thêm cột đá tự mọc (3 cột, ttl 25 s) để có vật cản dụ charge.
- **Khớp phần thưởng:** hợp với `Bao Tay Thiết Kỵ` (tích Chấn Lực từ các đòn của Mega Knight).

**8. Redstone Golem** (Bruiser · T2)
- **Sig:** *Lõi Cấp Điện.* **4 trụ redstone** quanh arena (`PILLAR`, 120 HP). Mỗi trụ còn sống: Golem `-12 %` damage nhận và `RedstoneOverload` `+25 %` damage. Phá hết 4 trụ trong khi Golem đang tụ Overload thì **hủy Overload** và Golem choáng 4 s.
- **Skill:** `RedstoneMineField` hiển thị **toàn bộ vị trí mìn** trước khi kích hoạt, 1,0 s. `RedstoneOverload` R = 12 dùng donut (r = 3 an toàn sát Golem) hoặc núp sau trụ.
- **P2:** trụ phá xong **hồi lại sau 25 s** (để cơ chế xuất hiện nhiều lần).

**9. Shogun** (Duelist · T3)
- **Sig:** *Thế Thủ.* Trong `ShogunParryCounter` có **cửa sổ parry** 1,2 s hiện rõ (viền kiếm sáng). Đánh trúng trong cửa sổ = phản đòn 100 %. Đánh **sau cửa sổ** hoặc đánh từ **phía sau** = phá thế → Shogun `STAGGER` 2 s. Dạy người chơi chờ chứ không lao vào.
- **Skill:** `ShogunIaidoDash` giữ 0,8 s (dash ngang). `ShogunCrimsonStorm` (R = 11): **6 làn kiếm, 2 hành lang an toàn rộng 3 block** tô màu xanh; kiếm 3D bay theo làn (đã đúng yêu cầu spec).
- **P3:** thêm 1 hành lang an toàn thứ 3 chỉ xuất hiện khi hạ trước Phase Gate 35 % (thưởng người chơi chuẩn bị tốt).

### 4.3. Dungeon Boss (6)

**10. The Immortal** (Beast · T2)
- **Sig:** *Phylactery.* P2 (`< 65 %`) mọc **3 Đèn Linh Hồn** (`PILLAR`, 80 HP). Khi HP `< 20 %`, nếu còn đèn sống thì Immortal **hồi 35 % HP một lần** và dựng lại 1 đèn. Phá hết đèn trước thì không hồi.
- **Skill:** `ImmortalBurrowAmbush` hiện **vệt đất chạy** về phía người chơi (đường đi), điểm trồi lên có vòng 1,0 s; Immortal chìm là **không bị đánh được** 2 s. `ImmortalUndyingSurge` (R = 10) donut (r = 2).
- **Phản ứng đúng:** cử 1 người phá đèn khi boss đang chìm.

**11. Grimgar** (Bruiser · T2)
- **Sig:** *Thanh Giận.* `RESOURCE_BAR` 0–100, tăng khi **nhận damage** (không phải khi gây). Đầy → **Cuồng Nộ 6 s** (+25 % tốc, rìu chém chuỗi 3 nhát), sau đó **kiệt sức 2,5 s** (`×1,3` damage nhận). Người chơi chọn: đánh dồn để ép Cuồng Nộ sớm rồi phản công, hay giữ nhịp để tránh.
- **Skill:** `GrimgarEarthquakeSmash` đường nứt thẳng 7 block (không vòng tròn), `GrimgarWarlordRampage` có 3 nhịp, khoảng nghỉ 0,6 s giữa các nhịp.
- **Liên kết phần thưởng:** hợp lý với `Chiến Phủ Cuồng Nộ` (đổi an toàn lấy burst).

**12. Morbex** (Caster · T3)
- **Sig:** *Quả Cầu Linh Hồn.* Luôn có **3 orb** xoay quanh (`ADD_LIMITED`, 1 hit là vỡ). Mỗi orb còn lại: Morbex `-18 %` damage nhận. Orb hồi mỗi 20 s. `MorbexSoulHarvest` **tiêu thụ orb còn lại** để tăng damage (`+10 % / orb`).
- **Skill:** `MorbexDreadBarrage` bắn **từ orb** (mỗi orb 1 tia, người chơi thấy rõ nguồn). `MorbexVoidRitual` vòng dưới chân mục tiêu, nhiều lớp.
- **Phản ứng đúng:** phá orb trước khi Ultimate; phá hết orb = Ultimate yếu hơn.

**13. Blighted Marrow** (Beast · T3)
- **Sig:** *Ôn Dịch Lan.* `MarrowPlagueNova` cho **stack Ôn Dịch** (tối đa 5, 12 s mỗi stack): 1–2 stack = Poison I; 5 stack = Weakness I + Wither 3 s. **Xô sữa** hoặc **vùng Thanh Tẩy** (hoa/đá trắng sáng, 2 vùng, ttl 15 s) xóa stack.
- **Skill:** `MarrowPestilenceStorm` (R = 12) chia cụm bào tử riêng với khoảng trống nhìn thấy; không phủ kín.
- **Phần thưởng liên quan:** Chuông Ôn Dịch (pháp khí) hợp chủ đề.

**14. Blazing Devil** (Kaiju · T3)
- **Sig:** *Sàn Hỏa Ngục Xoay.* Arena chia **4 múi** (`ZONE_ROTATE`); cứ 12 s một múi "cháy" (`PENALTY_ZONE`, 1 sát thương/0,5 s, chỉ là particle, **không đặt lửa thật**). P2: 2 múi. P3: chỉ còn 1 múi an toàn nhưng boss chậm hơn.
- **Skill:** `DevilInfernoDive` điểm đáp khóa ngay khi bật. `DevilBrimstoneNova` (R = 13) donut + múi an toàn; telegraph ≥ 1,6 s.
- **Miễn nhiễm lửa** của boss giữ nguyên.

**15. The Forsaken** (Duelist · T4)
- **Sig:** *Thính Giác.* Forsaken không nhìn mà **nghe**: người chơi chạy nhanh (sprint), nhảy, phá block sinh "tiếng ồn". Boss nhắm người ồn nhất. **Đi bộ chậm/shift** = ít ồn nhưng chậm. Người bị nhắm hiện chấm sáng nhẹ trên người.
- **Skill:** `ForsakenSonicScreech` R = 15, hình **nón** 90°; phía sau/ngoài nón an toàn. `ForsakenAbyssalDarkness` (R = 14): arena tối, **3 vùng sáng** (đèn lồng/soul lantern thật, đặt sẵn) là vùng an toàn; boss không sát thương trong vùng sáng.
- **Tương tác:** cân nhắc ảnh hưởng Nhiệt/Khát; không bật thêm `Darkness` vanilla gây khó nhìn (dùng particle + đèn).
- **Triển khai:** Core đọc `PlayerMoveEvent` (sprint) và `BlockBreakEvent`; cập nhật mỗi 10 tick để tránh polling nặng.

### 4.4. World Boss (5)

**16. Warped Mosco** (Beast · T3)
- **Sig:** *Vòi Hút.* Sau mỗi `MoscoHemolymphSpray`, vòi lộ **3 s** (`WEAKPOINT ×1,5`). Mỗi lần trúng người, Mosco tích **Máu Hút** (tối đa hồi 3 % HP/10 s); đánh vào vòi trong cửa sổ cắt giảm điều này.
- **Skill:** `MoscoPounceSlam` hitbox khớp thân lớn; `MoscoBloodFrenzy` (R = 11) có **4 túi huyết** quanh đấu trường; phá túi trước khi nổ giảm damage 15 %/túi.
- **P3:** vòi lộ 4 s nhưng spray phun 2 lần liên tiếp.

**17. Hullbreaker** (Kaiju · T4)
- **Sig:** *Đèn Dụ.* Đèn dụ trên đầu (`WEAKPOINT`) sáng lên trước mỗi `HullbreakerAbyssalLunge`. Đánh trúng đèn trong lúc tụ thì **hủy cú lao**, Hullbreaker choáng 2,5 s. Bỏ qua = lao thẳng 12 block.
- **Skill:** `HullbreakerMaelstrom` kéo tối đa 4 block (không kéo ra khỏi arena). `HullbreakerDepthCrush` (R = 14) dùng **donut** (tâm r = 3 + vành ngoài 9–14 có sát thương, vùng giữa 3–9 an toàn trung tâm? **Chọn 1 trong 2: tâm an toàn r=3** để nhất quán với 2.1).
- **Lưu ý môi trường:** nếu arena ngập, ghi rõ nước ảnh hưởng tốc chạy của người chơi và bù `Dolphin's Grace` từ Lõi Thủy Triều/cá Nether; kiểm thử trên mặt đất trước.

**18. Tremorzilla** (Kaiju · T4)
- **Sig:** *Quá Nhiệt.* `RESOURCE_BAR` Nhiệt 0–100: mỗi chiêu +15–25. Đầy thì **Meltdown sớm** hoặc **tản nhiệt 5 s** (boss đứng im, lộ lưng `×1,4`). Lưng có **4 gai** (`WEAKPOINT`, 90 HP): mỗi gai bị phá giảm 15 % nhiệt tăng và giảm `TremorNuclearMeltdown` 10 % damage.
- **Skill:** `TremorAtomicBreath` (18 block) quét tối đa 25°, chậm và có tia ngắm; hướng khóa sau telegraph. `TremorTailQuake` hình quạt 140° phía sau. `TremorNuclearMeltdown` (R = 15): donut (r = 3 an toàn sát chân) + telegraph **1,9 s**.
- **Arena:** Đấu Trường La Mã `51×23×37` đủ cho R = 15 (cần kiểm tra độ cao và các cột bị chặn LOS).

**19. Void Worm** (Kaiju · T4)
- **Sig:** *Lặn Hư Không.* Worm **lặn xuống hố** (marker tím 1,5 s trên sàn) rồi **trồi ở điểm khác**. Khi lặn không bị đánh được 2 s; điểm trồi lên có vòng dự báo 1,0 s. `VoidWormCoilCrush` là vòng thân khép **có 1 khe hở** rộng 3 block (hiển thị bằng cổng portal tím) để thoát ra.
- **Skill:** `VoidWormBeam` mảnh, hướng khóa. `VoidWormRiftCollapse` (R = 15): tâm hút **chỉ kéo nhẹ** (≤ 3 block), donut r = 3 an toàn. Không kéo người chơi vào tâm ép chịu damage.
- **Hitbox:** chỉ **đầu** (`hit_head`) nhận `×1,25`; thân nhận `×0,7` (khuyến khích nhắm đầu).

**20. Luxtructosaurus** (Kaiju · T5)
- **Sig:** *Thiên Thạch Vỡ.* `LuxMeteorStomp` tạo **3 thiên thạch** (80 HP). Phá được trong 6 s trước khi nổ: nếu phá ≥ 2 thì **giáp `18 → 8` trong 8 s** và Lux chịu `×1,2` damage. Không phá thì nổ gây damage bình thường. (Giải quyết việc giáp 18 quá dày.)
- **Skill:** `LuxVolcanicEruption` cột lửa **so le**, luôn có làn an toàn rộng ≥ 3 block. `LuxExtinctionCataclysm` (R = 16): **3 đợt**, mỗi đợt một hướng khác nhau, người chơi chuyển hành lang giữa các đợt; telegraph tổng **2,2 s** và đợt cuối là sóng quét (có thể nhảy qua). Tổng damage 38 giữ nguyên (chia theo đợt).
- **Recovery window:** 3,0 s ×1,25 sau Ultimate (mục 2.2).

---

## 5. Solo, party và quy mô

| Hạng | Party khuyến nghị | Ghi chú |
|---|---|---|
| Mini-Boss | 1–2 | Solo hoàn toàn khả thi |
| Dungeon (T2–T3) | 2–3 | Solo khả thi nếu đồ tốt hơn tier 1 bậc |
| Dungeon T4 (Forsaken) | 3–4 | |
| Raid | 3–4 | |
| World T3–T4 | 3–5 | |
| World T5 (Lux) | 4–6 | |

- **Hệ số solo (đề xuất, chỉ áp dụng khi `N = 1`):** World T3–T5: HP `×0,75`, damage boss `×0,85`. Phần thưởng giữ nguyên. Có thể thêm danh hiệu "Solo" (cosmetic).
- **Giữ nguyên scaling V1** (`HP = Base × (1 + a × (N−1)^b)`, high-water mark, tối đa 10 người). Test ở `N = 1, 2, 4, 6, 10`; ghi lại TTK, số lần chết, damage nhận, TPS.
- **Cơ chế chữ ký phải hoạt động đúng cả khi solo:** Ví dụ Fair Challenger giữ dấu cố định; Magnetron có đủ trụ; Tam Tỷ có thể hạ từng người nhờ kéo giãn.
- **Quy tắc đồng đội:** ít nhất 1 cơ chế chữ ký của mỗi boss lớn **cần phối hợp** (phá trụ trong khi đồng đội cầm chân). Khi solo thì cơ chế này có phiên bản đơn giản (ví dụ trụ ít hơn hoặc hồi chậm hơn).

---

## 6. Nguyên Tố: ngân sách damage và thức tỉnh

### 6.1. Ngân sách damage

- Một lần dùng kỹ năng Nguyên Tố gây **tối đa** `DPS_tham_chiếu_tier × 3 s` (ví dụ T3 ≈ 16 × 3 = 48 damage trên ≥ 3 mục tiêu; đơn mục tiêu ≤ 30).
- **Hệ số boss:** `×0,5` damage, `×0,5` thời lượng điều khiển (slow/knockback). Dash/teleport không phá hành lang an toàn hoặc cơ chế chữ ký (ví dụ Shadow Step không xuyên trụ boss).
- Với kỹ năng thiên về tiện ích (Wind, Shadow, Earth), damage gần bằng 0 là hợp lý.

### 6.2. Cooldown

Giữ bảng cooldown V0.2 (12–22 s). Nếu playtest thấy người chơi canh cooldown thay vì chiến đấu, **tăng 10–20 %** chứ không giảm damage.

### 6.3. Thức tỉnh có lựa chọn (PROPOSED)

- Thức tỉnh nhận **3 Nguyên Tố ngẫu nhiên khác nhau**, người chơi **chọn 1**. Vẫn có yếu tố bất ngờ nhưng không bị ép dùng Nguyên Tố không thích.
- **Không thêm reroll tự do** (giữ quyết định hiện tại: chỉ Admin ghi đè, có audit log).
- Lưu `element_candidates` trong SQLite để relog giữa chừng không đổi bộ ứng viên.

---

## 7. Tiến trình giai đoạn giữa và chống farm

### 7.1. Rank Bàn Tế (PROPOSED, thay thế "mỗi boss chỉ để rèn")

Vấn đề: giai đoạn T2–T3 nhiều boss ngang nhau, phần thưởng sidegrade nên người chơi không thấy mạnh lên.

**Ý tưởng:** Trophy dư (rơi 100%) có thể **nâng Rank vũ khí/pháp khí/di vật Boss** tại Bàn Tế Rèn (giữ nguyên Phù Phép).

| Rank | Chi phí (trophy cùng boss nguồn / khác boss cùng tier) | Hiệu ứng |
|---|---|---|
| I | 2 / 0 | +4 % damage (vũ khí) hoặc −5 % cooldown (pháp khí/di vật) |
| II | 3 / 2 | +4 % thêm hoặc −5 % cooldown thêm |
| III (tối đa) | 4 / 4 (cần hạ ≥ 3 boss khác nhau cùng tier) | +4 % thêm + 1 hiệu ứng phụ nhỏ theo món |

Quy tắc:
- **Trần Rank III**, tổng +12 % damage hoặc −15 % cooldown. Không cộng vào chỉ số Curios.
- Rank III cần trophy **boss khác nhau** để buộc đa dạng, không chỉ farm 1 boss.
- Không áp dụng cho 16 Cổ Vật (tránh thêm tầng cộng dồn).
- Mục tiêu: mốc sức mạnh **rõ ràng nhưng có trần**, vẫn là sidegrade tương đối với Stellarity.

### 7.2. Chống farm boss (Fatigue)

| Lần hạ cùng 1 boss trong 24 giờ thực (theo người chơi) | Trophy | EXP | Rơi vũ khí `25 %` |
|---|---|---|---|
| 1–2 | 100 % | 100 % | Có |
| 3–4 | 100 % | 50 % | Có |
| 5+ | 50 % | 25 % | Có |

- Làm mới lúc 04:00 giờ server hoặc cooldown cuộn 24 h (chọn 1).
- **Cooldown bàn tế triệu hồi:** 10 phút/bàn tế (đã có trong Boss System). Vật phẩm triệu hồi chế được giữ nguyên.
- Không phạt người chơi mới: ngưỡng chỉ tính từ lần hạ thứ 3.
- Lưu trong SQLite của `TripMonogatariCore` (`boss_fatigue(uuid, boss_id, kills, window_start)`).

---

## 8. Thế giới sống (module nhẹ, tùy chọn)

Chỉ làm khi 4 mục trên đã ổn. Giữ nguyên nguyên tắc **không khóa chéo**.

| Module | Mô tả | Tác dụng | Chi phí |
|---|---|---|---|
| **Biên Niên Sử nâng cấp** | Sách trong game thêm lore từng boss + gợi ý có chủ đích | Exploration/Collection có câu chuyện | Thấp |
| **Tủ Trưng Bày Trophy** | Khối trưng bày 3D (`item_display`) cho trophy/cá/đĩa | Collection có chỗ khoe | Thấp |
| **Thương Nhân Lữ Khách** | NPC (Villager vanilla + datapack trades hoặc mob Mythic) đổi trophy dư/cá hiếm lấy cosmetic, trophy trang trí | Sink trophy thứ hai, không tăng sức mạnh | Trung bình |
| **Sự kiện định kỳ** | Ví dụ "Huyết Nguyệt": mini-boss hiếm xuất hiện đêm, rơi cosmetic; "Vết Nứt Hư Không": 1 mini-boss tạm | Khoảnh khắc đáng nhớ, không bắt buộc | Trung bình |
| **Giải Câu Cá Tuần** | Bảng xếp hạng cá nặng nhất/hiếm nhất theo tuần, thưởng danh hiệu | Lifestyle có mục tiêu thi đua nhẹ | Trung bình |
| **Danh hiệu / Hồ sơ** | Tab Collection hiện "Huyền Thoại" theo nhánh (Thợ Săn / Đầu Bếp / Cần Thủ / Lữ Khách) | Ghi nhận từng phong cách | Thấp |

Phần thưởng của các module này là **cosmetic, danh hiệu, trưng bày**, không tăng DPS/HP (đúng V2.1).

---

## 9. Việc kỹ thuật phụ (ngoài gameplay trực tiếp)

1. **Curios (`QUYẾT ĐỊNH CHỐT — GIỮ 0.0`):** giữ `max-health: 0.0` / `attack-damage: 0.0` (không giới hạn trần HP & Attack Damage) vì số lượng món tăng HP/Damage thực tế không nhiều và tránh xung đột với **thành tựu +10 Max Health của Stellarity**. Chỉ giữ trần cho Armor (`6.0`), Movement Speed (`0.20`), Luck (`4.0`), Entity Interaction Range (`0.5`).
   - Toàn bộ bảng 16 Cổ vật + 6 Di vật Boss không bị chặn bởi hard-cap; cân bằng Boss được kiểm soát qua **Phase Gate**, **Recovery Window**, **Fatigue** và **Hệ số Nguyên Tố ×0.50**.
2. **Đổi ID/tên asset cho đúng nội dung (làm trước khi có người chơi):** `astral_void_blade → void_rift_orb`, `tremor_creation_splitter → tremor_reactor_core`, `marrow_plague_longsword → blighted_plague_bell`, `hullbreaker_abyssal_blade → abyssal_tide_core`, `farseer_watcher_claymore → farseer_oracle_eye`, `morbex_magi_scythe → morbex_soul_ring`, `immortal_lichblade → immortal_soul_core`, `challenger_royal_greatsword → challenger_arena_ring`, `megaknight_fuse_blade` (đã bỏ). Kèm migration cho loot table, recipe, advancement, wiki. Kiểm tra các món P1 (Mosco, Grimgar, Sunbreak, Mimic) xem đã khớp chưa.
3. **Đồng bộ docs (`ĐÃ XONG`):** Đã dọn bỏ toàn bộ tài liệu cũ/trùng lặp (`ASSET_MAP_STEP2`, `KIEM_KE_MOD_VA_LO_TRINH`, `BOSS_SYSTEM_SPECIFICATION`, `CONG_CU_VA_HA_TANG`...) và đồng bộ `STATUS.md`, `HE_THONG_20_BOSS_STEP4.md`, `LO_TRINH_NGUOI_CHOI_TU_A_DEN_Z.md`.
4. **Worldgen:** chạy `Chunky` pregen và kiểm tra khoảng cách structure/overlap giữa DnT, Towers, Structory, Explorify, Katter's; đo tốc độ sinh chunk khi khám phá mới.
5. **Bản quyền:** kiểm tra điều khoản phân phối lại của Blades of Majestica và các nguồn asset trước khi để repo công khai kèm texture.

---

## 10. Lộ trình triển khai và kiểm thử

### 10.1. Thứ tự đề xuất

| Bước | Việc | Điều kiện qua |
|---|---|---|
| 0 | Compile `TripMonogatariCore` (JDK 25), nạp lên Paper 26.3 thử | Server chạy, plugin không lỗi |
| 1 | Dummy đo DPS + đo TTK hiện tại của 20 boss | Có bảng TTK thực |
| 2 | Triển khai luật chung: **Phase Gate**, **Recovery window**, **telegraph theo bán kính** | Pass checklist 10.2 (A) |
| 3 | Làm thử **3 boss mẫu** (Mimic, Magnetron, Tremorzilla) đủ Sig | Playtest 1/2/4 người, chỉnh số |
| 4 | Làm các boss còn lại theo nhóm (Mini → Dungeon → Raid → World) | Mỗi nhóm pass playtest |
| 5 | Fatigue + Rank Bàn Tế | Không khai thác được, test dupe |
| 6 | Ngân sách Nguyên Tố + thức tỉnh 3 ứng viên | So với vũ khí cùng tier |
| 7 | Module thế giới sống (tùy chọn) | Không ảnh hưởng TPS |

### 10.2. Checklist nghiệm thu

**A. Luật chung**
- [ ] Mọi AoE `R ≥ 13` có vùng an toàn nhìn thấy.
- [ ] Telegraph đạt mức bảng 2.1; không đổi hướng sau khi khóa.
- [ ] Phase Gate: burst không đẩy boss qua phase; cơ chế chữ ký xuất hiện ≥ số lần yêu cầu ở bảng 2.6.
- [ ] Recovery window hiển thị đúng, không kích hoạt khi chiêu bị ngắt.

**B. Từng boss**
- [ ] Cơ chế chữ ký thỏa 3 điều kiện ở mục 2.4.
- [ ] Hoạt động khi solo và khi 4 người.
- [ ] Không còn entity/marker/display/task sau khi boss chết/despawn.
- [ ] Không có hiệu ứng làm hỏng địa hình (chỉ particle/display).

**C. Cân bằng**
- [ ] TTK nằm trong khung mục 2.6 sau chỉnh.
- [ ] Nguyên Tố không vượt ngân sách 6.1 (đo bằng Dummy).
- [ ] Rank Bàn Tế không vượt trần; trophy farm theo Fatigue.
- [ ] 1/2/4/6/10 người: ghi TTK, số lần chết, TPS (≥ 18).

**D. Lifestyle/Exploration (không bị ảnh hưởng)**
- [ ] Không có thay đổi nào khiến Combat bắt buộc phải làm nông/câu cá.
- [ ] Module thế giới sống chỉ thưởng cosmetic/danh hiệu.

---

## 11. Cấu hình mẫu (tham khảo cho `TripMonogatariCore`)

```yaml
# plugins/TripMonogatariCore/boss-mechanics.yml  (mẫu cấu trúc, cần chỉnh theo code thực tế)
defaults:
  recovery_window:
    large_skill: { duration_ticks: 24, damage_mult: 1.15 }   # 1.2 s
    ultimate:    { duration_ticks: 60, damage_mult: 1.25 }   # 3.0 s
  phase_gate:
    thresholds: [0.65, 0.45, 0.35]
    min_transition_ticks: 50                                 # 2.5 s
    mini_boss_thresholds: [0.50]

bosses:
  TRIP_BOSS_MIMIC:
    archetype: BEAST
    mechanics:
      - type: STAGGER_WINDOW
        trigger: skill_missed:MimicLeapingChomp
        duration_ticks: 50
        damage_mult: 1.5
  TRIP_BOSS_REDSTONE_GOLEM:
    archetype: BRUISER
    mechanics:
      - type: PILLAR
        count: 4
        hp: 120
        effect_per_alive: { damage_taken_mult: -0.12, overload_damage_mult: 0.25 }
        respawn_ticks: 500
  TRIP_BOSS_TREMORZILLA:
    archetype: KAIJU
    mechanics:
      - type: RESOURCE_BAR
        id: heat
        max: 100
        gain: { TremorAtomicBreath: 20, TremorTailQuake: 15 }
        at_max: { skill: TremorNuclearMeltdown, early: true }
      - type: WEAKPOINT
        bones: [hit_spine_1, hit_spine_2, hit_spine_3, hit_spine_4]
        hp_each: 90
        effect_on_break: { heat_gain_mult: -0.15, meltdown_damage_mult: -0.10 }
```

---

## 12. Quyết định đã chốt (Wave 1 — 11/12/2026)

1. **Phase Gate trong `TripMonogatariCore`:** **ĐÃ CHỐT (`APPROVED`)** — khóa sàn HP (`65% / 45% / 35%`, Mini `50%`), miễn thương chuyển pha `2.5s` (`50t`) + `Recovery Window` (`large_skill 24t ×1.15`, `ultimate 60t ×1.25`) cấu hình qua `boss-mechanics.yml`.
2. **Rank Bàn Tế I–III & Boss Fatigue 24h:** **ĐÃ CHỐT (`APPROVED`)** — tiêu thụ Trophy Boss dư để nâng cấp vũ khí/pháp khí/di vật Boss tối đa Rank III (`+4% DMG` / `-5% CD` mỗi cấp, loại trừ 16 Cổ vật) + `boss_fatigue` 24h trong SQLite.
3. **Thức tỉnh Nguyên Tố 3 ứng viên → chọn 1:** **ĐÃ CHỐT (`APPROVED`)** — roll 3 ứng viên lưu vào `player_profiles.element_candidates` (SQLite), thoát ra vào lại giữ nguyên 3 ứng viên, chọn xong khóa vĩnh viễn (không tự reroll). Hạ hệ số Nguyên Tố đánh Boss xuống **`×0.50 DMG` & `×0.50 CC`**.
4. **Solo Factor cho World Boss:** **ĐÃ CHỐT (`APPROVED`)** — `×0.75 HP` và `×0.85 DMG` khi `N = 1` ở World Boss T3–T5.
5. **Trần Curios & Hệ số Nguyên Tố:** **ĐÃ CHỐT (`APPROVED`)** — **Giữ `max-health: 0.0` / `attack-damage: 0.0` (không giới hạn)** để không ảnh hưởng thành tựu `+10 HP` của Stellarity; hạ Nguyên Tố đánh Boss về `0.50`.
6. **Phạm vi Wave 1 & Thế giới sống (P2):** **ĐÃ CHỐT (`APPROVED`)** — triển khai trước `TRIP_DUMMY` + 3 Boss mẫu (**Mimic**, **Magnetron**, **Tremorzilla**) + trích xuất model/VFX/SFX Zero-Shader từ `server-resourcepack tham khao/`; hoãn Thế giới sống (Mục 8) sang P2 sau khi playtest xong.

---

## 13. Tiến Độ Triển Khai Wave 1 Polish + Wave 2 (`10/20` Boss — `IMPLEMENTED` · chờ `TESTING`)

- **Wave 1 Polish (`IMPLEMENTED`):**
  - Toàn bộ `22` boss mob đã bật `Modules: {ThreatTable: true, ImmunityTable: true}`; nhóm Dungeon/Raid/World bổ sung `MaxCombatDistance: 48`.
  - `TremorNuclearMeltdown` chuyển vùng nổ ngoài sang MythicMobs Free `@PlayersInRing{min=7.2;max=15.5}`.
  - `Mimic` có thêm `TRIP_ADD_MIMIC_DECOY` (`SHULKER`, `<50% 1`, tự dọn `~onDeath`); `Magnetron` hạ lực kéo về `v=3.5` và triệu hồi 2 `TRIP_ADD_MAGNETRON_PYLON` (`BLAZE`, `<50% 1`, tự dọn `~onDeath`).
- **Wave 2 — 7 Boss tiếp theo (`IMPLEMENTED` -> tổng `10/20` boss V3):**
  1. **Royal Guard (`TRIP_BOSS_ROYAL_GUARD`):** Khiên chính diện (`120°`) chặn `-80%` sát thương khi chưa bị choáng; `GuardShieldSpin360` mở cửa sổ phản công `1.5s ×1.30`.
  2. **Tam Tỷ Phù Thủy (`Kaidaia / Malificaia / Sylvanaia`):** `Faction: WitchCoven`, liên kết giảm `-35%` sát thương khi còn `>=2` chị em trong `8b`, `WitchCovenRitual` vẽ Ngũ Mang Tinh ngang (`ho=18,162,-54,90,-126`) + vòng an toàn tâm `r<=2.5b` (`@PlayersInRing{min=2.6;max=10.0}`) + `1.2s ×1.20` Recovery, chết một chị em buff `WitchSisterVengeance` cho chị em còn lại.
  3. **Fair Challenger (`TRIP_BOSS_FAIR_CHALLENGER`):** `MARK` luân phiên `20s` (người ngoài `-60% DMG`), `FairChallengerShieldParry` mở `/trip admin parry` `1.5s` (phản đòn trước / đánh lén hoặc đòn nặng `>=14 DMG` phá choáng `1.5s ×1.35`).
  4. **Farseer (`TRIP_BOSS_FARSEER`):** `<60% HP` gọi 2 `TRIP_ADD_FARSEER_ILLUSION` (`VEX`, `18 HP`, tự dọn `~onDeath`) + `FarseerMindShatter` mở `1.2s ×1.20` Recovery.
  5. **Mega Knight (`TRIP_BOSS_MEGA_KNIGHT`):** `MegaIronCharge` & `MegaQuakeCombo` mở cửa sổ hở giáp `2.0s` (`×1.30` / `×1.25`) sau khi lao / đập 3 nhịp.
  6. **Redstone Golem (`TRIP_BOSS_REDSTONE_GOLEM`):** `<50% HP` triệu hồi 4 `TRIP_ADD_REDSTONE_PYLON` (`SHULKER`, `-12%/trụ`, phá hết 4 trụ gây choáng `4.0s ×1.35`), `RedstoneOverload` dùng donut an toàn sát chân `r<=3.5b` (`@PlayersInRing{min=3.6;max=12.0}`) + `1.5s ×1.25` Recovery.
  7. **Shogun (`TRIP_BOSS_SHOGUN`):** `ShogunParryCounter` dùng `/trip admin parry` (`1.2s`, đánh trước phản `6 DMG`, đánh lén sau lưng choáng `2.0s ×1.40`); `ShogunCrimsonStorm` sửa `sO=` thành `ho=0..300`, `40s CD`, `1.4s` telegraph + `3.0s ×1.25` Recovery (`state=take_damage`).

---

## 14. Tiến Độ Triển Khai Wave 3 (`20/20` Boss — `IMPLEMENTED` · chờ `TESTING`)

- **Wave 3 — 10 Dungeon & World Boss còn lại (`IMPLEMENTED` -> hoàn tất `20/20` boss V3):**
  1. **The Immortal (`TRIP_BOSS_THE_IMMORTAL`):** `<65% HP` gọi 3 `TRIP_ADD_SOUL_LANTERN` (`SHULKER`, `80 HP`); nếu còn đèn dưới `20% HP`, tự hồi `+35% HP` 1 lần (`tryTriggerPhylacteryRevive`); `ImmortalUndyingSurge` donut tâm an toàn `r<=2.4b` + `3.0s ×1.25` Recovery (`state=hurt`).
  2. **Grimgar (`TRIP_BOSS_GRIMGAR`):** Thanh Giận `0–100` tăng theo sát thương nhận; chạm `100` kích hoạt `6.0s` Cuồng Nộ rồi rơi vào `2.5s ×1.30` Kiệt Sức; `GrimgarEarthquakeSmash` dùng khe nứt thẳng `mr=8`, `GrimgarWarlordRampage` 3 nhịp (`6+6+12`) + `2.5s ×1.30` Recovery.
  3. **Morbex (`TRIP_BOSS_MORBEX`):** Sửa `sO=` → `ho=-15/0/15`; triệu hồi 3 `TRIP_ADD_MORBEX_ORB` (`VEX`, `-18%/orb`); `MorbexSoulHarvest` `36s CD` + `3.0s ×1.25` Recovery.
  4. **Blighted Marrow (`TRIP_BOSS_BLIGHTED_MARROW`):** Đánh trúng người chơi tích `1..5` stack Ôn Dịch (TTL `12s`), giải sạch bằng **Sữa** (`MILK_BUCKET`) hoặc đứng vào `TRIP_ADD_PURIFY_BEACON`; `MarrowPestilenceStorm` dùng donut `r<=2.9b` + `3.0s ×1.25` Recovery.
  5. **Blazing Devil (`TRIP_BOSS_BLAZING_DEVIL`):** Thêm `DevilInfernoQuadrant` (particle-only nón 90°, không đặt block lửa); `DevilBrimstoneNova` donut `r<=3.4b` + `3.0s ×1.25` Recovery.
  6. **The Forsaken (`TRIP_BOSS_THE_FORSAKEN`):** Hệ thống **Thính Giác** theo dõi sprint/jump/break block (lẻn stealth giảm ồn); bỏ hiệu ứng mù `DARKNESS` khỏi `ForsakenAbyssalDarkness`, thay bằng donut `r<=3.0b` + `3.0s ×1.25` Recovery; `ForsakenSonicScreech` nón 90° + `1.2s ×1.15` Recovery.
  7. **Warped Mosco (`TRIP_BOSS_WARPED_MOSCO`):** Sau `MoscoHemolymphSpray` vòi hút lộ `3.0s ×1.50`; `<50% HP` gọi 4 `TRIP_ADD_BLOOD_SAC` (`SLIME`, `-10%/túi`, phá hết choáng `2.5s ×1.35`); `MoscoBloodFrenzy` `38s CD` + `3.0s ×1.25` Recovery.
  8. **Hullbreaker (`TRIP_BOSS_HULLBREAKER`):** `HullbreakerAbyssalLunge` mở `/trip admin interrupt` `1.0s` (đánh Đèn Dụ `>=6 DMG` hủy lao và choáng `2.5s ×1.35`); `HullbreakerMaelstrom` cap kéo `v=3.5`; `HullbreakerDepthCrush` donut `r<=3.0b` + `3.0s ×1.25` Recovery.
  9. **Void Worm (`TRIP_BOSS_VOID_WORM`):** Đầu (`55°`) chịu `×1.25` DMG, thân `×0.75`; `VoidWormCoilCrush` dùng nón `290°` chừa khe thoát 70° phía sau; `VoidWormRiftCollapse` cap kéo `v=3.0` + donut `r<=3.0b` + `3.0s ×1.25` Recovery.
  10. **Luxtructosaurus (`TRIP_BOSS_LUXTRUCTOSAURUS`):** `LuxVolcanicEruption` chuyển sang 5 làn dung nham `ho=0,72,144,216,288` chừa hành lang rộng + `1.2s` Recovery; `LuxMeteorStomp` rơi 3 `TRIP_ADD_LUX_METEOR` (phá `>=2` trong 8s làm nứt giáp `8.0s ×1.20`); `LuxExtinctionCataclysm` chia 3 đợt `12+12+14 = 38 DMG` (`44t` telegraph) + `3.0s ×1.25` Apex Recovery.

*Nguyên tắc cuối: boss tốt không phải boss nhiều chiêu, mà là boss khiến người chơi biết mình vừa làm đúng điều gì.*
