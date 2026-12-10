# 🧭 LỘ TRÌNH NGƯỜI CHƠI TRIP MONOGATARI (TỪ PHÚT ĐẦU ĐẾN TRÙM CUỐI)

> **Dành cho người chơi bình thường trên Minecraft Java Vanilla 26.3** — không cần cài bất kỳ mod nào ở máy khách, chỉ cần vào server và đồng ý tải **Unified Resource Pack** tự động.  
> Tài liệu liên quan: [Bách khoa 20 Boss 3D & Kỹ năng](HE_THONG_20_BOSS_STEP4.md) · [Bách khoa 24 Vũ Khí & 16 Cổ Vật](VU_KHI_VA_CO_VAT_STEP5.md) · [Hệ thống 16 Mắt Ender 3D](HE_THONG_12_MAT_ENDER.md) · [Ẩm thực SOL & Câu cá](AM_THUC_VA_CAU_CA_STEP6.md)

---

## 🗺️ Sơ Đồ Tiến Trình Tổng Quan (5 Giai Đoạn)

```text
[Giai đoạn 0: Mới vào Server]
  └─ Nhận Resource Pack + sách "Biên Niên Sử 20 Boss" → Nhấn phím L mở 4 Tab Thành Tựu (91 mốc)
        │
[Giai đoạn 1: Early Game — Sinh tồn & Tích máu]
  ├─ Chặt nguyên cây (Timber), chống Khát/Nhiệt độ, lưu Waystone (Lodestone), giữ đồ bằng Mộ (/trip grave)
  ├─ Ăn đa dạng 40 món (SOL: Carrot) → Tăng vĩnh viễn +10 Tim tối đa (tổng 20 Tim = 40 HP)
  └─ Nấu ăn (Crop & Kettle) & Câu cá Overworld (Cần Sắt → Kim Cương → Neptunium)
        │
[Giai đoạn 2: Early-Mid — Săn Mini-Boss & Mặc 6 Ô Curios]
  ├─ Khám phá Dungeon/Mỏ cổ/Đền rừng → Hạ Mimic (100% rơi Cổ Vật!), Fair Challenger, Royal Guard, Tam Tỷ Phù Thủy
  ├─ Mở /trip curios đeo 6 phụ kiện (Mũ, Dây chuyền, Nhẫn, Thắt lưng, Găng tay, Giày)
  └─ Hạ Boss → Bàn Tế Rèn 3D tự mọc tại chỗ + rơi Sách Trống (ném lên bệ lấy Thần Binh Cổ Thư, ném Vũ Khí + Trophy để rèn giữ 100% Phù Phép!)
        │
[Giai đoạn 3: Mid Game — Nether Incendium & Raid/Dungeon Boss]
  ├─ Chế Cần Câu Dung Nham → Câu 6 loài Cá Lửa lấy buff chiến đấu & cộng Tim SOL
  ├─ Đánh Raid Làng, Pháo đài Illager, Hầm mộ, Pháo đài Nether → Hạ các Boss Tier 2–3 (Shogun, Blazing Devil, Warped Mosco...)
  └─ Rèn Vũ Khí Boss Tier 3 (nền Netherite) mở khóa Nội tại Xuyên Giáp / Hấp Huyết / Giáng Sét
        │
[Giai đoạn 4: Late Game — Săn 12/16 Mắt Ender 3D & Mở Cổng The End]
  ├─ Sưu tầm BẤT KỲ 12/16 Mắt Ender 3D khác nhau (Mắt Ender thường đã bị khóa!)
  ├─ Đủ 6/16 Mắt → Tự tặng Bản Đồ Stronghold
  └─ Lắp đủ 12 Mắt 3D khác nhau vào khung → Kích hoạt Nghi thức 170-tick của Stellarity 6.0.1 → Vào The End đại tu
        │
[Giai đoạn 5: End Game — Lập Party Săn 5 World Boss Tier 4–5]
  ├─ The Forsaken (Thành cổ đáy thế giới) → Hullbreaker (Thành phố chìm) → Tremorzilla (Đấu Trường La Mã 51×23×37) → Void Worm (Đảo xa The End) → Luxtructosaurus (Thành Cấm Địa Nether)
  ├─ Rèn bộ Thần Binh Tier 4–5 trên Bàn Tế Rèn 3D (Sunbreak, Vết Nứt Hư Vô, Đại Đao Hạt Nhân, Lưỡi Hái Sóng Âm...)
  └─ Hoàn tất 4 Tab Thành Tựu (Phím L — 91 Mốc) → Danh hiệu "Huyền Thoại Trip Monogatari"
```

