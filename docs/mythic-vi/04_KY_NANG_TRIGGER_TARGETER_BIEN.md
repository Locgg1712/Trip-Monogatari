# ⚡ Cẩm Nang 4: Kỹ Năng (`Skills`), Trigger, Targeter, Biến & Điều Kiện

> [← Quay lại Mục lục](00_MUC_LUC_VA_FREE_VS_PREMIUM.md) · Tổng hợp đầy đủ mảng `技能/` và `条件.md` · `计算.md`.

---

## 1. Cấu Trúc MetaSkill & Cú Pháp Dòng Kỹ Năng (`概览.md` · `列表.md`)

Một dòng kỹ năng trong Mob hoặc `Skills/*.yml` gồm:
```yaml
- skill{s=TenSubSkill;delay=10;repeat=2;repeatInterval=5;sync=true} @Targeter ~onTrigger <50% 0.8
```
- **Chỉnh sửa chung (`Generic Modifiers`) dùng được cho mọi skill:**
  - `cooldown` (`cd`): Hồi chiêu (giây, áp dụng tại đầu MetaSkill hoặc dòng skill).
  - `delay`: Độ trễ (ticks, `20 tick = 1 giây`).
  - `repeat` & `repeatInterval` (`repeati`): Lặp lại thêm `N` lần, cách nhau `K` ticks. *(Nhớ: `repeat=2` chạy tổng cộng `1 + 2 = 3` lần!)*
  - `origin=` / `fromOrigin=true` (`fo=true`): Khóa tâm hiệu ứng/projectile từ tọa độ gốc `@Origin` thay vì đi theo Boss.
  - `sync=true`: Ép chạy trên main thread (**bắt buộc** khi gọi `cancelevent`, spawn entity hoặc lệnh Bukkit).
  - `cancelIfNoTargets=true`: Không chạy skill (không ăn cooldown) nếu không ai vượt qua `TargetConditions`.
- **Skill nội tuyến (`Inline MetaSkill`):** Dùng `skills=[ - ... ]` ngay trong Mob hoặc `onTick=[ - ... ]` (chú ý dấu ngoặc `{` phải nằm cùng dòng tên skill).

---

## 2. Danh Sách Trigger Phổ Biến (`触发器.md`)

> **`~on` viết thường chuẩn xác**, riêng `~onTimer:<ticks>` (chữ `T` viết hoa) và `~onSignal:<tên>` phân biệt hoa/thường! Trigger **chỉ đặt trong file Mob**, không đặt trong `Skills/*.yml`.

| Trigger | Lúc kích hoạt & Ý nghĩa `@Trigger` | Hỗ trợ `<HP%>` |
|---|---|---:|
| `~onSpawn` | Khi mob vừa sinh ra | ❌ |
| `~onTimer:<tick>` | Lặp mỗi `N` ticks (`~onTimer:20` = 1s) | ✅ |
| `~onAttack` (`~onHit`) | Khi đánh trúng nạn nhân (`@Trigger` = nạn nhân) | ✅ |
| `~onDamaged` (`~onHurt`) | Khi bị đánh trúng (`@Trigger` = kẻ đánh) | ✅ |
| `~onDeath` | Khi mob chết (`@Trigger` = kẻ kết liễu) | ❌ |
| `~onDeSpawn` | Khi mob biến mất / bị `/mm m kill` | ✅ |
| `~onInteract` | Khi bị người chơi chuột phải (`@Trigger` = người chơi) | ✅ |
| `~onShoot` | Khi bắn cung/cầu lửa/đạn | ✅ |
| `~onSignal:<Tên>` | Khi nhận tín hiệu từ `/mm signal` hoặc skill `signal` | ✅ |
| `~onEnterCombat` / `~onDropCombat` / `~onChangeTarget` | Khi vào/thoát/đổi mục tiêu *(cần `ThreatTable: true`)* | ✅ |
| `~onKillPlayer` / `~onKill` | Khi giết được người chơi / mob | ✅ |
| `~onUse`, `~onSwing`, `~onCrouch`, `~onPress_F` | Dùng cho Item skill *(yêu cầu `MythicCrucible`)* | — |

> **Chặn ngưỡng máu `=...%`:** Viết `=65%` hoặc `<65% 1` với `Options.RepeatAllSkills: true` để chỉ kích hoạt đúng 1 lần tại pha đó (hoặc giao **Phase Gate** cho `TripMonogatariCore`).

