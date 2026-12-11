# TRIP MONOGATARI — REWORK VŨ KHÍ & PHẦN THƯỞNG BOSS
## Bản V2: Rà soát cùng Stellarity 6.0.1 và hệ sinh thái datapack
**Mục tiêu:** không tạo vũ khí trùng vai trò với đồ đã có trong Stellarity, Incendium và các datapack công trình; giữ bản sắc Boss; cân bằng tiến trình từ Overworld đến Endgame.

> **V2 thay thế đề xuất V1.** Bản V1 đã đánh giá danh sách 24 món Boss như thể chúng đứng riêng. Cách đó chưa đúng với Trip Monogatari vì người chơi còn nhận vũ khí, giáp, spellbook và trinket từ Stellarity 6.0.1 cùng các datapack nền.
>
> **Trạng thái đối chiếu ([`../STATUS.md`](../STATUS.md) — `IMPLEMENTED`):**
> - **Bảng cuối 24 món (`A5`):** `12` Vũ khí (`10` cận chiến + `Cung Freya` + `Đinh Ba Aegir` T4 giữ nguyên vai trò) + `2` Khiên + `4` Pháp Khí + `6` Di Vật Curios (gồm `Lõi Thủy Triều` của Hullbreaker & `Bao Tay Thiết Kỵ` của Mega Knight).
> - **Cập nhật sau bỏ cộng máu SOL (`B2`):** Trần Curios `max-health` và `attack-damage` trong `config.yml` đã mở về `0.0` (không giới hạn), vẫn giữ trần `Armor/Speed/Luck/Reach` và chặn đưa trinket Stellarity vào `/trip curios`.
> - Tham chiếu `ServerPack.zip` bên dưới là bối cảnh lịch sử lúc kiểm kê; bản phát hành đã chuyển sang tài nguyên `Blades of Majestica` & trích xuất chuẩn hóa không chứa `ServerPack.zip`.

---

# 1. Kết luận mới: không được cân bằng 24 món trong chân không

Trip Monogatari hiện có nhiều lớp trang bị cùng tồn tại:

1. **Stellarity 6.0.1:** vũ khí, công cụ, spellbook, trinket, giáp và trang bị endgame của The End; có Altar of the Accursed để chế tạo gear.
2. **Trip Monogatari Boss:** 24 món vũ khí/khiên 3D, 24 kỹ năng Zero-Tick và 16 Cổ Vật.
3. **Nguồn tài nguyên khác:** Blades of Majestica, ServerPack.zip, Incendium, Katter's Structures và các datapack nền.
4. **Trang bị vanilla và loot công trình:** kiếm, rìu, cung, nỏ, đinh ba, khiên, giáp, enchantment và vật phẩm hiếm.

Vì vậy, câu hỏi đúng không còn là “24 món Boss có cân bằng với nhau không?”, mà là:

- Người chơi đã có vũ khí cùng loại từ Stellarity trước khi gặp Boss này chưa?
- Món Boss mới có tạo ra lối chơi mới, hay chỉ là một bản nâng cấp chỉ số của món cũ?
- Món Boss có làm đồ Stellarity mất giá trị ngay khi người chơi nhận được không?
- Phần thưởng có đúng giai đoạn tiến trình và nguồn Boss không?
- Món đó có trùng slot Curios hoặc vai trò với 16 Cổ Vật hiện tại không?

**Nguyên tắc mới:** vũ khí Boss là *sidegrade chuyên biệt*, không phải luôn luôn là bản nâng cấp thẳng của trang bị datapack.

---

# 2. Kiểm kê Stellarity 6.0.1

## 2.1. Những món vũ khí được tài liệu Stellarity liệt kê

Wiki/điều hướng tài liệu Stellarity liệt kê các vũ khí sau. Danh sách này dùng để nhận diện các archetype và cơ chế đã có, không tự suy ra chỉ số hoặc tỉ lệ rơi.

