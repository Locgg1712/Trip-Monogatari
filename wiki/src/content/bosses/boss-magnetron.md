---
id: "boss-magnetron"
title: "Magnetron"
slug: "bosses/magnetron"
type: "boss"
description: "MINI_BOSS (Tier 3) (460 HP cơ bản) — tự thức tỉnh canh giữ công trình: Hầm Mỏ Deepslate / Sulfur Hopo / Tiền Đồn Khai Mỏ (1 Boss / công trình)."
summary: "MINI_BOSS (Tier 3)"
category:
  - "entities"
  - "bosses"
  - "combat"
tags:
  - "boss"
  - "mini_boss"
origin: "trip-monogatari"
aliases:
  - "magnetron"
  - "TRIP_BOSS_MAGNETRON"
  - "Magnetron"
icon: "/assets/bosses/magnetron.png"
image: "/assets/bosses/magnetron.png"
entityId: "trip_monogatari:magnetron"
modelId: "trip_magnetron"
bossTier: "MINI_BOSS"
bossTierLabel: "MINI_BOSS (Tier 3)"
tier: "MINI"
health: 460
damage: 13
armor: 14
movementSpeed: 0.26
knockbackResistance: 0.9
fireImmune: true
arena: "Hầm Mỏ Deepslate / Sulfur Hopo / Tiền Đồn Khai Mỏ"
spawnMode: "STRUCTURE_GUARDIAN"
summonMethod: "Tự thức tỉnh canh giữ công trình: Hầm Mỏ Deepslate / Sulfur Hopo / Tiền Đồn Khai Mỏ (1 Boss / công trình)."
trophy: "Lõi Nam Châm Lưỡng Cực"
eyeDropId: "eye-lost-eye"
signatureWeaponId: "item-magnetron-mjolnir"
v3Signature: "Từ Trường Capped (v=3.5): <50% HP kích hoạt 2 Trụ Từ Trường hút nhẹ xung quanh; cả Polarity Beam & Pull đều mở 1.2s ×1.15 Recovery."
phases:
  - name: "Phase 1"
    trigger: "100% – 65% HP"
    description: "Bộ chiêu thức cơ bản và telegraph 0.8s."
  - name: "Phase 2"
    trigger: "< 65% HP"
    description: "Kháng sát thương 2.5s + đẩy lùi, mở khóa Ultimate ở mốc < 45% HP."
attacks:
  - name: "MagnetronMagneticPull"
    id: "MagnetronMagneticPull"
    type: "Kỹ năng 1"
    damage: 14
    radius: 10
    cooldown: 7.5
    description: "Hai càng khép lại, 5 mảnh sắt xoáy vào tâm tạo lực hút mạnh qua các vòng co rồi chuyển sang lực đẩy trước khi kết thúc biến thể dài."
    counter: "Chạy ngược hướng hút và ưu tiên **phá 2 khối lõi sắt** khi Boss đang tụ lực để ngừng tác động từ trường."
  - name: "MagnetronPolarityBeam"
    id: "MagnetronPolarityBeam"
    type: "Kỹ năng 2"
    damage: 18
    radius: 12
    cooldown: 11.0
    description: "Hai tay phóng tia lệch nhịp rồi nhập lại thành một chùm sấm sét phân cực mạnh khiến thân Magnetron giật ngược về sau."
    counter: "Lợi dụng lúc hai tia còn tách đôi để tìm góc né chéo; tránh đứng thẳng trước mặt khi hai tia bắt đầu nhập tâm."
lootTable:
  - itemId: "trophy-magnetron"
    label: "Lõi Nam Châm Lưỡng Cực"
    count: "1"
    chance: "100%"
    note: "Cúp Boss (dùng rèn / trưng bày)."
    icon: "/assets/icons/trophy/magnetron.png"
  - itemId: "item-magnetron-mjolnir"
    label: "Lôi Búa Từ Trường Mjolnir"
    count: "1"
    chance: "25%"
    note: "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép)."
    icon: "/assets/weapons/magnetron_mjolnir.png"
  - itemId: "eye-lost-eye"
    label: "Mắt Mỏ Cổ"
    count: "1"
    icon: "/assets/icons/eyes/lost_eye.png"
    note: "Mắt Ender 3D thuộc tiến trình 12/16 mở cổng The End."
gallery:
  - src: "/assets/media/arenas-v4/magnetron-inside.webp"
    caption: "Đường ray và giàn chống hầm mỏ (nhìn đêm) · V4 trên thế giới phẳng"
    alt: "Magnetron — Đường ray và giàn chống hầm mỏ (nhìn đêm)"
    kind: "gameplay"
    version: "26.3"
  - src: "/assets/media/arenas-v4/magnetron.webp"
    caption: "Vòm đá phủ kín khu mỏ · V4 trên thế giới phẳng"
    alt: "Magnetron — Vòm đá phủ kín khu mỏ"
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
  - "item-magnetron-mjolnir"
  - "eye-lost-eye"
sources:
  - title: "Dữ liệu trong game Trip Monogatari 26.3"
    type: "in-game"
    accessedAt: "2026-12-24"
updatedAt: "2026-12-24"
---

## Tổng Quan
**Magnetron** là Boss **MINI_BOSS (Tier 3)** thuộc hệ thống **20 trận Boss (22 mô hình 3D)** của Trip Monogatari. Toàn bộ đòn đánh đều có tín hiệu cảnh báo rõ ràng (kỹ năng thường báo trước khoảng **0.8 giây**, tuyệt kỹ báo trước khoảng **1.4 giây**), sau mỗi tuyệt kỹ Boss sẽ có khoảng **3 giây nghỉ** để người chơi phản công.

## Vị Trí & Cách Gặp
Tự thức tỉnh canh giữ công trình: Hầm Mỏ Deepslate / Sulfur Hopo / Tiền Đồn Khai Mỏ (1 Boss / công trình).

Đấu trường nhiều khoảng trống với hai lõi sắt liên kết. Hãy để ý vị trí 5 mảnh sắt xoáy trên không để nhận diện ngay thời điểm lực hút bắt đầu.

## Diễn Biến Theo Giai Đoạn & Mẹo Chiến Đấu
- **Đổi mục tiêu thông minh (tổ đội):** Khi đánh nhiều người, Boss ưu tiên xoay sang mục tiêu khác còn trong tầm sau mỗi lượt chiêu — hãy luân phiên hút sự chú ý và giữ đội hình hợp lý.
- **Nhịp Phase:** Boss chuyển giai đoạn rõ rệt theo mốc máu (**Phase 2 < 65% HP**, mở khóa **Tuyệt Kỹ < 45% HP**, **Cuồng Nộ < 35% HP**).
- **Kinh nghiệm thực chiến:** Khi lực hút chuyển thành lực đẩy, đừng chạy quá sát mép hoặc chướng ngại. Phá hai khối sắt đúng lúc sẽ mở ra cửa sổ tấn công an toàn rất lớn.

## Trang Bị & Chuẩn Bị Khuyên Dùng
- Cúp đào nhanh để xử lý các lõi sắt, kèm giáp độ bền cao và thuốc hồi phục tức thì.
- Để nhận phần thưởng tổ đội, mỗi thành viên cần đạt ít nhất **10% tổng điểm đóng góp** và tối thiểu **25 điểm** (tính cả sát thương, hồi máu và chặn đòn).
- Chú ý **cửa sổ hồi thế (Recovery)** sau các chiêu lớn — đây là lúc lý tưởng để dồn sát thương tối đa!
