# TRIP MONOGATARI — ĐẶC TẢ CHI TIẾT KỸ NĂNG BOSS

> **Phạm vi ([`../STATUS.md`](../STATUS.md) mục `A2`):** `20` Boss Encounter (`19` Boss đơn thể + `1` nhóm Tam Tỷ Phù Thủy) = **`22` Mob & `22` Model `.bbmodel`**. Tài liệu này mô tả chi tiết **`55` chiêu người chơi nhìn thấy** (`13` cho 6 Mini-Boss + `42` cho 14 Boss lớn); bản mở rộng Combat V3 ([`TRIP_MONOGATARI_BOSS_COMBAT_REDESIGN_V3.md`](TRIP_MONOGATARI_BOSS_COMBAT_REDESIGN_V3.md)) đã nâng tổng cấu hình YAML thực tế lên **`147` MythicMobs Skill entries** (tính cả các skill phụ `_Locked`, `_Hit`, VFX đường đạn `VfxLine*`, add & cơ chế chữ ký V3). `TremorNuclearMeltdown` dùng đúng `delay 28` (`1.4s`).
> **Nền tảng mục tiêu:** Paper 26.3 · Java 25 · MythicMobs 5.14 · BetterModel 3.8 · Unified Resource Pack (Zero-Shader · không cần Oraxen) · vanilla client.
> **Quy ước:** Thông số chu kỳ, tầm, AoE, sát thương và Telegraph được giữ theo tài liệu gốc. Mô tả hoạt ảnh/VFX, cách né và triển khai là đề xuất sản xuất để đội model/animation/plugin thực hiện.

---

## 1. Quy chuẩn chung cho mọi kỹ năng

### 1.1 Pipeline bắt buộc
1. **CAST / WIND-UP:** Boss chuyển tư thế, lấy đà hoặc triệu hồi vũ khí. Animation phải cho người chơi nhận ra loại đòn.
2. **TELEGRAPH:** Hiển thị vùng nguy hiểm trên mặt đất hoặc đường ngắm. Kỹ năng thường dùng `0.8s` (16 tick); Ultimate dùng `1.4s` (28 tick).
3. **EXECUTION:** Vũ khí, projectile, beam hoặc cơ thể boss di chuyển theo hướng đã báo trước. Không đổi hướng tức thời sau telegraph.
4. **IMPACT:** Sát thương được áp dụng một lần theo hitbox đã định nghĩa; VFX va chạm, âm thanh và knockback xảy ra đồng bộ.
5. **RECOVERY / CLEANUP:** Boss kết thúc animation; projectile, display entity, marker và particle task được dọn sạch.

### 1.2 Nguyên tắc đọc đòn
- Đòn **định hướng** dùng đường thẳng/hình quạt/hành lang cảnh báo, không thay bằng vòng tròn AoE nếu bản chất chiêu là thrust, beam hoặc charge.
- Đòn **AoE** phải có đường biên rõ trên mặt đất. Tâm, rìa và vùng an toàn cần phân biệt được.
- Đòn **projectile** phải nhìn thấy vật thể hoặc lõi đạn, quỹ đạo và điểm va chạm.
- Đòn **vũ khí bay** phải dùng hình ảnh vũ khí 3D có thể nhận diện, đặc biệt là Shogun. Particle chỉ bổ trợ, không thay thế model vũ khí.
- Không dùng block thật để tạo lửa, dung nham, vết nứt hoặc hố nếu có nguy cơ phá địa hình. Ưu tiên particle, display entity và vùng sát thương ảo.
- Các con số trong file là chỉ số thiết kế gốc. Không tự cộng sát thương từ từng particle, từng projectile hoặc từng nhịp nếu chưa có bảng cân bằng riêng.

### 1.3 Gợi ý kỹ thuật
- **MythicMobs:** điều khiển skill trigger, cooldown, target, damage, potion effect, phase condition và signal animation.
- **BetterModel:** animation thân boss, tư thế cast, attack, recoil, roar và phase transition.
- **Display Entity / projectile:** vũ khí bay, lọ độc, orb, thiên thạch, mảnh đá, mô hình đinh ba và các vật thể VFX.
- **Particle / Sound:** telegraph, trail, impact, aura và âm thanh định hướng.
- **TripMonogatariCore:** party scaling, kiểm soát người chơi hợp lệ, giới hạn entity phụ, dọn task và ghi nhận damage.
- **Hiệu năng:** giới hạn số display/projectile đồng thời; không spawn particle dày mỗi tick trên toàn bán kính; mọi entity tạm phải có timeout và cleanup khi boss chết, despawn hoặc chunk unload.

### 1.4 Phase chung
- **Phase 1:** 100% đến 65% HP, dùng hai kỹ năng chủ lực luân phiên.
- **Phase 2:** dưới 65% HP, kích hoạt một lần: gầm, vòng `end_rod` bán kính 6 block, knockback trong 7 block và Resistance IV trong 2.5 giây.
- **Phase 3:** dưới 35% HP, kích hoạt một lần: gầm Wither, vòng `soul_fire_flame` bán kính 8 block, knockback trong 8 block, Speed II + Strength I trong 30 giây.
- **Ultimate:** mở khóa dưới 45% HP, dùng kỹ năng thứ ba với Telegraph 1.4 giây. Lưu ý ngưỡng Ultimate 45% cao hơn ngưỡng Phase 3 35%, vì vậy Ultimate có thể xuất hiện trước khi Phase 3 bắt đầu.
- **Ngoại lệ:** nhóm Mini-Boss trong tài liệu được mô tả là không có Phase 3 và tập trung hai kỹ năng đặc trưng. Witch Sisters có kỹ năng triệu hồi riêng.

---

## 2. Đặc tả chi tiết theo Boss

## 1. Mimic — Mini T1

- **Mob ID:** `TRIP_BOSS_MIMIC`
- **Số kỹ năng được mô tả:** 2

### 1.1. Quất Lưỡi (`MimicTongueLash`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 5.5 giây |
| Phạm vi | 6 block |
| Sát thương | 12 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Mimic há miệng rương, lưỡi dài bật thẳng về phía mục tiêu rồi quét ngang một cung rộng. Lưỡi phải là phần hình ảnh nổi bật, có thể dùng model/display kéo dài theo vector và thu hồi nhanh.

**VFX / âm thanh đề xuất**
- Vệt lưỡi đỏ sẫm hoặc tím thịt chạy từ miệng đến vùng quét; vòng cảnh báo dạng cung thấp dưới đất; hạt bụi bật lên ở điểm va chạm.

