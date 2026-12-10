# 📚 ĐỐI CHIẾU TOÀN BỘ 32 CHƯƠNG NHIỆM VỤ GỐC (FTB QUESTS — `1.922` MỐC) VS PAPER 26.3

> **Nguồn trích xuất trực tiếp:** `mod-source/config/ftbquests/quests/chapter_groups.snbt` + **32 file `.snbt`** trong `mod-source/config/ftbquests/quests/chapters/`.  
> Bản Modpack gốc chia **32 chương (`1.922` nhiệm vụ)** vào **5 Nhóm lớn** — trong đó **20/32 chương (`1.348` nhiệm vụ = 70%)** là danh sách sưu tầm từng món ăn của 20 mod nấu ăn khác nhau!

---

## 📊 Tóm Tắt Nhanh 5 Nhóm Gốc (32 Chương · 1.922 Nhiệm Vụ)

| Nhóm Gốc | Số Chương | Tổng Nhiệm Vụ | Tỉ Trọng | Trạng Thái Trên Paper 26.3 Hiện Tại |
|---|---:|---:|---:|---|
| **1. Khởi Đầu & Tổng Hợp (`初始综合`)** | `7` | `253` | `13.2%` | Đã tái hiện cốt lõi (Sinh tồn, Khát/Nhiệt độ, Waystone, SOL, **16 Mắt Ender 3D**); có thể mở rộng thêm **Đĩa Nhạc & Khảo Cổ**! |
| **2. Trang Bị & Chiến Đấu (`装备`)** | `3` | `176` | `9.2%` | Đã tái hiện **24 Phần Thưởng Boss V2 + 16 Cổ Vật Curios** + **53 món Tier List (gộp Stellarity & Incendium)** trong Tab `arsenal` (`23` mốc)! |
| **3. Trang Trí & Nội Thất (`装饰`)** | `1` | `139` | `7.2%` | Đa số là khối nội thất mod Forge (`chimes`, `astikorcarts`, `balanced_crates`...) |
| **4. Nông Nghiệp, Ẩm Thực & Câu Cá (`农业`)** | `20` | **`1.348`** | **`70.1%`** | Gộp gọn bằng **`Crop & Kettle v1.4` (200+ món)** + **`SOL: Carrot` 40 món** + **28 Loài Cá 3 Chiều (`Aquaculture` + `Nether Depths` + `Stellarity`)** |
| **5. Chiều Không Gian & Trùm Cuối (`维度`)** | `1` | `6` | `0.3%` | Bản Paper 26.3 **ĐÃ MỞ RỘNG MẠNH HƠN GỐC** với 20 Boss 3D, 28 Biome Stellarity × Nullscape, Terralith & Incendium! |

---

## 📋 Danh Sách Đầy Đủ Toàn Bộ 32 Chương Gốc

### NHÓM 1 — KHỞI ĐẦU & TỔNG HỢP (`初始综合` · 7 Chương · 253 Nhiệm Vụ)