| Vũ khí Stellarity | Nhóm / archetype cần tính đến | Vấn đề khi thiết kế đồ Boss Trip |
|---|---|---|
| Sharanga | Cung / vũ khí tầm xa | Freya Bow không nên chỉ là một cây cung gây sát thương lớn hơn |
| Clockwork Crossbow | Nỏ / bắn tầm xa | Cần phân biệt với các vũ khí bắn projectile khác |
| Dragonblade | Kiếm đặc trưng | Tránh tạo thêm kiếm endgame chỉ có damage cao hơn |
| Tamaris | Kiếm / hành quyết mục tiêu | Tránh trùng cơ chế execute của Forsaken, Morbex, Immortal |
| Call of The Void | Vũ khí/pháp khí chủ đề hư không | Astral Void Blade không nên độc quyền toàn bộ fantasy hút/kéo/vết nứt |
| Slayer Crossbow | Nỏ / săn mục tiêu | Freya Bow cần vai trò riêng nếu vẫn giữ |
| Spectral Fury | Vũ khí cận chiến chủ đề linh thể | Cần đối chiếu với vũ khí linh hồn của Immortal/Morbex |
| Chorus Dagger | Dao / tốc độ cao | Mimic Dagger không thể chỉ là dao nhanh hơn và hút máu hơn |
| The Beginning and The End | Cặp dao | Cần tránh trùng vai trò với Mimic và các dagger khác |
| Starless Scythe | Lưỡi hái | Forsaken/Morbex không nên đều là scythe gây sát thương lớn |
| Stellar Striker | Kiếm / cận chiến | Muramasa cần bản sắc katana/combo rõ, không chỉ là sword DPS |
| Frigid Harvester | Vũ khí thu hoạch / chủ đề băng | Cần phân biệt với scythe hoặc vũ khí hành quyết |
| Sandstorm Trident | Đinh ba / vũ khí tầm trung | Aegir Trident cần một cơ chế biển sâu khác biệt, hoặc chuyển thành relic |
| Prismatic Punch | Đòn đánh dạng nắm đấm / burst | Cần tính đến nhóm găng tay, fist weapon, melee burst |
| Prismember | Kiếm / vũ khí Empress of Light | Không để Sunbreak mặc định vượt mọi vũ khí endgame Stellarity |
| Kaleidoscope | Vũ khí tầm xa / cơ chế charge | Cần tránh lặp cơ chế tích điểm rồi xả kỹ năng của hệ Boss |

**Lưu ý phiên bản:** trang Stellarity 6.0.1 xác nhận hỗ trợ Minecraft 26.3. Danh mục wiki có các trang vũ khí được công bố; cần đối chiếu lại trực tiếp loot table và cấu hình bật/tắt của đúng gói 6.0.1 mà server cài trước khi chốt số lượng thực sự có thể kiếm trong Survival.

## 2.2. Những món Stellarity khác ảnh hưởng trực tiếp đến cân bằng

| Nhóm | Nội dung đã được tài liệu Stellarity ghi nhận | Ảnh hưởng đến Trip Monogatari |
|---|---|---|
| Công cụ Shulker | Shulker Axe, Pickaxe, Hoe, Shovel, Sword, Spear | Không nên biến phần thưởng Boss thành công cụ đào/thu hoạch nếu không có vai trò riêng |
| Vũ khí Empress of Light | Kaleidoscope, Fluffy Hammer of Justice, Prismatic Punch, Prismember, Starstruck Shield | Cần coi là hệ phần thưởng Boss/Endgame có sẵn, không thiết kế đồ Boss Trip cạnh tranh bằng chỉ số thô |
| Cổ vật / Trinkets | Copper Elektra Shield, Enderman Hand, Ender Insignia, Dragon's Eye, Crest of The End, Living Flesh, Duskberry, Starstruck Carcanet, Soaring Insignia và các món liên quan theo phiên bản | Có nguy cơ trùng vai trò với 16 Curios của Trip |
| Giáp | Chorus Champion, Hallowed, Shulker, Floral Armor; thêm các dạng wing/equipment | Boss Trip có thể trao mảnh giáp/đồ phòng thủ thay vì thêm kiếm |
| Spellbooks | Book of Conveyance, Book of Updraft, Book of Light, Nature's Wrath, Book of Jinx, Tome of Return | Witch Staff, Farseer focus, Void Conduit cần khác spellbook về nhịp sử dụng và vai trò |
| Chế tạo | Altar of the Accursed | Bàn Tế Rèn Trip phải có mục đích riêng, không thay thế hoặc phá tiến trình chế tạo của Stellarity |
| Nguyên liệu | Enderite Shard, Enderite Smithing Template, Chorus Plating, Hallowed Ingot, Pixie Dust | Có thể dùng làm nguyên liệu tương thích nếu phù hợp, không tạo nguyên liệu giả định hoặc thay đổi recipe Stellarity tùy tiện |

