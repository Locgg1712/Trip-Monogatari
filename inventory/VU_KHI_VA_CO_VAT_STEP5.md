# ⚔️ BÁCH KHOA 24 PHẦN THƯỞNG BOSS V2 (CÂN BẰNG CÙNG STELLARITY 6.0.1) & 16 CỔ VẬT (`Paper 26.3`)

> **Bản V2 — Rework theo hệ sinh thái toàn Server (`specs/TRIP_MONOGATARI_REWORK_VU_KHI_VA_CAN_BANG_V2_STELLARITY.md`):**  
> 24 phần thưởng Boss không còn là 24 cây kiếm/búa trùng vai trò hay làm lỗi thời trang bị **Stellarity 6.0.1** & **Incendium 5.5.4**. Chúng được chia thành **4 vai trò sidegrade chuyên biệt** (**12 Vũ Khí & Khiên · 4 Pháp Khí Chuột Phải · 6 Di Vật Curios · 1 Găng Hấp Huyết · 1 Cung Hỗ Trợ**), vận hành 100% Zero-Tick trên Vanilla Client 26.3.  
> Tài liệu liên quan: [Lộ trình người chơi từ A–Z](LO_TRINH_NGUOI_CHOI_TU_A_DEN_Z.md) · [Bách khoa 20 Boss 3D & Kỹ năng](HE_THONG_20_BOSS_STEP4.md) · [Báo cáo thiết kế V2](../specs/TRIP_MONOGATARI_REWORK_VU_KHI_VA_CAN_BANG_V2_STELLARITY.md)

---

## 📊 1. Mốc Đối Chiếu Thực Tế Từ Archive Server Đang Cài (`Stellarity 6.0.1` & `Incendium 5.5.4`)

Kiểm tra trực tiếp file `.zip` thực tế trong `dist/datapacks/` để đặt trần cân bằng cho đồ Boss Trip:

| Nguồn Gói | Vật Phẩm Tiêu Biểu | Chỉ Số Gốc Thực Tế | Vai Trò & Cách Phân Biệt Với Đồ Trip V2 |
|---|---|---|---|
| **Stellarity 6.0.1** | `Prismember` | `8.0 DMG` · `1.6/s` (`12.8 DPS`) | Kiếm lửa endgame The End → **Sunbreak V2** (`10.5 DMG`, `1.05/s`) đổi tốc đánh chậm lấy burst có báo trước `0.8s`. |
| **Stellarity 6.0.1** | `Tamaris` | `7.0 DMG` · `1.6/s` (`11.2 DPS`) | Kiếm hành quyết The End → **Forsaken Scythe V2** (`9.0 DMG`, `1.1/s`) chỉ hành quyết **quái thường** (`<= 60 MaxHP`), Boss chịu Stagger! |
| **Stellarity 6.0.1** | `Starless Scythe` | `10.0 DMG` · `0.9/s` (`+0.3` reach) | Scythe hút máu AoE The End → Trip chỉ giữ **1 Scythe duy nhất** (*The Forsaken*), **Morbex** chuyển sang *Ấn Ký Gặt Hồn*. |
| **Stellarity 6.0.1** | `Kaleidoscope` / `Fluffy Hammer` | `10.0 DMG` `0.8/s` / `15.0 DMG` `0.2/s` | Búa/Rìu burst endgame → **Mjolnir V2** thiên về hút từ & sét (`5s CD`); **Redstone Hammer** gài mìn `1.0s`; **Tremorzilla** chuyển sang *Lõi Phản Ứng*. |
| **Stellarity 6.0.1** | `Sandstorm Trident` | `6.0 DMG` · `0.9/s` (`5.4 DPS`) | Đinh Ba xoáy cát → **Đinh Ba Aegir V2** (`8.5 DMG`, `1.1/s`) chuyên thủy áp khi chạm nước/mưa (`4s CD`). |
| **Stellarity 6.0.1** | `Starstruck Shield` / `Spellbooks` | Khiên Sao Băng / 6 Sách Phép | Không cạnh tranh bằng khiên hồi máu party `1.5s CD` → **Thánh Ấn Hộ Mệnh** chuyển thành *Pháp Khí Chuột Phải `12s CD`*; **Tyr Shield** (`3s CD`) & **Medusa** (`6s CD`). |
| **Incendium 5.5.4** | `Warping Witherblade` / `Greatsword of Sacrifice` | `14.0 DMG` (`-15..22% speed`) / `19–21 DMG` (`1.15/s`) | Trang bị cấm kỵ vùng Forbidden Castle → giữ nguyên loot table & recipe của Incendium & Stellarity 100%, tuyệt đối không ghi đè namespace. |