| # | Tên Chương Gốc | Dịch Tiếng Việt | Số Mốc | Mod Nguồn Chính | Nội Dung Chi Tiết | Hiện Tại Trên Paper 26.3 |
|---|---|---|---:|---|---|---|
| **1** | `初始菜单` (`3C40C54A`) | **Menu Khởi Đầu & Sinh Tồn** | `23` | `cold_sweat`, `solcarrot`, `travelersbackpack`, `sereneseasons`, `spelunkery` | Hướng dẫn Ba lô, Waystone, Độ Khát, Nước sạch, Nhiệt độ (`Cold Sweat` — hằng nhiệt ở Nether), 4 Mùa, Ăn đa dạng SOL, hướng dẫn tân thủ | **Đã có ở Chương I (4 mốc):** SOL, Waystone, Nhiệt độ & Khát nước (`ThirstTempTask`) |
| **2** | `遗物飞镖` (`5DD07B08`) | **Đồ Chơi, Công Cụ & Thú Cưỡi Kỳ Lạ** | `88` | `alexsmobs`, `archeological`, `exposure`, `genshinstrument`, `blahaj` | Dụng cụ Alex's Mobs (Phi tiêu cổ, Máy định vị sóng âm, Cuốc ma, Móc mực...), máy ảnh `exposure`, đàn nhạc cụ `genshinstrument`, gấu bông `blahaj` | Một phần cơ chế Boss Alex's Mobs đã có (Void Worm, Warped Mosco, Farseer...) |
| **3** | `飞机~` (`28316CF2`) | **Máy Bay & Không Vực** | `20` | `immersive_aircraft` | Chế tạo 20 linh kiện & máy bay (Biplane, Airship, Gyrodyne...) | *Mod phương tiện Forge (không dùng được trên Vanilla Client)* |
| **4** | `交通工具...` (`4E72C0B3`) | **Đóng Tàu Buồm** | `9` | `alekiships` | Đóng thuyền buồm, tàu chiến & cài phím lái | *Mod phương tiện Forge* |
| **5** | `唱片收藏` (`10E8F070`) | **Bộ Sưu Tập Đĩa Nhạc** | `53` | Vanilla + `alexsmobs`, `betterend`, `biomesoplenty`, `idas`, `beachparty` | Sưu tầm 53 đĩa nhạc (gồm toàn bộ **19 đĩa nhạc Vanilla 1.21–26.3** + đĩa mod) | **Đã triển khai ở Chương X** *(mốc Sưu tầm 1 / 5 Đĩa Nhạc & Phòng Thử Thách)* |
| **6** | `考古学家` (`227EB0DC`) | **Nhà Khảo Cổ Học** | `44` | `archeological` + Vanilla Archaeology | Quét cát/sỏi nghi vấn, tìm mảnh gốm cổ (Pottery Sherds), mảnh tượng cổ & mẫu rèn giáp (`Armor Trims`) | **Đã triển khai ở Chương X** *(mốc Chổi Khảo Cổ, Pottery Sherd & Armor Trim)* |
| **7** | `收集十二种不同的末影之眼...` (`5707EAF6`) | **16 Mắt Ender (End Remastered)** | `16` | `endrem` | Sưu tầm từng viên trong 16 Mắt Ender (12/16 viên bất kỳ để mở Cổng The End!) | **Đã có đủ 16 Advancement riêng** trong tab `end_remastered` + 4 mốc ở Chương IV! |

---

### NHÓM 2 — TRANG BỊ & CHIẾN ĐẤU (`装备` · 3 Chương · 176 Nhiệm Vụ)

| # | Tên Chương Gốc | Dịch Tiếng Việt | Số Mốc | Mod Nguồn Chính | Nội Dung Chi Tiết | Hiện Tại Trên Paper 26.3 |
|---|---|---|---:|---|---|---|
| **8** | `射击！` (`03E919EA`) | **Vũ Khí, Cung Tên, Giáp & Cánh** | `104` | `archers_paradox`, `alexsmobs`, `icarus`, `vanity`, `betterend/nether` | 18 loại mũi tên nguyên tố (Sét, Băng, Nổ, Ender...), các bộ giáp cuối (Therminite, Enderite, Cincinnasite, Ruby), vũ khí đa dạng & cánh bay | **Đã có 24 Thần Binh 3D + 15 vũ khí Stellarity + 11 vũ khí Incendium** *(nhưng mới gộp thành 2 mốc ở Chương III — có thể mở rộng rất sâu!)* |
| **9** | `奇异饰品` (`aa22C229`) | **Cổ Vật Kỳ Dị (Artifacts)** | `44` | `artifacts` | Sưu tầm đủ 44 món Cổ Vật đeo Curios (Giày Hermes, Găng Cuồng Lực, Trái Tim Pha Lê, Kính Lặn, Đám Mây, Móng Vuốt...) | **Đã tái hiện 16 Cổ Vật tiêu biểu** (6 Mũ 3D + 10 Curios `/trip curios`), mới có 1 mốc quest |
| **10** | `古老遗物` (`6F7DF8A9`) | **Di Vật Cổ Xưa (Relics)** | `28` | `relics` | Sưu tầm 28 Di Vật hiếm (`Magic Mirror`, `Elytra Booster`, `Bastion Ring`, `Blazing Flask`, `Infinity Ham`, `Hunter Belt`...) | Gộp chung vào 16 Cổ Vật & 4 Thần Binh Kho Báu + Stellarity Trinkets (`Starstruck Shield`, `Void Pendant`, `Prismatic Pearl`...) |

