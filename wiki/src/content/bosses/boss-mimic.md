---
id: "boss-mimic"
title: "Mimic"
slug: "bosses/mimic"
type: "boss"
description: "MINI_BOSS (Tier 1) (220 HP cơ bản) — tự thức tỉnh canh giữ công trình: Đền Rừng / Di Tích Sa Mạc / Mimic Desert / Hầm Ngục (1 Boss / công trình)."
summary: "MINI_BOSS (Tier 1)"
category:
  - "entities"
  - "bosses"
  - "combat"
tags:
  - "boss"
  - "mini_boss"
origin: "trip-monogatari"
aliases:
  - "mimic"
  - "TRIP_BOSS_MIMIC"
  - "Mimic"
icon: "/assets/bosses/mimic.png"
image: "/assets/bosses/mimic.png"
entityId: "trip_monogatari:mimic"
modelId: "trip_mimic"
bossTier: "MINI_BOSS"
bossTierLabel: "MINI_BOSS (Tier 1)"
tier: "MINI"
health: 220
damage: 10
armor: 8
movementSpeed: 0.33
knockbackResistance: 0.6
fireImmune: false
arena: "Đền Rừng / Di Tích Sa Mạc / Mimic Desert / Hầm Ngục"
spawnMode: "STRUCTURE_GUARDIAN"
summonMethod: "Tự thức tỉnh canh giữ công trình: Đền Rừng / Di Tích Sa Mạc / Mimic Desert / Hầm Ngục (1 Boss / công trình)."
trophy: "Chiếc Răng Vàng Của Mimic"
eyeDropId: "eye-rogue-eye"
signatureWeaponId: "item-mimic-vampiric-needle"
v3Signature: "STAGGER_WINDOW: Né cú vồ MimicLeapingChomp khiến Boss kẹt nắp 2.5s (×1.50 DMG); <50% HP phân thân 2 Rương Mồi Nhử nổ 6 DMG khi vỡ."
phases:
  - name: "Phase 1"
    trigger: "100% – 65% HP"
    description: "Bộ chiêu thức cơ bản và telegraph 0.8s."
  - name: "Phase 2"
    trigger: "< 65% HP"
    description: "Kháng sát thương 2.5s + đẩy lùi, mở khóa Ultimate ở mốc < 45% HP."
attacks:
  - name: "MimicTongueLash"
    id: "MimicTongueLash"
    type: "Kỹ năng 1"
    damage: 12
    radius: 6
    cooldown: 5.5
    description: "Mimic bật nắp rương, vươn lưỡi đỏ dài theo trục thẳng rồi quét ngang trước mặt. Có tín hiệu báo chiêu trước 0.8 giây trước khi lưỡi quét ra."
    counter: "Lùi khỏi tầm quét hoặc vòng sang hai bên hông khi nắp rương bắt đầu bật mở."
  - name: "MimicLeapingChomp"
    id: "MimicLeapingChomp"
    type: "Kỹ năng 2"
    damage: 15
    radius: 5
    cooldown: 8.5
    description: "Mimic phóng vồ theo đường vòng cung tới vị trí đã khóa rồi ngoạm mạnh xuống mặt đất. Nắp rương nảy nhẹ sau cú đáp, tạo khoảnh khắc hở đòn."
    counter: "Di chuyển ngang sau khi Mimic khóa vị trí nhảy để dụ cú vồ đáp hụt rồi phản công trong lúc nắp rương hồi thế."
lootTable:
  - itemId: "trophy-mimic"
    label: "Chiếc Răng Vàng Của Mimic"
    count: "1"
    chance: "100%"
    note: "Cúp Boss (dùng rèn / trưng bày)."
    icon: "/assets/icons/trophy/mimic.png"
  - itemId: "item-mimic-vampiric-needle"
    label: "Đoản Kiếm Răng Vàng Mimic"
    count: "1"
    chance: "25%"
    note: "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép)."
    icon: "/assets/weapons/mimic_vampiric_needle.png"
  - itemId: "eye-rogue-eye"
    label: "Mắt Rừng Rậm"
    count: "1"
    icon: "/assets/icons/eyes/rogue_eye.png"
    note: "Mắt Ender 3D thuộc tiến trình 12/16 mở cổng The End."
gallery:
  - src: "/assets/media/arenas-v4/mimic.webp"
    caption: "Kho đá đổ nát giữa cây xanh · V4 trên thế giới phẳng"
    alt: "Mimic — Kho đá đổ nát giữa cây xanh"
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
  - "item-mimic-vampiric-needle"
  - "eye-rogue-eye"
sources:
  - title: "Dữ liệu trong game Trip Monogatari 26.3"
    type: "in-game"
    accessedAt: "2026-12-24"
updatedAt: "2026-12-24"
---

## Tổng Quan
**Mimic** là Boss **MINI_BOSS (Tier 1)** thuộc hệ thống **20 trận Boss (22 mô hình 3D)** của Trip Monogatari. Toàn bộ đòn đánh đều có tín hiệu cảnh báo rõ ràng (kỹ năng thường báo trước khoảng **0.8 giây**, tuyệt kỹ báo trước khoảng **1.4 giây**), sau mỗi tuyệt kỹ Boss sẽ có khoảng **3 giây nghỉ** để người chơi phản công.

## Vị Trí & Cách Gặp
Tự thức tỉnh canh giữ công trình: Đền Rừng / Di Tích Sa Mạc / Mimic Desert / Hầm Ngục (1 Boss / công trình).

Thường ẩn thân canh giữ kho báu trong hầm ngục và cấu trúc ngầm. Trước khi mở chiến đấu, nên dọn quái nhỏ quanh phòng và giữ khoảng trống 6–8 ô để dễ né cú vồ.

## Diễn Biến Theo Giai Đoạn & Mẹo Chiến Đấu
- **Đổi mục tiêu thông minh (tổ đội):** Khi đánh nhiều người, Boss ưu tiên xoay sang mục tiêu khác còn trong tầm sau mỗi lượt chiêu — hãy luân phiên hút sự chú ý và giữ đội hình hợp lý.
- **Nhịp Phase:** Boss chuyển giai đoạn rõ rệt theo mốc máu (**Phase 2 < 65% HP**, mở khóa **Tuyệt Kỹ < 45% HP**, **Cuồng Nộ < 35% HP**).
- **Kinh nghiệm thực chiến:** Ở giai đoạn đầu hãy dụ cú **Nhảy Vồ Ngoạm** để mở cửa sổ phản công. Khi máu giảm dưới mốc giữa, Mimic tăng tốc độ áp sát và xoay đòn nhanh hơn giữa Quất Lưỡi và Nhảy Vồ.

## Trang Bị & Chuẩn Bị Khuyên Dùng
- Trang bị giáp Sắt hoặc Kim Cương cơ bản, khiên chắn và vũ khí cận chiến tốc độ đánh tốt. Tránh bị dồn vào góc tường hẹp khi rương bật nắp.
- Để nhận phần thưởng tổ đội, mỗi thành viên cần đạt ít nhất **10% tổng điểm đóng góp** và tối thiểu **25 điểm** (tính cả sát thương, hồi máu và chặn đòn).
- Chú ý **cửa sổ hồi thế (Recovery)** sau các chiêu lớn — đây là lúc lý tưởng để dồn sát thương tối đa!
