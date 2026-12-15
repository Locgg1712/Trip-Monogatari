# TRIP MONOGATARI — HỆ TRANG BỊ WARDEN / HELL / QUARTZ
## Thiết kế giáp, vũ khí, công cụ và Smithing Template
**Phiên bản thiết kế:** Draft 0.1  
**Mục tiêu:** Nâng cấp trực tiếp Netherite Equipment thành ba nhánh trang bị mới bằng Smithing Table, theo mô hình Smithing Template của Minecraft và cách mở rộng công thức của Stellarity.  
**Phạm vi:** Warden Armor, Hell Armor, Quartz Armor; vũ khí/công cụ cùng chủ đề; template, nguyên liệu, chỉ số, kỹ năng, nguồn thu thập và quy tắc cân bằng.

> **Trạng thái:** Toàn bộ chỉ số và kỹ năng mới trong tài liệu này là ĐỀ XUẤT để thử nghiệm, chưa phải cấu hình đã triển khai hoặc thông số chính thức của Stellarity. Bốn bộ Stellarity hiện có phải được giữ nguyên.

---

# 1. Nguyên tắc thiết kế chung

1. Ba bộ mới đều nâng cấp từ **Netherite Armor**. Không chế tạo trực tiếp từ Diamond.
2. Mỗi nhánh có một Smithing Template riêng và một Core riêng.
3. Smithing Table dùng ba ô:
   - Ô 1: Netherite armor hoặc vũ khí nền được chỉ định.
   - Ô 2: Template của nhánh.
   - Ô 3: Core/nguyên liệu nâng cấp.
4. Mỗi template áp dụng cho cả bốn món giáp cùng nhánh. Không cần bốn template khác nhau.
5. Template có thể nhân bản bằng công thức kiểu Minecraft:
   - Template ở ô giữa hàng trên.
   - Vật liệu nhân bản đặc trưng ở ô giữa.
   - 7 Diamond ở 7 ô còn lại.
   - Kết quả: 2 template.
6. Không thay đổi chỉ số, hiệu ứng, recipe hay nguồn lấy của Chorus Champion, Floral, Hallowed và Shulker thuộc Stellarity.
7. Không cộng dồn hiệu ứng cùng loại vô hạn. Hiệu ứng set chỉ kích hoạt khi mặc đủ đúng 4 món.
8. Vũ khí có thể dùng độc lập. Mặc đủ set tương ứng chỉ kích hoạt cộng hưởng phụ, không khóa kỹ năng cơ bản của vũ khí.
9. Các con số trong tài liệu là mục tiêu cân bằng ban đầu. Cần kiểm thử trên Paper 26.3, Java 25 và client vanilla.

## 1.1. Khung chỉ số giáp

Để ba bộ mới không vượt xa Stellarity:

| Thuộc tính | Netherite nguyên bản (full set) | Mục tiêu ba bộ mới |
|---|---:|---:|
| Defense | 20 | 20 |
| Armor Toughness | 12 | 12 |
| Knockback Resistance | 40% | 40% |
| Bonus chỉ số | Không có | Chỉ cộng nhỏ theo nhánh |
| Set bonus | Không có | 1 cơ chế chính, có giới hạn |

Mỗi món giữ chỉ số phòng thủ vanilla của Netherite tương ứng:
- Helmet: 3 Defense, 3 Toughness.
- Chestplate: 8 Defense, 3 Toughness.
- Leggings: 6 Defense, 3 Toughness.
- Boots: 3 Defense, 3 Toughness.

Không tăng Defense/Toughness chỉ vì đây là đồ nâng cấp. Sự khác biệt nằm ở kỹ năng, tương tác và vai trò chiến đấu.

---

# 2. WARDEN ARMOR — GIÁP CỘNG HƯỞNG SCULK

## 2.1. Bản sắc

