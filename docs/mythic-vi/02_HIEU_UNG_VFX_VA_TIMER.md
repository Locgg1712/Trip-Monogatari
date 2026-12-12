# ✨ Cẩm Nang 2: Hiệu Ứng VFX, Danh Sách Particle & Bộ Đếm Thời Gian

> [← Quay lại Mục lục](00_MUC_LUC_VA_FREE_VS_PREMIUM.md) · Toàn bộ kỹ thuật trong cuốn này chạy bằng **Particle & Effect Vanilla thuần (Zero-Shader)** trên MythicMobs 5.14 Free.

---

## 1. VFX Telegraph 1: Vòng Tròn Ngang Mở Rộng Liên Tục (`不断扩大的水平圆.md`)

### Nguyên lý
Không cần dùng thực thể giả (`ArmorStand` / `Marker`): gọi nhiều dòng `effect:particlering` với bán kính tăng dần `0.1 → 7.0`, xen kẽ `delay 2`, kết hợp `repeat=10;repeatInterval=5` để vùng sóng đã quét qua tiếp tục sáng rực thành mảng đặc (rất hợp cho **Telegraph sóng nổ Boss**, **Nether Lava Wave**, hoặc **Magnetron / Hullbreaker Maelstrom**).

```yaml
ExpandingCircleVfx:
  Skills:
    - effect:particlering{repeat=10;repeatInterval=5;particle=flame;radius=0.1;points=32;amount=1;hS=0.1;vS=0} @Self
    - delay 2
    - effect:particlering{repeat=10;repeatInterval=5;particle=flame;radius=1.0;points=32;amount=1;hS=0.1;vS=0} @Self
    - delay 2
    - effect:particlering{repeat=10;repeatInterval=5;particle=flame;radius=2.0;points=32;amount=1;hS=0.1;vS=0} @Self
    - delay 2
    - effect:particlering{repeat=10;repeatInterval=5;particle=flame;radius=3.5;points=40;amount=1;hS=0.1;vS=0} @Self
    - delay 2
    - effect:particlering{repeat=10;repeatInterval=5;particle=flame;radius=5.0;points=48;amount=1;hS=0.1;vS=0} @Self
    - delay 2
    - effect:particlering{repeat=10;repeatInterval=5;particle=flame;radius=7.0;points=56;amount=1;hS=0.1;vS=0} @Self
```

---

## 2. VFX Telegraph 2: Ngũ Mang Tinh Ma Pháp Nằm Ngang (`水平五芒星.md`)

### Nguyên lý
Dùng **5 tia `projectile` vô hình (`se=false;sb=false`)** chạy song song trên mặt đất (`syo=0`), xoay góc phóng ngang `ho` lệch nhau theo góc đỉnh `36°` của sao năm cánh và dịch tâm phóng (`sfo` tiến/lùi, `sso` trái/phải). Cực kỳ hợp làm **Vòng Triệu Hồi Tam Tỷ Phù Thủy** hoặc **Morbex Soul Ritual**!

```yaml
Pentagram_Tick:
  Skills:
    - effect:particles{p=flame} @Origin

Pentagram_Cast:
  Skills:
    - projectile{repeat=19;repeatInterval=5;ot=Pentagram_Tick;i=1;hp=false;se=false;sb=false;v=4;mr=10;ho=18;sfo=-5;sso=-3.1;syo=0} @Forward{f=10000;y=0}
    - projectile{repeat=19;repeatInterval=5;ot=Pentagram_Tick;i=1;hp=false;se=false;sb=false;v=4;mr=10;ho=162;sfo=4.6;sso=0;syo=0} @Forward{f=10000;y=0}
    - projectile{repeat=19;repeatInterval=5;ot=Pentagram_Tick;i=1;hp=false;se=false;sb=false;v=4;mr=10;ho=-54;sfo=-5;sso=3.1;syo=0} @Forward{f=10000;y=0}
    - projectile{repeat=19;repeatInterval=5;ot=Pentagram_Tick;i=1;hp=false;se=false;sb=false;v=4;mr=10;ho=90;sfo=0.9;sso=-5;syo=0} @Forward{f=10000;y=0}
    - projectile{repeat=19;repeatInterval=5;ot=Pentagram_Tick;i=1;hp=false;se=false;sb=false;v=4;mr=10;ho=-126;sfo=0.9;sso=5;syo=0} @Forward{f=10000;y=0}
```