---

## 🟢 GIAI ĐOẠN 0 — 5 PHÚT ĐẦU TIÊN KHI VÀO SERVER

Ngay khi đặt chân vào thế giới **Trip Monogatari**, bạn có sẵn **4 công cụ cốt lõi** gắn liền suốt hành trình:

| Lệnh / Phím tắt | Tác dụng cho người chơi |
|---|---|
| **📖 `Biên Niên Sử 20 Boss`** | Tự tặng khi vào server lần đầu *(chế lại: `1 Sách + 1 La Bàn`)* — 12 trang gợi ý nhận diện địa hình & công trình của cả 20 Boss (0 dòng lệnh!) |
| **Phím `L` (Advancements)** | Mở **4 Tab Thành Tựu Trip Monogatari (91 Mốc / 10 Chương)** cùng thành tựu của Stellarity, Incendium & Dungeons & Taverns |
| **`/trigger tm_dialog`** | Sổ tay tra cứu nhanh 26.3 *(tùy chọn — không bắt buộc dùng khi rèn đồ hay triệu hồi Boss)* |
| **`/trip curios`** *(hoặc `/curios`)* | Mở túi **6 Ô Phụ Kiện Cổ Vật** (Mũ, Dây chuyền, Nhẫn, Thắt lưng, Găng tay, Giày) lưu riêng trong cơ sở dữ liệu |
| **`/trip waystone [tên]`** | Dịch chuyển nhanh giữa các điểm **Waystone** bạn đã đánh dấu (`Shift + Chuột phải` vào khối `Lodestone`) |
| **`/trip grave`** | Nhận lại **100% vật phẩm + 75% EXP** khi đứng gần Bia Mộ giữ đồ (trong bán kính `6 block`) |

> **Mẹo tân thủ:** Đừng vội chế tạo **Mắt Ender (`Eye of Ender`) thường** — trên server này công thức đó bị khóa để bạn đi phiêu lưu sưu tầm **16 Mắt Ender 3D** thật sự!

---

## 🌿 GIAI ĐOẠN 1 — EARLY GAME: SINH TỒN, TÍCH MÁU & KHÁM PHÁ THẾ GIỚI

### 1. Thế giới Overworld đã khác hoàn toàn Vanilla
- **Địa hình mới (`Terralith`):** Hơn 95 quần xã mới (hẻm núi, núi lửa, cao nguyên hoa anh đào, rừng cổ đại...).
- **Làng mạc & Công trình dày đặc:** `Towns & Towers`, `Dungeons & Taverns` (làm lại toàn bộ Đền Sa Mạc, Đền Rừng, Tháp Cướp Bóc, Dinh Thự, Đền Đại Dương, Thành Cổ), `Structory`, `Explorify`, `Hopo Mineshaft & Ruins`, `Tidal Towns`, `Katter's Structures`.
- **Tiện ích sinh tồn tiết kiệm thời gian:**
  - **Chặt nguyên cây (`Timber`)**: Dùng rìu chặt gốc là cả thân cây đổ xuống gọn gàng.
  - **Lá rụng siêu nhanh (`Fast Leaf Decay`)**: Sau khi chặt gỗ, tán lá tự tan nhanh để nhặt chồi cây/táo không cần chờ.