- Vai trò: **Detection / Control / Anti-mobility**.
- Chủ đề: Warden, Sculk, Echo, rung động và cộng hưởng.
- Màu: đen xanh, xanh Sculk, cyan phát sáng.
- Điểm mạnh: phát hiện mục tiêu, đánh dấu và làm gián đoạn khả năng di chuyển.
- Điểm yếu: không có sát thương bùng nổ cao; hiệu quả phụ thuộc thời điểm và khoảng cách.

## 2.2. Chỉ số từng món

| Món | Defense | Toughness | Knockback Resistance | Thuộc tính phụ đề xuất |
|---|---:|---:|---:|---|
| Warden Helmet | 3 | 3 | 10% | +1.5 block Detection Range |
| Warden Chestplate | 8 | 3 | 10% | Không cộng sát thương |
| Warden Leggings | 6 | 3 | 10% | +5% Sneaking Speed |
| Warden Boots | 3 | 3 | 10% | Giảm 10% thời gian bị Slowness |

Tổng full set: 20 Defense, 12 Toughness, 40% Knockback Resistance.

## 2.3. Full Set Bonus — Resonant Sense

Khi mặc đủ bốn món:
- Mob thù địch trong bán kính 12 block có thể bị đánh dấu khi phát ra hành động gây rung động: di chuyển nhanh, tấn công, bắn projectile hoặc kích hoạt kỹ năng.
- Mục tiêu bị đánh dấu hiển thị particle Sculk/Cyan kín đáo trong tối đa 3 giây.
- Người mặc nhận thông báo hướng mục tiêu, không được nhìn xuyên tường liên tục.
- Mỗi mục tiêu chỉ bị đánh dấu lại sau 8 giây.
- Boss chỉ bị đánh dấu trong thời gian ngắn; không tiết lộ toàn bộ cơ chế hoặc vùng yếu của boss.

**Cơ chế khống chế phụ — Echo Disruption**
- Đòn đánh cận chiến có 15% cơ hội gây Disruption trong 1.5 giây.
- Disruption chỉ giảm 15% Movement Speed của mob thường.
- Boss/elite chỉ nhận hiệu ứng giảm 5% tốc độ trong 1 giây hoặc miễn nhiễm tùy cơ chế boss.
- Cooldown nội bộ: 8 giây trên cùng mục tiêu.

**Giới hạn:** Không vô hiệu hóa Holy Protection, không hủy kỹ năng boss, không gây Darkness liên tục và không tạo sonar wallhack.

## 2.4. Bộ vũ khí/công cụ Warden

| ID đề xuất | Tên | Nền | Vai trò | Chỉ số/kỹ năng đề xuất |
|---|---|---|---|---|
| `echo_greatsword` | Echo Greatsword | Netherite Sword | Combo cộng hưởng | 7.5 damage, 1.6 attack speed; mỗi đòn trúng tích 1 Echo, tối đa 3; đòn thứ 4 tạo xung nhỏ, cooldown 7s |
| `sonic_hammer` | Sonic Hammer | Netherite Axe | Đòn nặng/gián đoạn | 10 damage, 0.9 attack speed; đánh trúng mục tiêu đang niệm kỹ năng mob thường có 20% ngắt; boss không bị ngắt miễn phí |
| `sculk_pickaxe` | Sculk Resonator Pickaxe | Netherite Pickaxe | Khai thác chuyên dụng | Hiệu suất ngang Netherite Pickaxe; khi đào Sculk/Deepslate có 10% cơ hội hoàn lại 1 Echo Shard, cooldown 10s |

### Vũ khí cộng hưởng
- Khi cầm Echo Greatsword hoặc Sonic Hammer và mặc đủ Warden Armor, thời gian tích Echo giảm nhẹ.
- Không tăng sát thương cơ bản quá 5%.
- Vũ khí không yêu cầu mặc giáp để dùng kỹ năng cơ bản.

## 2.5. Smithing Template và nguyên liệu

**Tên item:** `echo_smithing_template`  
**Tên hiển thị:** Echo Smithing Template  
**Nguyên liệu nâng cấp:** `echo_core`

