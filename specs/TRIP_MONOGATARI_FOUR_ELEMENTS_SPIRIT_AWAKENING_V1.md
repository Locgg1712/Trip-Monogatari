# TRIP MONOGATARI — FOUR ELEMENTS & SPIRIT AWAKENING

- **Version:** `1.0` *(kèm Addendum A, B, C)*
- **Status:** `PROPOSED`
- **Platform target:** Paper `26.3` · Vanilla Client · Zero-Shader · `TripMonogatariCore` + Datapack + Resource Pack
- **Design direction:** Four-element spirit-bond system inspired by the elemental philosophy and bending style of Avatar, with original Trip Monogatari lore, locations, guardians, trials, models and abilities.

---

## 0. Mục tiêu và quyết định thiết kế

Trip Monogatari chuyển hệ Nguyên Tố từ mô hình **9 nguyên tố thức tỉnh ngẫu nhiên** sang mô hình **4 nguyên tố** được khai mở thông qua hành trình tìm kiếm **Linh Thể** trong **Spirit Realm**.

**Bốn nguyên tố chính thức:**
1. **Hỏa (Fire)**
2. **Thủy (Water)**
3. **Phong (Air)**
4. **Thổ (Earth)**

Người chơi không quay số để nhận nguyên tố. Họ phải khám phá **Spirit Realm**, tìm đúng Linh Thể, vượt qua thử thách và nhận **Linh Hồn Nguyên Tố (`Spirit Soul`)**. Sau nghi thức liên kết tại Điện Tâm Linh, nguyên tố được ghi vào hồ sơ nhân vật.

### Quyết định nền tảng
- Mỗi người chơi chỉ liên kết **một nguyên tố** tại một thời điểm.
- Người chơi được **tự chọn Linh Thể** muốn theo đuổi bằng cách khám phá và tìm đến nơi cư ngụ của nó.
- Linh Thể không phải NPC bán vật phẩm. Chúng là những thực thể cổ xưa, chỉ trao linh hồn sau khi người chơi chứng minh được phẩm chất tương ứng.
- **Nhận Linh Hồn Nguyên Tố** và **Thức tỉnh/Liên kết nguyên tố** là hai bước riêng biệt.
- *(Cập nhật ở Addendum A & C)*: Mở khóa nguyên tố qua Spirit Soul cấp trọn bộ **3 kỹ năng điều khiển nguyên tố (bending moveset)** đặc trưng — không thêm Ultimate, cây kỹ năng, cấp nguyên tố hay điểm kỹ năng.
- **Race** vẫn là hệ thống riêng. Không nguyên tố nào yêu cầu một Race cụ thể.
- Không Boss, nhiệm vụ chính hay nhánh gameplay nào được bắt buộc người chơi phải sở hữu một nguyên tố cụ thể.

> **Lưu ý trạng thái:** Đây là thiết kế đề xuất mới (`PROPOSED`). Không được coi là tính năng đã triển khai cho đến khi được duyệt, code, compile và playtest trên Paper 26.3.

---

## 1. Trải nghiệm tổng thể của người chơi

```text
Hoàn thành hướng dẫn ban đầu
          |
          v
Chọn Race tại Character GUI
          |
          v
Nhận manh mối về Spirit Realm
          |
          v
Tìm cổng / khe nứt dẫn vào Spirit Realm
          |
          v
Khám phá vùng cư trú của bốn Linh Thể
          |
          v
Tìm thấy Linh Thể mình muốn gặp
          |
          v
Đối thoại và nhận lời thử thách
          |
          v
Hoàn thành thử thách nguyên tố
          |
          v
Linh Thể trao Spirit Soul
          |
          v
Mang Spirit Soul đến Điện Tâm Linh (Heart of Spirits)
          |
          v
Thực hiện nghi thức liên kết
          |
          v
Lưu nguyên tố vào PlayerProfile
          |
          v
Mở khóa trọn bộ kỹ năng nguyên tố (3 chiêu bending — Addendum A/C)
```

### 1.1 Hướng dẫn người chơi trong game
Không nên đưa tọa độ chính xác của Linh Thể ngay từ đầu. Hướng dẫn ban đầu chỉ nên nói:
- Có một cõi giới nằm giữa thế giới vật chất và thế giới linh hồn.
- Bốn dòng nguyên tố được canh giữ bởi bốn Linh Thể.
- Mỗi Linh Thể chỉ trao linh hồn cho người vượt qua thử thách của mình.
- Một người chỉ có thể liên kết với một Linh Hồn Nguyên Tố.