### 2. Cơ chế Khát Nước & Nhiệt Độ (`☀ °C | 💧 20/20`)
Trên thanh ActionBar phía trên thanh máu luôn hiện **Nhiệt độ môi trường** và **Độ khát**:
- **Hao nước:** Cứ mỗi `45 giây` giảm `1 điểm` nước (ở nơi nóng `>= 38°C` giảm gấp đôi: `2 điểm`).
- **Nếu để khát (`<= 3/20`):** Bị **Chậm chạp (Slowness I)**.
- **Cách hồi nước:**
  - Uống **Chai nước / Thuốc (Potion), Xô sữa, Chai mật ong** → hồi **`+8/20`**.
  - Ăn **Dưa hấu, Táo, Quả mọng ngọt, Quả mọng phát sáng** → hồi **`+2/20`**.
- **Sốc nhiệt & Đóng băng:**
  - **Nóng cực độ (`>= 46°C`, ví dụ xuống Nether `48°C`):** Bị **Yếu đuối (Weakness I)** trừ khi bạn uống **Thuốc Kháng Lửa (`Fire Resistance`)** hoặc ăn **Cá Lửa Blazefish**!
  - **Lạnh cực độ (`<= -8°C` ở đỉnh núi băng tuyết):** Tăng điểm đóng băng dần giống đứng trong tuyết bột.
  - Ngâm nước giảm `-8°C`, trời mưa bão giảm `-4°C`.

### 3. Bia Mộ Giữ Đồ & Hệ Thống Waystone
- **Khi tử nạn (`Corpse Grave`):** Toàn bộ đồ đạc không rơi vãi cháy mất mà được gói an toàn vào **Bia Mộ** tồn tại suốt **`120 phút`** (2 tiếng). Chạy lại trong phạm vi `6 block` gõ `/trip grave` để lấy lại **toàn bộ đồ + 75% EXP**.
- **Lưu điểm Waystone:** Tìm hoặc chế tạo `Lodestone` đặt tại nhà/cổng hầm ngục/làng → **`Shift + Chuột phải`** để đặt tên. Lưu được tối đa **`16 Waystone`**, thời gian hồi chiêu dịch chuyển **`45 giây`**.

### 4. Việc ưu tiên số 1: Tích Máu tối đa bằng Ăn Đa Dạng (`SOL: Carrot`)
- Server theo dõi **40 món ăn khác nhau**: **24 món Vanilla** (thịt bò, lợn, cừu, gà, thỏ, bánh mì, khoai nướng, súp nấm, súp củ dền, súp thỏ, bánh bí ngô, táo vàng, cà rốt vàng, mật ong, cá hồi, cá tuyết...) + **16 loài Cá đặc sản**.
- **Cứ ăn đủ 4 món mới chưa từng ăn → Tăng vĩnh viễn `+1 Tim` (`+2 HP`)!**
- Ăn đủ cả 40 món → Nhận tối đa **`+10 Tim` (`+20 HP`)**, nâng thanh máu cơ bản từ `10 Tim (20 HP)` lên **`20 Tim (40 HP)`** trước cả khi đeo Cổ Vật!
- Kết hợp trồng trọt & nấu món từ **`Crop & Kettle v1.4`** để nguồn thực phẩm luôn dồi dào.

### 5. Lộ trình Câu Cá Overworld (`Aquaculture 2`)
Nâng cấp cần câu tại Bàn Chế Tạo để câu đủ **10 loài Cá Overworld** (vừa để ăn tăng Tim SOL vừa dễ kiếm kho báu):
1. **Cần Câu Sắt** (`3 Thỏi Sắt + 2 Chỉ`) → `+1 Luck`, tăng tỉ lệ cá đặc sản.
2. **Cần Câu Kim Cương** (`3 Kim Cương + 2 Chỉ`) → `+2 Luck`, câu nhanh hơn.
3. **Cần Câu Hải Thần Neptunium** (`2 Tinh Thể Prismarine + 1 Trái Tim Đại Dương + 2 Chỉ`) → **`+4 Luck`, `65%` tỉ lệ dính cá đặc sản**!
- **3 vùng câu Overworld:**
  - *Sông / Rừng / Đồng bằng:* `Brown Trout`, `Rainbow Trout`, `Smallmouth Bass`, `Catfish`
  - *Rừng rậm / Đầm lầy:* `Arapaima`, `Piranha`, `Gar`
  - *Đại dương / Vùng băng:* `Tuna`, `Atlantic Halibut`, `Pink Salmon`

