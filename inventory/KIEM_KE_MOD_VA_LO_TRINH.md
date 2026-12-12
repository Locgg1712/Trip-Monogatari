# KIỂM KÊ MOD & LỘ TRÌNH CHUYỂN ĐỔI — TRIP MONOGATARI (PAPER 26.3)

> **[Lưu ý đối chiếu `STATUS.md`](../STATUS.md):** Đây là **tài liệu kiểm kê ban đầu** ở giai đoạn phân tích modpack gốc. Các quyết định sản xuất hiện tại đã được cập nhật trong `STATUS.md`: **bỏ Oraxen** (chạy 100% Datapack + Unified RP Zero-Shader), **bỏ cộng Tim SOL** (chỉ thưởng EXP), và **bỏ Shader hoàn toàn**.

> **Nguồn kiểm kê:** `mod-source/` (`Trip Monogatari - Primeval` gốc 1.20.1 Forge: **166 mod nội dung chính** + **41 mod tùy chọn** + **98 mod client/thư viện** + **32 chương FTB Quests** + **12 datapack & 12 resourcepack tích hợp**).
> **Đích triển khai:** **Paper 26.3 (Java 25 LTS)** cho người chơi vào bằng **client vanilla sạch (không cần cài mod)**.
> **Tài liệu liên quan:** [`HUONG_DAN_CHUYEN_MOD_TONG_QUAT.md`](../specs/HUONG_DAN_CHUYEN_MOD_TONG_QUAT.md) · [`CONG_CU_VA_HA_TANG.md`](../CONG_CU_VA_HA_TANG.md)

---

## 1. Kiến trúc phiên bản (ĐÃ CHỐT: CHỈ CHẠY PAPER 26.3)

- **Server lõi duy nhất:** **Paper 26.3** (Java 25 LTS) — chỉ hỗ trợ client **MC 26.3** để Resource Pack, model 3D, item component và datapack 26.3 chạy sạch tuyệt đối (không cần ViaBackwards, không lo vỡ item model giữa các bản cũ).
- Khớp sẵn với toàn bộ 8 plugin nền tảng trong [`server-plugins/`](../server-plugins/) (`Oraxen 1.221.0`, `MythicMobs 5.14.0`, `VaultUnlocked`, `EssentialsX`, `PlaceholderAPI`, `Multiverse-Core`, `Chunky`, `SkinsRestorer`).
- **Lưu ý Shader MC 26.3 (Vulkan/SPIR-V):** Luôn loại bỏ core shader OpenGL cũ (`*.vsh`, `*.fsh`, `*.glsl`) khỏi Resource Pack (cấu hình `excluded-file-extensions` & `pack.import.exclude: ['**/shaders/**']` trong Oraxen) để client 26.3 tải pack sạch 100%.

---

## 2. Phân loại toàn bộ 207 Mod (166 chính + 41 tùy chọn)

> **Quy tắc chung:**
> - **Tận dụng sẵn có trên mạng trước:** Ưu tiên tải Datapack chuẩn MC 26.3 (Modrinth/Planet Minecraft/Smithed) và Model 3D/Resource Pack hợp lý trên mạng trước khi tự làm lại.
> - **Boss qua Cổng duyệt Model (Mục 6.1):** Dựng/tải 1 prototype model boss trên Datapack để duyệt trước; **đạt → Datapack**, **không đạt → Plugin (`MythicMobs` + `BetterModel` miễn phí / `ModelEngine`)**.

