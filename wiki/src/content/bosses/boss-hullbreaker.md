---
id: "boss-hullbreaker"
title: "Hullbreaker"
slug: "bosses/hullbreaker"
type: "boss"
description: "WORLD_BOSS (Tier 4) (2,200 HP cơ bản) — Ném (Q) [Ngọc Trai Vực Thẳm] lên Bàn Tế Triệu Hồi tại Đền Đinh Ba / Thành Phố Biển Sâu (DnT / Hopo / Katter)."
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
  - "hullbreaker"
  - "TRIP_BOSS_HULLBREAKER"
  - "Hullbreaker"
icon: "/assets/bosses/hullbreaker.png"
image: "/assets/bosses/hullbreaker.png"
entityId: "trip_monogatari:hullbreaker"
modelId: "trip_hullbreaker"
bossTier: "WORLD_BOSS"
bossTierLabel: "WORLD_BOSS (Tier 4)"
tier: "WORLD"
health: 2200
damage: 18
armor: 14
movementSpeed: 0.34
knockbackResistance: 0.95
fireImmune: false
arena: "Đền Đinh Ba / Thành Phố Biển Sâu (DnT / Hopo / Katter)"
spawnMode: "SANCTUARY_ALTAR"
summonMethod: "Ném (Q) [Ngọc Trai Vực Thẳm] lên Bàn Tế Triệu Hồi tại Đền Đinh Ba / Thành Phố Biển Sâu (DnT / Hopo / Katter)."
summonRelic: "Chuông Triệu Hồi Vực Thẳm (Triệu Hồi Hullbreaker)"
summonRelicIcon: "/assets/icons/summon/abyssal_pearl_summon.png"
summonGrid:
  - id: "minecraft:prismarine_shard"
    name: "Mảnh Prismarine"
    icon: "/assets/mc/prismarine_crystals.png"
    color: "#14b8a6"
    short: "MP"
  - id: "minecraft:nautilus_shell"
    name: "Vỏ Ốc Nautilus"
    icon: "/assets/mc/bowl.png"
    color: "#f1f5f9"
    short: "VỐ"
  - id: "minecraft:prismarine_shard"
    name: "Mảnh Prismarine"
    icon: "/assets/mc/prismarine_crystals.png"
    color: "#14b8a6"
    short: "MP"
  - id: "minecraft:nautilus_shell"
    name: "Vỏ Ốc Nautilus"
    icon: "/assets/mc/bowl.png"
    color: "#f1f5f9"
    short: "VỐ"
  - id: "minecraft:heart_of_the_sea"
    name: "Trái Tim Đại Dương"
    icon: "/assets/icons/eyes/guardian_eye.png"
    color: "#06b6d4"
    short: "TT"
  - id: "minecraft:nautilus_shell"
    name: "Vỏ Ốc Nautilus"
    icon: "/assets/mc/bowl.png"
    color: "#f1f5f9"
    short: "VỐ"
  - id: "minecraft:prismarine_shard"
    name: "Mảnh Prismarine"
    icon: "/assets/mc/prismarine_crystals.png"
    color: "#14b8a6"
    short: "MP"
  - id: "minecraft:nautilus_shell"
    name: "Vỏ Ốc Nautilus"
    icon: "/assets/mc/bowl.png"
    color: "#f1f5f9"
    short: "VỐ"
  - id: "minecraft:prismarine_shard"
    name: "Mảnh Prismarine"
    icon: "/assets/mc/prismarine_crystals.png"
    color: "#14b8a6"
    short: "MP"
trophy: "Ngọc Trai Vực Thẳm"
eyeDropId: "eye-guardian-eye"
signatureWeaponId: "item-hullbreaker-abyssal-blade"
v3Signature: "Phá Đèn Dụ: Trong 1.0s tụ sáng Abyssal Lunge, đánh >=6 DMG hủy cú lao & choáng 2.5s ×1.35! Maelstrom giới hạn lực hút v=3.5; Depth Crush an toàn tâm r<=3.0b."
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
  - name: "HullbreakerAbyssalLunge"
    id: "HullbreakerAbyssalLunge"
    type: "Kỹ năng 1"
    damage: 22
    radius: 12
    cooldown: 8.0
    description: "Đuôi quẫy mạnh rồi lao thẳng dưới nước quét qua vùng va chạm rộng dọc đường đi."
    counter: "Dùng **Vây Cá Heo / Dòng Chảy** hoặc bộ **Scuba Gear** để lách thẳng lên/xuống (trục Y) thay vì chỉ bơi ngang."
  - name: "HullbreakerMaelstrom"
    id: "HullbreakerMaelstrom"
    type: "Kỹ năng 2"
    damage: 20
    radius: 10
    cooldown: 11.0
    description: "Tạo **xoáy nước khổng lồ** hút người chơi về tâm, kết thúc bằng một **cột bọt đẩy ngược lên**."
    counter: "Đứng nấp **sau vật chắn** để giảm lực hút hoặc đánh từ **≥ 6 sát thương lúc Boss đang báo chiêu** để ngắt niệm."
  - name: "HullbreakerDepthCrush"
    id: "HullbreakerDepthCrush"
    type: "Tuyệt kỹ (<45% HP)"
    damage: 30
    radius: 14
    cooldown: 25.0
    description: "Tuyệt kỹ mở dưới 45% máu: **Áp Suất Hủy Diệt** đánh thẳng vào vùng tâm trước rồi siết mạnh vành ngoài. Sau chiêu Boss nghỉ 3 giây."
    counter: "Di chuyển nhịp hai bước: tránh tâm ở nhịp đầu rồi lách vào trong/ra ngoài rìa an toàn khi vành ngoài siết lại."