> **Mốc hoàn thành Giai đoạn 1 (Chương I & II.1):** Bộ giáp Sắt/Kim Cương + đã ăn tối thiểu 12–20 món SOL (`+3` đến `+5 Tim`) + đặt Waystone ở nhà + có ít nhất 1 cần câu nâng cấp.

---

## ⚔️ GIAI ĐOẠN 2 — EARLY-MID GAME: SĂN MINI-BOSS, CỔ VẬT & ĐEO 6 Ô CURIOS

Khi đã có giáp Kim Cương và tầm `14–16 Tim`, bạn bắt đầu càn quét các công trình vừa và nhỏ để săn **Mini-Boss Tier 1–2** và tích bộ **16 Cổ Vật (Artifacts)**:

### 1. Những Boss đầu tiên nên săn
1. **Mimic (`220 HP` — Tier 1):** Ẩn trong Hầm ngục, Đền rừng & Hầm mỏ.
   - **Cực kỳ đáng săn sớm** vì mỗi lần hạ Mimic rơi **100% 1 Cổ Vật ngẫu nhiên** + `100%` **Mắt Rừng Rậm (`Rogue Eye`)** + `25%` **Đoản Kiếm Răng Vàng Mimic** *(đánh siêu nhanh & tự hồi máu Regeneration II!)*.
2. **Royal Guard (`320 HP` — Tier 2):** Gặp trong Pháo đài/Dinh thự Illager → lấy Chiến lợi phẩm rèn **Đại Khiên Hoàng Gia Tyr** (`+3 Giáp`, `+25% Kháng đẩy lùi`).
3. **Fair Challenger (`360 HP` — Tier 2):** Gặp ở Tàn tích Hoàng gia / Tháp tuyết → rơi `100%` **Mắt Băng Giá (`Cold Eye`)** + rèn **Đại Kiếm Vương Quyền Sa Ngã** *(làm chậm kẻ địch)*.
4. **Tam Tỷ Phù Thủy (`Kaidaia 320 HP` + gọi 2 chị em `260 HP` — Tier 2):** Gặp tại Túp Lều Đầm Lầy hoặc tự chế **Chén Độc Tam Tỷ** (`4 Mảnh Thạch Anh Tím + 4 Bụi Đá Sáng + 1 Mắt Nhện Lên Men`) để triệu hồi → rơi `100%` **Mắt Phù Thủy (`Witch Eye`)** + rèn **Quyền Trượng Tam Tỷ** *(gây Wither + Poison kép)*.

### 2. Mở khóa sức mạnh 6 Ô Cổ Vật (`/trip curios`)
- Gõ **`/trip curios`** để gắn phụ kiện vào **6 ô riêng biệt**: `Head (Mũ)`, `Necklace (Dây chuyền)`, `Ring (Nhẫn)`, `Belt (Thắt lưng)`, `Hands (Găng tay)`, `Boots (Giày)`.
- **6 Mũ 3D** có thể đội thẳng lên đầu hoặc nhét ô `Head` trong `/trip curios` (ví dụ: *Chiến Khôi Đại Đế* `+4 Giáp +2 Tim`, *Vương Miện Sừng Ác Quỷ* `+1.5 Sát thương`, *Mũ Thợ Mỏ Dạ Quang* `+30% Tốc đào +1 Tầm với`).
- **10 Phụ kiện** còn lại đeo trong `/trip curios` (hoặc cầm tay phụ) giúp tăng máu, sát thương, tốc độ chạy, nhảy cao, giảm cháy, kháng đẩy lùi...
- *Lưu ý cân bằng (Stat Caps):* Tổng cộng dồn từ 6 ô Curios bị giới hạn trần ở **`+12 HP (+6 Tim)`**, **`+5.0 Sát thương`**, **`+8.0 Giáp`**, **`+30% Tốc chạy`** và **`+6.0 May Mắn`**.

