---
id: "boss-blighted-marrow"
title: "The Blighted Marrow"
slug: "bosses/blighted-marrow"
type: "boss"
description: "DUNGEON_BOSS (Tier 3) (860 HP cơ bản) — tự thức tỉnh canh giữ công trình: Hầm Mộ Dịch Bệnh (Creeping Crypt) / Stronghold / Trại Đầm Lầy (1 Boss / công trình)."
summary: "DUNGEON_BOSS (Tier 3)"
category:
  - "entities"
  - "bosses"
  - "combat"
tags:
  - "boss"
  - "dungeon_boss"
origin: "trip-monogatari"
aliases:
  - "blighted_marrow"
  - "TRIP_BOSS_BLIGHTED_MARROW"
  - "The Blighted Marrow"
icon: "/assets/bosses/blighted_marrow.png"
image: "/assets/bosses/blighted_marrow.png"
entityId: "trip_monogatari:blighted_marrow"
modelId: "trip_blighted_marrow"
bossTier: "DUNGEON_BOSS"
bossTierLabel: "DUNGEON_BOSS (Tier 3)"
tier: "DUNGEON"
health: 860
damage: 14
armor: 12
movementSpeed: 0.31
knockbackResistance: 0.85
fireImmune: false
arena: "Hầm Mộ Dịch Bệnh (Creeping Crypt) / Stronghold / Trại Đầm Lầy"
spawnMode: "STRUCTURE_GUARDIAN"
summonMethod: "Tự thức tỉnh canh giữ công trình: Hầm Mộ Dịch Bệnh (Creeping Crypt) / Stronghold / Trại Đầm Lầy (1 Boss / công trình)."
trophy: "Tủy Xương Dịch Bệnh"
eyeDropId: "eye-undead-eye"
signatureWeaponId: "item-marrow-plague-longsword"
v3Signature: "Ôn Dịch 5 Stack (12s): Tích Poison → Weakness + Wither khi trúng đòn; giải sạch tức thì bằng Xô Sữa hoặc bước vào Vùng Thanh Tẩy trắng (<65% HP)."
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
  - name: "MarrowPlagueNova"
    id: "MarrowPlagueNova"
    type: "Kỹ năng 1"
    damage: 17
    radius: 8
    cooldown: 8.0
    description: "Phóng một làn sóng dịch bệnh (Nova) lan tròn từ thân Boss ra xung quanh."
    counter: "Lùi nhanh khỏi tầm thân Boss khi hàm và gai bắt đầu rung mở rộng."
  - name: "MarrowBlightCleave"
    id: "MarrowBlightCleave"
    type: "Kỹ năng 2"
    damage: 18
    radius: 6
    cooldown: 10.5
    description: "Chém chéo để lại vệt dịch bệnh kéo dài theo đúng hướng chém, phần đuôi phân đốt phản lực theo cú vung."
    counter: "Bước né vuông góc sang phía không có vệt dịch; tuyệt đối không đi ngược qua dải độc còn lưu lại."
  - name: "MarrowPestilenceStorm"
    id: "MarrowPestilenceStorm"
    type: "Tuyệt kỹ (<45% HP)"
    damage: 25
    radius: 12
    cooldown: 23.0
    description: "Tuyệt kỹ mở dưới 45% máu: **3 đợt bào tử ôn dịch** liên tiếp làm tích tầng dịch bệnh, có thể **lây lan sang đồng đội đứng gần hơn 3 block**. Sau chiêu Boss nghỉ 3 giây."
    counter: "Khi đi tổ đội, **giữ khoảng cách trên 3 block** giữa từng người chơi để chặn hiệu ứng lây tầng dịch bệnh!"
lootTable:
  - itemId: "trophy-blighted-marrow"
    label: "Tủy Xương Dịch Bệnh"
    count: "1"
    chance: "100%"
    note: "Cúp Boss (dùng rèn / trưng bày)."
    icon: "/assets/icons/trophy/blighted_marrow.png"
  - itemId: "item-marrow-plague-longsword"
    label: "Chuông Ôn Dịch Blighted"
    count: "1"
    chance: "25%"
    note: "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép)."
    icon: "/assets/weapons/marrow_plague_longsword.png"
  - itemId: "eye-undead-eye"
    label: "Mắt Bất Tử"
    count: "1"
    icon: "/assets/icons/eyes/undead_eye.png"
    note: "Mắt Ender 3D thuộc tiến trình 12/16 mở cổng The End."
gallery:
  - src: "/assets/media/arenas-v4/blighted-marrow.webp"
    caption: "Vòm xương bên bờ đầm · V4 trên thế giới phẳng"
    alt: "The Blighted Marrow — Vòm xương bên bờ đầm"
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
  - "item-marrow-plague-longsword"
  - "eye-undead-eye"
sources:
  - title: "Dữ liệu trong game Trip Monogatari 26.3"
    type: "in-game"
    accessedAt: "2026-12-24"
updatedAt: "2026-12-24"
---

## Tổng Quan
**The Blighted Marrow** là Boss **DUNGEON_BOSS (Tier 3)** thuộc hệ thống **20 trận Boss (22 mô hình 3D)** của Trip Monogatari. Toàn bộ đòn đánh đều có tín hiệu cảnh báo rõ ràng (kỹ năng thường báo trước khoảng **0.8 giây**, tuyệt kỹ báo trước khoảng **1.4 giây**), sau mỗi tuyệt kỹ Boss sẽ có khoảng **3 giây nghỉ** để người chơi phản công.

## Vị Trí & Cách Gặp
Tự thức tỉnh canh giữ công trình: Hầm Mộ Dịch Bệnh (Creeping Crypt) / Stronghold / Trại Đầm Lầy (1 Boss / công trình).

Đấu trường rộng rãi là chìa khóa cho tổ đội: hãy chia mỗi người một góc cách nhau tối thiểu 3–4 block.

## Diễn Biến Theo Giai Đoạn & Mẹo Chiến Đấu
- **Đổi mục tiêu thông minh (tổ đội):** Khi đánh nhiều người, Boss ưu tiên xoay sang mục tiêu khác còn trong tầm sau mỗi lượt chiêu — hãy luân phiên hút sự chú ý và giữ đội hình hợp lý.
- **Nhịp Phase:** Boss chuyển giai đoạn rõ rệt theo mốc máu (**Phase 2 < 65% HP**, mở khóa **Tuyệt Kỹ < 45% HP**, **Cuồng Nộ < 35% HP**).
- **Kinh nghiệm thực chiến:** Theo dõi thanh tầng dịch bệnh trên người; nếu bị trúng bào tử, chủ động tách khỏi đồng đội cho tới khi hết đợt rồi mới hội quân đánh tiếp.

## Trang Bị & Chuẩn Bị Khuyên Dùng
- Phù phép **Kháng Độc (Venom Protection)**, xô sữa hoặc thuốc giải độc và táo vàng hồi phục liên tục.
- Để nhận phần thưởng tổ đội, mỗi thành viên cần đạt ít nhất **10% tổng điểm đóng góp** và tối thiểu **25 điểm** (tính cả sát thương, hồi máu và chặn đòn).
- Chú ý **cửa sổ hồi thế (Recovery)** sau các chiêu lớn — đây là lúc lý tưởng để dồn sát thương tối đa!
