---
id: "boss-void-worm"
title: "Void Worm"
slug: "bosses/void-worm"
type: "boss"
description: "WORLD_BOSS (Tier 4) (2,600 HP cơ bản) — Ném (Q) [Ấu Trùng Hư Không] lên Bàn Tế Triệu Hồi tại Xương Rồng Hư Vô / Vết Nứt Nullscape / Lâu Đài End (The End)."
summary: "WORLD_BOSS (Tier 4)"
category:
  - "entities"
  - "bosses"
  - "combat"
tags:
  - "boss"
  - "world_boss"
origin: "trip-monogatari"
aliases:
  - "void_worm"
  - "TRIP_BOSS_VOID_WORM"
  - "Void Worm"
icon: "/assets/bosses/void_worm.png"
image: "/assets/bosses/void_worm.png"
entityId: "trip_monogatari:void_worm"
modelId: "trip_void_worm"
bossTier: "WORLD_BOSS"
bossTierLabel: "WORLD_BOSS (Tier 4)"
tier: "WORLD"
health: 2600
damage: 20
armor: 14
movementSpeed: 0.36
knockbackResistance: 1.0
fireImmune: true
arena: "Xương Rồng Hư Vô / Vết Nứt Nullscape / Lâu Đài End (The End)"
spawnMode: "SANCTUARY_ALTAR"
summonMethod: "Ném (Q) [Ấu Trùng Hư Không] lên Bàn Tế Triệu Hồi tại Xương Rồng Hư Vô / Vết Nứt Nullscape / Lâu Đài End (The End)."
summonRelic: "Trùng Hư Vô Bí Ẩn (Triệu Hồi Void Worm)"
summonRelicIcon: "/assets/icons/summon/mysterious_worm.png"
summonGrid:
  - id: "minecraft:ender_pearl"
    name: "Ngọc Ender"
    icon: "/assets/mc/ender_pearl.png"
    color: "#10b981"
    short: "NE"
  - id: "minecraft:popped_chorus_fruit"
    name: "Quả Điệp Khúc Nổ"
    icon: "/assets/mc/amethyst_shard.png"
    color: "#c084fc"
    short: "QĐ"
  - id: "minecraft:ender_pearl"
    name: "Ngọc Ender"
    icon: "/assets/mc/ender_pearl.png"
    color: "#10b981"
    short: "NE"
  - id: "minecraft:popped_chorus_fruit"
    name: "Quả Điệp Khúc Nổ"
    icon: "/assets/mc/amethyst_shard.png"
    color: "#c084fc"
    short: "QĐ"
  - id: "minecraft:nether_star"
    name: "Sao Địa Ngục"
    icon: "/assets/mc/glowstone_dust.png"
    color: "#fde047"
    short: "SĐ"
  - id: "minecraft:popped_chorus_fruit"
    name: "Quả Điệp Khúc Nổ"
    icon: "/assets/mc/amethyst_shard.png"
    color: "#c084fc"
    short: "QĐ"
  - id: "minecraft:ender_pearl"
    name: "Ngọc Ender"
    icon: "/assets/mc/ender_pearl.png"
    color: "#10b981"
    short: "NE"
  - id: "minecraft:popped_chorus_fruit"
    name: "Quả Điệp Khúc Nổ"
    icon: "/assets/mc/amethyst_shard.png"
    color: "#c084fc"
    short: "QĐ"
  - id: "minecraft:ender_pearl"
    name: "Ngọc Ender"
    icon: "/assets/mc/ender_pearl.png"
    color: "#10b981"
    short: "NE"
trophy: "Hàm Răng Cự Xà Hư Vô"
signatureWeaponId: "item-astral-void-blade"
v3Signature: "Hitbox Đầu (×1.25 đầu / ×0.75 thân): Vòng Siết Coil Crush chừa khe thoát 70° phía sau; Rift Collapse giới hạn kéo v=3.0, an toàn tâm r<=3.0b & 3.0s ×1.25 Recovery."
phases:
  - name: "Phase 1"
    trigger: "100% – 65% HP"
    description: "Bộ chiêu thức cơ bản và telegraph 0.8s."
  - name: "Phase 2"
    trigger: "< 65% HP"
    description: "Kháng sát thương 2.5s + đẩy lùi, mở khóa Ultimate ở mốc < 45% HP."
  - name: "Phase 3 (Enrage)"
    trigger: "< 35% HP"
    description: "Tăng nhịp chiến đấu (Speed II + Strength I trong 30s)."