### 3. Cách rèn Vũ Khí Boss 3D tại Bàn Tế Rèn Thế Giới *(Chuẩn Stellarity — 0 Lệnh!)*
Nếu hạ Boss mà chưa may mắn rơi thẳng vũ khí (`25%`), bạn luôn nhận **100% Chiến Lợi Phẩm Boss**, **Sách Ấn Ký Trống**, và một **Bàn Tế Rèn 3D** phát sáng mọc ngay tại chỗ Boss ngã *(hoặc chế **Lõi Bàn Tế** 3×3 ném lên `Smithing Table`/`Lodestone` để dựng cố định ở nhà)*:
- **Bước 1:** Ném (`Q`) **Sách Ấn Ký Trống** lên Bàn Tế → nhận **Thần Binh Cổ Thư** ghi đủ 24 công thức rèn!
- **Bước 2:** Ném (`Q`) **Vũ khí/Khiên nền** (`Kim Cương` cho Tier 1–2, `Netherite` cho Tier 3–5, `Khiên` cho Khiên Boss) + **Chiến Lợi Phẩm Boss** lên mặt Bàn Tế → rèn Thần Binh 3D **Bất Hoại** & **giữ nguyên 100% Phù Phép (Sharpness V, Mending...)**!

---

## 🔥 GIAI ĐOẠN 3 — MID GAME: CHINH PHỤC NETHER INCENDIUM & BOSS TIER 2–3

### 1. Sống sót trong Nether đại tu (`Incendium` + `DnT Nether Fortress`)
- Nhiệt độ mặc định tại Nether là **`48°C`** (trên ngưỡng `46°C` nên sẽ bị Yếu nếu không có Kháng Lửa).
- **Giải pháp rẻ & hiệu quả nhất:** Chế **Cần Câu Dung Nham (`Lava Fishing Rod`)** từ `2 Que Quỷ Lửa + 1 Kem Dung Nham + 2 Chỉ`, sau đó thả phao trực tiếp xuống hồ Lava!
- Câu **6 loài Cá Dung Nham (`Nether Depths Upgrade`)** — vừa cộng thêm Tim SOL vừa là thuốc buff di động:
  - **Blazefish:** Ăn vào nhận **Kháng Lửa 45 giây** *(chống nóng 48°C miễn phí!)*.
  - **Glowdine:** **Nhìn Đêm 45 giây**.
  - **Magmacubefish:** **Sức Mạnh (`Strength`) 30 giây** — mang theo đánh Boss cực mạnh!
  - **Obsidianfish:** **Kháng Sát Thương (`Resistance`) 30 giây** — uống/ăn trước khi ăn đòn Phase 3 của Boss!
  - **Soulsucker:** **Tốc Độ II (`Speed II`) 30 giây** — né vòng Telegraph AoE siêu dễ!
  - **Searing Cod:** Lương thực giàu dinh dưỡng & tính 1 món SOL mới.

### 2. Săn dàn Boss Trung Cấp (Raid Boss & Dungeon Boss Tier 2–3)
Chuẩn bị giáp Kim Cương/Netherite phù phép Bảo Vệ IV + 1 Vũ Khí Tier 2 + Curios để chinh phục:
- **Nhóm Raid & Hầm Ngục Overworld (Tier 2–3):**
  - **Mega Knight (`680 HP`)** & **Redstone Golem (`900 HP`)** (Raid / Pillager Outpost) → `100%` **Mắt Tha Hóa** + vũ khí Chấn Động / Búa Sét Redstone.
  - **Grimgar (`680 HP`)** & **The Immortal (`620 HP`)** (Hầm ngục Rừng / Hầm mộ Undead) → **Mắt Tham Lam** / **Mắt Bất Tử**.
  - **Magnetron (`460 HP`)** (Hầm mỏ sâu) & **Farseer (`420 HP`)** (Tháp cổ / Biên giới) → **Mắt Mỏ Cổ** / **Mắt Cổ Ngữ** + **Lôi Búa Mjolnir** (25% giáng sét!).
  - **Blighted Marrow (`860 HP`)** & **Morbex (`820 HP`)** (Hầm mộ Cổ / Tháp Phù Thủy) → **Mắt Bất Tử** + vũ khí Tier 3.
  - **Shogun — Kiếm Thánh (`1.150 HP` — Tier 3):** Boss Raid/Dinh Thự khó nhất Overworld tầm trung → rơi `100%` **Mắt Huyền Thuật** + **Yêu Đao Muramasa** *(đánh nhanh nhất Tier 3 + sát thương xuyên giáp!)*.