### Nhóm A — Thế giới, Địa hình & Công trình (`维度` + Worldgen)
*Các mod nguồn:* `WWOO`, `Biomes O' Plenty`, `ReTerraForged`, `Better Nether`, `Better End`, `Deeper Oceans`, `Difficult Caves`, `Subsurface`, `YUNG's` (8 mod công trình), `IDAS`, `Dungeons & Taverns` (Ancient City, Pillager Outpost), `Towns & Towers`, `SkyVillages`, `Wabi-Sabi Structures`, `Hopo Better Ruined Portals`, `Realm RPG: Fallen Adventurers`, `Gravestone Dungeons`, `Missing Wilds`, `Better Trees`, `Oh The Trees You'll Grow`, `CoralUp`, `Verdant Vibes`, `TaxVillageArchitect`; *(Tùy chọn)* `Oh The Biomes We've Gone`, `Expanded Ecosphere`, `Alex's Caves`, `Horror Element`.

| Mục tiêu tái hiện | Cách làm tối ưu trên Paper 26.3 | Tận dụng sẵn trên mạng? | Ưu tiên |
|---|---|---|---|
| Địa hình & Biome Overworld | Chọn **DUY NHẤT 1 gói Datapack Overworld** (tránh xung đột phẳng map): `WWOO` hoặc `Terralith` bản 26.3 | **Có sẵn trên Modrinth** | **P1** |
| Nether & The End mở rộng | Datapack `Incendium` (Nether) + `Stellarity` hoặc `Nullscape` (The End) bản 26.3 | **Có sẵn trên Modrinth** | **P1** |
| Hệ thống Công trình & Hầm ngục | Bộ Datapack sạch xung đột 26.3: `Dungeons and Taverns` (+ Overhauls), `Towns and Towers`, `Hopo Better Ruined Portals`, `Wabi-Sabi Structures`, `Structory Towers` + nâng cấp các datapack thuần vanilla trong `global_packs/required_data/` (`better-end-city-vanilla`, `No More Patrols`, `raid_illusioners`) | **Có sẵn trên Modrinth** | **P1** |
| Hang động đặc biệt kiểu `Alex's Caves` *(tùy chọn)* | Giản lược thành các khu vực/hang hầm ngục đặc thù + mob/boss (không tái hiện đầy đủ block/cơ chế vật lý nam châm/hạt nhân của mod gốc) | Một phần datapack + MythicMobs/Plugin | **P2** |

---

### Nhóm B — Nông nghiệp, Ẩm thực, Pha chế & Câu cá (`农业` — 20/32 chương FTB Quests)
*Đây là mảng nội dung lớn nhất của Trip Monogatari.*
*Các mod nguồn:* `Farmer's Delight` + 10 addon (`Fruits`, `Miners`, `My Nether's`, `End's`, `Ender's`, `Quark`, `Alex's`, `Aquaculture`, `Unusual`, `Casualness Delight`, `Large Meals`, `Vanilla Cookbook`), chuỗi `Let's Do` (`Farm & Charm`, `Vinery`, `Nether Vinery`, `Bakery`, `Candlelight`, `Meadow`, `Beachparty`), `Drink Beer Refill`, `Aquaculture 2`, `Nether Depths Upgrade`, `Fishing Overhaul`, `SOL: Carrot`, `Hunger System Change`.

| Mục tiêu tái hiện | Cách làm tối ưu trên Paper 26.3 | Tận dụng sẵn trên mạng? | Ưu tiên |
|---|---|---|---|
| Cây trồng 3D + Trạm bếp 3D + Nấu ăn đa dạng | Dùng sẵn Datapack + RP **`Crop & Kettle`** (native MC 26.3, có sẵn 200+ món ăn & trạm bếp) kết hợp asset `crops-3d` / `REVIVED_Farmer's Delight_crops_3D` trong `global_packs/required_resources/` | **Có sẵn trên Modrinth (`Crop & Kettle`)** | **P1** |
| Mở rộng món đặc sản (Nether/End/Biển/Đồ uống không cồn hoặc pha chế kiểu `Let's Do`/`Vinery`) | Bổ sung món đặc trưng qua **Oraxen + Plugin/Datapack** (tránh trùng lặp với `Crop & Kettle`) | Tham khảo texture từ `mod-source/` & RP sẵn có | **P2** |
| Câu cá mở rộng (`Aquaculture 2` + câu dung nham `Nether Depths Upgrade`) | Loot table Datapack (theo biome/nước) + Cần câu/Mồi/Cá 3D bằng **Oraxen + Plugin Java** (hỗ trợ câu dung nham Nether) | Tải sẵn texture/model cá sạch hoặc trích xuất hợp lệ | **P1** |
| Ăn đa dạng tăng tim (`SOL: Carrot`) & Giảm hồi đói khi ăn trùng (`Hunger System Change`) | **Datapack (scoreboard/advancement)** hoặc **Plugin Java** (nhẹ, lưu SQLite) | Tìm Datapack sẵn có trên Modrinth trước | **P1** |

