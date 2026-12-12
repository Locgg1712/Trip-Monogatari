# 🐉 Cẩm Nang 3: Thực Thể, AI, Threat, Options & Sinh Quái

> [← Quay lại Mục lục](00_MUC_LUC_VA_FREE_VS_PREMIUM.md) · Tổng hợp đầy đủ mảng `实体/`, `受伤间隔.md`, `定点生成.md` và `随机生成.md`.

---

## 1. Khung Cấu Hình Thực Thể (`实体.md` & `实体/种类.md`)

File đặt trong `plugins/MythicMobs/Mobs/*.yml` (bắt buộc UTF-8, không dùng dấu cách trong `MobID`). Chỉ có **`MobID`** và **`Type`** là bắt buộc:

```yaml
TRIP_BOSS_EXAMPLE:
  Type: IRON_GOLEM        # Bắt buộc: ZOMBIE, WITHER_SKELETON, BLAZE, WARDEN, MARKER, ITEM_DISPLAY...
  Display: '&6&lBoss Mẫu' # Tên hiển thị (nếu có dấu ' dùng <&sq>, dấu : dùng <&co>)
  Health: 2500            # Nếu > 2048 phải tăng maxHealth trong spigot.yml
  Damage: 20              # Sát thương đánh thường (1 dmg = 0.5 tim). Đặt 0 sẽ lấy mặc định Vanilla!
  Faction: BossFaction    # Phe để phân biệt bạn/thù trong AI và Condition samefaction
  BossBar:                # Thanh máu Boss trên đầu màn hình
    Enabled: true
    Title: '&6&lBoss Mẫu'
    Range: 64
    Color: RED            # PINK, BLUE, RED, GREEN, YELLOW, PURPLE, WHITE
    Style: SEGMENTED_10   # SOLID, SEGMENTED_6, SEGMENTED_10, SEGMENTED_12, SEGMENTED_20
  Options:
    PreventOtherDrops: true
    PreventRandomEquipment: true
    PreventSunburn: true
    Despawn: false
    Silent: true
    KnockbackResistance: 0.9
    MovementSpeed: 0.30
    FollowRange: 48
  Modules:
    ThreatTable: true     # Bật Bảng Đe Dọa (ghi đè AITargetSelectors)
    ImmunityTable: true   # Tính miễn thương hit độc lập cho từng nguồn đánh
```

### Lưu ý chọn `Type` từ nguồn (`实体/种类.md`)
- Hỗ trợ mọi mob vanilla đến 1.20+ (`WARDEN`, `ALLAY`, `BREEZE`, `IRON_GOLEM`, `MARKER`, `ITEM_DISPLAY`, `BLOCK_DISPLAY`, `TEXT_DISPLAY`...).
- **Tuyệt đối không chỉnh AI (`AIGoalSelectors`)** cho các mob AI cứng: `BAT`, `ENDER_DRAGON`, `WITHER`, `SLIME`, `PHANTOM`, `VEX`, `GHAST`, `PIGLIN`, `SQUID` — dễ gây lỗi hoặc sập server; chỉ dùng `Options.NoAI: true` nếu muốn đóng băng.
- **Mẹo `Damage: 0`:** Nếu muốn quái đánh cận chiến gây `0` sát thương mà không lấy mặc định Vanilla, đặt `Damage: 0.001` (hoặc chặn bằng `CancelEvent`).

---

## 2. Danh Sách Tùy Chọn Quan Trọng (`实体/选项.md`)