Công thức nâng giáp:
- Netherite Helmet + Echo Template + Echo Core → Warden Helmet
- Netherite Chestplate + Echo Template + Echo Core → Warden Chestplate
- Netherite Leggings + Echo Template + Echo Core → Warden Leggings
- Netherite Boots + Echo Template + Echo Core → Warden Boots

Nguồn:
- Echo Template: rương Ancient City, tỷ lệ thấp; có thể đặt một rương thưởng đặc biệt trong khu vực trung tâm.
- Echo Core: phần thưởng thử thách Deep Dark hoặc vật phẩm hiếm từ encounter Warden-themed.
- Không khuyến khích farm Warden vô hạn để lấy Core.

### Mô tả model Echo Template

- Kích thước icon: 16×16 hoặc 32×32 pixel; item model hiển thị vanilla.
- Silhouette: phiến kim loại/đá cổ hình thoi đứng, hai cạnh bên nhô ra như hai cánh cảm biến.
- Trung tâm: tinh thể cyan hình giọt nước hoặc Echo Shard nhỏ.
- Viền: đen xanh Sculk, có 2–3 đường vân cyan.
- Góc trên có hai nhánh ngắn giống cảm biến Sculk; đáy thuôn như mũi giáo.
- Không dùng glow shader; dùng pixel màu sáng hơn để tạo cảm giác phát sáng trong zero-shader.
- Không vẽ giống Netherite Upgrade Template: giữ bố cục item template Minecraft nhưng silhouette, lõi và hoa văn phải nhận diện riêng.

### Nhân bản template

- Ô giữa hàng trên: Echo Smithing Template.
- Ô giữa: Echo Shard Block (hoặc vật liệu Sculk Core riêng).
- 7 ô còn lại: Diamond.
- Kết quả: 2 Echo Smithing Template.

---

# 3. HELL ARMOR — GIÁP LINH HỒN ĐỊA NGỤC

## 3.1. Bản sắc

- Vai trò: **Attrition / Curse / Anti-defense**.
- Chủ đề: Wither, Soul Fire, Nether, tàn lụi và nguyền rủa.
- Màu: đen than, xám tro, tím Wither, điểm nhấn cam Soul Fire.
- Điểm mạnh: tạo áp lực theo thời gian, chống hiệu ứng suy yếu, trừng phạt mục tiêu phòng thủ.
- Điểm yếu: không có tốc độ cao; kỹ năng cần tích lũy và có cooldown.

## 3.2. Chỉ số từng món

| Món | Defense | Toughness | Knockback Resistance | Thuộc tính phụ đề xuất |
|---|---:|---:|---:|---|
| Hell Helmet | 3 | 3 | 10% | +10% Wither Resistance |
| Hell Chestplate | 8 | 3 | 10% | +5% Fire Resistance nội bộ (giảm sát thương lửa) |
| Hell Leggings | 6 | 3 | 10% | +5% hiệu quả chống hiệu ứng độc |
| Hell Boots | 3 | 3 | 10% | +5% tốc độ khi ở Nether |

Tổng full set: 20 Defense, 12 Toughness, 40% Knockback Resistance.

Các thuộc tính kháng là giảm một phần thời lượng hoặc sát thương, không cấp miễn nhiễm hoàn toàn. Không cộng dồn thành miễn nhiễm Fire/Wither.

## 3.3. Full Set Bonus — Soul Decay

Khi mặc đủ bốn món:
- Đòn đánh cận chiến có 20% cơ hội áp dụng Soul Decay lên mục tiêu trong 4 giây.
- Soul Decay gây sát thương nhỏ theo thời gian: 0.5 damage mỗi giây, tối đa 2 damage mỗi lần áp dụng.
- Mục tiêu bị Soul Decay nhận giảm 10% hiệu quả hồi máu trong thời gian hiệu ứng.
- Một mục tiêu chỉ bị áp dụng lại sau 8 giây.
- Boss chỉ nhận phiên bản giảm: 0.25 damage mỗi giây trong 3 giây, hoặc chuyển thành debuff không gây sát thương nếu boss có cơ chế miễn DoT.