---

### Nhóm C — Sinh tồn cốt lõi, Tiến trình & Tiện ích (`初始综合` — 7 chương FTB Quests)
*Các mod nguồn:* `End Remastered`, `ColdSweat`, `ThirstWasTaken`, `SereneSeasons`, `Waystones`, `Traveler's Backpack`, `Corpse`, `TreeChop`, `FastLeafDecay`, `UniversalBoneMeal`, `AntiBoneMeal`, `TrampleNoMore`, `EasierSleeping`, `Random Sleeping Ratio`, `XP Tome`, `Clumps`, `EasyAnvils`, `EasyMagic`, `No Villager Cure Discount`, `Village Nullifier`, `ArmorCurve`, `Iron Ender Chests`, `Ageing Spawners`, `Nature's Compass`, `Archeological`, `Ancient Tools`, `Spelunkery`, `Spelunkers Charm`, `Immersive Aircraft`, `Aleki's Nifty Ships`, `AstikorCarts`.

| Mục tiêu tái hiện | Cách làm tối ưu trên Paper 26.3 | Tận dụng sẵn trên mạng? | Ưu tiên |
|---|---|---|---|
| **12 Mắt Ender đặc biệt (`End Remastered`)** — khóa mắt Ender vanilla, phải sưu tầm mắt từ công trình/boss để mở End | **Datapack + Oraxen + Plugin Java** (chặn mắt vanilla kích hoạt cổng hoặc đổi công thức, phân bổ 12 mắt vào loot công trình/boss) | Kiểm tra Datapack tương đương trên Modrinth | **P1** |
| **Nhiệt độ (`ColdSweat`) + Khát nước (`Thirst`) + 4 Mùa (`SereneSeasons`)** | Tìm **Plugin/Datapack sẵn cho 26.3** hoặc viết module gọn trong **Plugin Java** (hiển thị ActionBar/HUD gọn, không spam packet) | Tra `RealisticSeasons` / Datapack Thirst-Temp 26.3 | **P1–P2** |
| **Tiện ích sinh tồn (`Waystones`, `Traveler's Backpack`, `Corpse`, `TreeChop`, `FastLeafDecay`, `XP Tome`, `EasierSleeping`, `ArmorCurve`, `No Villager Cure Discount`)** | Nhóm QoL nhẹ (`TreeChop`, `FastLeafDecay`, `EasierSleeping`, `TrampleNoMore`) ưu tiên **Datapack sẵn (Vanilla Tweaks / Modrinth)**; nhóm cần GUI/dữ liệu (`Waystones`, `Backpack`, `Corpse`, `ArmorCurve`) làm bằng **Plugin Java** | **Rất nhiều Datapack sẵn có** | **P1** |
| **Khảo cổ (`Archeological`, `Spelunkery`) & Sưu tầm Đĩa nhạc** | Datapack loot table khảo cổ (`brushable` suspicious sand/gravel) + item/nhạc trong Resource Pack | Có thể tận dụng Datapack khảo cổ trên Modrinth | **P2** |
| **Phương tiện (`Immersive Aircraft`, `Nifty Ships`, `AstikorCarts`)** | **Giản lược mạnh ở P2** (entity cưỡi + model `item_display` / plugin phương tiện nhẹ) — hoặc lược bỏ nếu ảnh hưởng TPS/hitbox | Tìm plugin/datapack xe/thuyền nhẹ nếu cần | **P2 / Giản lược** |