## 2.3. Stellarity không chỉ là “một datapack worldgen”

Stellarity mô tả The End có gear endgame, vũ khí có kỹ năng riêng và Altar of the Accursed. Vũ khí của Stellarity được thiết kế không chỉ để tăng damage mà có khả năng đặc thù lấy cảm hứng từ game hành động.

Vì thế:
- Không nên để Trip Boss Tier 4–5 làm toàn bộ vũ khí Stellarity trở nên lỗi thời.
- Không nên tạo thêm 3–4 kiếm Endgame chỉ khác màu, damage và particle.
- Nên để Stellarity cung cấp trang bị khám phá/chế tạo The End; Boss Trip cung cấp các món chuyên biệt để khắc chế một tình huống hoặc mở một build khác.
- Boss cuối Trip có thể có phần thưởng mạnh ngang Stellarity, nhưng phải có đánh đổi hoặc giới hạn tình huống.

---

# 3. Kiểm kê 24 món Boss Trip hiện tại: quyết định V2

Các quyết định dưới đây xét cả archetype Stellarity và vai trò của Boss. “Giữ” không có nghĩa giữ nguyên chỉ số/kỹ năng; toàn bộ món vẫn phải được kiểm tra DPS và hiệu ứng.

| Món Boss Trip hiện tại | Trùng/va chạm với hệ sinh thái nào? | Quyết định V2 | Hướng xử lý |
|---|---|---|---|
| Đoản Kiếm Răng Vàng Mimic | Chorus Dagger; The Beginning and The End; dagger tốc độ cao | **GIỮ, đổi bản sắc** | Biến thành dao săn kho báu/đánh dấu mục tiêu/nhặt chiến lợi phẩm có điều kiện. Không giữ hồi Regen mỗi hit vô hạn. |
| Đại Khiên Hoàng Gia Tyr | Copper Elektra Shield và các shield Stellarity | **GIỮ** | Khiên phòng thủ ổn định, block timing và bảo vệ đồng đội. Không cạnh tranh với Starstruck Shield bằng hồi máu quá mạnh. |
| Quyền Trượng Tam Tỷ | Spellbooks Stellarity | **GIỮ, tái định vị** | Pháp khí nguyền rủa 3 nhánh; khác spellbook ở cơ chế tích lời nguyền qua combo cận chiến. |
| Đại Kiếm Vương Quyền Sa Ngã | Dragonblade, Tamaris, Stellar Striker | **CHUYỂN** | Thành Vương Miện/Ấn Tín Đấu Trường. Thưởng kỹ năng đấu tay đôi, parry hoặc buff khi solo Boss. |
| Trọng Kiếm Tiên Tri Farseer | Call of The Void, Kaleidoscope, spellbooks | **CHUYỂN** | Thành Oracle Eye/Focus. Đánh dấu điểm yếu, đọc telegraph hoặc soi giáp Boss; không thành một kiếm phép nữa. |
| Lôi Búa Mjolnir | Fluffy Hammer of Justice | **GIỮ, khác vai trò** | Búa sét hút kim loại/đánh dấu mục tiêu và giáng sét theo combo. Fluffy Hammer là nguồn tham chiếu về hammer projectile, không phải lý do xóa Mjolnir. |
| Lichblade Bất Tử | Spectral Fury và hệ vũ khí linh thể | **CHUYỂN** | Thành Soul Core/Relic phòng hộ. Cơ chế cứu nguy một lần hoặc hấp thụ linh hồn có giới hạn, không hồi sinh vô hạn. |
| Trọng Kiếm Hắc Kỵ Sĩ Mega Knight | Dragonblade, Stellar Striker, Shulker Sword | **CHUYỂN** | Thành Giáp Vai/Ấn Kỵ Sĩ hoặc chùy nặng. Phần thưởng thiên về stagger, đỡ đòn và phản công. |
| Chiến Phủ Cuồng Nộ Grimgar | Shulker Axe là công cụ; nhóm heavy weapon Stellarity | **GIỮ** | Rìu chiến thiên về berserker, đổi HP/độ an toàn lấy burst. Phải khác búa Mjolnir và rìu Blazing Devil. |
| Lưỡi Hái Tử Linh Morbex | Starless Scythe, Frigid Harvester, Tamaris | **CHUYỂN** | Thành Soul Reaper Sigil hoặc lọ linh hồn. Đánh dấu mục tiêu và thu thập soul fragment thay vì thêm một scythe nữa. |
| Trường Kiếm Dịch Bệnh Blighted | Kiếm Stellarity + spellbooks/curse | **CHUYỂN** | Thành Plague Bell/Incense Censer. Gây vùng dịch theo thời gian, có thời gian chuẩn bị và vùng cảnh báo. |
| Chiến Búa Lõi Redstone | Fluffy Hammer of Justice | **GIỮ, tái cân bằng** | Búa công nghệ đặt mìn/đánh dấu vùng, chậm và nặng. Không dùng cùng kiểu projectile/burst như Fluffy Hammer. |
| Đại Rìu Ác Quỷ Blazing Devil | Shulker Axe; heavy weapon | **GIỮ** | Rìu lửa thiên về đốt/chém nặng, không thêm nhiều lớp AoE ở mọi hit. |
| Yêu Đao Muramasa | Dragonblade, Tamaris, Stellar Striker | **GIỮ CÓ ĐIỀU KIỆN** | Giữ katana nếu animation, combo và nhịp parry đủ khác biệt. Định vị là vũ khí kỹ thuật, không phải DPS cao nhất. |
| Lưỡi Hái Hắc Ám The Forsaken | Starless Scythe, Frigid Harvester, Spectral Fury | **GIỮ 1 SCYTHE CHỦ LỰC** | Trong hai scythe Trip, giữ Forsaken làm vũ khí Sculk/âm thanh/execute. Không giữ thêm Morbex Scythe như vũ khí chính. |
| Huyết Kiếm Warped Mosco | Dagger, lifesteal weapon, Living Flesh trinket | **CHUYỂN** | Thành Hemolymph Gauntlets/Whip hoặc Blood Catalyst. Hút máu có giới hạn theo giây, không Regen II mỗi hit. |
| Thánh Kiếm Vực Thẳm Hullbreaker | Dragonblade và nhóm kiếm; Aegir Trident cạnh tranh Sandstorm Trident | **LOẠI KHỎI POOL VŨ KHÍ** | Giữ model làm trophy/skin hoặc nguyên liệu. Chọn một phần thưởng chính cho Hullbreaker, không cho cả kiếm và đinh ba cùng cấp. |
| Đinh Ba Hải Thần Aegir | Sandstorm Trident | **CHUYỂN HOẶC GIỮ NHƯ SIDEGRADE** | Chỉ giữ nếu cơ chế thủy áp, dòng chảy và hỗ trợ dưới nước khác rõ Sandstorm Trident. Nếu không, đổi thành Aegir Tide Core/Necklace. |
| Đại Đao Phản Ứng Hạt Nhân Tremorzilla | Prismatic Punch/Fluffy Hammer ở nhóm burst; nhóm heavy weapon | **CHUYỂN** | Thành Primal Reactor Core hoặc Reactor Gauntlet. Tích nhiệt, xả năng lượng và có nguy cơ quá tải. |
| Lưỡi Kiếm Vết Nứt Hư Không Void Worm | Call of The Void, spellbooks, vũ khí hư không | **CHUYỂN** | Thành Rift Conduit/Focus. Mở khe nứt, dịch chuyển ngắn hoặc kéo mục tiêu theo hướng; không có xuyên 100% giáp thường trực. |
| Đại Kiếm Nhật Thực Sunbreak | Prismember, Dragonblade và kiếm endgame | **GIỮ, giới hạn vai trò** | Là đại kiếm lửa tối thượng của Trip, thiên về burst có telegraph. Không mặc định mạnh hơn tất cả đồ Stellarity. |
| Thần Cung Freya | Sharanga, Slayer Crossbow, Clockwork Crossbow | **CHUYỂN HOẶC GIỮ SUPPORT BOW** | Nếu giữ, chuyển thành cung đánh dấu/hỗ trợ party, không gây AoE mạnh trên từng mũi tên. Nếu không tạo được vai trò khác, chuyển thành Freya Quiver. |
| Thánh Khiên Ánh Sáng | Starstruck Shield | **CHUYỂN** | Thành Holy Ward/Relic bảo vệ party theo vùng có cooldown dài. Chỉ giữ shield nếu block animation và gameplay khác Starstruck Shield. |
| Khiên Hắc Xà Medusa | Copper Elektra Shield, Starstruck Shield và các shield khác | **GIỮ 1 SHIELD CONTROL** | Có thể giữ Medusa làm khiên khống chế, nhưng giảm số debuff và không hóa đá mọi mục tiêu liên tục. Nếu trùng quá nhiều, đổi thành Medusa Gaze relic. |

