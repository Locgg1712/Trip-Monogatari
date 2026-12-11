# BOSS SYSTEM SPECIFICATION — TRIP MONOGATARI (PAPER 26.3)

> **Phiên bản tài liệu:** `v1.0-draft` (`SUPERSEDED` ở một số mục — xem [`../STATUS.md`](../STATUS.md))  
> **Nền tảng mục tiêu:** Paper **26.3** (Java 25 LTS) · **100% Vanilla Client 26.3 · Zero-Shader**  
> **Tài liệu liên quan:** [STATUS.md](../STATUS.md) · [HUONG_DAN_CHUYEN_MOD_TONG_QUAT.md](HUONG_DAN_CHUYEN_MOD_TONG_QUAT.md) · [DANH_SACH_BOSS_VA_TIM_MODEL.md](../inventory/DANH_SACH_BOSS_VA_TIM_MODEL.md)
>
> > [!WARNING]
> > **Đối chiếu nhanh với bản hiện tại (`STATUS.md`):**
> > - **Plugin duy nhất:** Đã hợp nhất thành **`TripMonogatariCore`** *(tên nháp `TripBossCore` không dùng; **Oraxen không bắt buộc**; bảng `boss_arenas`, `/bossmail`, `Boss Token (pity)` hiện ở trạng thái **`PROPOSED`**)*.
> > - **Scaling & Phase đã `SUPERSEDED` bởi Rework V1:** Thay scale tuyến tính & Phase 3 `30%` bằng đường cong giảm dần $HP = Base \times (1 + a \times (N - 1)^b)$ và mốc **`<65%` Phase 2 / `<45%` Ultimate / `<35%` Phase 3 Enrage**.
> > - **`Tru.e Ending` & 7 boss ngoài danh sách 20** (`Void Conjurer`, `The Royal`, `Deep One`, `Umbraeus`, `Kharzûl`, `Storm Titan`, `Event Boss`): **`REJECTED / FUTURE BACKLOG`** *(Rồng Ender dùng bản đại tu `Stellarity 6.0.1`, không nằm trong 20 Boss Trip; `Royal Guard` = Mini-Boss Tier 2; `Master Samurai / Shogun` = 1 mob `TRIP_BOSS_MASTER_SAMURAI`)*.

---

## 1. Tổng quan hệ thống (Overview)

### 1.1. Mục tiêu
Xây dựng một **Hệ thống Boss RPG chuẩn hóa, mở rộng được** trên **Paper 26.3** để tái hiện và nâng tầm toàn bộ trải nghiệm săn Boss của modpack *Trip Monogatari* (`Alex's Mobs`, `Alex's Caves`, `Illager Additions`, `Gravestone Dungeons`, `Tru.e Ending`, `The Undead Revamped`) mà **người chơi chỉ cần vào bằng Minecraft Vanilla 26.3** (tự động nhận Resource Pack).

### 1.2. Phạm vi hệ thống
- **Bao gồm:** Quản lý Model 3D & Animation, Phân loại Boss (6 cấp), Chỉ số & Scaling theo tổ đội, AI & Kỹ năng nhiều Phase, Hệ thống Spawn/Triệu hồi & Đấu trường Dungeon, Cơ chế Loot công bằng chống cướp đồ, UI/UX chiến đấu, Party & Bảng xếp hạng sát thương, Lưu trữ Database, Chống Exploit/Lag và Quy trình QA.
- **Ngoài phạm vi tài liệu này:** Hệ thống Nông trại/Nấu ăn (`Farmer's Delight`), Giao thương/Kinh tế tổng thể, và Cơ chế kỹ nghệ (`Create`).

### 1.3. Đối tượng người chơi & Định hướng RPG
- **Đối tượng:** Nhóm bạn / cộng đồng server riêng (1–30 người chơi online đồng thời; tổ đội săn Boss từ **1–6 người**).
- **Định hướng RPG:**
  - **Đọc chiêu & Né đòn (Telegraph-first Combat):** Mọi kỹ năng sát thương lớn đều có hoạt ảnh lấy đà (*Anticipation*), vùng cảnh báo AoE trên mặt đất và âm thanh báo trước `0.8s–1.8s` — hạn chế tối đa tình trạng Boss "đứng chém trao đổi máu" nhàm chán.
  - **Tiến trình theo Tier (Tier 1 → Tier 5):** Đánh Boss cấp thấp rớt nguyên liệu/mắt/chìa khóa mở khóa trang bị 3D (*Oraxen*) và nghi thức triệu hồi Boss cấp cao hơn.
  - **Không Pay-to-Win, công bằng khi đánh nhóm:** Mọi người chơi đóng góp thực sự (gây sát thương, tank, hồi máu) đều nhận túi thưởng cá nhân tương xứng.

---

## 2. Kiến trúc kỹ thuật (Architecture)

### 2.1. Sơ đồ luồng giao tiếp hệ thống

```mermaid
flowchart LR
    Client["Vanilla MC 26.3 Client"] <-->|"Packets + Merged RP"| Paper["Paper 26.3 Core"]
    Paper --> MM["MythicMobs 5.14+\n(AI, Skills, Phases, Threat)"]
    Paper --> BM["BetterModel (MIT, 26.3)\nhoặc ModelEngine R4\n(3D Models, Anim, Hitboxes)"]
    Paper --> Oraxen["Oraxen 1.221+\n(3D Weapons, Relics, RP Host)"]
    Paper --> CorePlugin["TripBossCore (Custom Java Plugin)\n(Scaling, Arena, Instanced Loot, Party, DB)"]
    Paper --> DP["Datapacks 26.3\n(Tru.e Ending, Dungeon Structures)"]

    MM <-->|"Model / State / VFX Part"| BM
    MM <-->|"Custom Events & Loot Hook"| CorePlugin
    CorePlugin <-->|"Item Drops & Summon Keys"| Oraxen
    CorePlugin <-->|"SQLite / YAML Persistence"| DB[("Database\nboss_system.db")]
    CorePlugin <-->|"Placeholders %tripboss_*%"| PAPI["PlaceholderAPI + VaultUnlocked"]
    BM -->|"Model Assets"| RP["Unified Resource Pack\n(Oraxen + BetterModel + Sounds)"]
    Oraxen --> RP
    RP --> Client
```