---

### Nhóm D — Trang bị, Vũ khí, Phụ kiện & Chiến đấu (`装备` — 3 chương FTB Quests)
*Các mod nguồn:* `Archers Paradox`, `Shield Expansion`, `Responsive Shields`, `Artifacts`, `Relics`, `Curios`, `More Totems of Undying`, `Better Tridents`, `Scuba Gear`, `Icarus`, `Radiant Gear`, `Elytra Trims`, `Additional Trims`, bộ **6 gói `Vanity`** (`Colossal Weapons`, `Aesthetic Armory`, `Deep Forged`, `Viking`, `Spectral`, `Black Gold`); *(Tùy chọn)* **`Simply Swords`**, **`TaCZ` (súng)**.

| Mục tiêu tái hiện | Cách làm tối ưu trên Paper 26.3 | Tận dụng sẵn trên mạng? | Ưu tiên |
|---|---|---|---|
| **Vũ khí & Khiên 3D (`Vanity`, `Simply Swords`, `Shield Expansion`)** | **Oraxen** (hoặc item component + RP) + kỹ năng chiến đấu bằng **Plugin Java / Datapack** | Tận dụng model 3D sẵn trong `Vanity` / `Simply Swords` hoặc tải thêm model hợp lý | **P1** |
| **Khoang Phụ kiện & Cổ vật (`Curios` + `Artifacts` + `Relics`)** | GUI khoang phụ kiện (**Plugin Java**, có áp trần chỉ số tránh vỡ cân bằng) + item Oraxen + hiệu ứng | Icon/model sạch từ nguồn sẵn hoặc tự tinh chỉnh | **P1** |
| **Mũi tên đặc biệt (`Archers Paradox`), Totem mở rộng, Đồ lặn (`Scuba Gear`), Cánh (`Icarus`)** | Item component/Oraxen + xử lý sự kiện bắn cung/chết/lặn bằng **Plugin Java / Datapack** | Có nhiều Datapack mũi tên/totem mẫu trên Modrinth | **P2** |
| **Súng ống (`TaCZ` — tùy chọn)** | **Giản lược mạnh** (bắn đạn raycast/projectile + cooldown + model 3D bằng Oraxen + Plugin; **không** có ADS ngắm bắn mượt & animation nạp đạn phía client như mod gốc) — cân nhắc giữ ở P2 hoặc bỏ | Tải model súng 3D nhẹ nếu quyết định làm | **P2 / Giản lược** |

---

### Nhóm E — Mob, Boss & Đồng hành (**Qua Cổng duyệt Model Boss 6.1!**)
*Các mod nguồn:* **`Tru.e Ending`** (Ender Dragon overhaul), `Alex's Mobs`, `Creeper Overhaul`, `Enderman Overhaul`, `Illager Additions`, `Better Creeper`, `Bad Dreams`, `Golems Are Friends`, `More Dragon Eggs`, `Slimy Boyos`; *(Tùy chọn)* **`Alex's Caves`** (boss hang động), **`The Undead Revamped`**, **`Monsters & Girls`**, **`Secrets of Mermaids`**, **`More Mob Variants`**, **`Touhou Little Maid`**.