### Kết quả định hướng

- **Giữ làm vũ khí rõ vai trò:** Mimic Dagger, Tyr Shield, Witch Staff, Mjolnir, Grimgar Axe, Redstone Hammer, Blazing Devil Axe, Muramasa, Forsaken Scythe, Sunbreak.
- **Chuyển thành Relic/Focus/Armor/đồ đặc thù:** Fair Challenger, Farseer, Immortal, Mega Knight, Morbex, Blighted Marrow, Warped Mosco, Tremorzilla, Void Worm.
- **Cần kiểm tra trùng archetype kỹ:** Hullbreaker Blade, Aegir Trident, Freya Bow, Holy Well Aegis, Medusa Shield.

Đây là quyết định thiết kế sơ bộ dựa trên danh mục Stellarity. Không xóa file model/texture cho đến khi đối chiếu được asset thực tế và recipe/loot table của bản server.

---

# 4. Phân bổ vai trò mới cho phần thưởng Boss

## 4.1. Phần thưởng không bắt buộc là vũ khí

20 Boss không cần phải tạo ra 20 vũ khí cầm tay. Boss có thể trao:

- Vũ khí: kiếm, rìu, búa, cung, khiên, trượng, roi.
- Giáp: mũ, giáp vai, giáp ngực, giày.
- Relic/Focus: lõi năng lượng, con mắt tiên tri, bùa, chuông, ấn tín.
- Nguyên liệu: trophy, mảnh linh hồn, lõi phản ứng, vảy, răng, tinh thể.
- Cosmetic: skin, hiệu ứng, danh hiệu, trophy trưng bày.