Người chơi có thể tìm manh mối qua sách, bia đá, NPC dẫn đường, cấu trúc cổ và các dấu hiệu môi trường.

---

## 2. Spirit Realm — Vị trí của bốn Linh Thể

### 2.1 Cấu trúc thế giới
Đề xuất **Spirit Realm** là một **dimension riêng**, không phải một căn phòng nghi thức nhỏ. Dimension này có bốn khu vực nguyên tố nối với một khu trung tâm:

| Khu vực *(working name)* | Chủ đề | Địa hình chính | Linh Thể |
|---|---|---|---|
| **Verdant Ember Sanctum** | Rừng tro và dung nham | Rừng cháy cổ, vách đá nóng, hồ dung nham nhỏ | **Hỏa (`Cinderheart`)** |
| **Moonwell Sanctuary** | Hồ trăng và thủy đạo | Hồ sâu, thác, hang ngập nước, băng mỏng | **Thủy (`Nymara`)** |
| **Skyborne Monastery** | Quần đảo trên không | Đảo bay, cầu gió, cột đá cao, mây | **Phong (`Zephyra`)** |
| **Rootbound Citadel** | Thành trì lòng đất | Hang tinh thể, rừng rễ, vực đá, địa đạo | **Thổ (`Terrava`)** |
| **Heart of Spirits** | Trung tâm cân bằng | Điện cổ, hồ phản chiếu, bốn tượng nguyên tố | **Nơi liên kết linh hồn** |

*Tên khu vực là tên làm việc, có thể đổi theo lore cuối cùng.*

### 2.2 Vị trí Linh Thể Hỏa — `Cinderheart`
- **Nơi cư ngụ:** `Verdant Ember Sanctum`, sâu trong Rừng Tro Tàn, tại một miệng núi lửa đã tắt một nửa.
- **Dấu hiệu để tìm:**
  - Tro bay thành vòng xoáy dù không có gió.
  - Các khối đá đen có vết nứt phát sáng màu cam.
  - Những đốm lửa nhỏ xuất hiện rồi biến mất.
  - Bia đá cổ mô tả ngọn lửa không bị dập tắt bởi mưa.
- **Khu vực gặp Linh Thể:** `Ember Altar`, một bệ đá hình tròn nằm trong lòng miệng núi lửa. `Cinderheart` xuất hiện khi người chơi bước lên vòng khắc và tương tác với lõi than hồng.
- *Quy tắc:* Không đặt Linh Thể ngay cạnh cổng dimension. Người chơi phải khám phá một đoạn đường và nhận ra dấu hiệu nguyên tố trước khi gặp nó.

### 2.3 Vị trí Linh Thể Thủy — `Nymara`
- **Nơi cư ngụ:** `Moonwell Sanctuary`, dưới một hồ nước trong hang động lớn.
- **Dấu hiệu để tìm:**
  - Các dòng nước chảy ngược lên trần hang trong một số khu vực.
  - Cây thủy sinh phát sáng xanh lam.
  - Tiếng chuông nước vang lên khi người chơi đến gần.
  - Những bức phù điêu mô tả mặt trăng phản chiếu trên mặt hồ.
- **Khu vực gặp Linh Thể:** `Moonwell`, một hồ tròn có đền đá chìm dưới đáy. `Nymara` xuất hiện trên mặt nước khi người chơi kích hoạt bốn cột nước quanh hồ.
- *Lưu ý thiết kế:* Khu vực phải có đường tiếp cận và thoát ra an toàn. Không bắt người chơi bơi quá lâu hoặc có nguy cơ chết ngạt chỉ để tìm NPC.

### 2.4 Vị trí Linh Thể Phong — `Zephyra`
- **Nơi cư ngụ:** `Skyborne Monastery`, tu viện cổ nằm trên cụm đảo bay cao nhất.
- **Dấu hiệu để tìm:**
  - Cỏ và lá luôn nghiêng theo cùng một hướng.
  - Các vòng bụi gió xuất hiện trên cầu đá.
  - Chuông gió phát ra âm thanh khi không có vật thể chạm vào.
  - Những cột đá có biểu tượng lông vũ.