| Mục tiêu tái hiện | Cách làm tối ưu trên Paper 26.3 | Tận dụng sẵn trên mạng? | Ưu tiên |
|---|---|---|---|
| **Rồng Ender nâng cấp (`Tru.e Ending`)** | Dùng **Datapack `Tru.e Ending`** bản 26.3 (hoặc dùng luôn Hắc Long của `Stellarity` — chọn 1 trong 2 để tránh đè nhau!) | **Có sẵn trên Modrinth** | **P1** |
| **Các Boss & Quái Tinh Nhuệ chọn lọc** (`Illager Additions`, `The Undead Revamped`, `Alex's Caves` bosses, `Enderman/Creeper Overhaul`, `Alex's Mobs` nổi bật) | **BẮT BUỘC qua Cổng duyệt Model Boss (Mục 6.1):** dựng/tải sẵn 1 model `.bbmodel` mẫu test trên Datapack (`Blockbench + Animated Java`). **Đạt → Datapack** (`Beet + Bolt + Bookshelf`); **Không đạt → Plugin** (`MythicMobs 5.14.0` + **`BetterModel`** miễn phí hoặc `ModelEngine`) | **Tìm & tải model 3D `.bbmodel` hợp lý trên mạng** rồi tinh chỉnh bằng `bbmodel` MCP / Blockbench | **P1 (Prototype) → P2** |
| **Biến thể mob vanilla (`More Mob Variants`, `Creeper/Enderman Overhaul`)** | Dùng Resource Pack (`FreshAnimations` / `AL's Revamped` có sẵn trong `mod-source/resourcepacks/`) kết hợp Datapack/MythicMobs theo biome | **Đã có sẵn nhiều gói trong `mod-source/resourcepacks/`** | **P2** |
| **Đồng hành (`Touhou Little Maid` — tùy chọn)** | Giản lược thành hệ thống **Pet / Companion** (nhặt đồ, hỗ trợ chiến đấu/hồi máu) bằng Plugin + model 3D | Tải model `.bbmodel` hợp lý nếu dùng nhánh Plugin | **P2 / Giản lược** |

---

### Nhóm F — Trang trí (`装饰`) & Danh sách Mod CẦN LOẠI BỎ (Giới hạn Client Vanilla)

**Trang trí giữ chọn lọc (P2 — không chuyển toàn bộ để tránh tràn giới hạn block/pack nặng):**
- Chọn lọc các bộ nội thất/đồ trang trí đẹp nhất từ `Macaw's`, `Handcrafted`, `Supplementaries`, `Plushie Buddies`, `Straw Statues`, `Chimes`, `Cluttered`, `Fantasy Furniture`, `Yuushya` → làm dạng **Furniture (`item_display`)** qua Oraxen hoặc Datapack (tránh dùng quá nhiều custom block noteblock/stringblock).

**Các mod KHÔNG chuyển được nguyên bản sang Client Vanilla (Khuyến nghị LOẠI):**
| Mod trong `mod-source/` | Lý do không làm được trên Client Vanilla | Phương án xử lý |
|---|---|---|
| `Create` + toàn bộ addon (`create_central_kitchen`, `Steam_Rails`, `create_jetpack`, `create-stuff-additions`, `create_tweaked_controllers`, `create_better_villagers`, `garnished`, `Crystal-Clear`, `interiors`, `sliceanddice`, `prma`) | Cơ chế bánh răng quay, truyền động cơ học & công trình di động chạy sâu ở engine client+server | **Loại** (chỉ có thể giữ vài món ăn từ `garnished`/`central_kitchen` vào nhóm Ẩm thực nếu thích) |
| `Valkyrien Skies` + `Clockwork` *(tùy chọn)* | Vật lý tàu bay/thuyền nguyên khối động học phía engine | **Loại** |
| `Chisels & Bits` *(tùy chọn)* | Đục vi khối 16×16×16 cần renderer client riêng | **Loại** |
| `Chipped` *(tùy chọn)* | Hàng nghìn biến thể block vượt xa giới hạn block custom vanilla/Oraxen | **Loại** |
| `Physics Mod` *(tùy chọn)*, `Do a Barrel Roll` | Hiệu ứng vỡ khối vật lý / xoay camera bay 3D hoàn toàn phía client | **Loại** |
| `Yes Steve Model`, `Armourer's Workshop` *(tùy chọn)* | Đổi khung xương & model người chơi phía client | **Loại** (dùng `SkinsRestorer` + mũ/cánh 3D Oraxen thay thế) |
| `Exposure`, `XercaPaint`, `Immersive Paintings`, `Genshin Instrument`, `YWZJ MIDI` *(tùy chọn)* | GUI vẽ/chụp ảnh/đàn MIDI chuyên biệt phía client | **Loại** (hoặc thay tranh bằng map art nếu cần) |
| `CuteWords` *(tùy chọn)* | Gợi ý chat tiếng Trung | **Loại** |