**Soul Guard**
- Khi người mặc nhận Wither hoặc Poison, giảm 20% thời gian hiệu ứng.
- Không miễn nhiễm Wither hoàn toàn, vì điều đó sẽ trùng với hiệu ứng gốc của Shulker Armor.

## 3.4. Bộ vũ khí/công cụ Hell

| ID đề xuất | Tên | Nền | Vai trò | Chỉ số/kỹ năng đề xuất |
|---|---|---|---|---|
| `witherblade` | Witherblade | Netherite Sword | Suy yếu | 7 damage, 1.6 attack speed; 15% áp dụng Soul Mark 3s, cooldown 8s |
| `soul_reaper` | Soul Reaper | Netherite Hoe/Scythe model | Thu hoạch linh hồn | 8 damage, 1.2 attack speed; hạ mob tạo Soul Fragment, tối đa 1 fragment/5s |
| `infernal_axe` | Infernal Axe | Netherite Axe | Đòn nặng | 10 damage, 1.0 attack speed; có 15% gây Burn 3s, cooldown 7s |
| `hell_pickaxe` | Hellforged Pickaxe | Netherite Pickaxe | Khai thác Nether | Hiệu suất ngang Netherite; đào Ancient Debris/Blackstone có hiệu ứng âm thanh riêng, không nhân đôi quặng |

### Vũ khí cộng hưởng
- Mặc đủ Hell Armor: Soul Reaper có thể nhận thêm 1 Soul Fragment khi hạ mục tiêu đã bị Soul Decay, nhưng có cooldown.
- Không cho phép tích Soul Fragment vô hạn để đổi thành sát thương vô hạn.

## 3.5. Smithing Template và nguyên liệu

**Tên item:** `wither_smithing_template`  
**Tên hiển thị:** Wither Smithing Template  
**Nguyên liệu nâng cấp:** `wither_core`

Nguồn:
- Wither Template: Nether Fortress, Bastion hoặc một rương thử thách đặc biệt; ưu tiên Nether Fortress để gắn với Wither Skeleton.
- Wither Core: phần thưởng từ Wither encounter hoặc nhiệm vụ Nether endgame.
- Không bắt buộc người chơi phải giết Wither nhiều lần cho đủ từng mảnh giáp.

### Mô tả model Wither Template

- Kích thước: 16×16 hoặc 32×32 pixel.
- Silhouette: phiến kim loại đen hình đầu lâu cách điệu, phần trên có ba đỉnh nhô gợi hình ba đầu Wither.
- Lõi giữa: tím đậm hoặc xám tím, có một điểm sáng Soul Fire màu xanh/tím.
- Hai bên: hai cạnh nhọn như xương sườn hoặc cánh xương.
- Đáy: hình mũi nhọn, tạo cảm giác một mảnh kim loại bị nung và ăn mòn.
- Viền: đen than, xám tro; điểm nhấn cam Soul Fire rất tiết chế.
- Không dùng shader hoặc emissive phụ thuộc client.

### Nhân bản template

- Ô giữa hàng trên: Wither Smithing Template.
- Ô giữa: Wither Skeleton Skull hoặc Wither Bone Block (chốt một vật liệu duy nhất khi triển khai).
- 7 ô còn lại: Diamond.
- Kết quả: 2 Wither Smithing Template.

---

# 4. QUARTZ ARMOR — GIÁP TINH THỂ LĂNG KÍNH

## 4.1. Bản sắc

- Vai trò: **Refraction / Counter / Precision**.
- Chủ đề: Nether Quartz, Amethyst, tinh thể và phản chấn.
- Màu: trắng ngà, bạc, tím Amethyst, điểm nhấn hồng/tím nhạt.
- Điểm mạnh: phản ứng với đòn đánh, tích tụ năng lượng và phản đòn chính xác.
- Điểm yếu: không phải tank; hiệu ứng cần thời gian tích tụ và dễ mất nhịp nếu bị áp lực liên tục.