| Tùy chọn (`Options:`) | Giá trị | Tác dụng & Lưu ý |
|---|---|---|
| `MovementSpeed` | Số thực (`0.25–0.38`) | Tốc độ đi bộ. Nếu `< 0`, quái đứng im và hiệu ứng Slowness sẽ làm nó... chạy nhanh lên! |
| `KnockbackResistance` | `0.0` → `1.0` | Kháng đẩy lùi (`1.0` = `100%`, lưu ý cung Punch vẫn đẩy được nhẹ) |
| `FollowRange` | Số block (`48`) | Tầm bám theo mục tiêu (`gotoowner`/`gototarget`) |
| `Despawn` | `true` / `false` / `chunk` / `persistent` | `false`: không biến mất khi người chơi đi xa; `persistent`: giữ qua restart/killall |
| `Silent` | `true` / `false` | Tắt âm thanh vanilla gốc để thay bằng âm thanh thiết kế riêng |
| `PreventOtherDrops` | `true` / `false` | Tắt đồ rơi mặc định vanilla |
| `PreventRandomEquipment` | `true` / `false` | Chặn mob tự mặc giáp/cầm kiếm ngẫu nhiên khi spawn |
| `PreventSunburn` | `true` / `false` | Chống cháy nắng cho Undead |
| `PreventItemPickup` / `PreventLeashing` / `PreventRenaming` | `true` | Chống nhặt đồ, buộc dây thừng, đổi tên bằng NameTag |
| `Collidable` | `true` / `false` | Tắt/bật va chạm đẩy nhau |
| `NoAI` | `true` / `false` | Đóng băng AI hoàn toàn (hợp với `TRIP_DUMMY` hoặc Tượng/Trụ!) |
| `NoGravity` | `true` / `false` | Tắt trọng lực *(cảnh báo: tắt trọng lực khiến `velocity` không đẩy được và mob đi bộ đứng im tưởng mình đang bay)* |
| `NoDamageTicks` | Số tick (`10` mặc định) | Thời gian miễn thương i-frame (`10t = 0.5s`) |
| `MaxCombatDistance` | Số block | Miễn nhiễm sát thương từ người chơi đứng xa hơn khoảng cách này (chống bắn tỉa ngoài arena!) |
| `ReviveHealth` | Số hoặc `-1` | Máu hồi lại khi dùng `cancelevent` hủy chết (`~onDeath` nếu cứu Boss chuyển phase) |

---

## 3. Tùy Chỉnh AI: `AIGoalSelectors` & `AITargetSelectors` (`实体/AI.md` · `阵营.md`)

### `AIGoalSelectors` (Hành động của Mob)
| Selector | Mô tả | Ghi chú |
|---|---|---|
| `clear` (`reset`) | Xóa sạch AI gốc vanilla | Dùng đầu danh sách khi tự thiết kế AI mới |
| `meleeattack{attackreach=4}` | Áp sát đánh cận chiến | Cần mob có thuộc tính damage hoặc cấu hình `Damage:` |
| `movetowardstarget` | Đi về phía mục tiêu | Hữu ích cho Caster/Pháp sư không tự đánh tay |
| `randomstroll` / `lookatplayers` / `randomlookaround` | Đi dạo / nhìn người chơi | Tăng độ sống động ngoài combat |
| `float` (`swim`) | Nổi trên mặt nước | Tránh Boss chìm đáy hồ |
| `leapattarget` / `spiderattack` | Nhảy vồ tới mục tiêu | Hợp Beast / Quái nhanh nhẹn |
| `bowmaster` / `crossbowAttack` | Bắn cung / nỏ | Cho Skeleton / Pillager |
| `fleeplayers{distance=6;speed=1.5}` | Bỏ chạy khỏi người chơi | Hợp Pháp sư tầm xa / Goblin trộm |
| `gotospawnlocation` / `gotoowner` / `gotoparent` | Quay về điểm sinh / theo chủ | Kéo Boss về giữa Đấu trường |
| `patrol x1,y1,z1;x2,y2,z2` | Tuần tra theo tuyến điểm | Dùng cho lính gác |
| `doNothing{conditions=[...]}` / `fleeConditional` | Bất động / chạy theo điều kiện | **`[PREMIUM ONLY]`** |

### `AITargetSelectors` (Cách Mob Chọn Kẻ Thù)
| Selector | Mô tả | Ghi chú |
|---|---|---|
| `clear` | Xóa target selector mặc định | Quên mục tiêu cũ khi clear |
| `attacker` (`hurtbytarget`) | Đánh trả kẻ vừa gây sát thương đỏ | Rất cần cho Boss không chủ động đánh trước |
| `players` | Nhắm tất cả người chơi | Cơ bản |
| `otherfaction` / `otherfactionmonsters` | Đánh mob thuộc phe (`Faction`) khác | Chặn đệ/Boss đánh nhầm nhau nếu cùng `Faction` |
| `specificfaction <TênPhe>` | Chỉ đánh 1 phe nhất định | Chiến tranh giữa 2 phe |
| `nearestConditionalTarget{conditions=[...]}` | Chọn mục tiêu gần nhất thỏa điều kiện | **`[PREMIUM ONLY]`** |