**Cách né và yêu cầu gameplay**
- Người chơi có thể né sang hai bên hoặc lùi khỏi cung quét. Tránh làm vùng đánh thành vòng tròn toàn thân vì sẽ khiến đòn quét khó đọc.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 1.2. Nhảy Vồ Ngoạm (`MimicLeapingChomp`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 8.5 giây |
| Phạm vi | 5 block |
| Sát thương | 15 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Mimic hạ thấp thân rương, bật nhảy theo hướng mục tiêu, mở nắp giữa không trung rồi cắm mạnh xuống đất để ngoạm. Có thể chia thành nhịp lấy đà, bay và chạm đất.

**VFX / âm thanh đề xuất**
- Bụi đất ở chân khi lấy đà; bóng/đường dự báo điểm đáp; vòng tròn cảnh báo nhỏ tại điểm rơi; hạt gỗ vụn và bụi khi tiếp đất.

**Cách né và yêu cầu gameplay**
- Né khỏi điểm đáp trước khi Mimic chạm đất. Không khóa cứng mục tiêu trong toàn bộ cú nhảy; nên khóa hướng ở thời điểm bắt đầu lao để người chơi có cơ hội đọc và né.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

## 2. Royal Guard — Mini T2

- **Mob ID:** `TRIP_BOSS_ROYAL_GUARD`
- **Số kỹ năng được mô tả:** 2

### 2.1. Đâm Thương Hoàng Gia (`GuardSpearThrust`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 6.5 giây |
| Phạm vi | 5 block |
| Sát thương | 13 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Royal Guard đưa khiên về trước, kéo thương sát vai rồi đâm thẳng theo trục nhìn. Đòn có tính định hướng, phạm vi hẹp và dài hơn chiều ngang.

**VFX / âm thanh đề xuất**
- Đường thẳng cảnh báo màu vàng kim từ mũi thương đến tầm tối đa; lóe sáng nhỏ ở mũi thương; vệt thrust ngắn khi vũ khí lao tới.

**Cách né và yêu cầu gameplay**
- Né ngang khỏi đường đâm. Không dùng AoE tròn cho kỹ năng này vì sẽ làm mất bản sắc thương kích.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 2.2. Tường Khiên Phalanx (`GuardPhalanxWall`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 11 giây |
| Phạm vi | 5 block |
| Sát thương | 10 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Guard ghìm chân, dựng khiên trước ngực rồi lao tới một đoạn ngắn như bức tường thép. Va chạm tạo cú húc và đẩy lùi.

**VFX / âm thanh đề xuất**
- Khiên phát sáng vàng; vùng cảnh báo hình chữ nhật rộng theo hướng lao; bụi đá dọc hai chân và một vòng xung kích mỏng tại điểm dừng.

**Cách né và yêu cầu gameplay**
- Né sang hai bên hoặc tránh trục lao. Hạn chế hất người chơi quá xa để không đẩy họ vào địa hình chết.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

## 3. Tam Tỷ Phù Thủy — Mini T2

- **Mob ID:** `TRIP_BOSS_WITCH_KAIDAIA`
- **Số kỹ năng được mô tả:** 3

### 3.1. Gọi Tam Tỷ (`WitchSummonSisters`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | Khi xuất hiện |
| Phạm vi | 3 block |
| Sát thương | Không gây sát thương |
| Telegraph | Nghi thức xuất hiện |

**Trình tự hoạt ảnh / hành động**
- Kaidaia giơ quyền trượng và mở vòng triệu hồi; Malificaia xuất hiện ở một bên, Sylvanaia ở phía còn lại. Ba chị em tạo thành đội hình tam giác, mỗi người giữ khoảng cách để không chồng model.

**VFX / âm thanh đề xuất**
- Vòng rune ba lớp, ba cột khói màu khác nhau và âm thanh gọi hồn. Tên/role từng chị em nên hiện rõ qua bossbar hoặc hologram.

**Cách né và yêu cầu gameplay**
- Đây là kỹ năng triệu hồi, không gây sát thương. Có giới hạn một lần cho mỗi lần spawn; khi một chị em bị hạ không tự triệu hồi lại trừ khi thiết kế encounter quy định rõ.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 3.2. Lọ Độc Nguyền (`WitchHexPotion`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 6.5 giây |
| Phạm vi | 12 block |
| Sát thương | 13 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Malificaia ném một lọ độc theo đường cầu vồng về vị trí người chơi. Khi chạm đất hoặc trúng mục tiêu, lọ vỡ và tạo vùng độc lan ra trong thời gian ngắn.

**VFX / âm thanh đề xuất**
- Projectile là lọ potion 3D hoặc item display; vệt khói xanh lục; vòng cảnh báo vùng nổ; hạt độc dày nhất ở tâm rồi thưa dần ở rìa.

**Cách né và yêu cầu gameplay**
- Người chơi né khỏi điểm rơi trước khi lọ vỡ. Nên có thời gian tồn tại vùng độc ngắn, không để vùng hiệu ứng phủ kín đấu trường.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 3.3. Nghi Lễ Hắc Ám (`WitchCovenRitual`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 11 giây |
| Phạm vi | 10 block |
| Sát thương | 15 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Sylvanaia đứng niệm, các ký hiệu xoay quanh tay và một luồng năng lượng tụ xuống đất. Sau nhịp niệm, hơi rồng/luồng ma thuật bùng nổ quanh vùng nghi lễ.

**VFX / âm thanh đề xuất**
- Vòng rune tím dưới đất, hạt enchant và dragon_breath tụ tâm; tâm vòng đổi màu hoặc nhấp nháy nhanh trước khi nổ; âm thanh niệm phép rồi tiếng nổ ma thuật.

**Cách né và yêu cầu gameplay**
- Rời khỏi vòng nghi lễ trước khi kết thúc. Vòng cảnh báo phải bám mặt đất và có ranh giới rõ, không chỉ dùng particle bay trên không.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

## 4. Fair Challenger — Mini T2

- **Mob ID:** `TRIP_BOSS_FAIR_CHALLENGER`
- **Số kỹ năng được mô tả:** 2

### 4.1. Trảm Vương Quyền (`ChallengerRoyalCleave`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 6.5 giây |
| Phạm vi | 5 block |
| Sát thương | 14 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Kỵ sĩ xoay vai, kéo đại kiếm ngang hông rồi chém một cung rộng trước mặt. Lưỡi kiếm đi theo cung cong rõ ràng, kết thúc bằng tư thế giữ kiếm thấp.

**VFX / âm thanh đề xuất**
- Cung chém màu bạc/xanh băng ở ngang thân; vệt kiếm hình quạt; hạt băng nhỏ ở mép cung khi va chạm.

**Cách né và yêu cầu gameplay**
- Né lùi hoặc vượt qua phía sau boss. Cung chém phải có góc giới hạn, tránh biến thành AoE tròn 360 độ.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 4.2. Đâm Phán Quyết (`ChallengerJudgmentThrust`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 10 giây |
| Phạm vi | 6 block |
| Sát thương | 17 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Boss đưa kiếm về sau, khóa hướng mục tiêu trong thời gian ngắn rồi lao đâm thẳng. Đòn này nhanh và nguy hiểm hơn cú chém thường.

**VFX / âm thanh đề xuất**
- Một đường cảnh báo hẹp màu trắng xanh, điểm sáng tập trung ở mũi kiếm, vệt afterimage ngắn theo hướng lao.

**Cách né và yêu cầu gameplay**
- Né ngang đúng lúc. Hướng đâm được chốt sau telegraph, không bẻ góc liên tục theo người chơi.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

## 5. Farseer — Mini T3

- **Mob ID:** `TRIP_BOSS_FARSEER`
- **Số kỹ năng được mô tả:** 2

### 5.1. Tia Tâm Linh (`FarseerPsychicBeam`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 7 giây |
| Phạm vi | 14 block |
| Sát thương | 16 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Farseer nâng tay hoặc trượng, tạo lõi năng lượng trước ngực rồi bắn tia thẳng đến mục tiêu. Beam tồn tại ngắn, không quét vô hạn.

**VFX / âm thanh đề xuất**
- Lõi psychic hình cầu, đường beam có lõi sáng và viền hạt tím/xanh; điểm va chạm lóe sáng; âm thanh năng lượng cao dần trước khi bắn.

**Cách né và yêu cầu gameplay**
- Né khỏi đường ngắm khi thấy tia ngắm xuất hiện. Beam phải có chiều rộng nhỏ và kết thúc ở tầm 14 block.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 5.2. Nghiền Nát Tâm Trí (`FarseerMindShatter`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 11 giây |
| Phạm vi | 9 block |
| Sát thương | 15 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Farseer dang hai tay, tạo một xung tâm trí lan tỏa từ cơ thể. Sóng xung kích mở rộng theo vòng, tạo cảm giác áp lực tinh thần thay vì vụ nổ vật lý.

**VFX / âm thanh đề xuất**
- Vòng sóng bán trong suốt, hạt end_rod/witch; các mảnh rune vỡ bay ra; vòng cảnh báo mở rộng trên mặt đất trước xung kích.

**Cách né và yêu cầu gameplay**
- Rút khỏi bán kính 9 block hoặc né khỏi vùng đánh nếu kỹ năng được triển khai dạng cung. Không làm mờ màn hình quá mạnh gây khó chịu.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

## 6. Magnetron — Mini T3

- **Mob ID:** `TRIP_BOSS_MAGNETRON`
- **Số kỹ năng được mô tả:** 2

### 6.1. Lực Hút Từ Trường (`MagnetronMagneticPull`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 7.5 giây |
| Phạm vi | 10 block |
| Sát thương | 14 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Magnetron mở hai tay, các mảnh sắt/đá nhỏ quanh đấu trường rung lên rồi bị hút về phía lõi ngực. Người chơi trong vùng bị kéo nhẹ về tâm trước khi xung điện gây sát thương.

**VFX / âm thanh đề xuất**
- Các mảnh item_display/block_display bay theo quỹ đạo hội tụ; đường sức từ dạng vòng cung; lõi ngực sáng dần; vòng cảnh báo rộng dưới chân.

**Cách né và yêu cầu gameplay**
- Người chơi có thể chạy ra rìa vùng hút hoặc dùng địa hình chắn tầm nhìn nếu có. Lực kéo cần giới hạn, không kéo xuyên tường hoặc kéo vào hố chết.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 6.2. Tia Phân Cực Sấm Sét (`MagnetronPolarityBeam`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 11 giây |
| Phạm vi | 12 block |
| Sát thương | 18 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Magnetron xoay một cánh tay, hai cực năng lượng trái dấu hình thành rồi phóng tia điện theo đường thẳng. Tia có một nhịp nạp điện dễ nhận biết.

**VFX / âm thanh đề xuất**
- Hai vòng cực tính trái màu quay quanh tay; đường beam dạng tia sét phân nhánh nhỏ; điểm va chạm có burst điện và âm thanh hồ quang.

**Cách né và yêu cầu gameplay**
- Né ngang khỏi đường beam. Nhánh điện phụ chỉ là trang trí hoặc sát thương rất thấp, không được đánh trúng người chơi ngoài vùng đã báo trước.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

## 7. Mega Knight — Raid T2

- **Mob ID:** `TRIP_BOSS_MEGA_KNIGHT`
- **Số kỹ năng được mô tả:** 3

### 7.1. Nhảy Đập Chùy (`MegaLeapSlam`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 8.5 giây |
| Phạm vi | 6 block |
| Sát thương | 18 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Mega Knight nâng chùy qua đầu, khuỵu gối rồi nhảy lên và đập mạnh xuống vị trí mục tiêu đã khóa. Sau va chạm có một nhịp chấn động lan ra.

**VFX / âm thanh đề xuất**
- Vòng cảnh báo tại điểm đáp; bụi đá khi bật nhảy; vệt chùy; vòng shockwave lan sát mặt đất và mảnh đá văng.

**Cách né và yêu cầu gameplay**
- Rời khỏi điểm đáp hoặc nhảy qua sóng thấp nếu thiết kế có shockwave dạng vành. Tâm đập là vùng nguy hiểm chính.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 7.2. Xung Phong Thiết Giáp (`MegaIronCharge`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 12 giây |
| Phạm vi | 5 block |
| Sát thương | 16 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Boss hạ vai, ghì chùy sát thân và xông thẳng về phía trước. Đòn kết thúc bằng cú va chạm hoặc dừng lại sau quãng đường ngắn.

**VFX / âm thanh đề xuất**
- Đường cảnh báo hình chữ nhật, bụi kéo dài sau chân, vệt kim loại ở vai và cú lóe va chạm tại điểm dừng.

**Cách né và yêu cầu gameplay**
- Né ngang khỏi đường xung phong. Chốt hướng sau telegraph để người chơi có thể đọc đường lao.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 7.3. Liên Hoàn Địa Chấn (`MegaQuakeCombo`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 24 giây |
| Phạm vi | 10 block |
| Sát thương | 24 |
| Telegraph | 1.4 giây |

**Trình tự hoạt ảnh / hành động**
- Ultimate gồm ba nhịp: giơ chùy tích lực, đập lần một tạo vòng chấn động gần; xoay người đập lần hai tạo cung rộng; nhảy/đập kết thúc tạo shockwave lớn. Nhịp cuối là sát thương chính hoặc mỗi nhịp có sát thương đã cân bằng riêng.

**VFX / âm thanh đề xuất**
- Vòng cảnh báo lớn 10 block chia nhịp; nứt đất dạng tia từ tâm; bụi đá dày ở mỗi cú đập; nhịp cuối có vòng shockwave sáng hơn và âm thanh trầm.

**Cách né và yêu cầu gameplay**
- Người chơi phải đọc nhịp và di chuyển giữa các lần đập, không chỉ chạy thẳng ra xa. Giữ tổng sát thương không vượt mức 24 nếu con số gốc là tổng sát thương của chiêu.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

## 8. Redstone Golem — Raid T2

- **Mob ID:** `TRIP_BOSS_REDSTONE_GOLEM`
- **Số kỹ năng được mô tả:** 3

### 8.1. Đập Đất Lõi Redstone (`RedstoneSlam`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 8 giây |
| Phạm vi | 6 block |
| Sát thương | 16 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Golem giơ nắm đấm có lõi redstone, đập xuống đất và tạo các tia dung nham/đường năng lượng chạy trên mặt đất quanh điểm va chạm.

**VFX / âm thanh đề xuất**
- Lõi ngực và nắm đấm đỏ sáng; vòng cảnh báo đỏ cam; vết nứt đỏ lan ra theo nhánh ngắn; lava particles chỉ ở điểm nứt.

**Cách né và yêu cầu gameplay**
- Né khỏi vùng vòng tròn và tránh các nhánh nứt được báo trước. Không đặt lava thật kéo dài gây phá địa hình.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 8.2. Bãi Mìn Redstone (`RedstoneMineField`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 13 giây |
| Phạm vi | 9 block |
| Sát thương | 18 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Golem cắm tay xuống đất, đánh dấu một cụm mìn redstone theo mô hình vòng hoặc lưới. Sau thời gian chờ ngắn, các điểm mìn phát nổ lần lượt.

**VFX / âm thanh đề xuất**
- Các điểm mìn có block_display nhỏ hoặc hạt redstone; mỗi điểm nhấp nháy tăng tốc; đường nối giữa mìn cho biết thứ tự nổ; tiếng click/nạp điện.

**Cách né và yêu cầu gameplay**
- Rời các ô được đánh dấu hoặc di chuyển theo khoảng trống giữa các cụm. Cần hiển thị rõ tất cả vị trí nổ trước khi kích hoạt.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 8.3. Quá Tải Lõi Lò (`RedstoneOverload`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 26 giây |
| Phạm vi | 12 block |
| Sát thương | 26 |
| Telegraph | 1.4 giây |

**Trình tự hoạt ảnh / hành động**
- Golem đứng yên nạp năng lượng vào lõi ngực, các đường redstone trên cơ thể sáng dần. Sau telegraph, lõi phát nổ thành sóng xung kích tròn và đẩy văng người chơi.

**VFX / âm thanh đề xuất**
- Lõi ngực chuyển từ đỏ sang trắng cam; vòng cảnh báo 12 block; hạt redstone dust và flash; sóng xung kích nhiều lớp lan từ tâm.

**Cách né và yêu cầu gameplay**
- Thoát khỏi bán kính trước khi nổ hoặc núp sau vật cản nếu thiết kế cho phép chặn. Không để sóng nổ gây sát thương qua nhiều lớp liên tiếp ngoài mức 26.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

## 9. Shogun — Raid T3

- **Mob ID:** `TRIP_BOSS_SHOGUN`
- **Số kỹ năng được mô tả:** 3

### 9.1. Lướt Cư Hợp (`ShogunIaidoDash`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 7.5 giây |
| Phạm vi | 6 block |
| Sát thương | 20 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Shogun hạ thấp trọng tâm, tay đặt lên chuôi kiếm, rút kiếm trong một nhịp cực nhanh rồi lướt xuyên qua vị trí mục tiêu. Sau khi vượt qua, Shogun dừng lại và tra kiếm vào vỏ.

**VFX / âm thanh đề xuất**
- Vệt kiếm sáng mảnh, afterimage đỏ nhạt của Shogun, đường dash thẳng và một lát cắt lóe sáng đúng thời điểm rút kiếm. Âm thanh rút kiếm rõ nét.

**Cách né và yêu cầu gameplay**
- Né vuông góc khỏi đường dash. Đừng để boss tự xoay 180 độ trong lúc lao; hướng phải được khóa sau telegraph.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 9.2. Phản Đòn Kiếm Thánh (`ShogunParryCounter`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 11 giây |
| Phạm vi | 5 block |
| Sát thương | 18 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Shogun dựng kiếm trước mặt vào thế thủ. Nếu người chơi ở gần trong thời điểm phản đòn, Shogun gạt đòn rồi phản kích bằng một nhát chém nhanh. Đây là chiêu phản công có tư thế phòng thủ rõ ràng.

**VFX / âm thanh đề xuất**
- Vòng kiếm mỏng quanh thân, tia sáng tại lưỡi kiếm khi parry thành công, cung chém ngắn ở nhịp phản kích. Âm thanh kim loại va chạm rồi tiếng rút kiếm.

**Cách né và yêu cầu gameplay**
- Không lao vào đánh cận chiến trong cửa sổ phản đòn; lùi hoặc chờ thế thủ kết thúc. Cần có thời gian parry rõ, không phản đòn tức thời không báo trước.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 9.3. Huyết Phong Bão Kiếm (`ShogunCrimsonStorm`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 24 giây |
| Phạm vi | 11 block |
| Sát thương | 28 |
| Telegraph | 1.4 giây |

**Trình tự hoạt ảnh / hành động**
- Shogun mở hai tay, nhiều thanh kiếm 3D đỏ đen xuất hiện quanh cơ thể theo vòng quỹ đạo. Kiếm bay lơ lửng một nhịp, đồng loạt chĩa mũi về phía vùng mục tiêu rồi phóng ra theo nhiều làn. Cuối cùng Shogun lao xuyên qua tâm bão kiếm bằng một nhát chém kết thúc.

**VFX / âm thanh đề xuất**
- Bắt buộc nhìn thấy rõ từng thanh kiếm 3D: xoay quanh boss, phát sáng ở chuôi/lưỡi, có đường bay riêng và va chạm rõ. Vòng cảnh báo 11 block chia thành các hành lang an toàn/nguy hiểm; âm thanh kiếm rung và tiếng phóng đồng loạt.

**Cách né và yêu cầu gameplay**
- Người chơi đọc khe hở giữa các làn kiếm và di chuyển sang hành lang an toàn. Không dùng một cụm particle thay cho kiếm 3D; số kiếm phải đủ nhìn thấy nhưng giới hạn để tránh lag.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

## 10. The Immortal — Dungeon T2

- **Mob ID:** `TRIP_BOSS_THE_IMMORTAL`
- **Số kỹ năng được mô tả:** 3

### 10.1. Độn Thổ Tập Kích (`ImmortalBurrowAmbush`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 8.5 giây |
| Phạm vi | 6 block |
| Sát thương | 15 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Immortal chìm xuống đất hoặc biến mất trong lớp bụi linh hồn, di chuyển ngầm về phía người chơi rồi trồi lên bằng cú đánh bất ngờ. Điểm trồi lên phải được báo trước.

**VFX / âm thanh đề xuất**
- Vệt đất/linh hồn chạy dưới mặt đất; điểm trồi lên có vòng cảnh báo và hạt soul; bụi bắn tung khi boss xuất hiện.

**Cách né và yêu cầu gameplay**
- Rời khỏi điểm trồi lên khi vòng cảnh báo hiện rõ. Không cho boss xuất hiện ngay dưới người chơi mà không có dấu hiệu.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 10.2. Cắn Xé Linh Hồn (`ImmortalSoulBite`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 11.5 giây |
| Phạm vi | 5 block |
| Sát thương | 17 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Boss há miệng, hút một dải linh hồn về phía hàm rồi lao tới cắn mục tiêu ở cự ly gần. Đòn có thể tạo cảm giác hút nhẹ trước cú cắn nhưng không kéo quá mạnh.

**VFX / âm thanh đề xuất**
- Linh hồn màu xanh lục lam bị hút vào miệng; hàm phát sáng; vệt cắn hình cung; burst soul khi trúng.

**Cách né và yêu cầu gameplay**
- Lùi khỏi tầm cắn hoặc né sang bên khi boss lao tới. Hiệu ứng hút chỉ nên là tín hiệu, không được thay thế cửa sổ né.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 10.3. Sóng Bất Tử (`ImmortalUndyingSurge`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 23 giây |
| Phạm vi | 10 block |
| Sát thương | 22 |
| Telegraph | 1.4 giây |

**Trình tự hoạt ảnh / hành động**
- Immortal ngẩng đầu phát tiếng gầm, năng lượng undead dâng lên từ mặt đất rồi bùng thành vòng sóng đẩy lùi. Có thể thêm các bóng linh hồn thoáng xuất hiện ở rìa vòng.

**VFX / âm thanh đề xuất**
- Vòng soul_fire/soul màu xanh lục, bóng linh hồn mờ, mặt đất phát sáng theo vòng tròn và một xung sáng khi nổ.

**Cách né và yêu cầu gameplay**
- Thoát khỏi bán kính hoặc chuẩn bị chống đẩy lùi. Giữ hiệu ứng linh hồn trang trí không gây thêm sát thương ngoài chỉ số gốc.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

## 11. Grimgar — Dungeon T2

- **Mob ID:** `TRIP_BOSS_GRIMGAR`
- **Số kỹ năng được mô tả:** 3

### 11.1. Chùy Nghiền Địa Chấn (`GrimgarEarthquakeSmash`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 7.5 giây |
| Phạm vi | 7 block |
| Sát thương | 18 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Grimgar giơ chùy hai tay, đập xuống theo phương thẳng đứng rồi tạo đường nứt lan ra phía trước. Cú đập có trọng lượng lớn, hoạt ảnh cần chậm và rõ.

**VFX / âm thanh đề xuất**
- Vòng cảnh báo dưới chân, nứt đất dạng đường, bụi đá và mảnh đá bật lên; âm thanh va chạm trầm.

**Cách né và yêu cầu gameplay**
- Né khỏi vùng quanh điểm đập và tránh đường nứt. Không dùng hoạt ảnh quá nhanh khiến người chơi không kịp đọc.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 11.2. Bổ Rìu Cuồng Nộ (`GrimgarFrenzyCleave`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 10 giây |
| Phạm vi | 6 block |
| Sát thương | 16 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Grimgar kéo rìu về sau, xoay thân và bổ chéo xuống. Có thể nối hai nhát bổ trái/phải nếu tổng sát thương vẫn tuân thủ thông số đã chốt.

**VFX / âm thanh đề xuất**
- Vệt rìu hình cung rộng, afterimage ngắn, bụi và mảnh vụn ở điểm chém; tiếng rìu xé gió.

**Cách né và yêu cầu gameplay**
- Né về phía ngoài cung chém hoặc lùi khỏi tầm. Cung chém phải khớp hướng rìu trong animation.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 11.3. Chiến Tướng Càn Quét (`GrimgarWarlordRampage`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 22 giây |
| Phạm vi | 10 block |
| Sát thương | 24 |
| Telegraph | 1.4 giây |

**Trình tự hoạt ảnh / hành động**
- Grimgar gầm, dậm chân tạo vòng chấn động, sau đó lao càn quét một đoạn và kết thúc bằng cú bổ rìu. Ultimate có ba nhịp: gầm báo hiệu, càn quét, đòn kết thúc.

**VFX / âm thanh đề xuất**
- Vòng cảnh báo 10 block, bụi đất dày, vệt lao màu nâu đỏ, cung rìu cuối có particle lớn và camera shake chỉ ở mức âm thanh/visual nhẹ.

**Cách né và yêu cầu gameplay**
- Né khỏi đường càn quét rồi tránh vùng bổ cuối. Các nhịp phải có khoảng nghỉ ngắn để người chơi phản ứng.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

## 12. Morbex — Dungeon T3

- **Mob ID:** `TRIP_BOSS_MORBEX`
- **Số kỹ năng được mô tả:** 3

### 12.1. Loạt Đạn Kinh Hoàng (`MorbexDreadBarrage`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 7.5 giây |
| Phạm vi | 14 block |
| Sát thương | 18 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Morbex giơ tay hoặc trượng, tạo nhiều viên đạn hắc ám rồi bắn thành loạt theo hình quạt hẹp. Mỗi viên có quỹ đạo riêng nhưng vùng nguy hiểm được báo trước.

**VFX / âm thanh đề xuất**
- Các orb tím đen có lõi sáng, đường bay dạng vệt khói, dấu cảnh báo hình quạt trên mặt đất; impact tạo burst nhỏ.

**Cách né và yêu cầu gameplay**
- Né ngang khỏi hình quạt hoặc luồn qua khoảng trống giữa các viên. Không bắn dày đến mức không còn khe né.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 12.2. Nghi Lễ Hư Không (`MorbexVoidRitual`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 11.5 giây |
| Phạm vi | 9 block |
| Sát thương | 20 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Morbex dựng một vòng nghi lễ dưới chân mục tiêu hoặc vị trí đã khóa, các ký hiệu xoay ngược chiều rồi vùng hư không phát nổ từ tâm.

**VFX / âm thanh đề xuất**
- Vòng rune tím đen nhiều lớp, hạt portal, cột năng lượng ngắn; tâm vòng tối lại trước khi nổ; âm thanh tụ lực trầm.

**Cách né và yêu cầu gameplay**
- Rời khỏi vòng nghi lễ trước khi tâm phát nổ. Vòng phải hiển thị đủ lâu và tương phản với nền dungeon.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 12.3. Gặt Hái Linh Hồn (`MorbexSoulHarvest`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 23 giây |
| Phạm vi | 13 block |
| Sát thương | 26 |
| Telegraph | 1.4 giây |

**Trình tự hoạt ảnh / hành động**
- Morbex triệu hồi lưỡi hái linh hồn khổng lồ, kéo thành một đường quét ngang rộng trước mặt. Sau cú quét chính, một làn linh hồn chạy tiếp ra ngoài rìa vùng ảnh hưởng.

**VFX / âm thanh đề xuất**
- Lưỡi hái 3D hoặc display lớn xuất hiện cạnh boss, quỹ đạo quét cong rõ; vòng cảnh báo 13 block; linh hồn bị hút theo lưỡi hái và burst ở cuối đường quét.

**Cách né và yêu cầu gameplay**
- Né về phía sau boss hoặc ra ngoài cung quét. Không để lưỡi hái xuyên qua toàn bộ đấu trường nếu không có hành lang né.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

## 13. Blighted Marrow — Dungeon T3

- **Mob ID:** `TRIP_BOSS_BLIGHTED_MARROW`
- **Số kỹ năng được mô tả:** 3

### 13.1. Bùng Nổ Dịch Bệnh (`MarrowPlagueNova`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 8 giây |
| Phạm vi | 8 block |
| Sát thương | 17 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Marrow co rúm, các khe xương phát sáng xanh bệnh dịch rồi giải phóng một đợt nova từ cơ thể. Sóng nổ lan đều theo vòng.

**VFX / âm thanh đề xuất**
- Vòng cảnh báo xanh lục bẩn, hạt sneeze/witch và mảnh xương, tâm sáng lên trước khi vòng bung ra.

**Cách né và yêu cầu gameplay**
- Rút khỏi bán kính 8 block. Màu cảnh báo phải khác màu nền và không gây nhầm với hiệu ứng độc trang trí.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 13.2. Chém Mục Rữa (`MarrowBlightCleave`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 10.5 giây |
| Phạm vi | 6 block |
| Sát thương | 18 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Boss kéo vũ khí xương mục rữa ngang thân rồi chém chéo, để lại vệt dịch bệnh trên đường chém. Đòn là cung gần, nhanh nhưng có tư thế lấy đà.

**VFX / âm thanh đề xuất**
- Vệt chém xanh ô liu, mảnh xương nhỏ, giọt dịch bệnh ở điểm va chạm; đường cung hiện rõ theo hướng vũ khí.

**Cách né và yêu cầu gameplay**
- Né khỏi cung chém. Vệt dịch tồn tại sau đòn chỉ nên là trang trí hoặc vùng nguy hiểm riêng phải có telegraph độc lập.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 13.3. Bão Ôn Dịch (`MarrowPestilenceStorm`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 23 giây |
| Phạm vi | 12 block |
| Sát thương | 25 |
| Telegraph | 1.4 giây |

**Trình tự hoạt ảnh / hành động**
- Marrow nâng hai tay, các cột bào tử mọc lên quanh đấu trường theo vòng; sau nhịp cảnh báo, bào tử nổ thành nhiều đợt liên tiếp. Tâm boss là điểm xuất phát của cơn bão.

**VFX / âm thanh đề xuất**
- Các vùng tròn đánh dấu từng cụm bào tử, hạt xanh vàng xoáy, cột khói ngắn; nhịp nổ tuần tự có ánh sáng và âm thanh báo trước.

**Cách né và yêu cầu gameplay**
- Di chuyển qua các khoảng trống giữa cụm bào tử. Không phủ toàn bộ bán kính 12 block cùng lúc; cần có vùng an toàn nhìn thấy được.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

## 14. Blazing Devil — Dungeon T3

- **Mob ID:** `TRIP_BOSS_BLAZING_DEVIL`
- **Số kỹ năng được mô tả:** 3

### 14.1. Đinh Ba Địa Ngục (`DevilHellfireTrident`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 7.5 giây |
| Phạm vi | 12 block |
| Sát thương | 19 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Blazing Devil rút hoặc triệu hồi đinh ba lửa, xoay cổ tay rồi ném theo đường thẳng. Đinh ba 3D bay xuyên không khí, cắm xuống đất hoặc biến mất sau khi trúng.

**VFX / âm thanh đề xuất**
- Đinh ba display có hình khối rõ, lõi lửa cam, vệt flame/smoke sau đuôi, điểm cắm tạo vòng lửa nhỏ.

**Cách né và yêu cầu gameplay**
- Né khỏi đường bay. Projectile phải có tốc độ và hitbox nhất quán, không gây sát thương xuyên vật cản nếu chưa được thiết kế.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 14.2. Lao Xuống Hỏa Ngục (`DevilInfernoDive`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 11 giây |
| Phạm vi | 8 block |
| Sát thương | 20 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Boss bật lên hoặc biến thành vệt lửa, lao xuống vị trí người chơi đã khóa rồi tạo vụ nổ lửa cục bộ. Cần thấy rõ giai đoạn boss rời mặt đất và điểm rơi.

**VFX / âm thanh đề xuất**
- Vệt lửa kéo dài theo đường bay, bóng/marker điểm đáp, vòng cảnh báo cam đỏ, cột lửa ngắn khi tiếp đất.

**Cách né và yêu cầu gameplay**
- Rời khỏi điểm đáp. Không đặt lửa thật hoặc block magma vĩnh viễn; chỉ dùng hiệu ứng tạm thời để không phá địa hình.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 14.3. Tân Tinh Lưu Huỳnh (`DevilBrimstoneNova`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 23 giây |
| Phạm vi | 13 block |
| Sát thương | 27 |
| Telegraph | 1.4 giây |

**Trình tự hoạt ảnh / hành động**
- Devil gom lửa lưu huỳnh vào lõi, cơ thể phát sáng mạnh rồi giải phóng nova lớn. Có thể tạo 2 vòng nổ liên tiếp, vòng ngoài là hiệu ứng, vòng trong/ngoài có vùng sát thương được tính đúng một lần.

**VFX / âm thanh đề xuất**
- Lõi vàng lưu huỳnh, vòng cảnh báo 13 block, hạt flame/smoke, các tia lửa bắn ra theo hướng; âm thanh nạp lửa rồi nổ trầm.

**Cách né và yêu cầu gameplay**
- Thoát khỏi bán kính trước khi nova bung. Không dùng particle lửa dày che mất đường biên cảnh báo.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

## 15. The Forsaken — Dungeon T4

- **Mob ID:** `TRIP_BOSS_THE_FORSAKEN`
- **Số kỹ năng được mô tả:** 3

### 15.1. Tiếng Thét Sóng Âm (`ForsakenSonicScreech`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 8 giây |
| Phạm vi | 15 block |
| Sát thương | 24 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Forsaken ngửa đầu, nén âm thanh trong lồng ngực rồi phát ra một luồng sóng âm hình nón hoặc đường thẳng rộng dần. Đòn phải có cảm giác âm thanh áp đảo nhưng đường nguy hiểm vẫn đọc được.

**VFX / âm thanh đề xuất**
- Vòng sóng âm đồng tâm, hạt sculk/soul, méo hình bằng particle ring; vùng hình nón hiện rõ bằng đường biên xanh lam nhạt; âm thanh screech riêng.

**Cách né và yêu cầu gameplay**
- Né sang hai bên khỏi hình nón hoặc núp sau vật cản nếu line-of-sight được áp dụng. Không làm hiệu ứng màn hình che tầm nhìn quá lâu.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 15.2. Vồ Bóng Tối (`ForsakenShadowPounce`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 10.5 giây |
| Phạm vi | 8 block |
| Sát thương | 22 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Forsaken chìm vào bóng tối trong khoảnh khắc, xuất hiện ở vị trí lấy đà rồi vồ tới mục tiêu. Cú vồ kết thúc bằng đòn cào hoặc va chạm mạnh.

**VFX / âm thanh đề xuất**
- Bóng đen thấp dưới đất, hai mắt sáng báo vị trí, đường dash tối và vòng cảnh báo điểm đáp; impact có hạt sculk.

**Cách né và yêu cầu gameplay**
- Né khỏi hướng vồ và không đứng sát tường. Điểm xuất hiện trước khi vồ phải được đánh dấu để tránh cảm giác dịch chuyển không thể né.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 15.3. Bóng Tối Vực Thẳm (`ForsakenAbyssalDarkness`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 24 giây |
| Phạm vi | 14 block |
| Sát thương | 30 |
| Telegraph | 1.4 giây |

**Trình tự hoạt ảnh / hành động**
- Forsaken hút ánh sáng về phía mình, đấu trường tối đi trong thời gian ngắn; các vùng bóng tối xuất hiện theo vòng. Sau telegraph, một đợt sóng hắc ám quét qua toàn vùng rồi ánh sáng trở lại.

**VFX / âm thanh đề xuất**
- Vòng cảnh báo xanh đen viền sáng, các vệt sculk bò trên mặt đất, tâm tối sâu; khi kích hoạt có flash tím/xanh và âm thanh trầm.

**Cách né và yêu cầu gameplay**
- Giữ vùng nguy hiểm có đường biên sáng đủ rõ dù nền tối. Không làm tối toàn màn hình đến mức người chơi không thấy lối né.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

## 16. Warped Mosco — World T3

- **Mob ID:** `TRIP_BOSS_WARPED_MOSCO`
- **Số kỹ năng được mô tả:** 3

### 16.1. Vồ Đập Trọng Lực (`MoscoPounceSlam`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 7.5 giây |
| Phạm vi | 7 block |
| Sát thương | 20 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Mosco co cánh, gập thân và bật vọt tới vị trí mục tiêu rồi đập cả thân xuống. Cánh bung mạnh khi chạm đất, tạo cú dội trọng lực.

**VFX / âm thanh đề xuất**
- Bóng cánh mở rộng, vòng cảnh báo điểm đáp, bụi đỏ tím và shockwave thấp; âm thanh cánh đập nặng.

**Cách né và yêu cầu gameplay**
- Né khỏi điểm đáp. Vì boss có hình thể lớn, hitbox sát thương cần khớp footprint thực tế, không chỉ khớp tâm entity.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 16.2. Phun Tia Huyết Tương (`MoscoHemolymphSpray`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 11 giây |
| Phạm vi | 12 block |
| Sát thương | 18 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Mosco mở miệng hoặc tuyến huyết tương, phun một luồng dịch thành hình nón. Có thể chia thành các tia ngắn liên tiếp để tạo nhịp né.

**VFX / âm thanh đề xuất**
- Projectile/stream màu đỏ tím, hạt dịch bắn ra theo hình nón, đường biên hình quạt trên mặt đất và tiếng phun áp lực.

**Cách né và yêu cầu gameplay**
- Né sang bên ngoài hình nón hoặc lùi khỏi tầm. Không tạo chất lỏng thật làm thay đổi địa hình.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 16.3. Cuồng Huyết (`MoscoBloodFrenzy`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 23 giây |
| Phạm vi | 11 block |
| Sát thương | 28 |
| Telegraph | 1.4 giây |

**Trình tự hoạt ảnh / hành động**
- Mosco co cánh quanh thân, hút các hạt huyết tương về lõi rồi bung cánh tạo vòng nổ. Sau đó có thể tăng tốc ngắn để tạo cảm giác cuồng nộ, nhưng buff cần tách khỏi sát thương của ultimate.

**VFX / âm thanh đề xuất**
- Hào quang huyết tương đỏ sẫm, vòng cảnh báo 11 block, cánh bung với vệt đỏ, hạt máu bay xoáy vào tâm rồi nổ ra.

**Cách né và yêu cầu gameplay**
- Thoát khỏi vòng nổ trước khi cánh bung. Nếu có pha tăng tốc tiếp theo, phải hiển thị trạng thái cuồng nộ và không cộng thêm sát thương ngoài cân bằng.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

## 17. Hullbreaker — World T4

- **Mob ID:** `TRIP_BOSS_HULLBREAKER`
- **Số kỹ năng được mô tả:** 3

### 17.1. Lao Vực Sâu (`HullbreakerAbyssalLunge`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 8 giây |
| Phạm vi | 12 block |
| Sát thương | 22 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Hullbreaker hạ thấp thân, tích áp lực nước trước mặt rồi lao về phía trước. Cú lao tạo một luồng nước nén, kết thúc bằng va chạm nặng.

**VFX / âm thanh đề xuất**
- Dòng nước kéo dài sau thân, vòng cảnh báo dạng hành lang, hạt bubble/splash và một vòng áp lực ở điểm dừng.

**Cách né và yêu cầu gameplay**
- Né ngang khỏi hành lang lao. Hitbox nên theo thân quái rộng nhưng không vượt quá đường cảnh báo.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 17.2. Xoáy Nước Khổng Lồ (`HullbreakerMaelstrom`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 11 giây |
| Phạm vi | 10 block |
| Sát thương | 20 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Hullbreaker xoay thân hoặc giơ vũ khí tạo xoáy nước ở mặt đất. Xoáy kéo người chơi nhẹ về tâm rồi phát nổ thành cột nước.

**VFX / âm thanh đề xuất**
- Vòng xoáy nhiều lớp, bubble column, hạt nước quay theo quỹ đạo; tâm xoáy sáng lên trước khi bùng.

**Cách né và yêu cầu gameplay**
- Rời khỏi vùng xoáy hoặc chạy ngược hướng hút. Lực hút phải vừa phải và có giới hạn khoảng cách.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 17.3. Áp Suất Hủy Diệt (`HullbreakerDepthCrush`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 25 giây |
| Phạm vi | 14 block |
| Sát thương | 30 |
| Telegraph | 1.4 giây |

**Trình tự hoạt ảnh / hành động**
- Boss nâng hai chi trước, nước quanh đấu trường như bị ép xuống; sau telegraph, áp lực dồn vào vùng tròn rồi bùng thành sóng nước nặng. Có thể chia vùng tâm và vành ngoài để tạo lựa chọn né.

**VFX / âm thanh đề xuất**
- Vòng cảnh báo 14 block xanh biển đậm, cột bong bóng nén xuống, gợn sóng hướng tâm; thời điểm nổ có flash trắng xanh và âm thanh áp suất.

**Cách né và yêu cầu gameplay**
- Thoát khỏi vùng được đánh dấu hoặc chọn vùng an toàn được giữ trống. Không để hiệu ứng nước che hoàn toàn mặt đất.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

## 18. Tremorzilla — World T4

- **Mob ID:** `TRIP_BOSS_TREMORZILLA`
- **Số kỹ năng được mô tả:** 3

### 18.1. Hơi Thở Nguyên Tử (`TremorAtomicBreath`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 9 giây |
| Phạm vi | 18 block |
| Sát thương | 28 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Tremorzilla ngẩng đầu, các gai/lò phản ứng trên lưng sáng tuần tự từ đuôi lên cổ. Nó giữ đầu hướng về mục tiêu rồi phóng luồng hơi thở nguyên tử thẳng dài 18 block. Beam có thể quét một góc nhỏ nhưng phải chậm và có báo trước.

**VFX / âm thanh đề xuất**
- Lõi miệng sáng trắng xanh, gai lưng phát sáng tuần tự, beam có lõi sáng và viền hạt điện/năng lượng, điểm va chạm tạo burst nguyên tử.

**Cách né và yêu cầu gameplay**
- Né khỏi trục beam trước khi bắn hoặc di chuyển ngang nếu beam quét chậm. Không xoay beam tức thì theo người chơi sau khi đã khai hỏa.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 18.2. Quất Đuôi Địa Chấn (`TremorTailQuake`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 12 giây |
| Phạm vi | 10 block |
| Sát thương | 24 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Tremorzilla xoay hông, kéo đuôi sang một bên rồi quật mạnh theo cung rộng. Cú quật tạo sóng địa chấn chạy ngang mặt đất.

**VFX / âm thanh đề xuất**
- Đuôi có afterimage, cung cảnh báo theo hướng quật, bụi đất kéo dài, vòng shockwave thấp chạy ra từ điểm chạm.

**Cách né và yêu cầu gameplay**
- Né về phía trước/sau ngoài cung đuôi hoặc nhảy qua shockwave nếu nó là vành thấp. Cung đánh phải tương ứng chiều dài đuôi.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 18.3. Tan Chảy Lò Phản Ứng (`TremorNuclearMeltdown`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 27 giây |
| Phạm vi | 15 block |
| Sát thương | 36 |
| Telegraph | 1.4 giây |

**Trình tự hoạt ảnh / hành động**
- Tremorzilla gầm, đứng vững và kích hoạt lõi phản ứng. Gai lưng sáng đỏ rồi trắng, mặt đất quanh chân xuất hiện vòng cảnh báo. Sau thời gian nạp, nó giải phóng vụ nổ hạt nhân dạng sóng cầu thấp lan rộng.

**VFX / âm thanh đề xuất**
- Lõi ngực/lưng phát sáng theo cấp độ, vòng cảnh báo 15 block, cột năng lượng hướng lên, shockwave nhiều lớp, hạt điện và bụi nóng. Âm thanh nạp lõi tăng dần rồi nổ lớn.

**Cách né và yêu cầu gameplay**
- Rời khỏi bán kính trước khi nổ. Hiệu ứng phải hoành tráng nhưng không che ranh giới an toàn; không tạo lửa thật hoặc phá block.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

## 19. Void Worm — World T4

- **Mob ID:** `TRIP_BOSS_VOID_WORM`
- **Số kỹ năng được mô tả:** 3

### 19.1. Chùm Tia Hư Vô (`VoidWormBeam`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 8.5 giây |
| Phạm vi | 16 block |
| Sát thương | 26 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Void Worm nâng đầu, mở miệng và tạo lõi hư vô trước khi bắn beam thẳng. Đầu có thể xoay khóa hướng mục tiêu, nhưng hướng bắn phải cố định khi kết thúc telegraph.

**VFX / âm thanh đề xuất**
- Lõi đen tím viền sáng, beam thẳng có hạt portal bị hút vào, điểm va chạm tạo vết nứt không gian nhỏ.

**Cách né và yêu cầu gameplay**
- Né ngang khỏi trục beam. Giữ beam mảnh, dễ nhận biết và giới hạn đúng 16 block.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 19.2. Siết Chặt Vòng Xà (`VoidWormCoilCrush`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 11.5 giây |
| Phạm vi | 9 block |
| Sát thương | 24 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Void Worm cuộn thân thành vòng cung hoặc vòng khép hờ quanh khu vực mục tiêu, sau đó siết nhanh vào trong. Không nhất thiết dựng vòng thân kín hoàn toàn nếu gây kẹt đường đi.

**VFX / âm thanh đề xuất**
- Các đoạn thân chuyển động theo thứ tự, vòng cảnh báo co dần, hạt portal và bụi tím chạy dọc thân; âm thanh thân quái siết mạnh.

**Cách né và yêu cầu gameplay**
- Thoát khỏi vùng vòng trước khi khép lại. Không dịch chuyển thân xuyên qua người chơi hoặc block; cần kiểm tra collision và lối thoát.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 19.3. Sụp Đổ Không Gian (`VoidWormRiftCollapse`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 25 giây |
| Phạm vi | 15 block |
| Sát thương | 34 |
| Telegraph | 1.4 giây |

**Trình tự hoạt ảnh / hành động**
- Void Worm mở một khe nứt hư vô trên mặt đất. Các mảnh không gian/đá bị hút vào tâm, vùng nguy hiểm co lại rồi phát nổ thành xung lực cuối.

**VFX / âm thanh đề xuất**
- Rift dài hoặc vòng lớn màu tím đen, viền portal sáng, hạt bị hút hướng tâm, block_display mảnh vỡ bay vào khe; tâm lóe sáng trước khi sụp.

**Cách né và yêu cầu gameplay**
- Di chuyển ra khỏi vùng rift hoặc tránh tâm hút. Đừng kéo người chơi vào tâm quá mạnh khiến telegraph không còn ý nghĩa.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

## 20. Luxtructosaurus — Apex World T5

- **Mob ID:** `TRIP_BOSS_LUXTRUCTOSAURUS`
- **Số kỹ năng được mô tả:** 3

### 20.1. Núi Lửa Phun Trào (`LuxVolcanicEruption`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 8.5 giây |
| Phạm vi | 12 block |
| Sát thương | 28 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Luxtructosaurus dậm chân, năng lượng magma chạy dọc các khe giáp rồi các cột núi lửa phun lên tại nhiều điểm đã đánh dấu. Các điểm phun nên kích hoạt so le để tạo đường né.

**VFX / âm thanh đề xuất**
- Các vết nứt magma cam đỏ, marker tròn tại điểm phun, cột lava particle, mảnh đá nóng và âm thanh địa chấn.

**Cách né và yêu cầu gameplay**
- Di chuyển khỏi marker trước khi cột phun. Các điểm nổ phải có vùng an toàn giữa chúng; không rải ngẫu nhiên không thể đọc.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 20.2. Giẫm Thiên Thạch (`LuxMeteorStomp`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 12 giây |
| Phạm vi | 10 block |
| Sát thương | 26 |
| Telegraph | 0.8 giây |

**Trình tự hoạt ảnh / hành động**
- Luxtructosaurus nâng chân trước thật cao rồi giẫm xuống. Cú giẫm làm một khối thiên thạch/đá nóng rơi hoặc bật lên tại vùng mục tiêu, tạo vụ nổ cục bộ.

**VFX / âm thanh đề xuất**
- Chân phát sáng magma, bóng/marker thiên thạch trên mặt đất, vật thể thiên thạch 3D nếu dùng projectile display, bụi đá và vòng va chạm.

**Cách né và yêu cầu gameplay**
- Né khỏi điểm giẫm và tránh marker thiên thạch. Nếu dùng model thiên thạch, đảm bảo không che marker mặt đất.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

### 20.3. Đại Họa Diệt Chủng (`LuxExtinctionCataclysm`)

| Thuộc tính | Giá trị |
|---|---|
| Chu kỳ | 27 giây |
| Phạm vi | 16 block |
| Sát thương | 38 |
| Telegraph | 1.4 giây |

**Trình tự hoạt ảnh / hành động**
- Luxtructosaurus gầm, ngẩng đầu và tích tụ năng lượng vào các khe giáp. Đấu trường xuất hiện nhiều vết nứt magma theo vòng; sau telegraph, các cột dung nham bùng lên theo đợt và một sóng chấn động kết thúc quét toàn vùng. Đây là ultimate có mức sát thương cao nhất trong tài liệu.

**VFX / âm thanh đề xuất**
- Vòng cảnh báo lớn 16 block, nứt magma phân nhánh, cột lửa nhiều lớp, lõi sáng ở ngực/họng, sóng kết thúc màu cam trắng; âm thanh gầm, nạp năng lượng và nổ theo ba nhịp.

**Cách né và yêu cầu gameplay**
- Thoát khỏi vùng cảnh báo hoặc tìm hành lang an toàn giữa các đợt phun. Áp dụng Slowness II 4 giây và knockback theo tài liệu; tránh cộng thêm sát thương ẩn từ từng cột.

**Yêu cầu triển khai**
- Tách riêng các bước CAST, TELEGRAPH, EXECUTION, IMPACT và CLEANUP; không gộp toàn bộ vào một hiệu ứng tức thời.
- Chỉ áp dụng damage một lần cho mỗi mục tiêu trong một lần thi triển, trừ khi kỹ năng được thiết kế rõ là nhiều hit.
- Kiểm tra line-of-sight, khoảng cách, chiều cao địa hình và người chơi trong vùng trước khi gây sát thương.
- Khi boss chết hoặc skill bị hủy, phải xóa projectile/display/marker và dừng toàn bộ task liên quan.

---

## 3. Ma trận kiểm thử nghiệm thu

| Hạng mục | Điều kiện đạt |
|---|---|
| Telegraph | Đúng 0.8s cho kỹ năng thường và 1.4s cho Ultimate theo tài liệu gốc; vùng cảnh báo nhìn thấy rõ. |
| Hitbox | Khớp hình dạng đòn: line, cone, arc, circle hoặc projectile; không dùng một hitbox tròn cho mọi kỹ năng. |
| Damage | Mỗi mục tiêu nhận đúng sát thương cấu hình; không bị nhân đôi bởi particle/projectile phụ. |
| Knockback / potion | Đúng hiệu ứng và thời lượng được ghi trong tài liệu boss; không tự thêm debuff chưa được duyệt. |
| Animation sync | CAST, EXECUTION và IMPACT đồng bộ với BetterModel animation. |
| VFX readability | Người chơi phân biệt được loại đòn và vùng nguy hiểm trên nền dungeon/Nether/End. |
| Cleanup | Không còn display entity, projectile, marker hoặc task sau khi skill kết thúc/bị hủy. |
| Performance | Kiểm thử solo và party; giới hạn entity/particle; không gây tụt TPS khi nhiều boss hoặc nhiều projectile hoạt động. |
| Vanilla client | Người chơi không cài client mod; mọi model/texture hiển thị qua resource pack và hệ thống server-side đã chọn. |

## 4. Những điểm cần khóa trước khi viết YAML

1. Xác nhận mỗi kỹ năng AoE có hitbox tròn, hình quạt, đường thẳng hay nhiều vùng nối tiếp. Bán kính trong tài liệu không tự xác định hình dạng hitbox.
2. Xác nhận sát thương Ultimate là tổng sát thương của cả chuỗi hay sát thương của một lần nổ. Mặc định tài liệu này xem đó là tổng damage mục tiêu nhận từ một lần cast.
3. Chốt các kỹ năng có hiệu ứng kéo, hút, làm chậm, đẩy lùi hoặc vùng tồn tại sau va chạm. Không tự bổ sung hiệu ứng ngoài dữ liệu gốc.
4. Chốt animation keyframe và tên animation trong từng `.bbmodel` trước khi nối MythicMobs skill.
5. Chốt số lượng vũ khí/projectile hiển thị đồng thời và khoảng cách render. Với Shogun, ưu tiên khả năng nhìn rõ kiếm bay hơn số lượng kiếm quá dày.
6. Tạo test arena có nền sáng/tối khác nhau để kiểm tra telegraph, đặc biệt với Forsaken, Morbex, Void Worm và Blighted Marrow.

## 5. Nguồn thông số

- `HE_THONG_20_BOSS_STEP4.md`: danh sách boss, Mob ID, kỹ năng, chu kỳ, phạm vi, sát thương, Telegraph và cơ chế Phase.
- `STATUS.md`: nguồn sự thật duy nhất về kiến trúc triển khai 20 Boss (Datapack-First + MythicMobs/BetterModel rollback).
- Những mô tả animation, VFX, cách né và yêu cầu triển khai trong tài liệu này là **đề xuất thiết kế chi tiết**, cần được duyệt trước khi chuyển thành YAML chính thức.