## 4.2. Chỉ số từng món

| Món | Defense | Toughness | Knockback Resistance | Thuộc tính phụ đề xuất |
|---|---:|---:|---:|---|
| Quartz Helmet | 3 | 3 | 10% | +2% projectile resistance |
| Quartz Chestplate | 8 | 3 | 10% | +3% damage reduction khi đang có Crystal Guard |
| Quartz Leggings | 6 | 3 | 10% | +5% tốc độ đổi vũ khí (nếu hệ thống hỗ trợ) |
| Quartz Boots | 3 | 3 | 10% | +5% Movement Speed khi không bị đánh trong 4s |

Tổng full set: 20 Defense, 12 Toughness, 40% Knockback Resistance.

## 4.3. Full Set Bonus — Prismatic Guard

Khi mặc đủ bốn món:
- Khi nhận sát thương, tích 1 Crystal Charge.
- Tối đa 3 Charge; mỗi Charge tồn tại 6 giây.
- Khi đạt 3 Charge, đòn đánh tiếp theo tạo Prismatic Pulse.
- Pulse gây 2 damage phép trong bán kính 2.5 block và giảm 10% tốc độ mục tiêu trong 1.5 giây.
- Sau khi kích hoạt, cooldown 12 giây.
- Boss nhận sát thương giảm và không bị giảm tốc nếu có cơ chế chống khống chế.

**Precision**
- Khi đánh trúng mục tiêu đang có Crystal Charge marker, tăng 5% sát thương cho đòn đó.
- Không cộng dồn nhiều lần trong cùng một tick hoặc chuỗi đánh.

## 4.4. Bộ vũ khí/công cụ Quartz

| ID đề xuất | Tên | Nền | Vai trò | Chỉ số/kỹ năng đề xuất |
|---|---|---|---|---|
| `prismatic_sword` | Prismatic Sword | Netherite Sword | Phản chấn chính xác | 7 damage, 1.7 attack speed; đòn thứ 3 tạo tia tinh thể nhỏ, cooldown 6s |
| `crystal_rapier` | Crystal Rapier | Netherite Sword | Đâm nhanh | 6 damage, 2.0 attack speed; đòn đánh có tầm tiếp cận thêm 0.2 block, không xuyên tường |
| `quartz_bow` | Quartz Bow | Bow | Bắn chính xác | Draw speed vanilla; mũi tên có particle tinh thể, không tăng sát thương cơ bản quá 5% |
| `prism_pickaxe` | Prism Pickaxe | Netherite Pickaxe | Khai thác tinh thể | Hiệu suất ngang Netherite; đào Amethyst/Quartz có cơ hội rơi thêm shard nhỏ với cooldown |

### Vũ khí cộng hưởng
- Mặc đủ Quartz Armor: Prismatic Sword tích charge nhanh hơn 10%.
- Không cộng dồn charge vô hạn; vẫn giữ tối đa 3.
- Không biến Quartz thành bộ giáp né tránh thứ hai của Hallowed.

## 4.5. Smithing Template và nguyên liệu

**Tên item:** `prismatic_smithing_template`  
**Tên hiển thị:** Prismatic Smithing Template  
**Nguyên liệu nâng cấp:** `prismatic_core`

Nguồn:
- Prismatic Template: rương trong geode/dungeon tinh thể hoặc cấu trúc Overworld có chủ đề Quartz/Amethyst.
- Prismatic Core: chế tạo từ Amethyst Shard, Nether Quartz và vật phẩm hiếm từ cấu trúc.
- Không dùng Enderite và không lấy từ Stellarity Altar.

### Mô tả model Prismatic Template

- Kích thước: 16×16 hoặc 32×32 pixel.
- Silhouette: phiến tinh thể hình lục giác hoặc kim cương đứng, có các góc cắt rõ.
- Lõi: một tinh thể trắng ngà, giữa có đường tím Amethyst.
- Hai cạnh: hai mảnh tinh thể nhỏ đối xứng, như lăng kính tách ánh sáng.
- Viền: bạc/trắng xám; điểm nhấn tím.
- Tránh hiệu ứng cầu vồng quá nhiều để không giống vật phẩm End.
- Không dùng glow shader; dùng tương phản pixel để giữ rõ trên vanilla client.

