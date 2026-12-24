---
id: "boss-luxtructosaurus"
title: "Luxtructosaurus"
slug: "bosses/luxtructosaurus"
type: "boss"
description: "WORLD_BOSS (Tier 5) (3,200 HP cơ bản) — Ném (Q) [Hổ Phách Cổ Đại] lên Bàn Tế Triệu Hồi tại Bàn Tế Địa Ngục / Thành Cấm Địa / Lò Nether (Incendium)."
summary: "WORLD_BOSS (Tier 5)"
category:
  - "entities"
  - "bosses"
  - "combat"
tags:
  - "boss"
  - "world_boss"
origin: "trip-monogatari"
aliases:
  - "luxtructosaurus"
  - "TRIP_BOSS_LUXTRUCTOSAURUS"
  - "Luxtructosaurus"
icon: "/assets/bosses/luxtructosaurus.png"
image: "/assets/bosses/luxtructosaurus.png"
entityId: "trip_monogatari:luxtructosaurus"
modelId: "trip_luxtructosaurus"
bossTier: "WORLD_BOSS"
bossTierLabel: "WORLD_BOSS (Tier 5)"
tier: "WORLD"
health: 3200
damage: 24
armor: 18
movementSpeed: 0.3
knockbackResistance: 1.0
fireImmune: true
arena: "Bàn Tế Địa Ngục / Thành Cấm Địa / Lò Nether (Incendium)"
spawnMode: "SANCTUARY_ALTAR"
summonMethod: "Ném (Q) [Hổ Phách Cổ Đại] lên Bàn Tế Triệu Hồi tại Bàn Tế Địa Ngục / Thành Cấm Địa / Lò Nether (Incendium)."
summonRelic: "Hổ Phách Cổ Đại (Triệu Hồi Luxtructosaurus)"
summonRelicIcon: "/assets/icons/summon/amber_curiosity_summon.png"
summonGrid:
  - id: "minecraft:magma_block"
    name: "Khối Magma"
    icon: "/assets/mc/fire_charge.png"
    color: "#ea580c"
    short: "KM"
  - id: "minecraft:bone_block"
    name: "Khối Xương"
    icon: "/assets/mc/quartz.png"
    color: "#f8fafc"
    short: "KX"
  - id: "minecraft:magma_block"
    name: "Khối Magma"
    icon: "/assets/mc/fire_charge.png"
    color: "#ea580c"
    short: "KM"
  - id: "minecraft:bone_block"
    name: "Khối Xương"
    icon: "/assets/mc/quartz.png"
    color: "#f8fafc"
    short: "KX"
  - id: "minecraft:netherite_ingot"
    name: "Thỏi Netherite"
    icon: "/assets/mc/netherite_scrap.png"
    color: "#94a3b8"
    short: "TN"
  - id: "minecraft:bone_block"
    name: "Khối Xương"
    icon: "/assets/mc/quartz.png"
    color: "#f8fafc"
    short: "KX"
  - id: "minecraft:magma_block"
    name: "Khối Magma"
    icon: "/assets/mc/fire_charge.png"
    color: "#ea580c"
    short: "KM"
  - id: "minecraft:bone_block"
    name: "Khối Xương"
    icon: "/assets/mc/quartz.png"
    color: "#f8fafc"
    short: "KX"
  - id: "minecraft:magma_block"
    name: "Khối Magma"
    icon: "/assets/mc/fire_charge.png"
    color: "#ea580c"
    short: "KM"
trophy: "Mảnh Kiến Tạo Địa Chấn"
eyeDropId: "eye-nether-eye"
signatureWeaponId: "item-lux-sunbreak-greatsword"
v3Signature: "3 Thiên Thạch (Meteor Stomp): Phá >=2 thiên thạch trong 8s làm nứt giáp 8.0s (×1.20 DMG)! Núi Lửa chia 5 làn tia lửa, Cataclysm 3 đợt (12+12+14 DMG) & mở 3.0s ×1.25 Recovery."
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
  - name: "LuxVolcanicEruption"
    id: "LuxVolcanicEruption"
    type: "Kỹ năng 1"
    damage: 28
    radius: 12
    cooldown: 8.5
    description: "Cổ cuộn từng đốt rồi kích hoạt các **cột núi lửa phun trào lần lượt** trên mặt sân."
    counter: "Di chuyển liên tục theo vòng tròn quanh sân đấu và tránh giẫm vào vị trí cột dung nham sắp phun."
  - name: "LuxMeteorStomp"
    id: "LuxMeteorStomp"
    type: "Kỹ năng 2"
    damage: 26
    radius: 10
    cooldown: 12.0
    description: "Hai chân giẫm luân phiên kéo theo dao động cổ và thân, gọi **thiên thạch rơi chính xác vào vị trí đã khóa**."
    counter: "Luôn bước ra khỏi vòng tròn cảnh báo dưới chân ngay khi Boss nhấc chân chuẩn bị giẫm xuống."
  - name: "LuxExtinctionCataclysm"
    id: "LuxExtinctionCataclysm"
    type: "Tuyệt kỹ (<45% HP)"
    damage: 38
    radius: 16
    cooldown: 27.0
    description: "Tuyệt kỹ mở dưới 45% máu: tín hiệu sáng chạy dọc giáp trước khi **vành lửa Đại Họa khép dần vào trong** rồi quét đường đánh cuối cùng. Sau chiêu Boss nghỉ 3 giây."
    counter: "Tìm **khe hở** trên vành lửa trước khi nó khép lại hoàn toàn và né đường quét cuối cùng; tận dụng 3 giây nghỉ để kết liễu Boss."