- **Mẹo co giãn kích thước:** Muốn sao năm cánh nhỏ lại còn 50% (bán kính ~5 block), chia đôi `mr` (`5`) và chia đôi tất cả `sfo` / `sso`!
- **Lưu ý V3:** Phải giữ cố định hướng nhìn của Boss trong lúc phóng hoặc đặt `Caster` làm `marker` đứng yên để 5 cạnh khép kín chuẩn xác.

---

## 3. Đa Bộ Đếm Thời Gian — Scoreboard & Biến Đếm Ngược (`多种计时器.md` · `占位符.md`)

Có 2 cách dựng Timer thay cho `Cooldown:` cứng của YAML, giúp làm **giảm hồi chiêu động**, **thanh nhiệt / tích năng lượng**, hoặc **kỹ năng duy trì theo giây**:

### Cách A: Dùng Bảng Điểm (`Scoreboard` — Chạy 100% trên `[FREE]`)
```yaml
TimerMob_Scoreboard:
  Type: WITHER_SKELETON
  Options:
    NoAI: true
  Skills:
    # Giảm 1 điểm mỗi 1 tick (20 điểm = 1 giây)
    - modifytargetscore{o=Cooldown;v=1;a=SUBTRACT} @Self ~onTimer:1
    - skill{s=Score_Skill} @Self ~onDamaged

Score_Skill:
  Conditions:
    - score{o=Cooldown;v=<0}
  Skills:
    - damage{a=10;pi=true}
    # Đặt lại cooldown = 100 ticks (5 giây)
    - modifytargetscore{o=Cooldown;v=100;a=SET} @Self
```
> *Ứng dụng hay:* Muốn tăng tốc hồi chiêu ×2 trong 5 giây (giảm thời gian chờ Boss tung chiêu ở Phase 3), chỉ cần kích hoạt thêm `- modifytargetscore{o=Cooldown;v=1;a=SUBTRACT;repeat=99;repeatInterval=1} @Self`!

### Cách B: Dùng Biến Đếm (`Variable` + Placeholder — `[FREE]` khi trừ biến)
```yaml
TimerMob_Var:
  Type: WITHER_SKELETON
  Skills:
    - setvariable{var=caster.heat_timer;type=float;value="0"} @Self ~onSpawn
    - setvariable{var=caster.heat_timer;type=float;value="<caster.var.heat_timer> - 0.05"} @Self ~onTimer:1
```
- Mỗi `1 tick` trừ `0.05` → cứ mỗi `20 tick` (1 giây) giá trị biến giảm đúng `1.0`.
- Kiểm tra điều kiện bằng `- variableinrange{var=caster.heat_timer;v=<0}` (hoặc `>0` cho hiệu ứng duy trì 5 giây khi gán giá trị `5`).

---

## 4. Thư Viện Hiệu Ứng VFX (`技能/特效技能列表.md`)

Cú pháp rút gọn: dùng `effect:` hoặc viết tắt `e:` (ví dụ `e:particles{...}`). Tham số `audience=` chọn ai được thấy hiệu ứng (`World` mặc định, `Target`, `Self`, `NonSelf`, `Tracked`).