---

### NHÓM 3 — TRANG TRÍ & NỘI THẤT (`装饰` · 1 Chương · 139 Nhiệm Vụ)

| # | Tên Chương Gốc | Dịch Tiếng Việt | Số Mốc | Mod Nguồn Chính | Nội Dung Chi Tiết | Hiện Tại Trên Paper 26.3 |
|---|---|---|---:|---|---|---|
| **11** | `稻草雕像` (`2599C02A`) | **Nội Thất & Đồ Trang Trí** | `139` | `chimes`, `astikorcarts`, `balanced_crates`, `blahaj`, `betternether` | 139 món trang trí nhà cửa, xe ngựa đẩy hàng, chuông gió, thùng gỗ, tượng rơm | *Không có mod nội thất Forge trên Vanilla Client* |

---

### NHÓM 4 — NÔNG NGHIỆP, ẨM THỰC & CÂU CÁ (`农业` · 20 Chương · `1.348` Nhiệm Vụ!)

> *Lý do bản gốc có tới 32 chương chủ yếu vì mỗi addon nấu ăn (`*Delight` & `Let's Do *`) được tách thành 1 chương riêng để check-list từng món ăn cho mod `SOL: Carrot`!*

| # | Tên Chương Gốc | Dịch Tiếng Việt | Số Mốc | Mod Nguồn | Ghi Chú Quy Đổi Paper 26.3 |
|---|---|---|---:|---|---|
| **12** | `农夫乐事` | **Farmer's Delight & Large Meals** | `106` | `farmersdelight`, `largemeals` | Thay bằng **`Crop & Kettle v1.4`** (200+ món ăn & trạm nấu ăn chuẩn Vanilla 26.3) |
| **13** | `怪物乐逝` | **Unusual Delight (Ẩm Thực Quái Vật)** | `188` | `unusual_delight` | Gộp vào hệ thống Ẩm thực `Crop & Kettle` + `SOL: Carrot` |
| **14** | `随意乐事` | **Casualness Delight** | `45` | `casualness_delight` | Gộp vào `Crop & Kettle` |
| **15** | `果园乐事` | **Fruits Delight (Vườn Cây Ăn Quả)** | `106` | `fruitsdelight` | Gộp vào `Crop & Kettle` |
| **16** | `ALEX乐事` | **Alex's Delight** | `54` | `alexsdelight` | Gộp vào `Crop & Kettle` |
| **17** | `矿工乐事` | **Miner's Delight (Ẩm Thực Hầm Mỏ)** | `50` | `miners_delight` | Gộp vào `Crop & Kettle` |
| **18** | `下界乐事` | **My Nether's Delight (Ẩm Thực Nether)** | `52` | `mynethersdelight` | Gộp vào `Crop & Kettle` + Cá Lửa Nether |
| **19** | `末地乐事` | **End's Delight (Ẩm Thực The End)** | `57` | `ends_delight` | Đã có sẵn **Ẩm Thực The End của `Stellarity 6.0.1`** (Phở, Sushi, Chorus Pie, Prismatic Sushi...)! |
| **20** | `末影乐事` | **Ender's Delight** | `23` | `endersdelight` | Đã có sẵn trong **`Stellarity 6.0.1`** |
| **21** | `啤酒酿造` | **Drink Beer (Ủ Bia)** | `29` | `drinkbeer` | Đã có đồ uống / ủ ấm trong **`Crop & Kettle v1.4`** |
| **22** | `钓鱼佬真是除了鱼...` | **Câu Cá Overworld (`Aquaculture 2`)** | `84` | `aquaculture`, `aquaculturedelight` | **Đã tái hiện 10 loài Cá Overworld + 3 Cần Câu (Sắt/Kim Cương/Neptunium)** |
| **23** | `下界の水产品` | **Câu Cá Dung Nham (`Nether Depths`)** | `49` | `netherdepthsupgrade` | **Đã tái hiện 6 loài Cá Dung Nham có buff + Cần Câu Dung Nham** |
| **24** | `原版风格食物拓展~` | **Vanilla Cookbook** | `115` | `vanillacookbook` | Thay bằng `Crop & Kettle v1.4` + 24 món Vanilla SOL |
| **25** | `肥沃泥土` | **Let's Do: Farm & Charm** | `62` | `farm_and_charm` | Thay bằng `Crop & Kettle v1.4` |
| **26** | `爬架` | **Let's Do: Vinery & Nether Vinery (Rượu Vang)** | `67` | `vinery`, `nethervinery` | Thay bằng `Crop & Kettle v1.4` |
| **27** | `厨师长` | **Let's Do: Candlelight (Bếp Trưởng)** | `53` | `candlelight` | Thay bằng `Crop & Kettle v1.4` |
| **28** | `烤鲑鱼三明治` | **Let's Do: Bakery (Tiệm Bánh)** | `71` | `bakery` | Thay bằng `Crop & Kettle v1.4` |
| **29** | `充气船` | **Let's Do: Beachparty (Bãi Biển)** | `48` | `beachparty` | Thay bằng `Crop & Kettle v1.4` |
| **30** | `棕熊皮套装` | **Let's Do: Meadow (Đồng Cỏ & Phô Mai)** | `59` | `meadow` | Thay bằng `Crop & Kettle v1.4` |
| **31** | `其它-农业` | **Nông Nghiệp Khác** | `30` | `betterend`, `betternether`, `quarkdelight` | Gộp vào `Crop & Kettle` + `Stellarity` |