lootTable:
  - itemId: "trophy-hullbreaker"
    label: "Ngọc Trai Vực Thẳm"
    count: "1"
    chance: "100%"
    note: "Cúp Boss (dùng rèn / trưng bày)."
    icon: "/assets/icons/trophy/hullbreaker.png"
  - itemId: "item-hullbreaker-abyssal-blade"
    label: "Lõi Thủy Triều Vực Thẳm"
    count: "1"
    chance: "25%"
    note: "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép)."
    icon: "/assets/weapons/hullbreaker_abyssal_blade.png"
  - itemId: "eye-guardian-eye"
    label: "Mắt Biển Sâu"
    count: "1"
    icon: "/assets/icons/eyes/guardian_eye.png"
    note: "Mắt Ender 3D thuộc tiến trình 12/16 mở cổng The End."
gallery:
  - src: "/assets/media/arenas-v4/hullbreaker-inside.webp"
    caption: "Sân đá prismarine dưới nước (nhìn đêm) · V4 trên thế giới phẳng"
    alt: "Hullbreaker — Sân đá prismarine dưới nước (nhìn đêm)"
    kind: "gameplay"
    version: "26.3"
  - src: "/assets/media/arenas-v4/hullbreaker.webp"
    caption: "Bể nước nhìn từ trên cao · V4 trên thế giới phẳng"
    alt: "Hullbreaker — Bể nước nhìn từ trên cao"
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
  - "item-hullbreaker-abyssal-blade"
  - "eye-guardian-eye"
  - "recipe-summon-hullbreaker"
sources:
  - title: "Dữ liệu trong game Trip Monogatari 26.3"
    type: "in-game"
    accessedAt: "2026-12-24"
updatedAt: "2026-12-24"
---

## Tổng Quan
**Hullbreaker** là Boss **WORLD_BOSS (Tier 4)** thuộc hệ thống **20 trận Boss (22 mô hình 3D)** của Trip Monogatari. Toàn bộ đòn đánh đều có tín hiệu cảnh báo rõ ràng (kỹ năng thường báo trước khoảng **0.8 giây**, tuyệt kỹ báo trước khoảng **1.4 giây**), sau mỗi tuyệt kỹ Boss sẽ có khoảng **3 giây nghỉ** để người chơi phản công.

## Vị Trí & Cách Gặp
Ném (Q) [Ngọc Trai Vực Thẳm] lên Bàn Tế Triệu Hồi tại Đền Đinh Ba / Thành Phố Biển Sâu (DnT / Hopo / Katter).

Đấu trường ngập nước hoàn toàn với các cột bọt hỗ trợ di chuyển và vật chắn dưới đáy biển. Đừng quên trang bị **Thở Dưới Nước** trước khi triệu hồi!

## Diễn Biến Theo Giai Đoạn & Mẹo Chiến Đấu
- **Đổi mục tiêu thông minh (tổ đội):** Khi đánh nhiều người, Boss ưu tiên xoay sang mục tiêu khác còn trong tầm sau mỗi lượt chiêu — hãy luân phiên hút sự chú ý và giữ đội hình hợp lý.
- **Nhịp Phase:** Boss chuyển giai đoạn rõ rệt theo mốc máu (**Phase 2 < 65% HP**, mở khóa **Tuyệt Kỹ < 45% HP**, **Cuồng Nộ < 35% HP**).
- **Kinh nghiệm thực chiến:** Hullbreaker là trận chiến **3 chiều dưới nước** duy nhất trong 20 Boss. Tận dụng ngắt niệm (≥ 6 sát thương trong lúc báo Xoáy Nước) sẽ giúp kiểm soát nhịp trận rất tốt.

## Trang Bị & Chuẩn Bị Khuyên Dùng
- Bộ giáp **Scuba Gear** hoặc mũ **Hô Hấp / Thủy Tộc**, **Đinh Ba (Trident)** và **Thuốc Nhìn Đêm + Thở Dưới Nước**.
- Để nhận phần thưởng tổ đội, mỗi thành viên cần đạt ít nhất **10% tổng điểm đóng góp** và tối thiểu **25 điểm** (tính cả sát thương, hồi máu và chặn đòn).
- Chú ý **cửa sổ hồi thế (Recovery)** sau các chiêu lớn — đây là lúc lý tưởng để dồn sát thương tối đa!