- **Nhóm Nether (Tier 3):**
  - **Blazing Devil (`920 HP`):** Pháo đài Nether → rơi `100%` **Mắt Địa Ngục** + **Đại Rìu Ác Quỷ Địa Ngục**.
  - **Warped Mosco (`1.450 HP` — World Boss đầu tiên!):** Chế **Túi Máu Warped** (`4 Nấm Warped + 4 Nấm Crimson + 1 Que Quỷ Lửa`) → tìm Bàn Tế tại Tháp Rừng Nấm Xanh ở Nether rồi **ném (`Q`) lên bệ** → rơi `100%` **Mắt Nguyền Rủa** + **Huyết Kiếm Warped Mosco** *(hồi máu Regeneration II mỗi đòn đánh!)*.

> **Quy tắc vàng đánh Boss từ Tier 2 trở lên:** Mọi Boss lớn đều có **3 Giai đoạn (`100%` → `<65%` Phase 2 → `<35%` Cuồng Nộ Phase 3)** và luôn vẽ **vòng sáng Telegraph trên mặt đất** (`0.8 giây` cho chiêu thường, `1.4 giây` cho Tuyệt kỹ Phase 3) trước khi nổ sát thương. Thấy vòng hạt dưới chân Boss → **lùi ngay ra ngoài bán kính vòng!**

---

## 👁️ GIAI ĐOẠN 4 — LATE GAME: SƯU TẦM 12/16 MẮT ENDER 3D & MỞ CỔNG THE END

### 1. Bạn KHÔNG cần tìm đủ cả 16 Mắt — chỉ cần chọn 12 Mắt dễ nhất với bạn!
Dưới đây là **lộ trình 12 Mắt tối ưu nhất cho người chơi bình thường**:

| Thứ tự ưu tiên | Tên Mắt Ender 3D | Cách kiếm nhanh nhất |
|---|---|---|
| **1** | **Mắt Kỳ Dị (`exotic_eye`)** | Tự chế tạo 100% trên Bàn Chế Tạo (`1 Trái Tim Đại Dương + 4 Vỏ Ốc + 2 Mảnh + 2 Tinh thể Prismarine`) |
| **2** | **Mắt Cổ Ngữ (`cryptic_eye`)** | Phù phép đồ trên Bàn Enchant (`15%` mỗi lần) hoặc hạ **Farseer** (`100%`) |
| **3** | **Mắt Tham Lam (`evil_eye`)** | Giao dịch Dân Làng (`12%` mỗi lượt) hoặc hạ **Grimgar** (`100%`) |
| **4** | **Mắt Rừng Rậm (`rogue_eye`)** | Mở rương Đền Rừng (`75%`) hoặc hạ **Mimic** (`100%`) |
| **5** | **Mắt Cổ Đại (`old_eye`)** | Mở rương Kim Tự Tháp Sa Mạc (`70%`) |
| **6** | **Mắt Băng Giá (`cold_eye`)** | Mở rương Lều Tuyết (`70%`) hoặc hạ **Fair Challenger** (`100%`) → **Đạt mốc 6/16 Mắt: Tự tặng Bản Đồ Stronghold!** |
| **7** | **Mắt Mỏ Cổ (`lost_eye`)** | Rương Hầm Mỏ Bỏ Hoang (`55%`) hoặc hạ **Magnetron** (`100%`) |
| **8** | **Mắt Hải Tặc (`black_eye`)** | Kho Báu Chôn / Tàu Đắm / Di Tích Dưới Nước (`65%`) |
| **9** | **Mắt Phù Thủy (`witch_eye`)** | Túp Lều Đầm Lầy (`45%`) hoặc triệu hồi **Tam Tỷ Phù Thủy** (`100%`) |
| **10** | **Mắt Bất Tử (`undead_eye`)** | Hầm Ngục Quái (`60%`) hoặc hạ **The Immortal / Blighted Marrow / Morbex** (`100%`) |
| **11** | **Mắt Tha Hóa (`corrupted_eye`)** | Tháp Pillager (`75%`) hoặc hạ **Mega Knight / Redstone Golem** (`100%`) |
| **12** | **Mắt Địa Ngục (`nether_eye`)** | Pháo Đài Nether (`70%`) hoặc hạ **Blazing Devil** (`100%`) |
| *Dự phòng 13–16* | **Mắt Nguyền Rủa / Biển Sâu / Huyền Thuật / Hắc Ám** | Bastion / Warped Mosco · Đền Đại Dương / Elder Guardian / Hullbreaker · Evoker / Shogun · Wither / Ancient City / The Forsaken |