attacks:
  - name: "VoidWormBeam"
    id: "VoidWormBeam"
    type: "Kỹ năng 1"
    damage: 26
    radius: 16
    cooldown: 8.0
    description: "Phần đầu và tinh thể cùng hướng về mục tiêu rồi phóng **Chùm Tia Hư Vô** thẳng."
    counter: "Quan sát hướng đầu rắn và lách vuông góc ngay khi tinh thể sáng lên."
  - name: "VoidWormCoilCrush"
    id: "VoidWormCoilCrush"
    type: "Kỹ năng 2"
    damage: 24
    radius: 9
    cooldown: 11.5
    description: "12 đốt thân và 3 đốt đuôi uốn nối tiếp **siết chặt 3 nhịp liên tiếp** theo đúng vị trí thân vòng tròn có khe hở. Boss mở **3 vùng nhận đòn động** khớp với đầu, thân và đuôi."
    counter: "Đọc nhanh **khe hở thoát thân** của vòng xà tại từng nhịp siết; tập trung tấn công vào vùng đầu hoặc đốt thân ở gần nhất."
  - name: "VoidWormRiftCollapse"
    id: "VoidWormRiftCollapse"
    type: "Tuyệt kỹ (<45% HP)"
    damage: 34
    radius: 15
    cooldown: 25.0
    description: "Tuyệt kỹ mở dưới 45% máu: mở khe nứt không gian với **8 mảnh đá xoáy hút vào tâm** rồi phát nổ dữ dội. Sau chiêu Boss nghỉ 3 giây."
    counter: "Chạy ngược lực hút ra xa khỏi tâm khe nứt trước khi mảnh đá hội tụ phát nổ; quay lại đánh vào vùng đầu trong 3 giây hồi thế."
lootTable:
  - itemId: "trophy-void-worm"
    label: "Hàm Răng Cự Xà Hư Vô"
    count: "1"
    chance: "100%"
    note: "Cúp Boss (dùng rèn / trưng bày)."
    icon: "/assets/icons/trophy/void_worm.png"
  - itemId: "item-astral-void-blade"
    label: "Cầu Dẫn Khe Nứt Void"
    count: "1"
    chance: "25%"
    note: "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép)."
    icon: "/assets/weapons/astral_void_blade.png"
gallery:
  - src: "/assets/media/arenas-v4/void-worm.webp"
    caption: "Cầu thang xuống đảo End · V4 trên thế giới phẳng"
    alt: "Void Worm — Cầu thang xuống đảo End"
    kind: "gameplay"
    version: "26.3"
gameVersions:
  - "26.3"
projectVersions:
  - "2.0.0"
status: "published"
verification: "implemented"
related:
  - "mechanic-boss-v3"
  - "guide-boss-combat-tier"
  - "item-astral-void-blade"
  - "recipe-summon-void-worm"
sources:
  - title: "Dữ liệu trong game Trip Monogatari 26.3"
    type: "in-game"
    accessedAt: "2026-12-24"
updatedAt: "2026-12-24"
---

## Tổng Quan
**Void Worm** là Boss **WORLD_BOSS (Tier 4)** thuộc hệ thống **20 trận Boss (22 mô hình 3D)** của Trip Monogatari. Toàn bộ đòn đánh đều có tín hiệu cảnh báo rõ ràng (kỹ năng thường báo trước khoảng **0.8 giây**, tuyệt kỹ báo trước khoảng **1.4 giây**), sau mỗi tuyệt kỹ Boss sẽ có khoảng **3 giây nghỉ** để người chơi phản công.

## Vị Trí & Cách Gặp
Ném (Q) [Ấu Trùng Hư Không] lên Bàn Tế Triệu Hồi tại Xương Rồng Hư Vô / Vết Nứt Nullscape / Lâu Đài End (The End).

Sân đấu Hư Không rộng lớn với góc nhìn xa để theo dõi toàn bộ chiều dài 15 đốt thân của Void Worm.

## Diễn Biến Theo Giai Đoạn & Mẹo Chiến Đấu
- **Đổi mục tiêu thông minh (tổ đội):** Khi đánh nhiều người, Boss ưu tiên xoay sang mục tiêu khác còn trong tầm sau mỗi lượt chiêu — hãy luân phiên hút sự chú ý và giữ đội hình hợp lý.
- **Nhịp Phase:** Boss chuyển giai đoạn rõ rệt theo mốc máu (**Phase 2 < 65% HP**, mở khóa **Tuyệt Kỹ < 45% HP**, **Cuồng Nộ < 35% HP**).
- **Kinh nghiệm thực chiến:** Đừng đứng im cố thủ trước vòng siết — luôn để mắt tới hướng cuộn của đầu rắn và tìm khe thoát trước nhịp thứ 2 và 3. Tấn công vào **vùng đầu** cho hiệu quả tối ưu.

## Trang Bị & Chuẩn Bị Khuyên Dùng
- Vũ khí tầm xa mạnh (Cung/Nỏ với **Tiễn Vọng Âm** hoặc **Xạ Thủ Chuẩn Xác**), **Elytra** hoặc thuốc Rơi Chậm + Tốc Độ.
- Để nhận phần thưởng tổ đội, mỗi thành viên cần đạt ít nhất **10% tổng điểm đóng góp** và tối thiểu **25 điểm** (tính cả sát thương, hồi máu và chặn đòn).
- Chú ý **cửa sổ hồi thế (Recovery)** sau các chiêu lớn — đây là lúc lý tưởng để dồn sát thương tối đa!