- **Khu vực gặp Linh Thể:** `Eye of the Gale`, sân thiền trên đỉnh tu viện. `Zephyra` chỉ xuất hiện khi người chơi đến được sân bằng cách vượt qua tuyến đường nhảy và luồng gió.
- *Lưu ý thiết kế:* Không yêu cầu Elytra. Dùng cầu gió, bệ nhảy, luồng khí và đường đi có checkpoint để mọi người chơi đều tiếp cận được.

### 2.5 Vị trí Linh Thể Thổ — `Terrava`
- **Nơi cư ngụ:** `Rootbound Citadel`, thành trì bị chôn sâu dưới rừng rễ cổ.
- **Dấu hiệu để tìm:**
  - Mặt đất rung nhẹ theo chu kỳ.
  - Rễ cây xuyên qua đá và tạo thành cổng tự nhiên.
  - Tường đá có hoa văn hình bàn tay.
  - Các tinh thể nâu lục phát sáng khi người chơi đứng yên.
- **Khu vực gặp Linh Thể:** `The Deep Foundation`, căn phòng nằm dưới lõi thành trì. `Terrava` thức tỉnh khi người chơi đặt lại bốn mảnh ấn thạch vào bệ trung tâm.
- *Lưu ý thiết kế:* Không biến thử thách thành đào phá hàng trăm block. Dùng câu đố địa hình, piston/command-driven structure hoặc các khối mục tiêu được datapack kiểm soát.

---

## 3. Cách người chơi tìm được Linh Thể

### 3.1 Điểm bắt đầu: `Spirit Cartographer`
Tại khu vực hướng dẫn hoặc Hub, đặt một NPC tên **`Spirit Cartographer` — Người Vẽ Bản Đồ Linh Giới**. NPC này không trao nguyên tố, chỉ đảm nhận:
- Giới thiệu truyền thuyết bốn Linh Thể.
- Trao **`Torn Spirit Map`**, bản đồ bị rách có bốn biểu tượng.
- Hướng dẫn cách mở cổng Spirit Realm.
- Cho phép người chơi xem manh mối đã tìm được trong GUI.

### 3.2 Mở cổng Spirit Realm
Đề xuất cổng nằm tại một **Ancient Shrine** ở khu vực Exploration.
1. Người chơi hoàn thành phần hướng dẫn cơ bản.
2. Tìm **3 `Spirit Fragments`** nằm trong các cấu trúc khám phá khác nhau.
3. Đặt 3 mảnh vào **`Spirit Gate`**.
4. Kích hoạt cổng bằng cách tương tác với **`Spirit Core`**.

*Không yêu cầu cấp trang bị, Boss kill hoặc Race cụ thể. Các mảnh nên được đặt ở cấu trúc có thể khám phá, không rơi ngẫu nhiên với tỉ lệ quá thấp.*

### 3.3 Manh mối theo nguyên tố
Mỗi vùng có ít nhất **3 lớp gợi ý**:
- **Gợi ý môi trường:** ánh sáng, âm thanh, particle, block palette.
- **Gợi ý lore:** sách, bia đá, tranh tường.
- **Gợi ý định hướng:** bản đồ, biểu tượng hoặc câu đố dẫn đến khu vực cuối.

Người chơi có thể tự khám phá mà không cần wiki ngoài game. GUI chỉ ghi nhận manh mối đã phát hiện, không nhất thiết đánh dấu tọa độ chính xác.

---

## 4. Bốn thử thách để nhận `Spirit Soul`

> **Nguyên tắc:** Thử thách phải thể hiện triết lý của nguyên tố, không chỉ là một trận đánh. Mỗi thử thách có thể hoàn thành bằng kỹ năng chơi Minecraft thông thường; không yêu cầu người chơi đã sở hữu nguyên tố.