## 4.2. Bảng phần thưởng định hướng

| Boss | Phần thưởng chính nên có | Vai trò |
|---|---|---|
| Mimic | Golden Tooth Dagger | Săn kho báu, tốc độ, đánh dấu |
| Royal Guard | Tyr Shield | Phòng thủ, phản đòn |
| Witch Sisters | Triple Coven Staff | Nguyền rủa 3 nhánh |
| Fair Challenger | Judgment Seal / Champion Crown | Đấu tay đôi, parry |
| Farseer | Oracle Eye | Đọc telegraph, đánh dấu điểm yếu |
| Magnetron | Mjolnir | Hút mục tiêu, sét |
| The Immortal | Soul Core | Cứu nguy/sinh tồn có giới hạn |
| Mega Knight | Knight's Shoulderplate hoặc Heavy Mace | Stagger, chống đỡ |
| Grimgar | Berserker Axe | Đổi an toàn lấy burst |
| Morbex | Soul Harvest Sigil | Thu thập linh hồn, đánh dấu |
| Blighted Marrow | Plague Bell | Vùng dịch theo thời gian |
| Redstone Golem | Redstone Core Hammer | Đặt mìn, vùng kiểm soát |
| Blazing Devil | Infernal Greataxe | Đốt cháy, burst lửa |
| Shogun | Muramasa | Katana kỹ thuật |
| The Forsaken | Sculk Scythe | Âm thanh, execute có điều kiện |
| Warped Mosco | Hemolymph Gauntlets/Whip | Hút máu giới hạn |
| Hullbreaker | Aegir Tide Core hoặc Aegir Trident | Thủy áp, dòng chảy |
| Tremorzilla | Primal Reactor Core | Tích nhiệt, xả năng lượng |
| Void Worm | Rift Conduit | Khe nứt, dịch chuyển |
| Luxtructosaurus | Sunbreak Greatsword | Burst lửa tối thượng |