### 2. Nghi thức Mở Cổng Stellarity × 12 Mắt 3D
1. Đi theo **Bản Đồ Stronghold** (nhận miễn phí lúc đạt 6/16 Mắt) xuống phòng Cổng The End.
2. **Chuột phải lắp từng viên Mắt 3D** vào 12 khung `end_portal_frame` (mắt vanilla có sẵn sẽ tự xóa; không thể lắp trùng loại mắt).
3. Khi viên thứ **12** đặt xuống → Kích hoạt **hoạt ảnh mở cổng 170-tick (`8.5 giây`) của `Stellarity 6.0.1`**, biến đúng **12 viên Mắt 3D bạn vừa chọn** thành **12 Khối Cầu Mắt phát sáng bay xoay vĩnh viễn quanh Cổng The End**!
4. Bước vào **The End đại tu (`Stellarity 6.0.1 × Nullscape`)** với **28 quần xã The End**, công trình mới, Rồng Ender cải tiến và **Câu Cá Hư Không của Stellarity** hoàn toàn nguyên bản!

---

## 👑 GIAI ĐOẠN 5 — END GAME: LẬP PARTY SĂN 5 TRÙM CUỐI TIER 4–5

### 1. Cơ chế Tổ Đội (Party Scaling) & Chia Thưởng Công Bằng
Khi bạn cùng bạn bè săn Boss trong bán kính **`48 block`**, hệ thống Java plugin `TripMonogatariCore` tự động cân bằng theo số người (`1 → 10 người`):
- **Máu Boss tăng theo số người:**
  - Mini-Boss: `+30%` HP mỗi người thêm.
  - Raid / Dungeon Boss: `+45%` HP mỗi người thêm.
  - World Boss: **`+60%` HP mỗi người thêm**.
- **Sát thương Boss tăng nhẹ có trần:** `+8%` mỗi người thêm (tối đa `+48%` từ người thứ 7 trở đi — không bao giờ 1-shot bất công).
- **Chia thưởng công bằng:** Bất kỳ ai gây từ **`>= 10%` tổng sát thương** đều được vinh danh trên **Bảng Xếp Hạng DPS** toàn khu vực và nhận quyền nhận phần thưởng!

### 2. Thứ tự chinh phục 5 Trùm Cuối Tier 4–5

| Thứ tự | Trùm Cuối | HP gốc (1 người) | Cách gặp / Công thức Vật phẩm Triệu hồi | Thần Binh 3D Phần Thưởng |
|---|---|---|---|---|
| **1** | **The Forsaken** *(Tier 4 — Dungeon)* | `1.350 HP` | Gặp tại **Ancient City Overhaul / Hang Bóng Tối** | **Lưỡi Hái Hắc Ám The Forsaken** (`11.2` DMG + `+3.0` Magic + Darkness) |
| **2** | **Hullbreaker** *(Tier 4 — World)* | `2.200 HP` | Chế **Chuông Vực Thẳm** (`4 Mảnh Prismarine + 4 Vỏ Ốc + 1 Trái Tim Đại Dương`) → Triệu hồi ngoài **Đại Dương Sâu** | **Thánh Kiếm Vực Thẳm** (`11.0` DMG) + `20%` **Đinh Ba Hải Thần Aegir** (`10.5` DMG) |
| **3** | **Tremorzilla** *(Tier 4 — World)* | `2.500 HP` | Chế **Lõi Hạt Nhân Sơ Khai** → ném (`Q`) lên bệ giữa **Đấu Trường La Mã Cổ Đại 51×23×37** | **Đại Đao Phản Ứng Hạt Nhân** (`12.2` DMG + `+2.0` Magic + Poison II `4s`) |
| **4** | **Void Worm** *(Tier 4 — World)* | `2.600 HP` | Chế **Ấu Trùng Hư Không** → ném (`Q`) lên Bàn Tế tại Xương Rồng / Vết Nứt / Lâu Đài **The End** | **Lưỡi Kiếm Vết Nứt Hư Vô** (`11.5` DMG + **`+2.5` Xuyên Giáp** + Levitation) |
| **5** | **Luxtructosaurus** *(Tier 5 — Trùm Tối Thượng)* | **`3.200 HP`** | Chế **Hổ Phách Cổ Đại** → ném (`Q`) lên Bàn Tế tại Thành Cấm Địa / Lò Địa Ngục (**Nether**) | **Đại Kiếm Nhật Thực Sunbreak** (**`13.0` DMG** + `+2.5` Magic + Thiêu Cháy `5s`) |