lootTable:
  - itemId: "trophy-luxtructosaurus"
    label: "Mảnh Kiến Tạo Địa Chấn"
    count: "1"
    chance: "100%"
    note: "Cúp Boss (dùng rèn / trưng bày)."
    icon: "/assets/icons/trophy/luxtructosaurus.png"
  - itemId: "item-lux-sunbreak-greatsword"
    label: "Đại Kiếm Nhật Thực Sunbreak"
    count: "1"
    chance: "25%"
    note: "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép)."
    icon: "/assets/weapons/lux_sunbreak_greatsword.png"
  - itemId: "eye-nether-eye"
    label: "Mắt Địa Ngục"
    count: "1"
    icon: "/assets/icons/eyes/nether_eye.png"
    note: "Mắt Ender 3D thuộc tiến trình 12/16 mở cổng The End."
gallery:
  - src: "/assets/media/arenas-v4/luxtructosaurus-inside.webp"
    caption: "Vòm xương và các dải magma (nhìn đêm) · V4 trên thế giới phẳng"
    alt: "Luxtructosaurus — Vòm xương và các dải magma (nhìn đêm)"
    kind: "gameplay"
    version: "26.3"
  - src: "/assets/media/arenas-v4/luxtructosaurus.webp"
    caption: "Vách bazan cao bao quanh bàn tế · V4 trên thế giới phẳng"
    alt: "Luxtructosaurus — Vách bazan cao bao quanh bàn tế"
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
  - "item-lux-sunbreak-greatsword"
  - "eye-nether-eye"
  - "recipe-summon-luxtructosaurus"
sources:
  - title: "Dữ liệu trong game Trip Monogatari 26.3"
    type: "in-game"
    accessedAt: "2026-12-24"
updatedAt: "2026-12-24"
---

## Tổng Quan
**Luxtructosaurus** là Boss **WORLD_BOSS (Tier 5)** thuộc hệ thống **20 trận Boss (22 mô hình 3D)** của Trip Monogatari. Toàn bộ đòn đánh đều có tín hiệu cảnh báo rõ ràng (kỹ năng thường báo trước khoảng **0.8 giây**, tuyệt kỹ báo trước khoảng **1.4 giây**), sau mỗi tuyệt kỹ Boss sẽ có khoảng **3 giây nghỉ** để người chơi phản công.

## Vị Trí & Cách Gặp
Ném (Q) [Hổ Phách Cổ Đại] lên Bàn Tế Triệu Hồi tại Bàn Tế Địa Ngục / Thành Cấm Địa / Lò Nether (Incendium).

Trùm cuối đỉnh cao tại đấu trường dung nham rộng lớn. Hãy chuẩn bị sẵn đường rút và luôn đứng trên phần nền chắc chắn xa mép hồ lửa.

## Diễn Biến Theo Giai Đoạn & Mẹo Chiến Đấu
- **Đổi mục tiêu thông minh (tổ đội):** Khi đánh nhiều người, Boss ưu tiên xoay sang mục tiêu khác còn trong tầm sau mỗi lượt chiêu — hãy luân phiên hút sự chú ý và giữ đội hình hợp lý.
- **Nhịp Phase:** Boss chuyển giai đoạn rõ rệt theo mốc máu (**Phase 2 < 65% HP**, mở khóa **Tuyệt Kỹ < 45% HP**, **Cuồng Nộ < 35% HP**).
- **Kinh nghiệm thực chiến:** Sức ép của Luxtructosaurus nằm ở nhịp kết hợp giữa **thiên thạch dưới chân** và **vành lửa khép kín**. Đừng hoảng loạn khi giáp sáng lên — bình tĩnh tìm khe hở trước rồi mới nhìn lại Boss.

## Trang Bị & Chuẩn Bị Khuyên Dùng
- Trang bị tối thượng WHQ V2 (full set), **Thuốc Kháng Lửa** + **Táo Vàng Phù Phép**, **Bùa Hộ Mệnh Hỏa Ngục** và vũ khí có **Đao Phủ / Hút Huyết**.
- Để nhận phần thưởng tổ đội, mỗi thành viên cần đạt ít nhất **10% tổng điểm đóng góp** và tối thiểu **25 điểm** (tính cả sát thương, hồi máu và chặn đòn).
- Chú ý **cửa sổ hồi thế (Recovery)** sau các chiêu lớn — đây là lúc lý tưởng để dồn sát thương tối đa!
