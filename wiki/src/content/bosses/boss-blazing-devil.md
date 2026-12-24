---
id: "boss-blazing-devil"
title: "Blazing Devil"
slug: "bosses/blazing-devil"
type: "boss"
description: "DUNGEON_BOSS (Tier 3) (920 HP cơ bản) — tự thức tỉnh canh giữ công trình: Pháo Đài Nether / Nether Keep / Sanctum Incendium (1 Boss / công trình)."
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
  - "blazing_devil"
  - "TRIP_BOSS_BLAZING_DEVIL"
  - "Blazing Devil"
icon: "/assets/bosses/blazing_devil.png"
image: "/assets/bosses/blazing_devil.png"
entityId: "trip_monogatari:blazing_devil"
modelId: "trip_blazing_devil"
bossTier: "DUNGEON_BOSS"
bossTierLabel: "DUNGEON_BOSS (Tier 3)"
tier: "DUNGEON"
health: 920
damage: 15
armor: 12
movementSpeed: 0.33
knockbackResistance: 0.85
fireImmune: true
arena: "Pháo Đài Nether / Nether Keep / Sanctum Incendium"
spawnMode: "STRUCTURE_GUARDIAN"
summonMethod: "Tự thức tỉnh canh giữ công trình: Pháo Đài Nether / Nether Keep / Sanctum Incendium (1 Boss / công trình)."
trophy: "Sừng Ác Quỷ Rực Cháy"
eyeDropId: "eye-nether-eye"
signatureWeaponId: "item-blazing-demon-greataxe"
v3Signature: "Sàn Hỏa Ngục Xoay (particle-only 90° không đốt địa hình) + Brimstone Nova có tâm an toàn r<=3.4b & mở 3.0s ×1.25 Recovery."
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
  - name: "DevilHellfireTrident"
    id: "DevilHellfireTrident"
    type: "Kỹ năng 1"
    damage: 19
    radius: 12
    cooldown: 7.5
    description: "Vung cổ tay ném vật thể **đinh ba địa ngục** bay thẳng dọc trục (kiểm tra va chạm theo **5 đoạn bay**, mỗi đoạn 2.4 block, tổng tầm xa 12 block)."
    counter: "Quan sát cổ tay ném và bước ngang khỏi đường trục thẳng; đừng lùi thẳng theo hướng bay của đinh ba."
  - name: "DevilInfernoDive"
    id: "DevilInfernoDive"
    type: "Kỹ năng 2"
    damage: 20
    radius: 8
    cooldown: 11.0
    description: "Gập gối tụ lực rồi bổ nhào dữ dội tới vị trí đã khóa của người chơi."
    counter: "Đổi hướng ngay sau khoảnh khắc Boss gập gối bay lên để cú lao đáp hụt xuống mặt đất."
  - name: "DevilBrimstoneNova"
    id: "DevilBrimstoneNova"
    type: "Tuyệt kỹ (<45% HP)"
    damage: 27
    radius: 13
    cooldown: 23.0
    description: "Tuyệt kỹ mở dưới 45% máu: mở hai tay phát nổ **Tân Tinh Lưu Huỳnh** tạo 3 nhánh lửa/vành nổ nhưng **chừa vùng tâm và cửa sau**. Boss nghỉ 3 giây sau khi nổ."
    counter: "Chạy áp sát vào vùng tâm an toàn hoặc lách ra cửa sau khi thấy Boss mở rộng hai tay; nhớ **phá 2 vật liên kết** để tránh bị thiêu đốt liên tục."
lootTable:
  - itemId: "trophy-blazing-devil"
    label: "Sừng Ác Quỷ Rực Cháy"
    count: "1"
    chance: "100%"
    note: "Cúp Boss (dùng rèn / trưng bày)."
    icon: "/assets/icons/trophy/blazing_devil.png"
  - itemId: "item-blazing-demon-greataxe"
    label: "Đại Rìu Ác Quỷ Địa Ngục"
    count: "1"
    chance: "25%"
    note: "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép)."
    icon: "/assets/weapons/blazing_demon_greataxe.png"
  - itemId: "eye-nether-eye"
    label: "Mắt Địa Ngục"
    count: "1"
    icon: "/assets/icons/eyes/nether_eye.png"
    note: "Mắt Ender 3D thuộc tiến trình 12/16 mở cổng The End."
gallery:
  - src: "/assets/media/arenas-v4/blazing-devil-inside.webp"
    caption: "Những đường đỏ trên sàn thành (nhìn đêm) · V4 trên thế giới phẳng"
    alt: "Blazing Devil — Những đường đỏ trên sàn thành (nhìn đêm)"
    kind: "gameplay"
    version: "26.3"
  - src: "/assets/media/arenas-v4/blazing-devil.webp"
    caption: "Pháo đài gạch Nether · V4 trên thế giới phẳng"
    alt: "Blazing Devil — Pháo đài gạch Nether"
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
  - "item-blazing-demon-greataxe"
  - "eye-nether-eye"
sources:
  - title: "Dữ liệu trong game Trip Monogatari 26.3"
    type: "in-game"
    accessedAt: "2026-12-24"
updatedAt: "2026-12-24"
---

## Tổng Quan
**Blazing Devil** là Boss **DUNGEON_BOSS (Tier 3)** thuộc hệ thống **20 trận Boss (22 mô hình 3D)** của Trip Monogatari. Toàn bộ đòn đánh đều có tín hiệu cảnh báo rõ ràng (kỹ năng thường báo trước khoảng **0.8 giây**, tuyệt kỹ báo trước khoảng **1.4 giây**), sau mỗi tuyệt kỹ Boss sẽ có khoảng **3 giây nghỉ** để người chơi phản công.

## Vị Trí & Cách Gặp
Tự thức tỉnh canh giữ công trình: Pháo Đài Nether / Nether Keep / Sanctum Incendium (1 Boss / công trình).

Tọa lạc ở môi trường lửa nóng khắc nghiệt. Trước khi gọi Boss, hãy kiểm tra đường lùi khỏi dung nham xung quanh và xác định vị trí 2 vật liên kết.

## Diễn Biến Theo Giai Đoạn & Mẹo Chiến Đấu
- **Đổi mục tiêu thông minh (tổ đội):** Khi đánh nhiều người, Boss ưu tiên xoay sang mục tiêu khác còn trong tầm sau mỗi lượt chiêu — hãy luân phiên hút sự chú ý và giữ đội hình hợp lý.
- **Nhịp Phase:** Boss chuyển giai đoạn rõ rệt theo mốc máu (**Phase 2 < 65% HP**, mở khóa **Tuyệt Kỹ < 45% HP**, **Cuồng Nộ < 35% HP**).
- **Kinh nghiệm thực chiến:** Luôn duy trì **Kháng Lửa** xuyên suốt cả trận để tránh sát thương phụ từ môi trường và bỏng kéo dài khi dồn vào né 3 nhánh lửa.

## Trang Bị & Chuẩn Bị Khuyên Dùng
- **Thuốc Kháng Lửa (Fire Resistance)** là bắt buộc! Mang kèm **Cúp / Vũ khí tầm xa** để phá 2 vật liên kết nhanh và bộ giáp **Bước Qua Dung Nham** nếu có.
- Để nhận phần thưởng tổ đội, mỗi thành viên cần đạt ít nhất **10% tổng điểm đóng góp** và tối thiểu **25 điểm** (tính cả sát thương, hồi máu và chặn đòn).
- Chú ý **cửa sổ hồi thế (Recovery)** sau các chiêu lớn — đây là lúc lý tưởng để dồn sát thương tối đa!