### 4.1 Thử thách Hỏa — *The Trial of Resolve* (`Cinderheart`)
- **Chủ đề:** Ý chí, lòng can đảm, kiểm soát sức mạnh.
- **Bối cảnh:** Lò rèn cổ có 3 buồng thử thách:
  1. **Walk Through Ash:** Đi qua hành lang tro nóng, né đợt lửa phun theo nhịp, có vùng trú ẩn quan sát chu kỳ (không sát thương không thể tránh).
  2. **The Fading Flame:** Thu thập 3 `Ember Core` trong phòng lửa tắt dần; lõi giả biến mất khi chạm, dùng âm thanh/particle phân biệt lõi thật.
  3. **Controlled Inferno:** Đối đầu `Flame Sentinel` nhỏ (đòn dễ đọc, có hồi chiêu), kích hoạt 3 bệ lửa trong lúc né đòn (không yêu cầu DPS lớn).
- **Hoàn thành:** `Cinderheart` trao **`Spirit Soul: Flame`**.
- **Thông điệp:** *“Ngọn lửa mạnh nhất không phải ngọn lửa thiêu rụi tất cả, mà là ngọn lửa biết mình cần bảo vệ điều gì.”*

### 4.2 Thử thách Thủy — *The Trial of Adaptation* (`Nymara`)
- **Chủ đề:** Thích nghi, kiên nhẫn, cân bằng.
- **Bối cảnh:** Đền chìm có các kênh nước đóng/mở theo câu đố:
  1. **Changing Currents:** Điều hướng qua 3 phòng dòng nước đổi hướng, quan sát mũi tên/rong biển/particle (không bắt bơi quá lâu).
  2. **The Four Reflections:** Kích hoạt 4 gương nước theo thứ tự gợi ý từ tranh mặt trăng (sai chỉ reset câu đố, không mất đồ).
  3. **Still Water:** Đối đầu `Water Warden` (vùng đẩy lùi & vùng làm chậm); di chuyển giữa các bệ an toàn chờ thời điểm kích hoạt lõi hồ.
- **Hoàn thành:** `Nymara` trao **`Spirit Soul: Tide`**.
- **Thông điệp:** *“Nước không cần thắng bằng cách chống lại mọi thứ. Nó tìm con đường để tiếp tục chảy.”*

### 4.3 Thử thách Phong — *The Trial of Freedom* (`Zephyra`)
- **Chủ đề:** Tự do, linh hoạt, không cưỡng ép.
- **Bối cảnh:** Chuỗi đảo bay và tu viện trên cao:
  1. **Path of the Wind:** Parkour kết hợp luồng gió đẩy, có checkpoint từng đoạn (không yêu cầu Elytra hay kỹ năng nguyên tố).
  2. **Listen to Silence:** Đứng tại 3 điểm thiền chờ chuông gió vang, lần theo particle/lá chuyển động (thử lại không giới hạn).
  3. **The Unbound:** Đối đầu `Gale Spirit` (nhanh, HP thấp), né vùng gió xoáy và kích hoạt 3 cột chuông (không phải cuộc đua DPS).
- **Hoàn thành:** `Zephyra` trao **`Spirit Soul: Gale`**.
- **Thông điệp:** *“Tự do không phải là chạy khỏi mọi thứ. Đó là biết khi nào nên tiến lên và khi nào nên buông mình theo gió.”*

### 4.4 Thử thách Thổ — *The Trial of Endurance* (`Terrava`)
- **Chủ đề:** Kiên định, trách nhiệm, nền tảng vững chắc.
- **Bối cảnh:** Thành trì ngầm đang sụp đổ, các trụ đá mất liên kết:
  1. **The Broken Foundation:** Tìm 4 ấn thạch trong các phòng đá bằng cần gạt/nút bấm mở lối (không yêu cầu đào phá block).
  2. **Hold the Line:** Bảo vệ lõi địa mạch khỏi các đợt `Stone Wisp` (có khoảng nghỉ giữa các đợt).
  3. **The Unmoving Mountain:** Đối đầu `Stone Guardian` (đòn dậm đất telegraph rõ); đứng trên bệ ổn định tránh chấn động và kích hoạt 4 trụ khi Guardian mất cân bằng.
- **Hoàn thành:** `Terrava` trao **`Spirit Soul: Stone`**.
- **Thông điệp:** *“Vững chãi không có nghĩa là không bao giờ thay đổi. Nó là khả năng đứng lên sau mỗi lần mặt đất rung chuyển.”*

---

## 5. `Spirit Soul` và Nghi thức Liên kết

