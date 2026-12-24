---
id: "boss-redstone-golem"
title: "Redstone Golem"
slug: "bosses/redstone-golem"
type: "boss"
description: "RAID_BOSS (Tier 2) (900 HP cơ bản) — tự thức tỉnh canh giữ công trình: Phòng Thí Nghiệm Biển Sâu / Tháp Kỹ Sư / Đền Chiến Đấu T4–T5 (1 Boss / công trình)."
summary: "RAID_BOSS (Tier 2)"
category:
  - "entities"
  - "bosses"
  - "combat"
tags:
  - "boss"
  - "raid_boss"
origin: "trip-monogatari"
aliases:
  - "redstone_golem"
  - "TRIP_BOSS_REDSTONE_GOLEM"
  - "Redstone Golem"
icon: "/assets/bosses/redstone_golem.png"
image: "/assets/bosses/redstone_golem.png"
entityId: "trip_monogatari:redstone_golem"
modelId: "trip_redstone_golem"
bossTier: "RAID_BOSS"
bossTierLabel: "RAID_BOSS (Tier 2)"
tier: "RAID"
health: 900
damage: 14
armor: 10
movementSpeed: 0.25
knockbackResistance: 0.9
fireImmune: true
arena: "Phòng Thí Nghiệm Biển Sâu / Tháp Kỹ Sư / Đền Chiến Đấu T4–T5"
spawnMode: "STRUCTURE_GUARDIAN"
summonMethod: "Tự thức tỉnh canh giữ công trình: Phòng Thí Nghiệm Biển Sâu / Tháp Kỹ Sư / Đền Chiến Đấu T4–T5 (1 Boss / công trình)."
trophy: "Lõi Redstone Cổ Đại"
eyeDropId: "eye-corrupted-eye"
signatureWeaponId: "item-redstone-fuse-hammer"
v3Signature: "4 Lõi Pylon (<50% HP): Mỗi trụ giảm 12% DMG nhận (tối đa -48%); phá sạch cả 4 trụ gây quá tải choáng 4.0s ×1.35! RedstoneOverload an toàn ở r<=3.5b."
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
  - name: "RedstoneSlam"
    id: "RedstoneSlam"
    type: "Kỹ năng 1"
    damage: 16
    radius: 6
    cooldown: 8.0
    description: "Piston khóa lại trước khi thân máy hạ xuống đập đất, tạo các vết nứt hình chữ thập **4 hướng** phát nổ."
    counter: "Di chuyển chéo góc **45 độ** so với hướng Boss quay mặt để đứng gọn giữa khoảng an toàn của 4 nhánh chữ thập."
  - name: "RedstoneMineField"
    id: "RedstoneMineField"
    type: "Kỹ năng 2"
    damage: 18
    radius: 9
    cooldown: 13.0
    description: "Hai càng gài bãi mìn Redstone trên mặt sàn rồi kích nổ **lần lượt theo thứ tự** thay vì nổ cùng lúc."
    counter: "Quan sát thứ tự gài mìn và di chuyển ngược chiều để không bị mắc kẹt khi chuỗi nổ lan tới."
  - name: "RedstoneOverload"
    id: "RedstoneOverload"
    type: "Tuyệt kỹ (<45% HP)"
    damage: 26
    radius: 12
    cooldown: 26.0
    description: "Tuyệt kỹ mở dưới 45% máu: lõi lò nhô ra, bánh đà quay ngược và phát ra sóng quá tải mở rộng vòng có khe hở. Boss nghỉ 3 giây sau khi phóng xong."
    counter: "Tìm **khe hở** trên vòng sóng để lách qua và ưu tiên **phá 3 trụ Redstone** để giảm giáp Boss."
lootTable:
  - itemId: "trophy-redstone-golem"
    label: "Lõi Redstone Cổ Đại"
    count: "1"
    chance: "100%"
    note: "Cúp Boss (dùng rèn / trưng bày)."
    icon: "/assets/icons/trophy/redstone_golem.png"
  - itemId: "item-redstone-fuse-hammer"
    label: "Chiến Búa Lõi Redstone"
    count: "1"
    chance: "25%"
    note: "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép)."
    icon: "/assets/weapons/redstone_fuse_hammer.png"
  - itemId: "eye-corrupted-eye"
    label: "Mắt Tha Hóa"
    count: "1"
    icon: "/assets/icons/eyes/corrupted_eye.png"
    note: "Mắt Ender 3D thuộc tiến trình 12/16 mở cổng The End."
gallery:
  - src: "/assets/media/arenas-v4/redstone-golem.webp"
    caption: "Mỏ đá với giàn nâng · V4 trên thế giới phẳng"
    alt: "Redstone Golem — Mỏ đá với giàn nâng"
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
  - "item-redstone-fuse-hammer"
  - "eye-corrupted-eye"
sources:
  - title: "Dữ liệu trong game Trip Monogatari 26.3"
    type: "in-game"
    accessedAt: "2026-12-24"
updatedAt: "2026-12-24"
---

## Tổng Quan
**Redstone Golem** là Boss **RAID_BOSS (Tier 2)** thuộc hệ thống **20 trận Boss (22 mô hình 3D)** của Trip Monogatari. Toàn bộ đòn đánh đều có tín hiệu cảnh báo rõ ràng (kỹ năng thường báo trước khoảng **0.8 giây**, tuyệt kỹ báo trước khoảng **1.4 giây**), sau mỗi tuyệt kỹ Boss sẽ có khoảng **3 giây nghỉ** để người chơi phản công.

## Vị Trí & Cách Gặp
Tự thức tỉnh canh giữ công trình: Phòng Thí Nghiệm Biển Sâu / Tháp Kỹ Sư / Đền Chiến Đấu T4–T5 (1 Boss / công trình).

Đấu trường công nghiệp với **3 trụ Redstone** xung quanh. Phá sớm 3 trụ này giúp giảm rõ rệt giáp phòng thủ của Golem.

## Diễn Biến Theo Giai Đoạn & Mẹo Chiến Đấu
- **Đổi mục tiêu thông minh (tổ đội):** Khi đánh nhiều người, Boss ưu tiên xoay sang mục tiêu khác còn trong tầm sau mỗi lượt chiêu — hãy luân phiên hút sự chú ý và giữ đội hình hợp lý.
- **Nhịp Phase:** Boss chuyển giai đoạn rõ rệt theo mốc máu (**Phase 2 < 65% HP**, mở khóa **Tuyệt Kỹ < 45% HP**, **Cuồng Nộ < 35% HP**).
- **Kinh nghiệm thực chiến:** Luôn giữ tầm nhìn thoáng để đọc vị trí các quả mìn trên nền. Sau **Quá Tải Lõi Lò**, tận dụng 3 giây hồi thế để tung đòn mạnh nhất.

## Trang Bị & Chuẩn Bị Khuyên Dùng
- Cúp tốt để phá trụ nhanh, thuốc kháng lửa/nổ (Blast Protection) và giày chạy nhanh.
- Để nhận phần thưởng tổ đội, mỗi thành viên cần đạt ít nhất **10% tổng điểm đóng góp** và tối thiểu **25 điểm** (tính cả sát thương, hồi máu và chặn đòn).
- Chú ý **cửa sổ hồi thế (Recovery)** sau các chiêu lớn — đây là lúc lý tưởng để dồn sát thương tối đa!