---

### NHÓM 5 — CHIỀU KHÔNG GIAN & TRÙM CUỐI (`维度` · 1 Chương · 6 Nhiệm Vụ)

| # | Tên Chương Gốc | Dịch Tiếng Việt | Số Mốc | Mod Nguồn | Nội Dung Chi Tiết | Hiện Tại Trên Paper 26.3 |
|---|---|---|---:|---|---|---|
| **32** | `主世界` (`5AB9534D`) | **3 Chiều Không Gian & Trùm Vanilla** | `6` | Vanilla + `plushie_buddies` | Vào Nether, Vào The End, Hạ Rồng Ender (nhận Trứng Rồng), Hạ Wither, Hạ Warden, Lữ Khách Dị Giới | **Paper 26.3 đã nâng cấp thành Chương V** (Vượt Cổng Stellarity × Nullscape + Hạ 5 World Boss Tier 4–5!) |

---

## ✅ Đã Triển Khai Hoàn Tất: Cây Thành Tựu **4 Tab Native MC 26.3 (`92 Mốc` thuộc 10 Chương)**

Nhìn vào bảng đối chiếu 32 chương ở trên, **70% số nhiệm vụ gốc (`20/32` chương)** là checklist món ăn của 20 mod `*Delight` & `Let's Do` (và `3` chương là máy bay/tàu thuyền/nội thất Forge-only). Thay vì gom sơ sài 5 chương (20 mốc), server **Paper 26.3** hiện đã **triển khai hoàn chỉnh 4 Tab Thành Tựu Native MC (`Phím L`) gồm `92` mốc trải đều 10 Chương** (0 lag TPS, kèm thưởng EXP + đồng bộ 100% lên Wiki & Sổ Tay `/trigger tm_dialog`):