---

## 3. Targeter — Bộ Chọn Mục Tiêu (`目标选择器.md`)

> Mỗi dòng skill chỉ nhận **1 Targeter** bắt đầu bằng `@`. Từ bản MM `5.0.3+`, hầu hết hỗ trợ thêm lọc `ignore=creative,spectator`, `limit=2`, `sort=NEAREST | HIGHEST_THREAT | LOWEST_HEALTH`, và `targetinterval=2`.

### Nhóm 1: Chọn Thực Thể (Entity Targeters)
- `@Self` (`@caster`, `@mob`): Chính Boss thi triển.
- `@Target` (`@T`): Mục tiêu thù hận hiện tại của Boss.
- `@Trigger`: Kẻ vừa kích hoạt trigger (`~onDamaged`, `~onInteract`, `~onDeath`...).
- `@PlayersInRadius{r=20}` (`@PIR{r=20}`): Tất cả người chơi Survival/Adventure trong bán kính `20` block (mặc định bỏ qua Creative/Spectator).
- `@PlayersNearOrigin{r=5}` (`@PNO{r=5}`): Người chơi quanh điểm `@Origin` của sub-skill (**cực chuẩn cho chiêu khóa vị trí!**).
- `@PlayersInCone{a=100;r=6}` / `@LivingInCone{a=90;r=8}`: Người chơi/mob trong hình quạt góc `a` độ, bán kính `r`.
- `@PlayersInRing{min=5;max=15}` (`@PRing`): Người chơi trong **vành khuyên** giữa `min` và `max`!
- `@EntitiesInRadius{r=16;livingonly=true}` (`@EIR`): Mọi sinh vật trong bán kính `r`.
- `@NearestPlayer{r=32}` / `@Parent` / `@Children` / `@Owner`.

### Nhóm 2: Chọn Tọa Độ (Location Targeters)
- `@TargetLocation` (`@TL`): Vị trí mục tiêu tại thời điểm gọi (**dùng kết hợp `skill{s=Sub_Locked} @TargetLocation` để khóa telegraph không xoay theo người chơi!**).
- `@Origin` (`@Source`): Vị trí điểm gốc đã khóa từ skill cha (hoặc tọa độ đầu đạn `projectile`).
- `@SelfLocation{y=1.0}` / `@Forward{f=5;y=0;so=0}` / `@TriggerLocation`.
- `@Ring{radius=6;points=24}` / `@RingAroundOrigin{r=6;points=24}` / `@Cone{...}` / `@Sphere{...}`.
- `@RandomLocationsNearOrigin{a=5;r=8;s=2}` (`@RLNO`): Chọn ngẫu nhiên `5` điểm rải rác quanh tâm (đạn rơi / thiên thạch).

---

## 4. Biến (`Variables`), Placeholder & Toán Học (`变量.md` · `占位符.md` · `计算.md`)

### Phạm vi biến (`setvariable{var=<phạm_vi>.<tên>;type=FLOAT|INTEGER|STRING;value="..."}`)
| Phạm vi ghi (`setvar`) | Placeholder đọc | Nơi lưu trữ |
|---|---|---|
| `caster.<tên>` | `<caster.var.<tên>>` | Gắn trên Boss/Người thi triển hiện tại |
| `target.<tên>` | `<target.var.<tên>>` | Gắn trên mục tiêu của dòng `setvariable` |
| `skill.<tên>` | `<skill.var.<tên>>` | Tồn tại trong chuỗi gọi MetaSkill hiện tại |
| `world.<tên>` / `global.<tên>` | `<world.var.*>` / `<global.var.*>` | Dùng chung toàn World hoặc toàn Server |

> **Lưu ý kiểu biến:** Ép kiểu từ `FLOAT` sang `INTEGER` **cắt bỏ phần thập phân (làm tròn xuống)** chứ không làm tròn lên (`2.99 -> 2`). Nếu gán `type=STRING` với giá trị là biến `FLOAT` đôi khi không parse sang chuỗi như mong muốn.

