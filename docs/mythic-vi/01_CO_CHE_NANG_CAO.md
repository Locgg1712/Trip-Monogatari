# ⚙️ Cẩm Nang 1: 6 Cơ Chế Boss Nâng Cao (Dịch từ `机制教学/`)

> [← Quay lại Mục lục](00_MUC_LUC_VA_FREE_VS_PREMIUM.md) · **Lưu ý quan trọng:** Các ví dụ YAML dưới đây giữ nguyên cú pháp MythicMobs; tên biến bên trong đã được chuyển sang tiếng Anh/Việt dễ đọc và đánh dấu rõ chỗ nào chỉ chạy trên **Premium** vs **Free 5.14**.

---

## 1. Chia Sẻ Máu & Thanh Giáp Ảo (`共享血量.md` — Chạy tốt trên Free `[FREE]`)

### Ý tưởng
Giả sử có 3 thực thể sinh cùng lúc (ví dụ **Tam Tỷ Phù Thủy** hoặc **3 Trụ Bảo Hộ**) và muốn đánh 1 con sẽ trừ chung tổng HP của cả 3 (nếu chỉ dùng `Remove` khi chết sẽ khiến tổng HP thực tế cao gấp 3 nếu người chơi chia đều sát thương). Ta tạo **1 biến máu ảo chung (`shared_hp`)** kết hợp `cancelevent` và `samefaction`:

### Cấu hình mẫu
```yaml
SharedHpMob:
  Type: ZOMBIE
  Faction: CovenTeam
  Options:
    PreventSunburn: true
    NoAI: true
  Skills:
    # Khởi tạo 100 máu ảo khi spawn
    - setvariable{var=caster.shared_hp;type=float;value="100"} @Self ~onSpawn
    # sync=true bắt buộc khi dùng cancelevent!
    - skill{s=SharedHp_Absorb;sync=true} @Trigger ~onDamaged
```

```yaml
SharedHp_Absorb:
  TriggerConditions:
    - samefaction false
  Conditions:
    - variableinrange{var=caster.shared_hp;v=>0}
  Skills:
    - cancelevent @Self
    - setvariable{var=caster.shared_hp;type=float;value="<caster.var.shared_hp> - <skill.var.damage-amount>"} @Self
    - skill{s=SharedHp_SyncPeers} @EIR{r=16}
    # Tự đánh 0 dmg để kích hoạt hiệu ứng nháy đỏ nhận đòn (vì cùng phe nên không bị loop cancelevent!)
    - damage{a=0;pk=true;pi=true} @Self

SharedHp_SyncPeers:
  TargetConditions:
    - samefaction
  Skills:
    - setvariable{var=target.shared_hp;type=float;value="<caster.var.shared_hp> - <skill.var.damage-amount>"}
    - damage{a=0;pk=true;pi=true}
```

### Giải thích cơ chế "mẹo"
- Tại sao đã `cancelevent` vẫn đọc được `<skill.var.damage-amount>`? Vì MythicMobs đọc placeholder và evaluate condition bất đồng bộ trước khi hủy event.
- Tại sao `- damage{a=0} @Self` không bị hủy lần nữa? Vì lúc đó `@Trigger` là chính `caster` (cùng `Faction: CovenTeam`), vi phạm `samefaction false` ở `TriggerConditions`!
- Khi `shared_hp <= 0`, khiên/máu ảo coi như vỡ → các đòn sau đi thẳng vào HP thật (hoặc cho gọi `remove` ở `<= 0`).

---

## 2. Phân Phối Phần Thưởng Theo Hạng Sát Thương (`奖励分配.md` — Chạy tốt trên `[FREE]`)

### Ý tưởng
Dùng **`copyThreatTable=true`** khi Boss chết để triệu hồi 1 thực thể `marker` vô hình thừa kế toàn bộ Bảng Đe Dọa (`ThreatTable`) của Boss, rồi lặp lấy `sort=HIGHEST_THREAT;limit=1`: phát thưởng hạng 1 → đặt lại `threat=0` → đánh dấu biến `rewarded=1` → gọi tiếp hạng 2 → hạng 3 → tự xóa (`remove @Self`).

*(Trên **Trip Monogatari**, phần thưởng tổ đội chính đã được `TripMonogatariCore` `BossContributionTracker` xử lý công bằng theo Damage + Heal + Mitigation chống abuse, nhưng mẫu này cực hữu ích nếu muốn rớt thưởng phụ trực tiếp trong MythicMobs DropTables/Skills!)*

```yaml
BossWithRankedDrop:
  Type: ZOMBIE
  Modules:
    ThreatTable: true
  Skills:
    - summon{t=DeathRewardDistributor;copyThreatTable=true} @Self ~onDeath

DeathRewardDistributor:
  Type: MARKER
  Modules:
    ThreatTable: true
  Skills:
    - setvariable{var=target.rewarded;v="0"} @PIR{r=50} ~onSpawn
    - skill{s=GiveRank1} @PIR{r=50;limit=1;sort=HIGHEST_THREAT} ~onSpawn
```

```yaml
GiveRank1:
  TargetConditions:
    - variableinrange{var=target.rewarded;v=<1}
  Skills:
    - giveitem{i=DIAMOND}
    - threat{amount=0;m=SET}
    - setvariable{var=target.rewarded;v="1";save=true}
    - skill{s=GiveRank2} @PIR{r=50;limit=1;sort=HIGHEST_THREAT}

GiveRank2:
  TargetConditions:
    - variableinrange{var=target.rewarded;v=<1}
  Skills:
    - giveitem{i=GOLD_INGOT;repeat=1;repeatInterval=1}
    - threat{amount=0;m=SET}
    - setvariable{var=target.rewarded;v="1";save=true}
    - remove @Self
```