### Nhân bản template

- Ô giữa hàng trên: Prismatic Smithing Template.
- Ô giữa: Block of Amethyst.
- 7 ô còn lại: Diamond.
- Kết quả: 2 Prismatic Smithing Template.

---

# 5. Công thức Smithing Table tổng quát

Mỗi bộ có một template riêng. Người chơi nâng từng món từ Netherite sang bộ tương ứng.

| Base Item | Template | Addition | Result |
|---|---|---|---|
| Netherite Helmet | Echo Template | Echo Core | Warden Helmet |
| Netherite Chestplate | Echo Template | Echo Core | Warden Chestplate |
| Netherite Leggings | Echo Template | Echo Core | Warden Leggings |
| Netherite Boots | Echo Template | Echo Core | Warden Boots |
| Netherite Helmet | Wither Template | Wither Core | Hell Helmet |
| Netherite Chestplate | Wither Template | Wither Core | Hell Chestplate |
| Netherite Leggings | Wither Template | Wither Core | Hell Leggings |
| Netherite Boots | Wither Template | Wither Core | Hell Boots |
| Netherite Helmet | Prismatic Template | Prismatic Core | Quartz Helmet |
| Netherite Chestplate | Prismatic Template | Prismatic Core | Quartz Chestplate |
| Netherite Leggings | Prismatic Template | Prismatic Core | Quartz Leggings |
| Netherite Boots | Prismatic Template | Prismatic Core | Quartz Boots |

**Bảo toàn dữ liệu:** Recipe nâng cấp cần giữ enchantment, custom name, damage/durability và các data component hợp lệ từ item nền. Phải kiểm thử riêng trên Minecraft Java 26.3.

## 5.1. Có cho phép đổi nhánh không?

Không. Sau khi nâng Netherite thành Warden, Hell hoặc Quartz:
- Không thể dùng template khác để đổi nhánh.
- Không thể tháo giáp trở lại Netherite.
- Không thể kết hợp 2 món Warden + 2 món Hell để kích hoạt set bonus.
- Set bonus chỉ hoạt động khi đủ đúng 4 món cùng nhánh.

---

# 6. So sánh ba bộ giáp mới

| Tiêu chí | Warden | Hell | Quartz |
|---|---|---|---|
| Vai trò | Detection / Control | Attrition / Curse | Counter / Precision |
| Chủ đề | Sculk / Echo | Wither / Soul | Quartz / Amethyst |
| Điểm mạnh | Truy dấu, làm gián đoạn | Sát thương theo thời gian | Phản chấn, tích charge |
| Điểm yếu | Không burst mạnh | Không cơ động | Cần tích tụ |
| Template | Echo | Wither | Prismatic |
| Core | Echo Core | Wither Core | Prismatic Core |
| Khu vực | Deep Dark | Nether | Overworld |
| Vũ khí tiêu biểu | Echo Greatsword | Witherblade | Prismatic Sword |

---

# 7. Định hướng model và texture

## 7.1. Armor Model

Mỗi bộ phải có:
- Front / Back / Left / Right.
- Helmet, Chestplate, Leggings, Boots tách riêng.
- Texture 64×64 hoặc độ phân giải phù hợp với format armor vanilla đang dùng.
- Texture không blur, không anti-aliasing quá mức.
- Model/texture phải giữ silhouette đọc được ở góc nhìn thứ nhất và thứ ba.
- Không sử dụng shader bắt buộc, không phụ thuộc OptiFine, EMF hoặc ETF.

## 7.2. Smithing Template Model

Ba template phải có cùng ngôn ngữ thiết kế:
- Kích thước icon thống nhất.
- Viền kim loại tối.
- Lõi trung tâm là biểu tượng nguyên tố.
- Silhouette khác nhau rõ ràng.
- Hiển thị đẹp ở GUI, inventory, item frame và khi thả dưới đất.
- Không dùng hiệu ứng ánh sáng cần shader.