### Placeholder hữu ích nhất trên Free 5.14
- **Ký tự đặc biệt (tránh lỗi cú pháp YAML khi dùng `:` `'` `,`):** `<&co>` (`:`), `<&sq>` (`'`), `<&dq>` (`"`), `<&cm>` (`,`), `<&sc>` (`;`), `<&sp>` (dấu cách), `<&nl>` (xuống dòng), `<&heart>` (`♥`), `<&skull>` (`☠`).
- **Thông số Entity:** `<caster.uuid>`, `<caster.name>`, `<caster.hp>`, `<caster.mhp>`, `<caster.php>` (`0..1`), `<caster.l.x>`, `<caster.l.y>`, `<caster.l.z>`, `<caster.l.yaw>`, `<origin.l.x>`, `<origin.l.y>`, `<origin.l.z>`.
- **Sự kiện `~onDamaged` / `Aura`:** `<skill.var.damage-amount>`, `<skill.var.damage-type>`, `<skill.var.aura-stacks>`, `<skill.targets>`.
- **Toán học (`计算.md`):** Hỗ trợ `+`, `-`, `*`, `/`, `^`, `%`, `abs(x)`, `floor(x)`, `ceil(x)`, `sqrt(x)`, `sin(x)`, `cos(x)`, `atan2(y,x)`, `toradian(x)`, `todegree(x)`, `random(a,b)`.
  *(Chú ý: nhúng placeholder vào trường số của mechanic như `damage{a=<caster.var.x>}` đòi hỏi `[PREMIUM]`, nhưng tính toán ngay trong `setvariable` + `command` hoặc logic Java của `TripMonogatariCore` chạy 100% `[FREE]`.)*

---

## 5. Điều Kiện (`Conditions` · `TargetConditions` · `TriggerConditions`)

- **`Conditions:`** Kiểm tra **Boss (Caster)** có đủ điều kiện tung chiêu không (ví dụ: `- incombat`, `- offgcd`, `- variableinrange{var=caster.heat;v=>80}`).
- **`TargetConditions:`** Lọc **từng mục tiêu** do Targeter chọn (ví dụ: `- samefaction false`, `- distance{d=>7.2}`, `- isplayer true`, `- blocking false`).
- **`TriggerConditions:`** Lọc **kẻ vừa kích hoạt Trigger** (`~onDamaged`, `~onInteract`).
- **Hành động điều kiện (`Condition Action`):** `true`/`required` (mặc định), `false`/`cancel` (đảo ngược), `cast SkillPhu`, `castinstead SkillKhac`, `orElseCast SkillDuPhong` (chạy nếu điều kiện sai!).
- **Cảnh báo:** Điều kiện dạng nội dòng ngay trên dòng skill (`?isplayer`, `?distance{d=<5}`) chỉ dùng được trên **`[PREMIUM]`** — trên **Free 5.14** hãy đưa vào khối `Conditions:` / `TargetConditions:` của sub-skill!

---

## 6. Bảng Tra Nhanh Các Mechanic Thiết Yếu Cho Boss (`技能/列表.md`)

| Nhóm | Mechanic quan trọng |
|---|---|
| **Sát thương & Chiến đấu** | `damage{a=N;i=true/false;pk=true/false}` · `damagepercent{a=0.1}` · `consume{damage=D;heal=H}` · `shield{amount=N;duration=T}` · `shieldbreak{ticks=60}` · `stun{d=40}` · `ignite{ticks=60}` · `freeze{ticks=60}` · `potion{type=SLOWNESS;d=60;l=1}` |
| **Di chuyển & Vật lý** | `leap{v=200}` · `lunge{v=1.4;vy=0.4}` · `propel{v=0.4}` · `throw{v=1.2;vy=0.5}` · `pull{v=5.0}` · `velocity{m=set;x=0;y=0.5;z=0}` · `teleport` / `teleportin` / `teleportto` · `swap` · `look{ho=false}` |
| **Đạn & Tia** | `projectile{v=30;i=1;hR=1;vR=1.5;mr=18;sb=true;hnp=true;onTick=...;onHit=...}` · `missile{...}` · `shootfireball` · `shootpotion` · `shootskull` · `arrowvolley` · `orbital` |
| **Điều phối & Trạng thái** | `skill{s=...}` · `randomskill{skills=A,B,C}` · `sudoskill{s=...}` · `cancelevent` · `setstance{stance=...}` · `summon{t=...;amount=N;r=3}` · `signal{s=...}` · `command{c="..."}` · `barset` · `threat{amount=...;m=ADD|SET}` · `setai` · `remove` |
| **Hội thoại & UI** | `actionmessage{m="..."}` · `message{m="..."}` · `sendtitle{title="...";subtitle="...";d=40}` · `speak{m="..."}` · `sound{s=...;v=1.5;p=1.0}` |