---

# 5. Chuẩn phân biệt vũ khí Trip và Stellarity

| Nhóm | Stellarity nên giữ vai trò | Trip Monogatari nên bổ sung |
|---|---|---|
| Kiếm | Gear khám phá The End, kỹ năng kiếm độc bản | Vũ khí Boss có cơ chế matchup/đánh đổi riêng |
| Dao | Cặp dao, tốc độ, combo | Dao Mimic thiên về săn kho báu, không cạnh tranh DPS thuần |
| Scythe | Starless Scythe, Frigid Harvester | Chỉ giữ Forsaken làm scythe Sculk chủ lực |
| Cung/nỏ | Sharanga, Slayer Crossbow, Clockwork Crossbow | Freya chỉ nên là support/marking bow hoặc quiver |
| Đinh ba | Sandstorm Trident | Aegir cần gameplay thủy áp, không chỉ thêm một trident mạnh hơn |
| Búa | Fluffy Hammer of Justice | Mjolnir thiên về sét/hút; Redstone Hammer thiên về mìn; không cùng chức năng |
| Găng tay | Prismatic Punch | Hemolymph Gauntlets thiên về hút máu có giới hạn |
| Pháp khí | Spellbooks và Kaleidoscope | Witch Staff nguyền rủa; Oracle Eye đọc telegraph; Rift Conduit mở khe nứt |
| Khiên | Starstruck Shield và shield/trinket khác | Tyr phòng thủ, Medusa khống chế; tránh thêm shield hồi máu toàn đội trùng vai trò |
| Relic | Trinkets và armor sets của Stellarity | Chỉ thêm relic khi có slot/giới hạn cộng dồn rõ ràng |

---

# 6. Tiến trình sức mạnh mới

## 6.1. Không chia tier chỉ theo damage

Tier phải xét đồng thời:
- Thời điểm người chơi có thể nhận được món.
- Độ khó Boss/structure.
- Giá trị kỹ năng.
- Độ linh hoạt khi đánh quái và Boss.
- Độ bền của món trong hệ sinh thái Stellarity.
- Khả năng kết hợp với Curios, giáp và enchantment.

## 6.2. Vai trò theo giai đoạn

| Giai đoạn | Nguồn trang bị | Mục tiêu cân bằng |
|---|---|---|
| Early Overworld | Vanilla, loot công trình, Mimic và Boss T1–T2 | Boss reward tạo build đầu tiên, không vượt gear giữa game |
| Mid Overworld/Nether | Boss T2–T3, Incendium, ServerPack assets | Đồ Boss có kỹ năng riêng, nhưng không xóa giá trị vũ khí loot |
| Late game trước End | Chuẩn bị giáp, Curios, nguyên liệu | Không cấp vũ khí endgame quá sớm |
| The End | Stellarity gear, Altar of the Accursed, Void Fishing | Stellarity vẫn có giá trị khám phá/chế tạo |
| Endgame Boss Trip | Forsaken, Hullbreaker, Tremorzilla, Void Worm, Luxtructosaurus | Boss Trip trao sidegrade chuyên biệt hoặc relic endgame, không power-creep toàn bộ Stellarity |

