# DANH SÁCH TOÀN BỘ BOSS / MINI-BOSS & KẾT QUẢ TÌM MODEL SẴN TRÊN MẠNG

> **Dự án:** Trip Monogatari (Paper **26.3** — Client Vanilla 100%)  
> **Mục tiêu:** Liệt kê **100% Boss, Mini-Boss và Quái tinh anh** có trong `mod-source/` (cả gói chính lẫn `optional-mods/`), kiểm tra xem **model nào đã có sẵn trong JAR**, **model nào tìm được sẵn trên mạng (miễn phí / trả phí)**, rồi mới chốt con nào cần dựng riêng!

> [!IMPORTANT]
> **Xác nhận hạ tầng Paper 26.3:** Plugin **[BetterModel](https://modrinth.com/plugin/bettermodel)** (miễn phí, mã nguồn mở MIT) đã hỗ trợ chính thức **Paper 26.1 – 26.3** + **MythicMobs** và đọc trực tiếp file `.bbmodel` (tương tự ModelEngine nhưng miễn phí và rất nhẹ). Ngoài ra, **ModelEngine** vẫn là chuẩn chung của đa số gói model thương mại trên MCModels / BuiltByBit / MythicCraft.

---

## PHẦN 1 — DANH SÁCH ĐẦY ĐỦ TẤT CẢ BOSS & MINI-BOSS TRONG `mod-source/`

### Nhóm A — Boss Vanilla được nâng cấp (Gói chính)

| # | Tên Boss | Mod / Nguồn trong `mod-source/` | Khu vực | Trạng thái model / logic hiện có |
|---|---|---|---|---|
| 1 | **Ender Dragon (Overhaul)** | `[更好的末影龙]tru.e-ending-v1.1.0c.jar` + `Boss Music Mod` | The End | **Có sẵn Datapack** ([True Ending trên Modrinth](https://modrinth.com/datapack/true-ending)) dùng model Ender Dragon vanilla + pha bắn laser, shockwave, ultra fireball, nhạc boss |
| 2 | **Wither (Overhaul)** | `Boss Music Mod` + FTB Quests | Overworld / Nether | Model Vanilla + nhạc boss (có thể nâng cấp AI bằng MythicMobs) |
| 3 | **Warden (Overhaul)** | `dungeons-and-taverns-ancient-city-overhaul` + FTB Quests | Deep Dark | Model Vanilla (hoặc nâng cấp/thêm Boss phụ Deep Dark như *Sculk Goliath*) |

---

### Nhóm B — Gravestone Dungeons (Gói chính — `global_packs/required_data/`)

> Datapack `Gravestone Dungeons v1.4.1 by ZaccMaster .zip` đang bật mặc định trong bản chính và đã có phiên bản 1.21.x trên [Modrinth](https://modrinth.com/datapack/gravestone-dungeons). Trong bản gốc, 4 Boss và 2 Mini-Boss dùng mob vanilla mặc giáp/vũ khí + skill lệnh — **rất thích hợp thay bằng model 3D RPG xịn từ trên mạng!**

| # | Tên Boss / Mini-Boss | Cấp | Hình gốc trong Datapack | Chủ đề / Phong cách |
|---|---|---|---|---|
| 4 | **Blazing Devil** | Boss | Quỷ lửa (gọi Piglin, sóng lửa, sét, đạn lửa) | Demon / Infernal / Nether |
| 5 | **Grimgar the Ferocious Bugbear** | Boss (300 HP) | Evoker / Quái thú hung tợn (gọi Skeleton, Silverfish, nguyền rủa) | Bugbear / Ogre / Minotaur Dungeon |
| 6 | **The Blighted Marrow** | Boss (500 HP) | Wither Skeleton dịch bệnh xương (màu xanh độc) | Undead / Skeleton Lord / Lich |
| 7 | **Morbex the Feared One** | Boss (300 HP) | Illusioner / Pháp sư hắc ám đỏ thẫm | Necromancer / Dark Mage / Vampire Lord |
| 8 | **Boss Witch (3 Chị Em: Kaidaia, Malificaia, Sylvanaia)** | Mini-Boss | Witch ném độc, phi tiêu, triệu hồi nhện/phantom | Dark Witch / Coven Leader |
| 9 | **Fair Challenger (Hradgar the Barbarian & Kỵ sĩ Xương)** | Mini-Boss | Vindicator / Kỵ sĩ ngựa xương đấu tay đôi | Fallen Knight / Barbarian Duelist |

---

### Nhóm C — Alex's Mobs (Gói chính — `mods-content/alexsmobs-1.22.9.jar`)

> Model trong JAR viết bằng code Java (`AdvancedEntityModel`), **không có `.geo.json`**, nên cần dùng model dựng lại (`.bbmodel`) hoặc tìm model thay thế trên mạng.

| # | Tên Mob | Cấp | Khu vực | Ngoại hình đặc trưng |
|---|---|---|---|---|
| 10 | **Void Worm** | **Boss chính** | The End | Giun hư vô 5 đốt giáp tím-đen, mỏ xương, 2 càng kìm, vây lưng pha lê phát sáng *(đã có bản v2 `.bbmodel`)* |
| 11 | **Warped Mosco** | **Boss chính** | Nether (Warped/Crimson) | Muỗi đột biến cơ bắp khổng lồ màu xanh lam, vòi chích dài, 2 túi ngực phát sáng đỏ *(đã có bản v2 `.bbmodel`)* |
| 12 | **Farseer** | Mini-Boss / Elite | World Border / End | Sinh vật siêu linh lơ lửng 4 cánh tay, mắt xoáy tím |
| 13 | **Bone Serpent** | Elite lớn | Nether (Biển dung nham) | Rắn xương khổng lồ bơi trong dung nham |
| 14 | **Laviathan** | Quái khổng lồ | Nether (Biển dung nham) | Rùa/quái thú dung nham khổng lồ giáp đá đen |
| 15 | **Murmur** | Elite hang sâu | Overworld (Hang sâu) | Thân không đầu cổ kéo dài ngoằng tấn công từ trần hang |
| 16 | **Giant Squid & Cachalot Whale** | Quái khổng lồ | Đại dương sâu | Mực khổng lồ & cá nhà táng trắng/xám |
| 17 | **Mimicube** | Elite | End City | Khối slime sao chép vũ khí/giáp người chơi |

---

### Nhóm D — Illager Additions (Gói chính — `mods-content/illager_additions-1.20.1-0.1.0-beta.jar`)

> [!TIP]
> **TIN RẤT TỐT:** Toàn bộ Boss & Elite của mod này **ĐÃ CÓ SẴN `.geo.json` + `.animation.json` + `.png` ngay trong file JAR**! Có thể chuyển trực tiếp sang `.bbmodel` giữ nguyên 100% tạo hình & animation gốc (miễn phí 100%), hoặc thay bằng model Samurai/Golem RPG xịn hơn từ marketplace nếu muốn.

| # | Tên Boss / Elite | Cấp | File gốc có sẵn trong `illager_additions` JAR |
|---|---|---|---|
| 18 | **Shogun** | **Raid Boss** | `shogun.geo.json` + `shogun.animation.json` + `shogun_armor.geo.json` |
| 19 | **Redstone Golem** | **Boss / Mini-Boss** | `redstone_golem.geo.json` + `redstone_golem.animation.json` |
| 20 | **Mega Knight** | **Boss / Mini-Boss** | `mega_knight.geo.json` + `mega_knight.animation.json` + `mega_knight_armor.geo.json` |
| 21 | **Void Conjurer** | Mini-Boss | `void_conjurer_armor.geo.json` + `void_conjurer.animation.json` + `void_beam.geo.json` |
| 22 | **Master Samurai & Samurai** | Elite | `samurai.geo.json` + `master_samurai.animation.json` + `samurai.animation.json` |
| 23 | **Royal Guard & Spearman** | Elite | `royal_guard.geo.json`, `spearman.geo.json`, `royal_guard.animation.json` |
| 24 | **Blastioner, Enchanter, Cowboy, Beamloger** | Elite Raid | Đều có `.geo.json` + `.animation.json` đầy đủ trong JAR |
| 25 | **Raid Illusioner** | Elite Raid | `global_packs/required_data/raid_illusioners-1.0.0.zip` (Vanilla Illusioner) |

---

### Nhóm E — Alex's Caves (Gói mở rộng — `optional-mods/群系结构-类型/alexscaves-1.1.5.jar`)

> Model gốc viết bằng Java code (không có `.geo.json`). Đây là 4 Boss hang động đặc sắc nhất của gói mở rộng.

| # | Tên Mob | Cấp | Hang động / Biome | Ngoại hình đặc trưng |
|---|---|---|---|---|
| 26 | **The Forsaken** | **Boss chính** | Forlorn Hollows | Quái dơi bóng tối gù lưng, khung xương sườn lộ, cánh dơi lớn, mắt đỏ *(đã có bản v2 `.bbmodel`)* |
| 27 | **Tremorzilla** | **Boss chính** | Toxic Caves | Kaiju Godzilla phóng xạ, hàng gai lưng phát sáng xanh neon, phun tia hạt nhân *(đã có bản v2 `.bbmodel`)* |
| 28 | **Hullbreaker** | **Boss chính** | Abyssal Chasm | Cá cần câu vực sâu bọc giáp sọ xương, đèn dụ phát sáng, hàm răng nanh *(đã có bản v2 `.bbmodel`)* |
| 29 | **Luxtructosaurus** | **Boss chính** | Primordial Caves | Khủng long cổ dài bộ xương núi lửa, khoang sườn chứa lõi dung nham *(đã có bản v2 `.bbmodel`)* |
| 30 | **Magnetron** | **Mini-Boss** | Magnetic Caves | Golem từ trường khổng lồ tự ghép thân từ khối sắt nam châm |
| 31 | **Deep One Knight & Deep One Mage** | Elite | Abyssal Chasm | Chiến binh & pháp sư người cá vực sâu cầm đinh ba / gậy phép |
| 32 | **Tremorsaurus & Atlatitan** | Quái khổng lồ | Primordial Caves | Khủng long T-Rex & khủng long cổ dài tiền sử |
| 33 | **Brainiac & Nucleeper** | Elite | Toxic Caves | Đột biến phóng xạ vác thùng chất thải & Creeper hạt nhân |

---

### Nhóm F — The Undead Revamped (Gói mở rộng — `optional-mods/生物-类型/THEUNDEADREVAMPED_1.3b_1.20.1.jar`)

> [!TIP]
> **TIN RẤT TỐT:** Toàn bộ 31 sinh vật & boss của mod này **ĐÃ CÓ SẴN `.geo.json` + `.animation.json` + `.png` trong JAR** (chuyển sang `.bbmodel` rất nhanh)!

| # | Tên Boss / Elite | Cấp | File gốc có sẵn trong JAR |
|---|---|---|---|
| 34 | **The Immortal** | **Boss chính** | `immortal.geo.json` + `immortal.animation.json` (có cả phòng boss `bossroom.nbt`) |
| 35 | **The Royal** | **Boss / Mini-Boss** | Có texture `royalglows.png`, âm thanh riêng + `bigbossroom.nbt` |
| 36 | **Clogger / The Dungeon / The Plague / The Horrors / The Moonflower / The Heavy / Necroth** | Mini-Boss & Elite | Đều có sẵn `clogger.geo.json`, `thedugeon.geo.json`, `the_plague.geo.json`, `horror.geo.json`, `moonflower.geo.json`... |

---

### Nhóm G — Mini-Boss & Quái tinh anh rải rác từ các mod khác

| # | Tên Mob | Mod nguồn | Gói | Trạng thái model gốc |
|---|---|---|---|---|
| 37 | **Mimic** | `artifacts-forge-9.5.13.jar` | Chính | Quái rương bẫy dưới hang (dễ dựng `.bbmodel` hoặc dùng model Mimic miễn phí) |
| 38 | **Naga** | `better-nether-9.0.10.jar` | Chính | Rắn phép đền Nether (Java model) |
| 39 | **Shadow Walker** | `better-end-4.0.11.jar` | Chính | Quái bóng tối rừng Shadow Forest |
| 40 | **Forgotten & Wraith** | `Quark-4.0-460.jar` | Chính | Bộ xương cổ đại hang sâu & hồn ma Soul Sand Valley |
| 41 | **Pumpkin Warden** | `Oh-The-Biomes-Weve-Gone` | Mở rộng | **Có sẵn `pumpkinwarden.geo.json` trong JAR!** |
| 42 | **Depth Slasher** | `MG_Secrets_of_mermaids` | Mở rộng | **Có sẵn `depthslasher.geo.json` trong JAR!** |
| 43 | **Biome Endermen (18 loại) & Creepers (15 loại)** | `endermanoverhaul` + `creeperoverhaul` | Chính | **Có sẵn 50 `.geo.json` + 20 `.animation.json` trong JAR!** |

---

## PHẦN 2 — KẾT QUẢ TÌM KIẾM MODEL SẴN TRÊN MẠNG (ĐỐI CHIẾU 1-ĐỐI-1)

### 2.1. Các nguồn tìm kiếm đã kiểm tra & Lưu ý quan trọng

| Nền tảng | Loại tài nguyên | Lưu ý thực tế vừa xác minh |
|---|---|---|
| **[MCModels](https://mcmodels.net/products)** | Boss Packs, Mobs, VFX (ModelEngine + MythicMobs) | Chợ Boss RPG chất lượng cao nhất; đa số **trả phí**, thỉnh thoảng có mẫu miễn phí khuyến mãi. Phần lớn gói trả phí chỉ kèm file đóng gói cho ModelEngine, không mở file `.bbmodel` gốc. |
| **[BuiltByBit](https://builtbybit.com/resources/)** | Minecraft Models, Mob/Boss Packs, Config MythicMobs | Có bộ lọc **Free** lẫn **Paid** (mục *Minecraft Models* + tag `ModelEngine` / `MythicMobs`). Rất nhiều Boss lẻ giá mềm hoặc miễn phí từ cộng đồng. |
| **[MythicCraft](https://mythiccraft.io/)** | Mythic Packs, ModelEngine Models | Trang chủ của MythicMobs — có mục tải **Free** (mob mẫu, mini-boss cộng đồng) kèm sẵn file `.yml` MythicMobs. |
| **[Phaven Studio](https://phavenstudio.com/)** | Boss nhiều phase (Kharzûl, Baron Gorgemore...) | Chuyên Boss RPG đa phase chất lượng cao cho ModelEngine + MythicMobs (trả phí). |
| **[Modrinth](https://modrinth.com/)** | Plugin **BetterModel**, Datapack Boss (`True Ending`, `Stellarity`, `Gravestone Dungeons`) | **Miễn phí 100%**, nguồn tốt nhất cho Datapack Boss & Plugin BetterModel 26.3. |
| **[SpigotMC](https://www.spigotmc.org/resources/) / [Sketchfab](https://sketchfab.com/) / [itch.io](https://itch.io/game-assets/tag-bbmodel) / GitHub** | File **`.bbmodel` gốc miễn phí** | Nguồn tốt nhất nếu muốn tải **`.bbmodel` miễn phí chỉnh sửa được** để bỏ thẳng vào **BetterModel** hoặc **Animated Java** (cần kiểm tra license từng tác giả). |
| *Lưu ý về `nerysia.com`* | *(Đã kiểm tra lại)* | Tên miền `nerysia.com` hiện là agency thiết kế web Pháp (còn `nerysia.fr` là server Cobblemon). Các mẫu rồng như *Angel Dragon* / *Elemental Dragons* thực tế nên tìm trực tiếp trên **MythicCraft**, **MCModels** và **BuiltByBit**. |

---

### 2.2. Bảng đối chiếu Model có sẵn trên mạng cho từng nhóm Boss của Modpack

| Khu vực / Modpack | Boss cần trong Trip Monogatari | Model sẵn tìm thấy trên mạng (đã xác minh tồn tại) | Nền tảng | Chi phí | Hỗ trợ Plugin |
|---|---|---|---|---|---|
| **The End / Void** | **Void Worm** *(Alex's Mobs)* · Boss mở rộng End | **Umbraeus – The Void Hydra** *(Peach Tree / TacticalKing)* — 15+ anim, black hole VFX | MCModels, BuiltByBit | Trả phí | ModelEngine + MythicMobs |
| **The End / Void** | **Void Worm** / Boss rồng vũ trụ | **Solvanyx, The Comet Wyrm** *(NightBeam Studio — Champions of the Rift Vol. 1)* — dáng rắn/giun vũ trụ cực hợp thay thế Void Worm! | MCModels / BuiltByBit | Trả phí | ModelEngine + MythicMobs |
| **The End / Void** | **Ender Dragon Overhaul** | **True Ending** hoặc **Stellarity** *(Datapack)* | [Modrinth (True Ending)](https://modrinth.com/datapack/true-ending) · [Stellarity](https://modrinth.com/datapack/stellarity) | **Miễn phí** | Datapack Vanilla (Paper 26.3) |
| **Nether / Demon** | **Blazing Devil** *(Gravestone Dungeons)* | **Demons (Svarg the Ash Eater)** & **Archdemon** *(Necron)* · **Demon Knight** *(ModelFoundry)* · **Abyssal Sanctum Vol. 3** *(KaizerMarket)* | MCModels, BuiltByBit | Trả phí | ModelEngine + MythicMobs |
| **Nether / Titan** | **Warped Mosco** / Boss Titan Nether | **Kharzûl, the Ash Titan** *(Phaven Studio)* · **Piglin Warlord** *(BuiltByBit)* | Phaven Studio, BuiltByBit | Trả phí | ModelEngine + MythicMobs |
| **Cave / Deep Dark** | **The Forsaken** *(Alex's Caves)* · **Warden Overhaul** | **Sculk Goliath** *(HypactC)* — Boss hang sâu Deep Dark đa phase | BuiltByBit | Trả phí | ModelEngine + MythicMobs |
| **Cave / Prehistoric / Kaiju** | **Tremorzilla**, **Luxtructosaurus** *(Alex's Caves)* | **Rex Dunarum** / các gói Dinosaur & Dragon *(BuiltByBit / MythicCraft)* — *lưu ý: không có sẵn mẫu giống 100% Tremorzilla/Luxtructosaurus, nên bản `.bbmodel` v2 tự dựng rất có giá trị* | BuiltByBit, MythicCraft, Sketchfab | Trả phí / Free `.bbmodel` lẻ | ModelEngine / BetterModel |
| **Abyss / Sea** | **Hullbreaker** *(Alex's Caves)* · Boss Đại dương | **Leviathan – The Colossal of the Sea** · **Deep Sea Ice Leviathan** *(Gibberishs)* · **Drowned Captain** *(Harmony Studios)* | MCModels, BuiltByBit | Trả phí | ModelEngine + MythicMobs |
| **Dungeon / Undead / Lich** | **The Blighted Marrow**, **Morbex** *(Gravestone Dungeons)* · **The Immortal** *(Undead Revamped)* | **The Necromancer / Necromancer Dungeon** · **The Skeleton Colossus** *(Endesman)* · **Hollow King** *(Boss Dungeon Vol. 4)* | MCModels, BuiltByBit, MythicCraft | Trả phí | ModelEngine + MythicMobs |
| **Dungeon / Brute / Beast** | **Grimgar the Ferocious Bugbear** *(Gravestone Dungeons)* | **Minotaur Mini Boss** *(Wardenful Studio — 5 skill sẵn)* · **Baron Gorgemore, the Glutton Lord** *(Phaven Studio)* | MCModels, Phaven Studio | Trả phí | ModelEngine + MythicMobs |
| **Dungeon / Knight** | **Fair Challenger** *(Gravestone Dungeons)* · **Mega Knight** *(Illager Additions)* | **Crow Knight** *(Raven Knights Boss Pack)* · **Fallen King** *(có bản Free trên BuiltByBit!)* | MCModels, BuiltByBit | **Có bản Free** (Fallen King) / Trả phí | ModelEngine / BetterModel + MythicMobs |
| **Illager / Samurai / Golem** | **Shogun**, **Redstone Golem**, **Master Samurai** *(Illager Additions)* | **Redstone Golem [EPIC DUNGEON]** *(Charys Creative)* · **Ascended Shogun** *(Noobio)* · **SAMURAI** *(KoLord)* · **Samurai Demon / Raijin Samurai** *(BuiltByBit)* | MCModels, MythicCraft, BuiltByBit | Trả phí *(hoặc dùng **miễn phí 100%** từ `.geo.json` trong JAR!)* | ModelEngine + MythicMobs |

---

## PHẦN 3 — CHIẾN LƯỢC PHÂN NHÓM 4 NGUỒN (TỐI ƯU CÔNG SỨC & NGÂN SÁCH)

Thay vì dựng tay tất cả 40+ con hoặc mua tất cả, ta nên chia **4 nhóm xử lý rõ ràng**:

| Chiến lược | Áp dụng cho những Boss nào? | Chi phí | Ưu điểm |
|---|---|---|---|
| **1. Dùng lại Datapack gốc (0 cần model mới)** | `Ender Dragon (Tru.e Ending)`, khung dungeon của `Gravestone Dungeons` | **0 đ** | Có sẵn 100% logic + nâng cấp nhẹ lên pack format 26.3 là chạy |
| **2. Chuyển trực tiếp `.geo.json` + `.animation.json` CÓ SẴN trong `mod-source/` sang `.bbmodel`** | Toàn bộ **Illager Additions** (`Shogun`, `Redstone Golem`, `Mega Knight`, `Void Conjurer`, `Samurai`...), toàn bộ **The Undead Revamped** (`The Immortal`, `The Royal`, `Clogger`...), `Pumpkin Warden`, `Enderman/Creeper Overhaul` | **0 đ** | **Giữ nguyên 100% dáng đẹp & animation chuẩn của mod gốc**, chạy thẳng trên **BetterModel** (miễn phí)! *(Lưu ý: dùng cho server riêng phi thương mại)* |
| **3. Tải Miễn phí / Mua sẵn trên Marketplace** *(nếu bạn muốn đầu tư hoặc chọn mẫu Free)* | Các Boss của **Gravestone Dungeons** (`Blazing Devil`, `Grimgar`, `Blighted Marrow`, `Morbex`, `Fair Challenger`, `Boss Witch`) vì bản gốc chỉ là mob vanilla! Hoặc thay `Void Worm` bằng `Solvanyx`, thêm `Sculk Goliath`, `Leviathan`... | **0 đ (Free)** hoặc tùy ngân sách mua pack | Ngoại hình RPG/Dark Fantasy đỉnh cao + có sẵn config MythicMobs & VFX |
| **4. Giữ bản tự dựng `.bbmodel` v2 (chỉ làm riêng những con không có sẵn trên mạng)** | 6 Boss đặc trưng **Alex's Mobs & Alex's Caves** (`Void Worm`, `Warped Mosco`, `Forsaken`, `Tremorzilla`, `Hullbreaker`, `Luxtructosaurus`) + `Magnetron`, `Mimic`, `Farseer` | **0 đ** | Độc quyền đúng 100% danh sách modpack, đã kiểm định 0 lỗi khớp/animation, nạp thẳng vào **BetterModel** hoặc **Animated Java** |

---

## PHẦN 4 — CHECKLIST TRƯỚC KHI CHỐT TỪNG MODEL (TỪ YÊU CẦU CỦA BẠN)

Khi bạn chọn tải miễn phí hoặc mua bất kỳ model nào trên mạng, nhớ kiểm tra đủ 6 mục này trước khi chốt:
- [ ] Có file `.bbmodel` gốc (bắt buộc nếu dùng **BetterModel** miễn phí hoặc **Animated Java**) hay file đóng gói cho **ModelEngine R4**.
- [ ] Có đủ animation cơ bản: `idle`, `walk`, `attack`, `death` (và skill phase nếu là Boss chính).
- [ ] Có kèm file cấu hình **MythicMobs** (`.yml`) + âm thanh/VFX hay chỉ có model thô.
- [ ] Kiểm tra bản **MythicMobs Free 5.14.0** có chạy được skill trong gói không (nhiều pack MCModels đòi **MythicMobs Premium**).
- [ ] Kiểm tra quyền sử dụng (vì server bạn làm **riêng, không bán/không thương mại**, các asset Free phi thương mại dùng thoải mái).
- [ ] Gộp Resource Pack chung với **Oraxen** + **BetterModel/ModelEngine** để không xung đột CustomModelData / shader.

---

## BƯỚC TIẾP THEO — CHỐT DANH SÁCH CÙNG BẠN

Bạn xem qua **Phần 1** và **Phần 3** rồi chốt giúp mình 3 câu để lên kế hoạch làm cực gọn:
1. **Phạm vi Boss muốn đưa vào server:**
   - Chỉ lấy **Gói chính** (`Ender Dragon`, 4 Boss `Gravestone Dungeons`, 2 Boss `Alex's Mobs`, dàn Boss `Illager Additions`)?
   - Hay đưa thêm luôn **Alex's Caves** (`Forsaken`, `Tremorzilla`, `Hullbreaker`, `Luxtructosaurus`, `Magnetron`) và **The Undead Revamped** (`The Immortal`, `The Royal`) từ `optional-mods/`?
2. **Hướng lấy model cho các nhóm:**
   - **Nhóm có sẵn `.geo.json` trong JAR** (`Illager Additions`, `Undead Revamped`...): bạn có muốn mình **viết script chuyển tự động sang `.bbmodel`** và render ảnh duyệt thử không?
   - **Nhóm Boss cần tìm thêm trên mạng** (nhất là 4 Boss `Gravestone Dungeons` + Boss mở rộng): bạn ưu tiên **100% miễn phí** (mình sẽ săn các link Free `.bbmodel` / BuiltByBit Free / Sketchfab / MythicCraft Free cụ thể cho từng con) hay bạn **sẵn sàng mua vài pack trả phí** trên MCModels / BuiltByBit / Phaven Studio?
3. **Engine chạy Boss trên Paper 26.3:** Dùng **BetterModel (miễn phí, hỗ trợ Paper 26.3 + MythicMobs)** hay mua **ModelEngine**?