| Template | Silhouette | Lõi nhận diện |
|---|---|---|
| Echo | Phiến cảm biến có hai nhánh | Cyan Echo Shard |
| Wither | Đầu lâu ba đỉnh | Tím Soul Core |
| Prismatic | Lăng kính lục giác | Trắng Quartz + tím Amethyst |

---

# 8. Hướng dẫn hiển thị recipe trong sách nâng cấp

Mục tiêu là người chơi có thể xem recipe như Smithing Template của Minecraft/Stellarity.

Các trang cần có:

1. **Echo Smithing Template**
   - Công thức tìm/nhận template.
   - Công thức nhân bản template.
   - 4 recipe nâng Netherite Armor thành Warden Armor.
   - Công thức vũ khí Warden.

2. **Wither Smithing Template**
   - Công thức tìm/nhận template.
   - Công thức nhân bản template.
   - 4 recipe nâng Netherite Armor thành Hell Armor.
   - Công thức vũ khí Hell.

3. **Prismatic Smithing Template**
   - Công thức tìm/nhận template.
   - Công thức nhân bản template.
   - 4 recipe nâng Netherite Armor thành Quartz Armor.
   - Công thức vũ khí Quartz.

Sách hướng dẫn chỉ hiển thị recipe đã khám phá hoặc mở khóa theo advancement nếu muốn tạo cảm giác tiến trình. Không nên để sách tự trao template hoặc nguyên liệu.

---

# 9. Checklist kiểm thử trước khi phát hành

- [ ] 3 Smithing Template có icon/model riêng.
- [ ] 3 template có recipe nhân bản theo đúng bố cục 7 Diamond + vật liệu lõi + template.
- [ ] 12 recipe nâng cấp giáp hoạt động.
- [ ] Netherite Armor giữ enchantment và durability.
- [ ] Không thể nâng một bộ sang bộ khác.
- [ ] Set bonus chỉ kích hoạt khi đủ 4 món đúng bộ.
- [ ] Không kích hoạt với 3+1 hoặc 2+2.
- [ ] Boss không bị khống chế vô hạn.
- [ ] Warden detection không thành wallhack.
- [ ] Hell không vô hiệu hóa Wither của Shulker hoặc gây DoT vô hạn.
- [ ] Quartz không tạo vòng lặp charge.
- [ ] Vũ khí dùng được khi không mặc giáp cùng hệ.
- [ ] Cộng hưởng vũ khí/giáp có cooldown và giới hạn.
- [ ] Resource pack hoạt động với vanilla client 26.3, zero-shader.
- [ ] Kiểm tra hiển thị ở inventory, tay chính, tay phụ, item frame và dropped item.
- [ ] Kiểm tra recipe book/advancement trên Paper 26.3.

---

# 10. Quyết định thiết kế cần chốt

**Đề xuất mặc định để bắt đầu test:**
- Giáp: giữ nguyên Defense/Toughness/Knockback Resistance của Netherite.
- Mỗi bộ chỉ có một Full Set Bonus chính.
- Nâng cấp từ Netherite bằng Smithing Table.
- Mỗi nhánh có template và Core riêng.
- Template nhân bản theo công thức 7 Diamond + vật liệu đặc trưng.
- Vũ khí có kỹ năng riêng và cộng hưởng nhẹ với set.
- Không sửa bất kỳ chỉ số hay recipe gốc nào của Stellarity.

**Các con số ở đây là bản cân bằng thử nghiệm.** Trước khi triển khai live, cần kiểm tra sát thương thực tế, cooldown, boss immunity và tương tác với Curios của TripMonogatariCore.


các nguồn : 
- https://modrinth.com/resourcepack/warden-pack/gallery
https://modrinth.com/resourcepack/hell-pack/gallery
https://modrinth.com/resourcepack/quartz-pack/gallery