---

## ⚙️ 2. Nguyên Tắc Cân Bằng Kỹ Năng V2 (Rule 7.1)

1. **Xóa xuyên giáp thường trực:** Không còn món nào xuyên 100% giáp ở mọi đòn đánh; **Yêu Đao Muramasa** chỉ xuyên giáp ở đòn kỹ thuật thứ 4 (`4s CD`).
2. **Xóa hồi máu vô hạn:** Không còn Regen II ở mỗi đòn; **Găng Tay Huyết Tương Mosco** (`6s CD`) hồi tối đa `4 HP` mỗi 3 đòn, **Lõi Bất Tử** có hồi chiêu cứng `45s`.
3. **Không phá phase Boss:** Cơ chế Hành Quyết của **Lưỡi Hái The Forsaken** chỉ áp dụng với quái thường (`MaxHealth <= 60` & `HP <= 14`); khi đánh Boss chỉ kích hoạt *Sonic Stagger* (`+3.0` Phép + `Slowness I`).
4. **Cơ chế đặc thù theo nút bấm & vị trí:** Kết hợp đủ Đòn Đánh / Combo Có Hồi Chiêu, **Chuột Phải Pháp Khí** (`minecraft:use_cooldown`), **Khiên Đỡ Đòn**, **Áo Giáp Nặng**, và **Di Vật Curios** (`Head / Necklace / Ring / Belt / Hands / Boots`).

---

## 🏆 3. Bảng Đầy Đủ 24 Phần Thưởng Boss V2

### ⚔️ Nhóm A — 12 Vũ Khí, Cung & Khiên Sidegrade Có Hồi Chiêu