---

## 3. Chia Đội Ngẫu Nhiên / Đánh Dấu Người Chơi (`随机分队.md` — Áp dụng template `MARK`)

### Ý tưởng
Lợi dụng đặc tính **làm tròn xuống phần nguyên** khi gán một biến `float` sang biến `integer` trong MythicMobs (`1.0 -> 1`, `1.5 -> 1`, `2.0 -> 2`):
1. Đặt biến toàn cục `global.team_counter = 1.0`.
2. Khi chạy qua mỗi người chơi bằng `sudoskill{s=AssignTeam}`, mỗi người lấy phần nguyên của `global.team_counter` vào `caster.team_id` (`type=integer`) rồi cộng `global.team_counter + 0.5`.
3. Hai người liên tiếp nhận cùng số `team_id` (`1.0` & `1.5` đều ra `1`); hai người tiếp theo nhận `2` (`2.0` & `2.5`).
4. Dùng điều kiện `stringequals{val1="<caster.var.team_id>";val2="<target.var.team_id>"}` để kiểm tra đồng đội/cùng dấu ấn.

```yaml
AssignTeam:
  Skills:
    - setvariable{var=caster.team_id;type=integer;value="<global.var.team_counter>"} @Self
    - setvariable{var=global.team_counter;type=float;value="<global.var.team_counter> + 0.5"} @Self
    - message{m="&6[Đánh Dấu] &fĐội của bạn là: &a<caster.var.team_id>"} @Self
```

---

## 4. Thực Thể Bay Đuổi Theo Người Chơi (`飞行实体.md` — Ứng dụng cho Beast/Caster trên `[FREE]`)

### Ý tưởng
Biến mob đi bộ (`HUSK`, `ZOMBIE`...) thành mob biết bay đuổi mục tiêu theo trục Y:
- Kiểm tra `pitch{p=0to90}` (góc nhìn hướng xuống hay hướng lên):
  - Nếu mục tiêu ở trên (`!pitch{p=0to90}`): đẩy `velocity{m=subtract;x=0;y=0.1;z=0}` (hoặc `m=add;y=0.1` tùy chiều nâng) để bay lên.
  - Nếu mục tiêu ở dưới (`pitch{p=0to90}`) và dưới chân là không khí (`onblock{m=air}`): hạ xuống nhẹ `velocity{m=add;x=0;y=-0.1;z=0}`.
  - Dùng `propel{v=0.3}` + `look{ho=false;i=true}` để lao về phía mục tiêu khi đang ở trên không (`onground false`).
- **Lưu ý quan trọng từ nguồn:** Không dùng `velocity{m=set}` khi đang kết hợp `lunge`, và phải đặt `DamageModifiers: - FALL 0` (hoặc `cancelevent{sync=true} ~onDamaged ?damagecause{c=fall}`) để không chết vì rơi!

---

## 5. Chuyển Hóa Sát Thương Đánh Trả (`伤害转化.md` — `[PREMIUM]` cho `ondamaged` aura + inline placeholder)

### Ý tưởng
Trong vòng `N` giây hấp thụ toàn bộ sát thương nhận vào, cộng dồn vào biến `caster.absorbed_dmg`, hết giờ nhân hệ số (ví dụ `0.7`) rồi chia đều thành `5` nhát chém xung quanh.
- Nguồn gốc đánh dấu yêu cầu **MythicMobs `>= 4.11` bản Premium** do sử dụng aura `ondamaged{os=...;oh=...;oe=...}` và công thức placeholder trực tiếp trong `repeat=<caster.var.*>` / `a=<caster.var.*>`.
- **Cách làm tương đương trên Free 5.14 (`Trip Monogatari`):** dùng trạng thái `stance` (`setstance{stance=absorbing}` + `delay` rồi `setstance{stance=normal}`) kết hợp listener `~onDamaged` + biến `caster.absorbed_dmg`, hoặc cài đặt trực tiếp trong `TripMonogatariCore` (`BossMechanicsListener`) như **Bao Tay Thiết Kỵ** (`IroncladCounterListener`).

---

## 6. Tụ Lực Vật Phẩm Hold-to-Cast (`物品蓄力.md` — Yêu cầu `MythicCrucible` `[PREMIUM]`)

### Ý tưởng
Dùng vật phẩm chuột phải (`~onUse`) để bật công tắc tụ lực `charge_on`, tăng biến `charge_progress` mỗi `1 tick` (`+0.05/tick = 1 điểm/giây` trong `~onTimer:1`), chuột phải lần 2 hủy tụ lực, đổi ô vật phẩm (`wearing{s=HAND;m=...} false`) tự ngắt, và chuột trái (`~onSwing`) bắn cầu lửa với uy lực/tốc độ tỉ lệ theo giai đoạn tụ lực `1..3`.
- **Lưu ý cho Trip Monogatari:** Tính năng gán skill trực tiếp lên Item (`~onUse` / `~onSwing`) yêu cầu addon **MythicCrucible (Premium)**. Trên **Vanilla Datapack 26.3 + Paper Free**, ta đạt cơ chế tương tự bằng component `minecraft:consumable` / `minecraft:use_cooldown` + `TripMonogatariCore` (`PlayerInteractEvent`) như cách 4 Pháp Khí Boss hiện tại đang dùng.