| Tab Advancement (`Phím L`) | Bao Phủ Các Chương | Số Mốc | Nội Dung Đã Triển Khai Thực Tế |
|---|---|---:|---|
| **`quests`** (*Hành Trình & Phiêu Lưu*) | Chương I, II, VI, X | `26 mốc` | Sinh tồn (Giáp, Waystone, `/graves` / sưu tầm 40 món SOL lấy EXP — đã bỏ cộng máu), Hội Cần Thủ 3 Chiều (4 Cần câu + Cá Overworld + 6 Cá Lửa + Void Stellarity), Cổng The End & Rồng Ender, **Khảo Cổ & Đĩa Nhạc Vanilla** (`Brush`, `Pottery Sherd`, `Armor Trim`, `Trial Chamber`, Đĩa nhạc) |
| **`boss_hunter`** (*Săn 20 Boss 3D*) | Chương III, IV, V, VIII | `25 mốc` | Theo dõi hạ đủ từng con trong **20 Boss 3D** (6 Mini-Boss, 3 Raid Boss, 6 Dungeon Boss, 5 World Boss Tier 3–5 + Bàn Tế Triệu Hồi & Đấu Trường La Mã Tremorzilla `51×23×37`) |
| **`arsenal`** (*Thần Binh & Cổ Vật*) | Chương III, IX | `23 mốc` | Mốc rèn/sở hữu **24 Phần Thưởng Boss V2** (Tier 1→5, Pháp Khí Chuột Phải, Di Vật Curios) & **16 Cổ Vật `/trip curios`** (mốc `1 / 6 / đủ 16`) |
| **`end_remastered`** (*16 Mắt Ender 3D*) | Chương VII | `18 mốc` | Root + **16 Mắt Ender 3D** độc bản + mốc **12/16 Mắt** khai mở Cổng **Stellarity × Nullscape** (`Bản đồ Stronghold` tự tặng ở mốc 6/16) |

> **Tổng cộng thực tế trong `datapack/trip_monogatari/data/trip_monogatari/advancement/`:** **`92` mốc hiển thị (`4` Tab · `10` Chương)** — cộng thêm `40` advancement ẩn theo dõi món ăn `SOL: Carrot` và `43` advancement sự kiện chiến đấu/rèn/câu cá (tổng **`175` file advancement JSON**), đi cùng hơn **158 thành tựu** của `Stellarity`, `Incendium` & `Dungeons & Taverns`!

---

## ⚖️ Kiểm Toán Phụ Thuộc Chéo & Phân Nhánh V2.1 (`GAMEPLAY REWORK V1 — Mục 8`)

> **Trạng thái:** `IMPLEMENTED` *(tự do 4 nhánh Combat / Lifestyle / Exploration / Collection — không nhánh nào khóa tiến trình nhánh khác)*.

| Nhóm Gốc (5 Nhóm / 32 Chương) | Nhánh Gameplay V2.1 | Chính Tuyến Hay Tùy Chọn | Khóa Chéo Tiến Trình Khác? | Tuyến Thay Thế / Ghi Chú Bảo Toàn |
|---|---|---|---|---|
| **1. Khởi Đầu & Tổng Hợp (`Ch. 1–7`)** | `Exploration` + `Collection` | **Tùy chọn** *(riêng `16 Mắt Ender` là tuyến mở The End)* | **KHÔNG** *(khảo cổ/đĩa nhạc không khóa Boss)* | 12/16 Mắt Ender cho phép chọn linh hoạt nguồn rương, giao dịch, enchant hoặc săn Boss |
| **2. Trang Bị & Chiến Đấu (`Ch. 8–10`)** | `Combat` + `Collection` | **Tùy chọn theo tiến độ săn Boss** | **KHÔNG** *(không đòi Lifestyle mới được săn Boss)* | Hỗ trợ nhiều build (V2 Sidegrade, Pháp Khí, Khiên, Curios, Stellarity, Tộc Hệ) |
| **3. Trang Trí & Nội Thất (`Ch. 11`)** | `Lifestyle` + `Collection` | **Hoàn toàn tùy chọn** | **KHÔNG** | Giá trị xây dựng & trưng bày cá nhân |
| **4. Nông Nghiệp, Ẩm Thực & Câu Cá (`Ch. 12–31`)** | `Lifestyle` + `Collection` | **Hoàn toàn tùy chọn** *(200+ món Crop & Kettle · 40 món SOL · 28 Cá)* | **KHÔNG** *(không khóa Boss, Stronghold hay Tộc Hệ)* | Giữ nguyên 100% **Crop & Kettle v1.4**, **Stellarity Void Fishing** & phạm vi 40 món SOL |
| **5. Chiều Không Gian & Trùm Cuối (`Ch. 32`)** | `Combat` + `Exploration` | **Chính tuyến Combat / End Game** | **KHÔNG** *(chỉ cần chuẩn bị trang bị, không đòi Lifestyle/Tộc cố định)* | Mọi Tộc/Nguyên Tố và mọi phong cách trang bị đều tham gia được Boss |