> **Quy tắc `Faction`:** Quái cùng `Faction` không tự cắn nhau bằng AI đánh thường, **nhưng skill `damage{...}` vẫn gây sát thương lên đồng đội nếu bạn không thêm `TargetConditions: - samefaction false`**! Ngoài ra Player có permission `faction.<Tên>` sẽ được coi là thành viên phe đó.

---

## 4. Bảng Đe Dọa `ThreatTables` & `ImmunityTable` (`威胁度.md` · `受伤间隔.md`)

- **`Modules.ThreatTable: true`:**
  - Mob tự ghi tổng sát thương/đe dọa của từng người chơi, ưu tiên đánh người đứng top (Tanker).
  - Người khác phải vượt **> 1.1×** lượng Threat của người hiện tại mới giật được aggro (tránh Boss quay đầu loạn xạ).
  - **Ghi đè `AITargetSelectors`!** Có thể chỉnh Threat bằng mechanic `threat{amount=500;m=ADD}` (tuyệt chiêu khiêu khích cho Khiên hoặc Boss ép chuyển mục tiêu).
  - Khi người chơi chạy ra khỏi tầm chiến đấu hoặc chuyển Creative, Threat của người đó tự xóa.
- **`Modules.ImmunityTable: true`:**
  - Mặc định Vanilla dùng i-frame chung: nếu 5 người chơi cùng chém liên tục, đòn của 4 người bị nuốt mất. Bật `ImmunityTable: true` kết hợp `NoDamageTicks: 10` giúp **mỗi nguồn tấn công được tính nhịp i-frame riêng biệt** (rất tốt khi đi party!).

---

## 5. Điều Chỉnh Sát Thương (`DamageModifiers`) & Sức Mạnh (`LevelModifiers` / `Power`)

```yaml
DamageModifiers:
  - ENTITY_ATTACK 0.75     # Giảm 25% sát thương cận chiến
  - PROJECTILE 0.50        # Giảm 50% sát thương cung/tên
  - FIRE 0                 # Miễn nhiễm 100% lửa
  - LAVA -2                # Hồi máu khi đứng trong dung nham (số âm = hồi HP!)
  - FALL 0                 # Bắt buộc 0 với Boss hay nhảy/bay (Mimic, Mosco, Forsaken)
```
- **Lưu ý `Power`:** Thuộc tính `Power` từ `LevelModifiers` tự động nhân với `{amount}`, `{damage}`, `{heal}`, `{velocity}`, `{maxrange}` trong các skill `damage`, `consume`, `basedamage`, `projectile`, `missile`. Nếu không muốn Boss tăng dmg bất thường theo Level, **đừng** cộng `Power` trong `LevelModifiers`.
- **`Template:` & `Exclude:` (`模板.md`):** Cho phép nhiều quái con hoặc Boss kế thừa chung `Options`, `DamageModifiers`, `AIGoalSelectors` từ 1 mob mẫu (ví dụ `Template: BaseBossTemplate`, rồi dùng `Exclude: [Skills]` nếu không muốn kế thừa kỹ năng).

---

## 6. Trang Bị (`Equipment`), Spawners & RandomSpawns (`定点生成.md` · `随机生成.md`)

- **Slot `Equipment:`:** `Head` (`4`), `Chest` (`3`), `Legs` (`2`), `Feet` (`1`), `Hand`/`MainHand` (`0`), `OffHand` (`5`). Có thể viết trực tiếp inline từ MM 4.12+: `DIAMOND_SWORD{name="Kiếm Boss";enchants=SHARPNESS:5}:0`.
- **Spawners (`plugins/MythicMobs/Spawners/`):**
  - Quan trọng: **`Warmup` (thời gian chờ hồi sinh sau khi mob chết) ưu tiên cao hơn `Cooldown`**.
  - `ActivationRange: 40`, `CheckForPlayers: true`, `LeashRange: 32` (kéo Boss về điểm sinh nếu người chơi dụ đi quá xa), `HealOnLeash: false` (tránh gây ức chế khi boss tự hồi đầy máu).
- **RandomSpawns (`plugins/MythicMobs/RandomSpawners/`):**
  - `Action: ADD` (thêm trực tiếp không ảnh hưởng mob cap, cần bật `RandomSpawning.GenerateSpawnPoints: true` trong `config.yml`) hoặc `Action: REPLACE` (thay thế mob vanilla tự nhiên).
  - Mẹo giới hạn 1 Boss trong vùng lớn: dùng condition `- mobsinradius{type=TenBoss;amount=<1;r=1600}`.