| Tier | Tên Vật Phẩm (`ID`) | Boss Nguồn & Nền Rèn | Chỉ Số Căn Bản | Cơ Chế V2 Độc Bản |
|---|---|---|---|---|
| **T5** | **Đại Kiếm Nhật Thực Sunbreak** (`lux_sunbreak_greatsword`) | **Luxtructosaurus** *(Kiếm Netherite)* | `10.5 DMG` · `1.05/s` | Thiêu `4s`. Đòn 3 (`6s CD`): gài **Hố Nắng báo trước `0.8s`** → nổ `4.0b` (`+5.5` Phép + Kháng Lửa `5s`). |
| **T4** | **Lưỡi Hái Hắc Ám The Forsaken** (`forsaken_sculk_scythe`) | **The Forsaken** *(Kiếm Netherite)* | `9.0 DMG` · `1.1/s` · `+0.3` tầm | Scythe duy nhất (`5s CD`): Hành Quyết quái thường (`<=60 MaxHP`, `<=14 HP`) `+6.5` Xuyên Giáp + Hấp Thụ; gặp Boss gây **Stagger** (`+3.0` Phép + Slow I). |
| **T4** | **Đinh Ba Hải Thần Aegir** (`aegir_ocean_trident`) | **Hullbreaker (`20%`)** / Craft *(Đinh Ba)* | `8.5 DMG` · `1.1/s` | Cận chiến & Ném (`4s CD`): `+2.5` Phép (**`+2.0` thêm nếu đang ở nước/mưa!**) + Dolphin's Grace & Conduit Power `4s`. |
| **T3** | **Yêu Đao Muramasa** (`shogun_muramasa`) | **Shogun** *(Kiếm Netherite)* | `7.2 DMG` · `1.85/s` | 3 đòn đầu tích thế (0 xuyên giáp). Đòn 4 (`4s CD`): **Nhất Kích Cư Hợp** `+4.5` Xuyên Giáp + Speed II `2.5s`. |
| **T3** | **Găng Tay Huyết Tương Mosco** (`hemolymph_bloodedge`) | **Warped Mosco** *(Kiếm Netherite)* | `6.8 DMG` · `1.8/s` · `-0.25` tầm | Đánh sát thân đổi hồi máu có giới hạn: Đòn 3 (**`6s CD`**) `+2.0` Phép & hồi đúng `4 HP` (không Regen vô hạn). |
| **T3** | **Đại Rìu Ác Quỷ Địa Ngục** (`blazing_demon_greataxe`) | **Blazing Devil** *(Rìu Netherite)* | `10.0 DMG` · `0.95/s` | Thiêu `4s`. Chém trúng mục tiêu đang cháy (`3.5s CD`): kích nổ đơn mục tiêu `+2.5` Phép (không AoE spam). |
| **T3** | **Lôi Búa Từ Trường Mjolnir** (`magnetron_mjolnir`) | **Magnetron** *(Rìu Netherite)* | `9.2 DMG` · `1.0/s` | Đánh dấu Glowing `4s`. Đòn 3 (`5s CD`): hút quái `4.0b` & giáng **1 tia Sét** chuẩn xác (`+4.0` Phép `3.5b`). |
| **T3** | **Thần Cung Hỗ Trợ Freya** (`freya_celestial_bow`) | **Farseer/Void Worm** / Craft *(Cung)* | Cung 3D Bất Hoại | Không AoE từng mũi tên (`4s CD`): đánh dấu Glowing `6s` + Weakness I `4s` & tăng **Speed I (`4s`)** cho đồng đội `8b`! |
| **T3** | **Khiên Hắc Xà Medusa** (`medusa_aegis_shield`) | **Marrow/Immortal** / Craft *(Khiên)* | `+3.0 Giáp` · `+25% KB` | Đỡ đòn (**`6s CD`**): xung chấn `4.0b` hóa đá **Slowness III `2.5s`** & `+2.5` Phép. |
| **T2** | **Chiến Búa Lõi Redstone** (`redstone_fuse_hammer`) | **Redstone Golem** *(Rìu Kim Cương)* | `9.5 DMG` · `0.85/s` | Đòn 3 (`5s CD`): gài **Mìn Redstone hẹn giờ `1.0s`** tại chân mục tiêu → nổ `3.5b` (`+4.0` Phép + Slow II). |
| **T2** | **Chiến Phủ Cuồng Nộ Grimgar** (`grimgar_demonic_cleaver`) | **Grimgar** *(Rìu Kim Cương)* | `8.5 DMG` · `1.05/s` | Gây Mining Fatigue I. Khi HP người cầm **`<= 14` (`<= 7 Tim`)** (`4s CD`): bùng Cuồng Nộ `+3.0` Phép + Strength I `3s`! |
| **T2** | **Quyền Trượng Tam Tỷ Phù Thủy** (`witch_coven_loki_staff`) | **Witch Sisters** *(Kiếm Kim Cương)* | `6.5 DMG` · `1.6/s` | Xoay vòng tuần tự 3 nhịp: 1=Kaidaia (*Wither 3s*) → 2=Malificaia (*Độc 3s*) → 3=Sylvanaia (*Slow II + 2.5 Phép*). |
| **T2** | **Đại Khiên Hoàng Gia Tyr** (`royal_guard_tyr_shield`) | **Royal Guard** *(Khiên)* | `+2.5 Giáp` · `+20% KB` | Đỡ đòn (**`3s CD`**): phản xung `3.5b` (`+3.0` Phép + Slow I `2.5s`) & Resistance I `2s`. |
| **T1** | **Đoản Kiếm Răng Vàng Mimic** (`mimic_vampiric_needle`) | **Mimic** *(Kiếm Kim Cương)* | `6.0 DMG` · `2.0/s` | Đánh dấu Glowing `5s`. Đòn 4 (`4s CD`): `+2.5` Phép, ban **Luck II (`8s`)** & `20%` rơi thưởng Hạt Vàng! |

*(Ghi chú: 14 món dùng cơ chế đánh/bắn/khiên — gồm 10 Vũ Khí cận chiến + 1 Đinh Ba + 1 Cung Hỗ Trợ + 2 Khiên.)*

---

### 🔮 Nhóm B — 4 Pháp Khí Kích Hoạt Chuột Phải (`warped_fungus_on_a_stick` + `use_cooldown`)