### 5.1 Vật phẩm `Spirit Soul`
| Nguyên tố | Tên vật phẩm | Hình ảnh gợi ý |
|---|---|---|
| **Hỏa** | `Spirit Soul: Flame` | Lõi tinh thể đỏ cam, có vệt lửa bên trong |
| **Thủy** | `Spirit Soul: Tide` | Giọt tinh thể xanh lam, có vòng nước |
| **Phong** | `Spirit Soul: Gale` | Tinh thể xanh ngọc/trắng, có vòng khí |
| **Thổ** | `Spirit Soul: Stone` | Tinh thể nâu lục, có lõi đá và vân khoáng |

**Thuộc tính bắt buộc:**
- Có `minecraft:item_model` riêng trong Resource Pack (dùng base item trơ như `minecraft:flint`).
- Có tên, lore và custom identifier nội bộ riêng (`custom_data` / PDC).
- Không thể chế tạo, nhân bản hoặc giao dịch với villager.
- Không cho vứt/đốt/mất vĩnh viễn; có cơ chế khôi phục an toàn nếu người chơi làm mất.
- Chỉ chấp nhận Spirit Soul hợp lệ do quest cấp; một người không thể dùng nhiều Soul để sở hữu nhiều nguyên tố.

### 5.2 `Heart of Spirits` — Điện Tâm Linh
1. Người chơi cầm `Spirit Soul` tương ứng và tương tác với bệ nguyên tố.
2. Hệ thống xác minh UUID, quest completion và item identifier.
3. Hiển thị chuỗi animation `5–8` giây.
4. Trừ `Spirit Soul` **nguyên tử (atomic)** sau khi xác minh thành công.
5. Lưu nguyên tố vào `PlayerProfile` ngay lập tức, cấp kỹ năng nguyên tố & cập nhật Character GUI.
6. *Chống lỗi:* Không được mất Soul mà không nhận Element, hoặc nhận Element mà Soul vẫn còn; khôi phục sạch từ DB nếu disconnect giữa animation.

### 5.3 Đổi nguyên tố (Bản 1.0)
- Không cho đổi tự do, không reroll, không bán item đổi nguyên tố.
- Chỉ Admin được ghi đè khi xử lý lỗi (bắt buộc ghi audit log).

---

## 6. Kỹ năng nguyên tố (Phiên bản khởi thảo 1 chiêu — xem bản cập nhật 3 chiêu ở Addendum A & C)

| Nguyên tố | Kỹ năng v1.0 nháp | Vai trò chính | Cooldown đề xuất |
|---|---|---|---|
| **Hỏa** | Flame Burst | Sát thương diện nhỏ (`6–8b`) | `14s` |
| **Thủy** | Water Whip | Kiểm soát khoảng cách (`7b`) | `16s` |
| **Phong** | Air Burst | Cơ động & đẩy lùi (`5–6b`) | `18s` |
| **Thổ** | Earth Guard | Phòng thủ hấp thụ sát thương (`2–3b` chấn động) | `22s` |

**Các giới hạn không đưa vào bản đầu:**
- Không tách Lightning / Ice / Lava / Metal / Sand / Blood thành nguyên tố độc lập.
- Không thêm Ultimate, cây kỹ năng, cấp kỹ năng hay điểm kỹ năng.
- Không cộng sát thương nguyên tố vào mọi đòn đánh thường; không thay thế vai trò vũ khí/giáp/Curios/Boss loot.

---

## 7. Hướng dẫn dựng Model 4 Linh Thể (Blockbench Voxel Fantasy)

- **Canvas:** `64×64` px (hoặc `128×128`), phong cách voxel cạnh vuông, ít cube, ưu tiên silhouette rõ từ xa.
- **Cấu trúc chuẩn:** `root → body → head/core → arms/appendages → ornaments` (pivot đúng khớp).
- **4 Animation tối thiểu:** `idle`, `talk`, `trial_start`, `reward`.