| Mechanic VFX | Tác dụng chính | Gợi ý dùng cho Boss Trip |
|---|---|---|
| `effect:particles` (`e:p`) | Bắn hạt particle tại điểm chọn (`p=dust;color=#HEX;size=...;a=...`) | Hạt chuẩn màu nguyên tố & cảnh báo |
| `effect:particlering` | Vẽ vòng tròn rỗng (`r=bán_kính;points=số_điểm;y=độ_cao`) | Vòng Telegraph, vùng an toàn Cyan Donut |
| `effect:particleline` | Đường thẳng hạt nối từ Origin tới Target (`db=khoảng_cách_hạt`) | Tia ngắm Laser / Polarity Beam / Atomic Breath |
| `effect:particlesphere` | Hình cầu hạt 3D (`r=...;a=...`) | Tụ năng lượng lõi hạt nhân / lá chắn |
| `effect:particleorbital` | Hạt quay quanh thực thể | Hào quang phase enrage |
| `effect:particletornado` | Cột lốc xoáy particle | Lốc xoáy Phong / Storm |
| `effect:particlebox` | Khối hộp hạt không gian | Cột sáng / đánh dấu rương Mimic |
| `effect:enderbeam` | Tia pha lê End nối tới mục tiêu | Nghi thức Phù Thủy / Void Worm |
| `effect:guardianbeam` | Tia Guardian bắn từ Boss tới mục tiêu | Tia tâm linh Farseer / Eldritch |
| `effect:explosion` / `lightning` | Hiệu ứng nổ / sét giả **không gây sát thương & không phá block** | An toàn tuyệt đối cho Đấu trường La Mã (Zero-grief!) |
| `effect:blockmask` / `blockunmask` | Biến đổi tạm bề mặt block trên client rồi trả lại | Hiệu ứng nứt đất/đóng băng sàn đấu mà không hỏng công trình |
| `effect:sound` (`sound{s=...;v=...;p=...}`) | Phát âm thanh vanilla hoặc `.ogg` RP (`trip_monogatari:combat.*`) | Khóa Telegraph, Phase Shift, Victory |
| `effect:totem` / `flames` / `smoke` / `geyser` | Totem nổ, lửa spawner, cột nước/lava bốc lên | Phase transition & Dung nham |

---

## 5. Bảng Tra Cứu Particle Hay Dùng (`技能/粒子列表.md`)

> Tất cả tên hạt dưới đây hoạt động chuẩn trên **Paper 26.3 Vanilla Client**.

| Tên Particle | Phiên bản | Đặc điểm & Mẹo dùng |
|---|---|---|
| `dust` (`reddust`) | Mọi bản | Đổi màu tùy ý qua `color=#RRGGBB` và chỉnh kích thước `size=1.8` — **chủ lực vẽ vòng Telegraph Đỏ / Vùng an toàn Xanh Cyan** |
| `dust_color_transition` | `1.17+` | Chuyển dần từ màu A sang màu B (từ cảnh báo vàng sang đỏ đậm!) |
| `electric_spark` | `1.17+` | Tia lửa điện (Magnetron) |
| `sonic_boom` / `shriek` / `sculk_soul` / `sculk_charge_pop` | `1.18–1.19+` | Bộ hạt Deep Dark (The Forsaken, Farseer) |
| `end_rod` / `portal` / `reverse_portal` | Mọi bản | Hạt Hư Không & Thánh Quang (Void Worm, Farseer, Phase Gate) |
| `flame` / `soul_fire_flame` / `lava` / `crimson_spore` | `1.16+` | Bộ hạt Hỏa Ngục (Blazing Devil, Luxtructosaurus, Câu Dung Nham) |
| `bubble_pop` / `bubble_column_up` / `splash` / `dolphin` | `1.13+` | Bộ hạt Đại Dương (Hullbreaker, Thủy Tộc) |
| `campfire_cosy_smoke` / `large_smoke` / `cloud` | `1.14+` | Khói chấn động dậm chân (Tremorzilla, Grimgar, Redstone Golem) |
| `sweep_attack` / `crit` / `enchanted_hit` / `damage_indicator` | Mọi bản | Vệt chém kiếm & chí mạng (Shogun, Fair Challenger, Mimic) |
| `totem_of_undying` / `witch` / `happy_villager` / `cherry_leaves` | `1.20+` | Phục hồi / Phép Phù Thủy / Bức xạ xanh / Hoa anh đào |
| `block` (`block_crack`) / `falling_dust` | Mọi bản | Mảnh vỡ đất đá theo loại block |