### 3. Mốc Đích Cuối Cùng (4 Tab Thành Tựu — Phím `L`)
Khi bạn đã chinh phục đồng thời **20 Boss 3D**, sưu tầm **Thần Binh Tier 5** và hoàn tất **4 Tab Thành Tựu (91 Mốc)**, bạn chính thức trở thành **Huyền Thoại Trip Monogatari**!

---

## 💡 8 Mẹo Sinh Tồn & Chiến Đấu Quan Trọng Nhất Cho Người Mới

1. **Ăn 40 món SOL càng sớm càng tốt:** Có thêm `+10 Tim` (tổng 20 Tim) cộng với Curios (tối đa thêm `+6 Tim`) giúp bạn đạt tới **`26 Tim (52 HP)`** — sống khỏe trước cả Tuyệt Kỹ Phase 3 của Luxtructosaurus!
2. **Săn Mimic đầu tiên:** Mimic chỉ có `220 HP` nhưng rơi `100%` Cổ Vật, giúp bạn lấp đầy 6 ô `/trip curios` cực nhanh.
3. **Luôn mang Cá Lửa khi đi Boss:** Ăn **Obsidianfish** (`Kháng Sát Thương 30s`) + **Magmacubefish** (`Sức Mạnh 30s`) + **Soulsucker** (`Tốc Độ II 30s`) mạnh ngang thuốc cao cấp mà rất dễ câu ở Nether.
4. **Đừng cố tank chay Tuyệt Kỹ Phase 3:** Khi Boss dưới `45%` HP và vẽ vòng lửa/hạt sáng kéo dài `1.4 giây` (`28 tick`), hãy chạy ngay ra khỏi vòng (`10–16 block`) vì đòn đó gây `22–38` sát thương kèm đẩy văng mạnh.
5. **Tận dụng Sát Thương Xuyên Giáp (`rpg_pierce`) vs Boss Giáp Dày:** Với các Boss có giáp từ `14–18` (Tremorzilla, Magnetron, Luxtructosaurus, Void Worm), dùng **Yêu Đao Muramasa** hoặc **Lưỡi Kiếm Vết Nứt Hư Vô** để xuyên qua toàn bộ giáp!
6. **Chuyển Khiên 3D sang Tay Phụ:** Các khiên boss (**Đại Khiên Tyr**, **Khiên Medusa**, **Thánh Khiên Ánh Sáng**) cộng thẳng Giáp (`+3` đến `+5`), Kháng đẩy lùi hoặc **`+2 Tim`** ngay khi cầm ở Tay Phụ.
7. **Không dùng vũ khí/cổ vật custom làm nguyên liệu chế tạo Vanilla:** Plugin đã tự chặn để bảo vệ bạn khỏi lỡ tay craft mất đồ quý.
8. **Chết đừng hoảng:** Đồ được cất an toàn trong **Bia Mộ suốt 2 tiếng** — nhớ tọa độ quay lại gõ `/trip grave` là lấy đủ 100% đồ và 75% EXP.