| Linh Thể | Chiều cao | Bộ phận chính | Palette màu |
|---|---|---|---|
| **Cinderheart (Hỏa)** | `~1.8b` | Torso `8×10×5`, Head `6×6×6`, 2 Shoulder rocks, 2 Arms, Lower body, 3 Flame crown, Chest core | `#302B32`, `#713A32`, `#F07824`, `#FFD45A`, `#8E2525` |
| **Nymara (Thủy)** | `~1.9b` | Torso `7×10×4`, Head `6×6×5`, 2 Arms, Lower body, 2 Water crest, 4 Floating droplets, 4–6 Water ring | `#164C70`, `#238FB5`, `#70DCEB`, `#D5FFFF`, `#12334F` |
| **Zephyra (Phong)** | `~1.7b` | Torso `6×9×4`, Head `5×5×5`, 2 Arms, Lower body, 4 Shoulder feathers, 4 Wind ribbons, 3 Floating feathers | `#E8F0E8`, `#8ED8D0`, `#B8F5E8`, `#718D91`, `#E9DFA5` |
| **Terrava (Thổ)** | `~2.0b` | Torso `9×10×6`, Head `7×6×6`, 2 Shoulder plates, 2 Arms, Lower body, 3 Crystal crown, 4 Roots, Chest stone | `#594638`, `#77766A`, `#536D42`, `#8CBF65`, `#C9A45B` |

---

## 8. Resource Pack & VFX (Zero-Shader)

- **4 `Spirit Soul` item models:** cùng silhouette tinh thể cơ bản để nhận diện theo bộ (Flame đỏ cam tâm vàng, Tide giọt xanh lam, Gale tinh thể trắng xanh 2 dải khí, Stone tinh thể nâu lục vân đá).
- **Bảng VFX:**

| Sự kiện | Hỏa | Thủy | Phong | Thổ |
|---|---|---|---|---|
| **Idle** | `ember` | `bubble` / `drip` | `cloud` / `dust` | `dust` / `crit` |
| **Xuất hiện** | flame ring | water ring | gust spiral | stone burst |
| **Thử thách** | sparks | splash | gust | block dust |
| **Trao Soul** | flame converge | water converge | wind converge | crystal rise |

---

## 9. Kiến trúc triển khai & Dữ liệu

### 9.1 Phân chia trách nhiệm *(sẽ chốt lại theo kiến trúc Datapack-First trong phiên `/grill-me`)*
- **Datapack:** Dimension `Spirit Realm`, cấu trúc, câu đố puzzle, trigger, ritual structures, hành vi kỹ năng bending & sự kiện thiên văn.
- **Core Plugin (`TripMonogatariCore` + SQLite):** Lưu `PlayerProfile` chính thức theo UUID, xác minh Spirit Soul chống dupe, giao dịch liên kết nguyên tử, cooldown theo timestamp (nếu cần), audit log & kiểm tra claim/protection.
- **Resource Pack:** Item model, icon, texture, âm thanh, model 3D Linh Thể (Zero-Shader).
- *(Lưu ý mục 9.1 bản gốc ghi MythicMobs/BetterModel cho 4 Linh Thể & 4 quái thử thách — cần chốt trong `/grill-me` có chuyển sang 100% Datapack `item_display` đồng bộ Đợt B hay không.)*

### 9.2 Schema dữ liệu minh họa (`PlayerProfile`)
```json
{
  "uuid": "player-uuid",
  "race": "HUMAN",
  "element": "FIRE",
  "element_source": "SPIRIT_TRIAL",
  "spirit_soul_claimed": "FIRE",
  "spirit_trial_progress": {
    "FIRE": "COMPLETED",
    "WATER": "NOT_STARTED",
    "AIR": "NOT_STARTED",
    "EARTH": "NOT_STARTED"
  },
  "element_awakened_at": 0,
  "element_cooldown_until": 0,
  "profile_version": 2
}
```

### 9.3 Migration từ hệ 9 nguyên tố cũ
- Mapping trực tiếp: `FIRE → FIRE`, `WATER → WATER`, `WIND → AIR`, `EARTH → EARTH`.
- `LIGHTNING`, `ICE`, `LIGHT`, `SHADOW`, `VOID` → `LEGACY_UNMAPPED` (lưu vào `legacy_element`, không tự ép đổi, sao lưu SQLite trước migration, có rollback & log thống kê).

---

## ADDENDUM A — ELEMENTAL BENDING SKILLSET (DATAPACK-FIRST)