| Tier | Tên Pháp Khí (`ID`) | Boss Nguồn & Nền Rèn | Hồi Chiêu | Cơ Chế Chủ Động Chuột Phải |
|---|---|---|---|---|
| **T4** | **Cầu Dẫn Khe Nứt Void** (`astral_void_blade`) | **Void Worm** *(Warped Stick)* | `10s CD` | Mở khe nứt tím `6.5b` phía trước: hút nhẹ quái thường `4.5b` vào tâm & **dịch chuyển lướt `4.5b`** an toàn! |
| **T4** | **Lõi Phản Ứng Sơ Khai Tremor** (`tremor_creation_splitter`) | **Tremorzilla** *(Warped Stick)* | `14s CD` | Tụ áp suất báo trước **`1.0s`** rồi nổ Sóng Nguyên Tử `5.0b` (`+8.0` Phép + Weakness I) — **đánh đổi tự dính Quá Nhiệt** (*Wither I + Slow I `2s`*)! |
| **T4** | **Thánh Ấn Hộ Mệnh (3D)** (`holy_well_aegis`) | **Lux (`20%`)** / Craft *(Warped Stick)* | `12s CD` | Dựng vòng Thánh Quang `5.0b` hồi **Regen I (`4s`) + Resistance I (`3s`)** cho cả đội & gây `3.0` Phép quái áp sát. |
| **T3** | **Chuông Ôn Dịch Blighted** (`marrow_plague_longsword`) | **Blighted Marrow** *(Warped Stick)* | `12s CD` | Rung chuông đặt Vùng Dịch **`1.0s`** cảnh báo trước mặt (`4.5b`) → 2 nhịp Độc I (`4s`) + `5.0` Phép tổng. |

---

### 🛡️ Nhóm C — 6 Di Vật Boss Tương Thích `/trip curios`

| Tier | Tên Vật Phẩm (`ID`) | Boss Nguồn & Nền Rèn | Ô Đeo | Hiệu Ứng & Đánh Đổi |
|---|---|---|---|---|
| **T4** | **Lõi Thủy Triều Vực Thẳm** (`hullbreaker_abyssal_blade`) | **Hullbreaker** *(Heart of the Sea)* | `NECKLACE` / Tay Phụ | `+4.0 Oxy`, `+35% Bơi nhanh`, `+2.0 Độ Cứng Giáp`; kích hoạt *Dolphin's Grace* khi chạm nước. |
| **T3** | **Ấn Ký Gặt Hồn Morbex** (`morbex_magi_scythe`) | **Morbex** *(Amethyst Shard)* | `RING` / Tay Phụ | `+1.0 DMG`. Hạ gục quái (`10s CD`) thu Mảnh Hồn ban **Speed I + Absorption I (`5s`)**. |
| **T3** | **Nhãn Cầu Tiên Tri Farseer** (`farseer_watcher_claymore`) | **Farseer** *(Ender Eye)* | `NECKLACE` / Tay Phụ | `+0.4 Tầm Đánh`, `+1.5 May Mắn`. Tự động đánh dấu Glowing + Weakness I mọi quái `14b` mỗi `8s` khi cầm Tay Phụ. |
| **T2** | **Lõi Linh Hồn Bất Tử** (`immortal_lichblade`) | **The Immortal** *(Echo Shard)* | `BELT` / Tay Phụ | `+2.0 HP`, `+1.0 Giáp`. Khi tụt `<= 3 Tim` (**`45s CD`**): lập tức cứu nguy **Absorption II (`6s`) + Resistance II (`3s`)**! |
| **T2** | **Ấn Tín Đấu Trường Sa Ngã** (`challenger_royal_greatsword`) | **Fair Challenger** *(Gold Ingot)* | `RING` / Tay Phụ | `+1.0 DMG`, `+1.0 Giáp`. Thưởng đấu solo (không đồng đội `16b`): tự nhận **Resistance I**. |
| **T2** | **Bao Tay Thiết Kỵ** (`ironclad_counter_gauntlets`) | **Mega Knight** *(Iron Ingot)* | **`HANDS` (`/trip curios`)** | **0 chỉ số thụ động.** Nhận đòn quái/Boss tích **Chấn Lực (`1..3`, 10s, ICD 1.5s)**. Đủ 3 tầng → đòn cận chiến tiếp nổ **`+3.0` Phép** mục tiêu chính & sóng phản chấn `3b` (**`+2.0` Phép** + đẩy nhẹ tối đa 3 quái, `10s CD`, không ngắt Boss!). |

---

## 🔨 4. Bàn Tế Rèn 3D & Thần Binh Cổ Thư V2
- Cách thức hoạt động giữ nguyên 100% (tự mọc sau khi hạ Boss hoặc dựng tại căn cứ bằng **Lõi Bàn Tế**, **giữ nguyên 100% Phù Phép** của vật phẩm nền), nhưng bạn hãy xem **Thần Binh Cổ Thư V2** để biết đúng **Vật Phẩm Nền** cho từng món mới (`Kiếm/Rìu/Thỏi Sắt/Warped Fungus Stick/Heart of the Sea/Ender Eye/Echo Shard/...`).
- Bàn Tế Rèn Trip hoàn toàn độc lập với **Altar of the Accursed** của **Stellarity 6.0.1**.