---

## 3. Hệ thống Nhiệm vụ (Chuyển đổi từ 32 chương FTB Quests gốc)

Trong `mod-source/config/ftbquests/quests/` có **5 nhóm / 32 chương** gốc:
1. **`初始综合` (Khởi Đầu & Tổng Hợp — 7 chương):** Khởi đầu, Sinh tồn, Phương tiện *(giản lược/loại)*, Sưu tầm đĩa, Khảo cổ, **12 Mắt Ender (`End Remastered`)**.
2. **`装备` (Trang Bị — 3 chương):** Bắn cung/Mũi tên, Phụ kiện (`Artifacts`), Cổ vật (`Relics`) → mở rộng thêm nhánh Vũ khí 3D (`Vanity`/`Simply Swords`).
3. **`农业` (Nông Nghiệp, Ẩm Thực & Câu Cá — 20 chương):** Gom gọn từ 20 chương mod lẻ thành **4–6 chương tinh gọn** đồng bộ đúng với `Crop & Kettle` + Câu cá mở rộng (`Aquaculture`/`Nether Depths`) + Đồ uống/Ẩm thực đặc sản.
4. **`装饰` (Trang Trí — 1 chương):** Gắn với bộ Furniture chọn lọc (P2).
5. **`维度` (Thế Giới & Boss — 1 chương):** Mở rộng thành chuỗi tiến trình Overworld → Nether → 12 Mắt Ender → The End (`Tru.e Ending`) + Boss chọn lọc.

> **Một nguồn sự thật duy nhất:** Chốt dùng **1 hệ thống nhiệm vụ duy nhất** (Advancement Datapack nếu thiên vanilla, hoặc GUI Sổ Tay trong Plugin Java nếu muốn giao diện giống FTB Quests có nhận thưởng & cây phụ thuộc).

---

## 4. Kế hoạch triển khai ngay (Bước tiếp theo)

1. **Bước 1 — Chốt gói Datapack có sẵn MC 26.3 (P1 Worldgen + Ẩm thực):**
   - Chọn **1** gói Overworld (`WWOO` hay `Terralith`), **1** gói Nether (`Incendium`), **1** gói End (`Stellarity` hay `Nullscape` + `Tru.e Ending`), bộ công trình (`Dungeons & Taverns` + `Towns & Towers` + `Hopo Better Ruined Portals` + `Wabi-Sabi`) và **`Crop & Kettle`** cho Nông nghiệp/Ẩm thực.
2. **Bước 2 — Chạy "Cổng duyệt Model Boss" (Mục 6.1) NGAY TRƯỚC KHI CODE BOSS:**
   - Chọn **1 con Boss mẫu** tiêu biểu của Trip Monogatari → dùng `bbmodel` MCP / Blockbench + tải/dựng model `.bbmodel` mẫu → xuất thử Datapack (`Animated Java`) cho bạn vào test thực tế trên client 26.3.
   - Bạn chốt **Đạt → Datapack** hay **Không đạt → Plugin (`MythicMobs` + `BetterModel`)**.
3. **Bước 3 — Dựng khung dự án P1 sạch:**
   - Khởi tạo `datapack/` (Beet + Bolt + Mecha), `resourcepack/`, `plugin-config/`, `plugin-source/` (JDK 25 / Paper 26.3), `tests/validate.py`.
   - Làm xong & nghiệm thu toàn bộ **P1** trên Paper 26.3 sạch → sau đó mới mở thêm `ViaVersion + ViaBackwards` (nếu cần nhiều phiên bản) và triển khai **P2**.