---

# 7. Chuẩn cân bằng kỹ năng và sát thương

## 7.1. Xóa các đặc quyền quá dễ gây mất cân bằng

| Cơ chế hiện tại | Vấn đề | Chuẩn mới |
|---|---|---|
| Xuyên 100% giáp trên đòn thường | Bỏ qua hoàn toàn thiết kế giáp Boss; vũ khí trở thành bắt buộc | Chuyển thành xuyên một phần hoặc chỉ áp dụng cho kỹ năng có cooldown |
| Regen II trên mọi hit | Tốc đánh càng cao càng gần bất tử | Hồi máu theo combo hoặc có giới hạn HP/giây |
| AoE mỗi mũi tên Freya | Cung tốc độ cao tạo DPS AoE quá lớn | Mark/charge/đạn đặc biệt theo cooldown |
| Khiên hồi máu party mỗi 1.5s | Khó tạo áp lực cho Boss | Hồi máu lớn có cooldown 8–12s; phản đòn nhỏ có thể ngắn hơn |
| Nhiều debuff cùng một hit | Mục tiêu gần như không thể phản công | Mỗi món có 1 hiệu ứng chính + tối đa 1 hiệu ứng phụ |
| Execute áp dụng trên Boss | Có thể phá vỡ pha Boss | Chỉ áp dụng cho mob thường; Boss dùng ngưỡng stagger riêng |
| Combo 3 hit trên hầu hết vũ khí | Các món khác model nhưng cùng nhịp chơi | Mỗi nhóm có nhịp riêng: charge, parry, mark, hold, projectile, resource |
| Bất Hoại trên tất cả món | Giảm giá trị durability và tài nguyên | Có thể giữ nếu đây là chuẩn thiết kế, nhưng phải cân bằng bằng recipe/điều kiện sở hữu |

## 7.2. Bộ quy tắc DPS

Không chốt sát thương chỉ từ damage mỗi hit.

`DPS kỳ vọng = DPS đánh thường + DPS kỹ năng trung bình theo thời gian`

Khi tính DPS kỹ năng:
- Chia tổng damage combo cho thời gian thực tế để hoàn thành combo.
- Tính thời gian chạy đến mục tiêu và thời gian nạp/charge.
- Tính tỉ lệ trúng mục tiêu thực tế.
- Tách DPS đơn mục tiêu và AoE.
- Tính lượng hồi máu, khống chế và buff như một phần ngân sách sức mạnh, không coi là miễn phí.

### Dải kiểm thử ban đầu

Không dùng các dải damage ở bản V1 như luật cứng. Phải đo lại Stellarity và vũ khí vanilla trên cùng một bộ giáp/enchant trước, sau đó mới đặt trần cho Boss Trip.

---

# 8. Curios và Trinkets: phải cân bằng chung

Trip có 16 Cổ Vật, Stellarity có thêm hệ trinket và armor set. Không thể chỉ cân 16 món Trip độc lập.

### Việc cần làm
1. Kiểm kê slot của toàn bộ Stellarity trinkets.
2. Đối chiếu 6 slot `Head / Necklace / Ring / Belt / Hands / Boots` của Trip.
3. Không cho một món chiếm hai hệ slot nếu người chơi có thể đeo đồng thời và cộng dồn cùng chỉ số.
4. Chặn cộng dồn HP, damage, armor, reach, speed và lifesteal vượt trần.
5. Kiểm tra armor set bonus Stellarity kết hợp Curios Trip.
6. Xác định rõ món nào là `Stellarity item`, món nào là `Trip item`, không đổi namespace hoặc ghi đè item ID gốc.

### Trần Curios V1 chỉ là giả thuyết

Các trần `+8 HP`, `+2.5 damage`, `+6 armor`, `+20% speed`, `+4 luck`, `+0.5 block reach` trong bản V1 chỉ được xem là mốc thử nghiệm. Không chốt trước khi kiểm tra:
- HP nền đã tăng từ SOL: Carrot.
- Giáp và set bonus Stellarity.
- Trinkets Stellarity.
- Enchantment và potion.
- Boss damage Tier 4–5.