---

## 💍 5. 16 Cổ Vật `/trip curios` & Trần Chống Cộng Dồn V2 (`TripMonogatariCore`)

- **Chống cộng dồn giữa Stellarity & Trip:** GUI `/trip curios` vẫn từ chối mọi trinket của Stellarity (giữ đúng hệ slot riêng). Do **đã bỏ cơ chế ăn 40 món SOL tăng máu**, `TripMonogatariCore` **mở trần không giới hạn cho Máu tối đa & Sát thương** của 6 ô Curios (`config.yml` đặt `0.0`), chỉ giữ trần các chỉ số tiện ích còn lại:
- **Tương thích Bia Mộ 3D `GravesX`:** 6 ô Curios được lưu riêng trong SQLite của `TripMonogatariCore` nên không bị rơi vào mộ khi chết; đồ trên người + 75% EXP được **GravesX** bảo quản an toàn 120 phút (`/graves`).
  - **Max Health:** **Không giới hạn** *(đã bỏ trần `+8.0 HP`)*
  - **Attack Damage:** **Không giới hạn** *(đã bỏ trần `+2.5`)*
  - **Armor:** trần **`+6.0`**
  - **Movement Speed:** trần **`+20%`**
  - **Luck:** trần **`+4.0`**
  - **Entity Reach:** trần **`+0.5 block`**

| # | ID | Tên Cổ Vật 3D / Phụ Kiện | Ô Curios | Chỉ Số V2 Đã Cân Bằng |
|---|---|---|---|---|
| 1 | `royal_boss_helm` | **Chiến Khôi Đại Đế** | `Head` | `+3.0 Giáp` & `+4.0 HP (+2 Tim)` |
| 2 | `demon_horn_crown` | **Vương Miện Sừng Ác Quỷ** | `Head` | `+1.0 Sát thương` & Giảm `50%` cháy |
| 3 | `witch_coven_hat` | **Mũ Phù Thủy Tam Tỷ** | `Head` | `+1.5 May Mắn` & `+2.0 HP (+1 Tim)` |
| 4 | `miner_lantern_hat` | **Mũ Thợ Mỏ Dạ Quang** | `Head` | `+25%` Tốc đào & `+1.0b` Tầm đào |
| 5 | `scuba_goggles` | **Kính Lặn Biển Sâu** | `Head` | `+6.0` Oxy & `+40%` Tốc bơi |
| 6 | `seraph_halo` | **Hào Quang Thiên Sứ** | `Head` | `-15%` Trọng lực & `+5.0b` Rơi an toàn |
| 7 | `crystal_heart` | **Trái Tim Pha Lê** | `Necklace` | `+4.0 HP (+2 Tim)` |
| 8 | `obsidian_skull` | **Đầu Lâu Hắc Diện Thạch** | `Necklace` | `+2.0 Độ cứng giáp` & Giảm `60%` cháy |
| 9 | `lucky_scarf` | **Khăn Choàng May Mắn** | `Necklace` | `+2.0 May Mắn` |
| 10 | `vampiric_ring` | **Nhẫn Huyết Tộc** | `Ring` | `+0.8 Sát thương` & `+2.0 HP (+1 Tim)` |
| 11 | `scarab_amulet` | **Bùa Bọ Hung Sa Mạc** | `Ring` | `+0.45b` Tầm đánh & `+6%` Tốc chạy |
| 12 | `cloud_in_a_bottle` | **Đám Mây Trong Chai** | `Belt` | `+22%` Nhảy cao & `+4.0b` Rơi an toàn |
| 13 | `power_glove` | **Găng Tay Cuồng Lực** | `Hands` | `+1.2 Sát thương` & `+8%` Tốc đánh |
| 14 | `digging_claws` | **Móng Vuốt Đào Hầm** | `Hands` | `+35%` Tốc đào khối |
| 15 | `running_shoes` | **Giày Lướt Gió Hermes** | `Boots` | `+12%` Tốc chạy & `+0.5b` Bước cao |
| 16 | `steadfast_spikes` | **Đinh Giày Vững Chãi** | `Boots` | `+35%` Kháng đẩy lùi & `+2.0 Giáp` |