> **Status:** `PROPOSED` — Thay thế bản nháp 1 chiêu/nguyên tố bằng bộ **3 kỹ năng điều khiển nguyên tố (`4 × 3 = 12` chiêu)** thiết kế theo hướng **Datapack-First**, kích hoạt qua tư thế + hướng nhìn + vật phẩm tương tác (không bịa phím tắt mà Vanilla Client không có).

### A1. Ngữ pháp điều khiển thống nhất
| Mẫu thao tác | Ý nghĩa |
|---|---|
| `Sneak + kích hoạt` | Kỹ năng phòng thủ / giữ thế |
| `Sprint + kích hoạt` | Cơ động / lướt tới trước |
| `Nhìn mục tiêu + kích hoạt` | Đòn tấn công / đạn đạo |
| `Sneak + đứng yên + kích hoạt` | Tụ lực / duy trì tại chỗ |
| `Kích hoạt gần nguồn môi trường` | Kỹ năng phụ thuộc môi trường (nguồn nước / mặt đất) |

### A2. Bảng 12 Kỹ năng Bending & Cooldown khởi điểm
| Nguyên tố | Mã & Tên kỹ năng | Vai trò | Điều kiện / Tư thế | Cooldown đề xuất | Quy tắc an toàn bắt buộc |
|---|---|---|---|---|---|
| **Hỏa** | `FIRE_01` **Fire Blast** | Đạn lửa tầm xa | Nhìn mục tiêu + kích hoạt | `5–7s` | Không đốt block/cháy lan; giảm sát thương Boss |
| **Hỏa** | `FIRE_02` **Flame Wave** | Quạt lửa tầm gần | Đứng trên mặt đất + kích hoạt | `12–16s` | 1 hit/mục tiêu/cast, không xuyên tường đặc |
| **Hỏa** | `FIRE_03` **Dragon's Breath** | Tụ lực phun tia lửa mạnh | `Sneak` + đứng yên tụ lực | `20–26s` | Hủy tụ nếu di chuyển/bị ngắt; telegraph rõ |
| **Thủy** | `WATER_01` **Water Whip** | Roi nước tầm xa + làm chậm/đẩy nhẹ | Gần nguồn nước (sông/hồ/biển) | `8–12s` | Không lấy/xóa khối nước thật; báo rõ nếu chỗ khô không trừ CD |
| **Thủy** | `WATER_02` **Water Shield** | Vòng nước quay giảm sát thương/đạn | `Sneak` + kích hoạt | `18–22s` | Giảm sát thương có giới hạn, không bất tử |
| **Thủy** | `WATER_03` **Tidal Push** | Sóng đẩy lùi diện rộng | Gần nguồn nước + nhìn nhóm địch | `16–20s` | Boss miễn/giảm mạnh đẩy lùi, không đẩy xuyên rào arena |
| **Phong** | `AIR_01` **Air Shield** | Màn gió phòng thủ tại chỗ | `Sneak` + đứng yên | `16–20s` | Hủy khi di chuyển quá ngưỡng; không bất tử |
| **Phong** | `AIR_02` **Gale Dash** | Lướt tốc độ cao theo hướng nhìn | `Sprint` + kích hoạt | `10–14s` | Raycast chặn tường/cửa khóa/rào Boss |
| **Phong** | `AIR_03` **Repelling Gust** | Luồng gió đẩy lùi địch gần | Nhìn địch gần + kích hoạt | `12–16s` | Boss kháng đẩy; giảm knockback trong PvP |
| **Thổ** | `EARTH_01` **Stone Wall** | Dựng tường đá tạm chắn tầm nhìn/đạn | Nhìn nền đất hợp lệ + kích hoạt | `18–24s` | Chỉ thay thế block trong allowlist hoặc dùng `block_display`, bắt buộc khôi phục 100% |
| **Thổ** | `EARTH_02` **Seismic Stomp** | Dậm đất dựng cột gai đá tuần tự | `Sneak` trên mặt đất | `14–18s` | Không phá công trình, khôi phục 100%, không hất xuyên trần |
| **Thổ** | `EARTH_03` **Boulder Shot** | Nâng khối đá ảo phóng đơn mục tiêu | Đứng trên nền đất hợp lệ | `8–12s` | Đạn đá ảo, không đục/xóa block thế giới |