---

# 9. Kiến trúc tương thích: không phá Stellarity

- Không sửa trực tiếp namespace `stellarity:*` trong datapack lõi Trip.
- Không ghi đè loot table Stellarity nếu không có lý do tương thích cụ thể.
- Đặt item Trip trong namespace `trip_monogatari:*`.
- Nếu cần thay đổi loot hoặc recipe Stellarity, dùng addon compatibility pack riêng, load sau Stellarity và có ghi chú rõ.
- Bàn Tế Rèn Trip không được vô hiệu hóa Altar of the Accursed.
- Không tự động đổi vật phẩm Stellarity thành vật phẩm Trip.
- Kiểm tra `/loot`, recipe, advancement, item component và resource pack sau mỗi lần cập nhật Stellarity.
- Vì Stellarity có thể bật/tắt từng weapon/tool/trinket qua cấu hình, phải kiểm tra config thật của server trước khi thiết kế phần thưởng trùng vai trò.

---

# 10. Danh sách việc cần kiểm tra trực tiếp từ bản 6.0.1 server đang cài

Danh mục wiki giúp tìm archetype, nhưng quyết định cuối cùng cần kiểm tra đúng archive 6.0.1 và đúng config server. Không tự giả định mọi item đều có loot Survival hoặc đang bật.

- [ ] Trích danh sách `data/stellarity/loot_table/item/**`.
- [ ] Trích `data/stellarity/function/_cmd/give/**` để tìm item granter và nhóm item.
- [ ] Trích `data/stellarity/item_modifier/**` và item definitions để xác định ID, component, enchantment.
- [ ] Trích recipe/crafting của Altar of the Accursed.
- [ ] Trích config bật/tắt weapon, tool, trinket, spellbook và armor.
- [ ] Ghi nguồn nhận từng món: boss, chest, vault, altar, fishing, villager hoặc crafting.
- [ ] Đo chỉ số thực tế trong game, không dùng chỉ số từ guide bên thứ ba làm số chốt.
- [ ] Đối chiếu thêm vũ khí từ Incendium và Katter's Structures sau khi hoàn tất Stellarity.

---

# 11. Quyết định V2

**Không chốt 24 món như 24 vũ khí độc lập nữa.** Đổi định nghĩa thành:

> **24 phần thưởng Boss độc bản**, gồm vũ khí, khiên, pháp khí, relic, giáp và nguyên liệu đặc thù.

Khuyến nghị:
- Giữ khoảng **10–12 vũ khí cầm tay thực sự khác biệt** sau khi đối chiếu Stellarity.
- Chuyển các món trùng archetype thành relic/focus/armor/material.
- Giữ 24 kỹ năng độc bản nếu mỗi kỹ năng thật sự có gameplay khác nhau; không cần ép mỗi món đều phải là vũ khí.
- Stellarity giữ vai trò gear khám phá và chế tạo The End.
- Trip Boss giữ vai trò phần thưởng chuyên biệt, sidegrade và build counterplay.

**Nguyên tắc cuối:** người chơi nên có lý do để dùng cả Stellarity lẫn phần thưởng Boss Trip. Không món nào được tồn tại chỉ để có damage lớn hơn món đã có.

---

## Nguồn đối chiếu

- Stellarity 6.0.1, datapack release cho Minecraft 26.3: https://modrinth.com/datapack/stellarity/version/oNpN3EJL
- Stellarity project và mô tả chính thức: https://github.com/Prismatic-Shards/Stellarity
- Stellarity v6 source tree: https://github.com/Prismatic-Shards/Stellarity/tree/v6
- Stellarity wiki navigation và danh mục vũ khí/trinket: https://github.com/koharas-Basement/Stellarity-Wiki/blob/main/mkdocs.yml
- Trip Monogatari `VU_KHI_VA_CO_VAT_STEP5.md`, `LO_TRINH_NGUOI_CHOI_TU_A_DEN_Z.md`, `ASSET_MAP_STEP2.md` và `README.md`.