### 2.2. Vai trò từng thành phần

| Thành phần | Công nghệ / Phiên bản | Trách nhiệm chính |
|---|---|---|
| **Server Core** | **Paper 26.3** (Java 25 LTS) | Xử lý thế giới, entity gốc, packet mạng, Adventure UI (`BossBar`, `MiniMessage`). |
| **Model & Animation Engine** | **BetterModel** *(khuyên dùng — miễn phí, hỗ trợ gốc Paper 26.3)* hoặc **ModelEngine R4** | Nạp `.bbmodel`, dựng entity bằng `item_display` packet, chạy animation mượt, đồng bộ sub-hitbox (`b_`, `ob_`, `hit_`) & điểm phát VFX (`vfx_`). |
| **Boss AI & Skill Engine** | **MythicMobs 5.14.0** *(có sẵn trong `server-plugins/`)* | Định nghĩa mob, AI mục tiêu, danh sách kỹ năng, cooldown, chuyển phase HP, âm thanh & hạt particle. |
| **Custom Items & RP Compiler** | **Oraxen 1.221.0** *(có sẵn)* | Quản lý vũ khí 3D (kiểu *Blades of Majestica*), giáp, đá triệu hồi Boss, vật phẩm rơi độc quyền; **gộp & phát Resource Pack duy nhất** (SHA-1) xuống client. |
| **Companion Boss Plugin** | **`TripBossCore`** *(Custom Java Plugin gọn nhẹ)* | Đảm nhiệm những phần MythicMobs Free thiếu hoặc khó bảo trì: Scaling HP động theo số người, Đấu trường & chống cheese, Túi thưởng cá nhân (Instanced Loot), Bảng xếp hạng Damage, Cooldown hồi sinh bền vững (SQLite), Tương thích Party & PlaceholderAPI. |
| **Datapack 26.3** | `Tru.e Ending` + Structure Packs | Giữ nguyên cấu trúc Dungeon (`Gravestone Dungeons`, YUNG's, IDAS) và nâng cấp Rồng Ender vanilla. |
| **Plugin phụ trợ** | `PlaceholderAPI`, `VaultUnlocked`, `Multiverse-Core`, `EssentialsX`, `Chunky` | Biến hiển thị HUD/Scoreboard, tiền tệ thưởng, quản lý thế giới/Dungeon riêng, pre-gen map. |

### 2.3. Hợp đồng giao tiếp (Integration Contract)
1. **MythicMobs ↔ BetterModel/ModelEngine:** Mọi Boss YAML gọi model qua ID chuẩn hóa (ví dụ `trip_void_worm`) và bắn hiệu ứng từ xương định vị (`vfx_mouth`, `vfx_hand_r`, `vfx_core`) thay vì tâm entity.
2. **MythicMobs ↔ TripBossCore:** Lắng nghe `MythicMobSpawnEvent`, `MythicMobDeathEvent`, `EntityDamageByEntityEvent` để tính sát thương đóng góp, kích hoạt Scaling, khóa/mở cửa đấu trường và cấp Instanced Loot.
3. **Oraxen ↔ BetterModel (Gộp Resource Pack):** Quy trình build tự động gộp thư mục `assets/` của BetterModel (model + texture + shader/font) vào pack của Oraxen → xuất 1 file `.zip` duy nhất kèm mã hash SHA-1 gửi tới Vanilla Client.

---

## 3. Quản lý Boss Model (Model Management)

### 3.1. 4 Nguồn Model hợp lệ
1. **Chuyển đổi từ `.geo.json` + `.animation.json` có sẵn trong `mod-source/`:** `Illager Additions`, `The Undead Revamped`, `Oh The Biomes We've Gone` (server riêng phi thương mại).
2. **Tải miễn phí / Mua từ Marketplace uy tín:** `MCModels`, `BuiltByBit`, `MythicCraft`, `Phaven Studio`, `Modrinth`, `Sketchfab`, `itch.io` (vũ khí tham khảo thêm `Realm of Majestica / Blades of Majestica`).
3. **Tự dựng `.bbmodel` theo Skill `minecraft-rpg-3d-modeling`:** Áp dụng cho các Boss độc trưng không có sẵn bản chuẩn (nhóm `Alex's Mobs`, `Alex's Caves`).
4. **Vanilla Model + Datapack / VFX:** `Ender Dragon (Tru.e Ending)`, `Wither`, `Warden`.

### 3.2. Quy chuẩn kỹ thuật Model, Texture, Animation, VFX & Sound

| Hạng mục | Quy chuẩn bắt buộc |
|---|---|
| **Định dạng gốc** | Blockbench 5.0 `.bbmodel` (`model_format: "free"`, `box_uv: false`, hướng mặt về **Bắc `-Z`**, chân chạm **`Y = 0`**). |
| **Ngân sách hình học** | Boss thường: **10–24 bone / 30–65 chi tiết**; Boss khổng lồ: **≤ 35 bone / ≤ 110 chi tiết**. Không có part bay rời (`floating = 0`), không lỗi gương (`mirror = 0`). |
| **Texture** | PNG chuẩn lũy thừa 2 (`64×64`, `128×128`, tối đa `256×256`), không viền tối 1px quanh mặt khối, có bản phát sáng Emissive (`_e.png` / kênh glow) cho mắt, lõi, vết nứt năng lượng. |
| **Tag xương (Bone Tags)** | `h_` / `hi_` (xoay đầu), `b_` / `ob_` / `hit_` (hitbox phụ & vùng điểm yếu), `p_` / `seat_` (ngồi/cưỡi), `tag_` / `mtag_` (tên trên đầu), `li` / `ri` (vũ khí cầm tay), `vfx_*` (điểm phát skill). |
| **Bộ Animation tối thiểu** | `idle` (loop 2–3s), `walk` hoặc `fly`/`swim` (loop), `attack_1` (melee), `skill_1` (đòn đặc trưng), `roar` / `phase` (chuyển giai đoạn), `death` (once). Tuân thủ nhịp *40–50% Anticipation → 10–15% Strike → 35–45% Follow-through*. |
| **VFX & Sound** | Âm thanh chuẩn `.ogg` mono (cho âm 3D có khoảng cách) & stereo (cho nhạc nền Boss), tần số `44.1kHz`, lưu dưới `assets/trip_monogatari/sounds/boss/<boss_id>/`. VFX tách thành particle MythicMobs + model hiệu ứng (`shockwave`, `beam`, `slash`). |

### 3.3. Quy chuẩn đặt tên & Cấu trúc thư mục
- **ID chuẩn (snake_case, không dấu, không khoảng trắng):**
  - Model: `trip_<boss_id>.bbmodel` (ví dụ: `trip_void_worm.bbmodel`, `trip_shogun.bbmodel`)
  - Animation: `animation.<boss_id>.<action>` (ví dụ: `animation.void_worm.attack_bite`)
  - MythicMobs ID: `TRIP_BOSS_<NAME>` (ví dụ: `TRIP_BOSS_VOID_WORM`)
  - Oraxen Item ID: `trip_<boss_id>_<item>` (ví dụ: `trip_void_worm_mandible`, `trip_forsaken_scythe`)
  - Sound ID: `trip_monogatari:boss.<boss_id>.<event>` (`spawn`, `roar`, `attack`, `phase`, `death`, `music`)
- **Cây thư mục chuẩn trong workspace:**
  ```text
  models/bosses/<boss_id>/
    ├── trip_<boss_id>.bbmodel
    ├── textures/<boss_id>.png (+ _e.png)
    ├── previews/<boss_id>_3q.png (_front.png, _side.png)
    └── metadata.yml (nguồn gốc, license, tác giả, phiên bản kiểm định)
  ```

---

## 4. Phân loại Boss (Boss Classification)

Hệ thống chia **6 cấp độ Boss/Quái đặc biệt**, ánh xạ trực tiếp từ danh sách thực tế của `Trip Monogatari`:

| Cấp | Ký hiệu | Số người khuyến nghị | Boss Bar & Thông báo | Ví dụ cụ thể trong Trip Monogatari |
|---|---|---|---|---|
| **1. Elite Mob** | `ELITE` | 1 người | Không Boss Bar (chỉ tên màu + hào quang nhẹ) | `Deep One Knight/Mage`, `Master Samurai`, `Royal Guard`, `Blastioner`, `Bone Serpent`, `Murmur`, `Forgotten`, `Naga`, `Shadow Walker` |
| **2. Mini Boss** | `MINI_BOSS` | 1–2 người | Boss Bar tầm gần (24 block), không thông báo toàn server | `Warped Mosco` *(bản thường)*, `Magnetron`, `Boss Witch Sisters`, `Fair Challenger`, `Void Conjurer`, `Farseer`, `Mimic` |
| **3. Dungeon Boss** | `DUNGEON_BOSS` | 1–4 người | Boss Bar phạm vi đấu trường (48 block), khóa phòng khi đánh | `Blazing Devil`, `Grimgar`, `The Blighted Marrow`, `Morbex`, `The Forsaken`, `The Immortal`, `The Royal` |
| **4. Raid Boss** | `RAID_BOSS` | 2–6 người | Boss Bar toàn khu Raid (64 block), xuất hiện ở đợt cuối Raid | `Shogun` (Illager Raid), `Mega Knight`, `Redstone Golem` |
| **5. World Boss** | `WORLD_BOSS` | 3–8 người | Boss Bar phạm vi lớn (96 block) + **Thông báo toàn server** khi xuất hiện & bị hạ | `Void Worm` (The End), `Tremorzilla` (Toxic Caves), `Hullbreaker` (Abyssal Chasm), `Luxtructosaurus` (Primordial Caves), `Ender Dragon (Tru.e Ending)` |
| **6. Event Boss** | `EVENT_BOSS` | Toàn server (4–15+) | Thông báo đếm ngược toàn server, bảng xếp hạng sát thương công khai | Boss Sự kiện định kỳ / Huyết Nguyệt / Vết Nứt Hư Không *(ví dụ: Umbraeus Void Hydra, Kharzûl Ash Titan, Storm Titan)* |

---

## 5. Chỉ số Boss (Stats System)

### 5.1. Ma trận chỉ số cơ sở theo Tier tiến trình

| Tier | Khu vực / Giai đoạn | Cấp đồ người chơi chuẩn | HP Cơ sở (`MINI` / `DUNGEON` / `WORLD`) | Sát thương cơ sở (Normal / Skill) | Giáp / Giảm sát thương | Tốc độ (`movement_speed`) | Kháng đẩy lùi (`KB_Res`) |
|---|---|---|---|---|---|---|---|
| **Tier 1** | Overworld / Hang thường / Làng | Sắt – Kim cương sớm | `150` / `300` / `500` | `7` / `12` | `4` (15%) | `0.26–0.32` | `0.50` |
| **Tier 2** | Dungeon sâu / Raid / Biển | Kim cương Enchant | `260` / `550` / `900` | `10` / `18` | `8` (25%) | `0.28–0.34` | `0.70` |
| **Tier 3** | Nether / Hang Độc / Hang Từ | Netherite cơ bản | `400` / `850` / `1,500` | `14` / `24` | `12` (32%) | `0.28–0.36` | `0.85` |
| **Tier 4** | Hang Vực Sâu / Hang Bóng Tối / The End | Netherite max + Relic | `600` / `1,200` / `2,400` | `18` / `32` | `15` (40%) | `0.30–0.38` | `0.95` |
| **Tier 5** | Endgame / World Event / True Ending | Bộ Boss Relic + Vũ khí 3D | `900` / `2,000` / `4,000+` | `22` / `40` | `18` (45%) | `0.30–0.40` | `1.00` |

### 5.2. Hệ thống Kháng nguyên tố & Điểm yếu (Resistances)
Mỗi Boss mang bảng hệ số sát thương (`Damage Modifiers`):
- `FIRE / LAVA` (ví dụ: `Blazing Devil`, `Luxtructosaurus` miễn nhiễm `0.0×`, nhận thêm `1.25×` từ sát thương Băng/Nước).
- `PROJECTILE` (chống đứng xa bắn cung vô hạn: đa số Dungeon/World Boss nhận `0.65×` sát thương cung ở khoảng cách > 20 block, hoặc kích hoạt kỹ năng dịch chuyển/kéo vào).
- `EXPLOSION / FALL / SUFFOCATION / CRAMMING` (miễn nhiễm `0.0×` để chống cheese bẫy giường, đẩy rơi, ngạt cát/sỏi).
- `MAGIC / POISON / WITHER` (tùy chủ đề Undead/Void/Toxic).

### 5.3. Công thức Scaling động theo số lượng người chơi (`N`)
Khi Boss bước vào giao chiến (hoặc mỗi 10s kiểm tra số người chơi hợp lệ `N` trong bán kính chiến đấu, tối đa tính đến `N_max = 10`):
- **Máu tối đa (HP Scaling):**
  $$HP_{\text{final}} = HP_{\text{base}} \times \big(1 + k_{hp} \times (N - 1)\big)$$
  Trong đó $k_{hp} = 0.45$ cho `DUNGEON_BOSS` / `RAID_BOSS`, và $k_{hp} = 0.60$ cho `WORLD_BOSS` / `EVENT_BOSS`. Khi `N` tăng giữa trận, giữ nguyên **tỷ lệ % HP hiện tại** để không gây cảm giác Boss tự hồi máu bất công.
- **Sát thương (Damage Scaling nhẹ):**
  $$DMG_{\text{final}} = DMG_{\text{base}} \times \big(1 + 0.08 \times \min(N - 1, 6)\big)$$
  *(Tăng nhẹ tối đa +48% để tránh 1-shot người chơi khi đánh đông).*
- **Level Boss (tùy chọn theo độ sâu/khoảng cách spawn):** Hỗ trợ biến `Level 1–5` trong MythicMobs (`+15% HP`, `+8% DMG` mỗi level) cho Elite & Mini-Boss ngoài thế giới mở.

---

## 6. AI và hành vi (AI System)

### 6.1. Máy trạng thái hành vi (Finite State Machine)

```mermaid
stateDiagram-v2
    [*] --> IDLE
    IDLE --> DETECT: Người chơi vào Aggro Radius
    DETECT --> ENGAGE: Hoạt ảnh Roar/Intro xong
    ENGAGE --> TELEGRAPH: Chọn Skill hợp lệ (đủ CD + khoảng cách)
    TELEGRAPH --> CAST: Hết thời gian báo chiêu (0.8–1.8s)
    CAST --> RECOVER: Gây sát thương/VFX xong
    RECOVER --> ENGAGE: Hết hậu chiêu (GCD)
    ENGAGE --> PHASE_SHIFT: HP chạm ngưỡng Phase (65% / 30%)
    PHASE_SHIFT --> ENGAGE: Kết thúc i-frame & mở bộ chiêu mới
    ENGAGE --> ENRAGE: Hết thời gian giao chiến (Enrage Timer)
    ENGAGE --> RESET: Không còn người chơi / Ra ngoài Leash Radius
    RESET --> IDLE: Dịch chuyển về tâm + hồi 100% HP
    ENGAGE --> DEATH: HP <= 0
    DEATH --> [*]
```

### 6.2. Quy tắc hành vi chi tiết
1. **Phát hiện & Kéo mục tiêu (Detection & Threat Table):**
   - Bán kính phát hiện: `16` block (`MINI_BOSS`), `24–32` block (`DUNGEON_BOSS`), `48` block (`WORLD_BOSS`).
   - Sử dụng **Bảng hận thù (Threat Table)** của MythicMobs: Tank mặc giáp nặng / gây sát thương cận chiến gần giữ Aggro chính; Boss thỉnh thoảng (mỗi 20–30s) bắn 1 kỹ năng nhắm ngẫu nhiên vào **người chơi đứng xa / bắn cung / hồi máu** để mọi vị trí đều phải di chuyển.
2. **Di chuyển & Chống kẹt địa hình (Pathfinding & Anti-Stuck):**
   - Boss cận chiến cỡ lớn tự động **lướt / nhảy vồ / kéo người chơi** nếu không chạm được mục tiêu sau `4 giây` (xử lý triệt để người chơi xây cột cao 4 block đứng chém).
   - Boss bay/bơi (`Void Worm`, `Hullbreaker`, `Ender Dragon`) dùng AI bay/lượn theo quỹ đạo vòng cung, định kỳ lao xuống (dive) tạo cửa sổ để người chơi cận chiến đánh trả.
3. **Né tránh & Phòng thủ chủ động:** Boss nhanh nhẹn (`Shogun`, `The Forsaken`, `Morbex`) có kỹ năng lùi bước/dịch chuyển chớp nhoáng kèm khung phản đòn (*Parry/Counter*) hoặc dựng khiên tạm thời.
4. **Triệu hồi lính (Summon Cap):** Luôn giới hạn số quái đệ tối đa cùng lúc (ví dụ tối đa `4–6` con); khi Boss chết hoặc Reset, toàn bộ quái triệu hồi bị xóa sạch để không gây lag.
5. **Dây xích đấu trường (Leash & Anti-Kite):** Nếu Boss bị kéo quá `Leash Radius` (ví dụ `32–48` block từ tâm spawn) quá `6 giây`, Boss bật trạng thái bất tử tạm thời, dịch chuyển về tâm và hồi đầy máu.

---

## 7. Kỹ năng (Skill System)

### 7.1. Phân loại 7 nhóm kỹ năng chuẩn

| Nhóm kỹ năng | Mục đích thiết kế | Thời gian báo chiêu | Cooldown chuẩn |
|---|---|---|---|
| **1. Normal Attack** | Đòn đánh thường (cận chiến/cắn/quét) có animation rõ ràng | `0.3–0.5s` | `1.5–2.5s` |
| **2. Ground AoE** | Vòng tròn / Hình nón / Đường thẳng cảnh báo đỏ trên mặt đất trước khi nổ/dậm đất | `1.0–1.6s` | `8–14s` |
| **3. Projectile / Beam** | Cầu lửa, tinh thể hư vô, sóng âm, tia laser hạt nhân bắn ra từ xương `vfx_mouth` | `0.8–1.5s` | `6–12s` |
| **4. Mobility / Gap-Closer** | Lao tới (Charge), Nhảy dậm (Leap Slam), Dịch chuyển sau lưng | `0.7–1.0s` | `10–16s` |
| **5. Summon / Hazard** | Triệu hồi đệ tử, tạo vũng độc/nham thạch/gai trồi từ đất | `1.2–1.5s` | `20–35s` |
| **6. Passive Aura** | Hào quang thụ động (bỏng nhiệt gần Boss, phản gai, hồi máu khi đứng trong vũng năng lượng) | Liên tục (tick mỗi 1–2s) | Không |
| **7. Ultimate** | Tuyệt kỹ diện rộng cấp Phase 2/3, bắt buộc thực hiện cơ chế né/trốn/phá trụ | `2.0–3.0s` | `35–60s` |

### 7.2. Cơ chế Combo, Trọng số & Global Cooldown (GCD)
- **Global Cooldown (GCD):** Sau khi tung xong 1 kỹ năng lớn, Boss bắt buộc nghỉ `2.0s–3.0s` trước khi tung kỹ năng lớn tiếp theo — chống lỗi Boss xả 3 chiêu AoE chồng lên nhau gây chết không kịp phản ứng.
- **Combo chuỗi (Chained Skills):** Hỗ trợ chuỗi 2–3 đòn có nhịp (ví dụ `Shogun`: *Lao chém ngang → Đập kiếm tạo sóng kiếm khí*; `Warped Mosco`: *Chụp hất tung → Đập đất AoE*).
- **Chọn chiêu theo điều kiện (Conditional AI):**
  - Mục tiêu `< 5 block` → ưu tiên Normal / Ground AoE / Knockback Cleave.
  - Mục tiêu `6–20 block` → ưu tiên Projectile / Gap-Closer.
  - Mục tiêu `> 20 block` hoặc ở độ cao `ΔY > 4` → ưu tiên Pull / Teleport / Anti-Pillar Beam.

---

## 8. Phase và cơ chế chiến đấu (Combat Mechanics)

### 8.1. Cấu trúc đa giai đoạn (Multi-Phase theo % HP)
- **Mini-Boss:** 1–2 Phase (`100% → 40%`).
- **Dungeon / Raid / World Boss:** Chuẩn **3 Phase** (hoặc 2 Phase đậm cơ chế):
  - **Phase 1 (`100% – 65% HP`):** Dạy người chơi bộ chiêu cơ bản (Normal + 2 Skill chính).
  - **Phase 2 (`65% – 30% HP`):** Boss gầm chuyển giai đoạn → bật **Bất tử ngắn (`2.5s i-frame`)** + đẩy nhẹ người chơi ra + đổi ánh sáng/animation (`glow` mạnh hơn), mở khóa Skill nâng cao & cơ chế tương tác.
  - **Phase 3 (`< 30% HP` — Desperation):** Tăng `15%` tốc độ đánh, giảm `20%` cooldown skill, mở khóa **Ultimate** và hiệu ứng môi trường (sấm sét, tro bụi, tiếng tim đập).

### 8.2. Cơ chế đặc biệt, Điểm yếu & Trạng thái
1. **Điểm yếu theo bộ phận (Weak-Point Hitbox):** Dùng xương `hit_head` / `hit_core` (BetterModel/ModelEngine) để đòn đánh trúng đầu hoặc lõi phát sáng gây **`1.35×` sát thương** kèm âm thanh "crit" và hạt tia lửa.
2. **Phá giáp / Choáng (Stagger / Break Bar):** Một số Boss (`Tremorzilla`, `Redstone Golem`, `Luxtructosaurus`) có thanh trạng thái phá giáp hoặc cột trụ/tinh thể cần phá; khi bị phá, Boss **choáng `4 giây`** và nhận `1.5×` sát thương.
3. **Ngắt chiêu (Interrupt):** Khi Boss đang tụ lực Ultimate, nếu người chơi gây đủ ngưỡng sát thương (hoặc phá vật thể triệu hồi) trong `2.5s`, đòn Ultimate bị hủy và Boss bị phản chấn.
4. **Enrage (Cuồng nộ chống kéo dài vô hạn):**
   - `DUNGEON_BOSS`: Soft Enrage ở phút thứ **8**, Hard Enrage ở phút thứ **10** (`+100%` sát thương, miễn nhiễm hồi chiêu).
   - `WORLD_BOSS / EVENT_BOSS`: Enrage ở phút thứ **15**.

---

## 9. Spawn và Dungeon (Spawn System)

### 9.1. 4 Hình thức xuất hiện Boss

| Hình thức | Áp dụng cho | Cơ chế kích hoạt |
|---|---|---|
| **1. Triệu hồi theo Nghi thức (Altar / Summon Item)** | `Void Worm`, `Warped Mosco`, `Tremorzilla`, `Luxtructosaurus` | Người chơi chế tạo/tìm vật phẩm triệu hồi (Oraxen) và đặt/ném tại đúng Biome hoặc Bàn tế → tạo hiệu ứng triệu hồi `3s` trước khi Boss xuất hiện. |
| **2. Phòng Boss trong Dungeon (Trigger Zone)** | 4 Boss `Gravestone Dungeons`, `The Forsaken`, `The Immortal`, `The Royal` | Bước vào phòng Boss có khối kích hoạt/marker → đóng cổng bằng rào chắn hạt năng lượng, hiển thị tiêu đề Boss & bắt đầu chiến đấu. |
| **3. Tự nhiên / Raid theo điều kiện** | `Shogun`, `Mega Knight`, `Redstone Golem`, `Hullbreaker`, `Magnetron`, `Mimic` | Xuất hiện ở đợt cuối Raid làng, hoặc spawn giới hạn theo mật độ trong Biome đặc thù (có kiểm tra không trùng 2 Boss trong bán kính 128 block). |
| **4. Lịch sự kiện (Scheduled Event)** | `EVENT_BOSS` | Spawn tự động theo lịch (ví dụ 20:00 tối Thứ 7) tại Đấu trường Sự kiện hoặc tọa độ ngẫu nhiên công bố trước `5 phút`. |

### 9.2. Quản lý Đấu trường, Hồi sinh & Giới hạn người chơi
- **Thời gian hồi sinh (Respawn Cooldown):**
  - `MINI_BOSS`: `15–30 phút`.
  - `DUNGEON_BOSS`: `45–60 phút` (hoặc hồi sinh ngay khi dùng Chìa khóa Dungeon tái đấu tại bàn tế).
  - `WORLD_BOSS`: `2–4 giờ` (trừ Boss triệu hồi bằng vật phẩm hiếm thì cooldown bàn tế là `10 phút` để chống spam lag).
- **Bảo vệ đấu trường (Arena Protection):** Trong phạm vi phòng Boss đang giao chiến: chặn đặt/phá block (trừ block tạm được phép), chặn đổ nước/lava, chặn nổ phá địa hình (`mobGriefing` giả lập theo vùng), chặn dùng Ender Pearl xuyên tường thoát/vào lỗi, chặn `/home` / `/tp` vào giữa trận nếu vượt quá giới hạn người chơi.
- **Giới hạn người chơi đấu trường Dungeon:** Tối đa `6 người` trong 1 phiên Dungeon Boss (World/Event Boss không giới hạn nhưng áp trần Scaling ở `N = 10`).

---

## 10. Loot và phần thưởng (Reward System)

### 10.1. Kiến trúc Drop Table 4 tầng
1. **Guaranteed Drop (100%):** Nguyên liệu Boss (vảy, xương, lõi năng lượng), điểm kinh nghiệm (XP) và tiền tệ thưởng (`VaultUnlocked`).
2. **Tiered Rare Drop (5% – 25%):** Vũ khí 3D độc quyền (*Oraxen*, phong cách *Blades of Majestica*), mảnh giáp/Relic đặc trưng, sách phù phép hiếm.
3. **Cosmetic / Trophy Drop (2% – 10%):** Đầu Boss trưng bày, tượng/cờ kỷ niệm, thú cưỡi/pet hoặc danh hiệu (Title).
4. **First-Kill Bonus (1 lần duy nhất mỗi người chơi):** Rương thưởng mở khóa cột mốc tiến trình + thành tựu (Advancement) + công thức chế tạo Tier tiếp theo.

### 10.2. Chống cướp đồ & Chia thưởng công bằng (Instanced Personal Loot)
- **Không thả vật phẩm hiếm trực tiếp xuống đất cho ai nhanh tay nhặt!**
- Khi Boss chết, `TripBossCore` tổng hợp danh sách người chơi đủ điều kiện nhận thưởng và phát trực tiếp **Túi chiến lợi phẩm Boss (Boss Loot Bag)** vào túi đồ (hoặc Hòm thư `/bossmail` nếu túi đầy) cho từng người hợp lệ:
  - **Điều kiện hợp lệ (Participant Threshold):** Gây ít nhất **`5%` tổng sát thương** (hoặc `>= 3%` đối với World/Event Boss đông người), **HOẶC** thực hiện vai trò **Tank** (chịu sát thương từ Boss `>= 8%` tổng sát thương Boss gây ra) / **Healer** (hồi máu/buff cho đồng đội trong phạm vi đấu trường).
  - **Thưởng Top Sát Thương:** Top 1 nhận `+25%` tỷ lệ rơi đồ hiếm (Luck bonus) + thêm nguyên liệu; Top 2 `+15%`; Top 3 `+10%`.
  - **Hệ thống Bảo hiểm chống đen (Pity / Token System):** Mỗi lần hạ Boss rơi `1–3 Boss Token` (không thể giao dịch hoặc tùy cấu hình). Gom đủ `5–8 Token` có thể đổi trực tiếp vũ khí 3D độc quyền của Boss đó tại NPC/Thợ rèn — đảm bảo **không bao giờ đánh 30 lần vẫn trắng tay**.

---

## 11. Giao diện người chơi (UI/UX)

Tất cả dùng chuẩn **Adventure API (`MiniMessage`) + Resource Pack Vanilla 26.3** (không cần mod client):

1. **Boss Bar tùy biến:**
   - Hiển thị: `[Icon cấp Boss] Tên Boss (Tier) — HP hiện tại / HP tối đa (XX%) — Phase I/II/III`.
   - Đổi màu động theo giai đoạn: Xanh/Vàng (Phase 1) → Cam (Phase 2) → Đỏ rực nhấp nháy (Phase 3 / Enrage).
2. **Cảnh báo kỹ năng & Vùng AoE:**
   - **ActionBar + Title phụ:** Hiện tên chiêu khi Boss bắt đầu tụ lực (ví dụ: `⚠ [Tremorzilla] Đang tụ Tia Hạt Nhân!`).
   - **Vùng cảnh báo mặt đất (Ground Telegraph):** Vòng tròn/đường thẳng bằng `text_display` / `item_display` (vòng phép phát sáng) hoặc hạt `DUST` màu đỏ thu hẹp dần về thời điểm nổ để người chơi nhìn cực rõ cả khi tắt shader.
3. **Âm thanh & Nhạc Boss:** Tự động phát nhạc nền Boss (tái sử dụng `Boss Music Mod` / `Tru.e Ending` `.ogg` trong RP) khi vào vùng Boss và ngắt mượt khi Boss chết hoặc rời vùng.
4. **Bảng xếp hạng sát thương cuối trận (Combat Summary):**
   - Sau khi hạ Boss, gửi bảng gọn gàng trong khung chat cho tất cả người tham gia:
     - Thời gian tiêu diệt, tổng HP Boss.
     - **Top 5 Sát thương** (`#1 Tên — 1,240 DMG (42.5%)`), cùng dòng riêng báo vị trí & % đóng góp của chính người chơi nếu ngoài Top 5.
     - Trạng thái phần thưởng đã gửi vào túi đồ / `/bossmail`.

---

## 12. Multiplayer và Party System

### 12.1. Liên kết Tổ đội (Party)
- Hỗ trợ Party gọn nhẹ ngay trong `TripBossCore` (hoặc tích hợp plugin Party ngoài qua API): `/party create`, `/party invite`, `/party accept`, `/party leave`.
- **Lợi ích khi đánh Boss theo Party (tối đa 6 người):**
  - Tắt Friendly Fire (không chém nhầm đồng đội trong đấu trường).
  - Chia sẻ điều kiện tham gia tối thiểu tốt hơn cho vai trò Hỗ trợ/Tank trong cùng Party (nếu cả Party đóng góp đủ tổng sát thương).
  - Thành viên cùng Party được ưu tiên vào chung phòng Dungeon khi cổng đóng.

### 12.2. Xử lý người chơi tử vong (Death & Re-entry Rules)
- **Trong trận World Boss / Event Boss:** Người chơi chết vẫn **giữ nguyên điểm sát thương đã đóng góp** trong vòng `90 giây` nếu chạy/quay lại vùng chiến đấu; nếu Boss chết trong lúc người chơi đang hồi sinh (trong cửa sổ `60 giây`), vẫn nhận thưởng bình thường.
- **Trong trận Dungeon Boss:**
  - Nếu **còn ít nhất 1 thành viên sống** trong phòng: Boss tiếp tục đánh; người chơi chết chờ hồi sinh ngoài cửa hoặc dùng giới hạn tối đa `1–2 mạng tái nhập` (tùy độ khó Dungeon) để tránh lối chơi "chết rồi chạy lại vô hạn không sợ thua".
  - Nếu **toàn đội chết hết (Party Wipe):** Sau `5 giây`, Boss Reset về trạng thái đầy máu, mở cửa phòng để đội chuẩn bị lại.

---

## 13. Persistence và Database

### 13.1. Công nghệ lưu trữ
- **Mặc định (Server 1 node Paper 26.3):** **SQLite** (`plugins/TripBossCore/data/boss_system.db`) với truy vấn bất đồng bộ (Async I/O) — không cần cài MySQL rời, sao lưu chỉ cần copy 1 file, dễ nâng cấp lên MySQL/MariaDB nếu sau này mở nhiều cụm server.
- **File cấu hình đọc được bằng tay (YAML):** Toàn bộ định nghĩa Boss Tier, Scaling, Loot Table, Pity Exchange và vị trí Đấu trường lưu dạng YAML để dễ chỉnh cân bằng nhanh.

### 13.2. Lược đồ bảng dữ liệu cốt lõi (Schema)

| Bảng | Khóa chính | Dữ liệu lưu trữ |
|---|---|---|
| `boss_arenas` | `arena_id` | `boss_id`, `world`, `x, y, z`, `radius`, `leash_radius`, `respawn_seconds`, `next_spawn_epoch`, `state` (`READY`/`ACTIVE`/`COOLDOWN`) |
| `player_boss_stats` | `(player_uuid, boss_id)` | `kills`, `deaths`, `best_damage`, `fastest_kill_ms`, `first_kill_epoch`, `pity_tokens` |
| `boss_kill_history` | `kill_id` | `boss_id`, `arena_id`, `killed_at`, `duration_ms`, `participant_count`, `top_damagers_json` |
| `boss_mail_rewards` | `mail_id` | `player_uuid`, `boss_id`, `items_serialized`, `created_at`, `claimed` (chống mất đồ khi full túi hoặc rớt mạng ngay lúc Boss chết!) |

### 13.3. Xử lý Restart / Crash an toàn
- Khi server tắt đột ngột giữa trận Boss: Boss đang sống được gắn tag `persistent: false` cho entity tạm trong đấu trường; khi server bật lại, đấu trường tự động đưa về trạng thái `READY` (hoặc hoàn trả vật phẩm triệu hồi vào `/bossmail` nếu trận chưa kéo dài quá 60 giây).

---

## 14. Hiệu năng và bảo mật (Performance, Anti-Exploit & Folia Readiness)

### 14.1. Giới hạn & Tối ưu TPS/MSPT
- **Giới hạn Boss hoạt động đồng thời:** Tối đa `1` Boss cùng loại trong bán kính `128 block`; tối đa `6` Boss cấp Dungeon/World hoạt động cùng lúc trên toàn server.
- **Ngân sách Entity & Packet:**
  - Dùng **BetterModel** (`item_display` packet-based, tự culling theo tầm nhìn `view-range: 48–64 block` và không tạo entity thật cho từng bone trên server thread!).
  - Particle VFX giới hạn mật độ (`<= 60` hạt/lần phát, chỉ gửi cho người chơi trong bán kính `48 block`).
  - Mọi truy vấn DB, ghi log, tính bảng xếp hạng chạy trên **Async Thread**; tuyệt đối không chạy I/O trên Main Tick.
- **Tối ưu Resource Pack:** Tổng dung lượng Resource Pack nén mục tiêu **`< 25 MB`** (nén PNG bằng `oxipng`/`pngquant` không mất nét, âm thanh `.ogg` bitrate `96–128 kbps`, chỉ đóng gói texture của những Boss thực sự bật trên server).

### 14.2. Chống Exploit / Anti-Cheese (Bắt buộc)
1. **Chống bẫy thuyền / xe mỏ (`Boat / Minecart Trap`):** Hủy sự kiện `VehicleEnterEvent` với mọi entity có tag `TRIP_BOSS`.
2. **Chống xây cột 3–4 block / đào hố chôn Boss:** Boss kiểm tra `ΔY` và trạng thái bị kẹt mỗi `3s` → kích hoạt kỹ năng kéo người chơi xuống, bắn tia phá vị trí đứng hoặc dịch chuyển tới mục tiêu.
3. **Chống bẫy giường Nether/End & Đẩy xuống Void:** Miễn nhiễm sát thương nổ giường/respawn anchor; nếu `Y < min_y` của đấu trường, Boss lập tức dịch chuyển về tâm đấu trường.
4. **Chống nhận thưởng AFK / Đánh 1 hit rồi chạy:** Yêu cầu đạt ngưỡng sát thương/vai trò **và** phải có mặt trong vùng chiến đấu trong `60 giây` gần nhất (trừ trường hợp vừa chết).
5. **Chống đẩy lag Chunk Unload:** Khi tất cả người chơi rời chunk đấu trường quá `15 giây`, Boss tự Despawn sạch sẽ và reset trạng thái đấu trường thay vì treo entity vĩnh viễn trong chunk.

### 14.3. Kiểm tra tương thích Folia (Folia-Safe Architecture)
Dù hiện tại chạy **Paper 26.3**, `TripBossCore` được viết theo nguyên tắc **Folia-ready ngay từ đầu**:
- Không dùng `Bukkit.getScheduler().runTask*()` cho thao tác đụng vào Entity/Location → bọc qua lớp `SchedulerAdapter` sử dụng `entity.getScheduler()` / `Bukkit.getRegionScheduler()` / `Bukkit.getAsyncScheduler()`.
- Không lưu trạng thái chia sẻ dạng `HashMap` thường xuyên ghi giữa các vùng → dùng `ConcurrentHashMap` và tách dữ liệu đấu trường độc lập theo từng vùng tọa độ (`arena_id`).
- Kiểm tra phiên bản `BetterModel` (đã hỗ trợ gốc Folia) và `MythicMobs` (cập nhật hỗ trợ Folia) trước khi bật chế độ đa luồng vùng.

---

## 15. Kiểm thử và triển khai (Testing & Deployment)

### 15.1. Ma trận kiểm thử 6 lớp (QA Checklist bắt buộc trước khi mở cho người chơi)

| Lớp kiểm thử | Công cụ / Cách thực hiện | Tiêu chí Đạt (Pass Criteria) |
|---|---|---|
| **1. Model & Animation** | Blockbench MCP (`bbmodel_validate`, `bbmodel_validate_animations`, `bbmodel_contact_sheet`) + vào game test `/bm spawn` | 0 lỗi `floating`/`mirror`/`detachment`/`ground_sink`; hitbox khớp thân Boss; không vỡ texture/mixel trên Vanilla 26.3. |
| **2. Skill & Combat Loop** | Test 1 người (đồ chuẩn Tier) + Test GM kiểm tra từng chiêu | Đủ thời gian né mọi AoE (`>= 0.9s`); chuyển Phase không bị kẹt bất tử; GCD hoạt động đúng; đánh thắng được bằng kỹ năng mà không cần đồ bất tử. |
| **3. Multiplayer & Loot** | Test 3–4 tài khoản đồng thời (DPS + Tank + Healer + 1 người AFK + 1 người chết giữa trận) | HP Scale đúng công thức; người AFK không được loot; người chết trong cửa sổ 60s vẫn nhận loot; full túi vẫn nhận được qua `/bossmail`. |
| **4. Anti-Exploit** | Thử đặt thuyền, xây cột 4 block, đẩy xuống vực, kéo Boss ra khỏi phòng, kéo lag rồi `/stop` server | Mọi trò cheese đều bị vô hiệu hóa; sau restart không bị nhân đôi Boss hoặc mất trạng thái đấu trường. |
| **5. Hiệu năng (TPS / MSPT)** | **Spark Profiler** trên Paper 26.3 với 3 Boss đánh cùng lúc + 6 người chơi | TPS duy trì **`>= 19.8`**, MSPT **`< 35ms`**, FPS client Vanilla ổn định, tải Resource Pack `< 5 giây`. |
| **6. Đồng bộ Resource Pack** | Test trên Vanilla 26.3 sạch (không OptiFine, không mod) | Không hiện khối tím-đen (`missing texture`), âm thanh Boss phát chuẩn, font Boss Bar không lỗi ô vuông. |

### 15.2. Quy trình triển khai & Cập nhật (Deployment Pipeline)
1. **Môi trường Staging (Local Paper 26.3):** Đẩy `.bbmodel` mới → build Resource Pack Oraxen + BetterModel → kiểm thử 6 lớp ở mục 15.1.
2. **Đóng gói phiên bản (Release Tag):** Lưu backup `plugins/MythicMobs/`, `plugins/BetterModel/`, `plugins/Oraxen/`, `boss_system.db` vào thư mục `backups/YYYY-MM-DD_vX.Y/`.
3. **Cập nhật lên Server chính:**
   - Thông báo bảo trì ngắn (`5 phút`) → sao lưu DB.
   - Chép model, YAML và JAR mới → chạy `/bm reload` → `/mm reload` → `/oraxen reload pack`.
   - Kiểm tra log console **0 lỗi đỏ (`ERROR`/`Exception`)** → triệu hồi kiểm tra nhanh 1 Boss tại phòng test Admin rồi dọn sạch trước khi mở cửa.
4. **Kế hoạch Rollback:** Nếu phát sinh lỗi nghiêm trọng (crash/rơi đồ lỗi), khôi phục bản sao lưu trong `< 2 phút` và chỉ vô hiệu hóa `arena_id` của Boss lỗi bằng lệnh `/tripboss disable <boss_id>` mà không cần tắt toàn bộ server.

---

## Phụ lục — Các quyết định cần chốt để chuyển sang giai đoạn Thực thi (Implementation)

Sau khi bạn duyệt bản đặc tả `v1.0-draft` này, mình chỉ cần bạn xác nhận nhanh **4 điểm chốt** để bắt đầu dựng hệ thống ngay:
1. **Phạm vi Boss Đợt 1 (MVP):** Chốt danh sách Boss đưa vào trước (ví dụ: chọn **Gói chính** trước hay làm luôn cả **Alex's Caves** & **The Undead Revamped**).
2. **Model Engine:** Chốt dùng **BetterModel (miễn phí, hỗ trợ gốc Paper 26.3)** hay **ModelEngine R4**.
3. **Ngân sách Model:** Dùng **100% miễn phí** (convert `.geo.json` sẵn trong JAR + model Free trên mạng + tự dựng theo skill `minecraft-rpg-3d-modeling`) hay có mua thêm vài pack trả phí từ danh sách chợ.
4. **Companion Plugin `TripBossCore`:** Có đồng ý viết plugin Java gọn nhẹ này trên Paper 26.3 (để làm Instanced Loot, Scaling động, Arena Anti-Cheese, Party, SQLite & Damage Leaderboard) kết hợp với MythicMobs + BetterModel + Oraxen không?