### A3. Chuẩn an toàn Block tạm (`Stone Wall` & `Seismic Stomp`)
1. Ưu tiên `block_display` khi không cần va chạm cứng.
2. Nếu dùng block thật: chỉ ghi đè block thuộc allowlist (air/grass/snow...), lưu state gốc theo session ID, bắt buộc khôi phục 100% khi hết giờ / logout / chết / restart / lỗi hàm.
3. Tuyệt đối không ghi đè rương, container, biển hiệu, redstone, cổng portal, vùng bảo vệ hay chặn vĩnh viễn lối đi/đấu trường Boss.

---

## ADDENDUM B — CELESTIAL EVENTS & ELEMENTAL BALANCE

| Sự kiện | Flag thế giới | Nguyên tố chịu ảnh hưởng | Hiệu ứng đề xuất | Ghi chú Lore / Cân bằng |
|---|---|---|---|---|
| **Solar Eclipse (Nhật Thực)** | `tm.event.solar_eclipse` | **Hỏa** | Phong ấn hoặc suy yếu mạnh kỹ năng Hỏa trong thời gian ngắn (có cảnh báo trước) | Chuẩn nguyên tác Avatar (*Day of Black Sun*); không xóa nguyên tố trong hồ sơ |
| **Full Moon (Trăng Tròn)** | `tm.event.full_moon` | **Thủy** | Tăng vừa phải tầm/sát thương/hiệu lực Water Whip, Shield, Tidal Push | Nymara cộng hưởng mạnh nhất; kẹp trần tránh mất cân bằng PvP |
| **Lunar Eclipse (Nguyệt Thực)** | `tm.event.lunar_eclipse` | **Thủy** | Suy yếu kỹ năng Thủy hoặc khóa tạm 1 chiêu nâng cao | Giữ lại chiêu phòng thủ cơ bản để không quá phạt người chơi |
| **Sozin's Comet (Sao Chổi Sozin)** | `tm.event.sozin_comet` | **Hỏa** | Tăng vừa phải tốc độ/độ rộng/tụ lực kỹ năng Hỏa | Kẹp chặt hệ số Boss & PvP |
| **Blood Moon *(Tùy chọn lore riêng)*** | `tm.event.blood_moon` | Dị biến Spirit Realm | Sự kiện hiếm riêng của Trip Monogatari *(khuyến nghị dùng Solar Eclipse cho phong ấn Hỏa chuẩn Avatar)* | Tách biệt rõ với Avatar canon |

*Nguồn tham khảo thiết kế:* `ProjectKorra`, `ProjectKorraRPG` (World Events), `Bending` (Modrinth Paper 26.3), `Overgrown's Origins: Elemental Bendings` (nghiên cứu thiết kế, không cài trực tiếp).

---

## ADDENDUM C — BẢNG ĐỐI CHIẾU QUYẾT ĐỊNH ĐÃ CẬP NHẬT

| Hạng mục | Nháp 1.0 ban đầu | Đề xuất cập nhật (Addendum C) |
|---|---|---|
| Số nguyên tố | `4` (`Fire, Water, Air, Earth`) | `4` (`Fire, Water, Air, Earth`) |
| Số kỹ năng / nguyên tố | `1` | **`3` (`4 × 3 = 12` kỹ năng bending)** |
| Hỏa | Flame Burst | **Fire Blast, Flame Wave, Dragon's Breath** |
| Thủy | Water Whip | **Water Whip, Water Shield, Tidal Push** |
| Phong | Air Burst | **Air Shield, Gale Dash, Repelling Gust** |
| Thổ | Earth Guard | **Stone Wall, Seismic Stomp, Boulder Shot** |
| Điều kiện nguồn nước | Chưa nêu | Bắt buộc gần sông/hồ/biển cho chiêu chọn lọc |
| Phong thủ tại chỗ | Chưa nêu | `Sneak` + đứng yên cho `Air Shield` |
| Địa hình tạm Thổ | Chưa nêu | `Stone Wall` & `Seismic Stomp` có dọn sạch bắt buộc |
| Sự kiện thiên văn | Chưa nêu | `Solar Eclipse`, `Full Moon`, `Lunar Eclipse`, `Sozin's Comet` (+ tùy chọn `Blood Moon`) |
| Phân lớp kỹ thuật | Core + DP + RP | **Datapack-First cho hành vi kỹ năng**, Core quản lý Profile / Security / Protection |
