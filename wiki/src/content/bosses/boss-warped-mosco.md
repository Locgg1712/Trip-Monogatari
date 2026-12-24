---
id: "boss-warped-mosco"
title: "Warped Mosco"
slug: "bosses/warped-mosco"
type: "boss"
description: "WORLD_BOSS (Tier 3) (1,450 HP cơ bản) — Ném (Q) [Túi Máu Warped] lên Bàn Tế Triệu Hồi tại Tiền Đồn & Tháp Warped (Structory / DnT · Nether)."
summary: "WORLD_BOSS (Tier 3)"
category:
  - "entities"
  - "bosses"
  - "combat"
tags:
  - "boss"
  - "world_boss"
origin: "trip-monogatari"
aliases:
  - "warped_mosco"
  - "TRIP_BOSS_WARPED_MOSCO"
  - "Warped Mosco"
icon: "/assets/bosses/warped_mosco.png"
image: "/assets/bosses/warped_mosco.png"
entityId: "trip_monogatari:warped_mosco"
modelId: "trip_warped_mosco"
bossTier: "WORLD_BOSS"
bossTierLabel: "WORLD_BOSS (Tier 3)"
tier: "WORLD"
health: 1450
damage: 16
armor: 11
movementSpeed: 0.34
knockbackResistance: 0.9
fireImmune: true
arena: "Tiền Đồn & Tháp Warped (Structory / DnT · Nether)"
spawnMode: "SANCTUARY_ALTAR"
summonMethod: "Ném (Q) [Túi Máu Warped] lên Bàn Tế Triệu Hồi tại Tiền Đồn & Tháp Warped (Structory / DnT · Nether)."
summonRelic: "Bọc Huyết Tương Biến Dị (Triệu Hồi Warped Mosco)"
summonRelicIcon: "/assets/icons/summon/hemolymph_sac.png"
summonGrid:
  - id: "minecraft:warped_fungus"
    name: "Nấm Warped"
    icon: "/assets/mc/emerald.png"
    color: "#14b8a6"
    short: "NW"
  - id: "minecraft:crimson_fungus"
    name: "Nấm Crimson"
    icon: "/assets/mc/redstone_block.png"
    color: "#ef4444"
    short: "NC"
  - id: "minecraft:warped_fungus"
    name: "Nấm Warped"
    icon: "/assets/mc/emerald.png"
    color: "#14b8a6"
    short: "NW"
  - id: "minecraft:crimson_fungus"
    name: "Nấm Crimson"
    icon: "/assets/mc/redstone_block.png"
    color: "#ef4444"
    short: "NC"
  - id: "minecraft:blaze_rod"
    name: "Que Quỷ Lửa"
    icon: "/assets/mc/blaze_powder.png"
    color: "#f97316"
    short: "QQ"
  - id: "minecraft:crimson_fungus"
    name: "Nấm Crimson"
    icon: "/assets/mc/redstone_block.png"
    color: "#ef4444"
    short: "NC"
  - id: "minecraft:warped_fungus"
    name: "Nấm Warped"
    icon: "/assets/mc/emerald.png"
    color: "#14b8a6"
    short: "NW"
  - id: "minecraft:crimson_fungus"
    name: "Nấm Crimson"
    icon: "/assets/mc/redstone_block.png"
    color: "#ef4444"
    short: "NC"
  - id: "minecraft:warped_fungus"
    name: "Nấm Warped"
    icon: "/assets/mc/emerald.png"
    color: "#14b8a6"
    short: "NW"
trophy: "Túi Huyết Thanh Warped"
eyeDropId: "eye-cursed-eye"
signatureWeaponId: "item-hemolymph-bloodedge"
v3Signature: "Lộ Vòi Hút 3.0s (×1.50 DMG) ngay sau khi phun Huyết Tương; <50% HP mọc 4 Túi Huyết (-10%/túi, phá hết choáng 2.5s ×1.35)."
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
  - name: "MoscoPounceSlam"
    id: "MoscoPounceSlam"
    type: "Kỹ năng 1"
    damage: 20
    radius: 7
    cooldown: 7.5
    description: "Hai tầng cánh vỗ lệch nhịp rồi lao vồ xuống đất tạo chấn động quanh điểm đáp."
    counter: "Di chuyển liên tục sang hai bên khi Boss nâng người lấy đà trên không."
  - name: "MoscoHemolymphSpray"
    id: "MoscoHemolymphSpray"
    type: "Kỹ năng 2"
    damage: 18
    radius: 12
    cooldown: 11.0
    description: "Vòi trước giật mạnh theo nhịp phun ra **5 tia huyết tương** về phía trước."
    counter: "Quan sát hướng vòi và bước vòng ra phía sau cánh để tránh trọn loạt tia huyết tương."
  - name: "MoscoBloodFrenzy"
    id: "MoscoBloodFrenzy"
    type: "Tuyệt kỹ (<45% HP)"
    damage: 28
    radius: 11
    cooldown: 23.0
    description: "Tuyệt kỹ mở dưới 45% máu: ngực bật mạnh, bụng co rút phát nổ vòng **Cuồng Huyết**, tự tăng tốc và **hồi máu dựa trên túi máu**. Boss nghỉ 3 giây sau đợt nổ."
    counter: "Ưu tiên **phá túi máu** sớm để chặn Boss hồi phục khi đánh trúng, sau đó né hết đợt tăng tốc trước khi lao vào kết liễu."
lootTable:
  - itemId: "trophy-warped-mosco"
    label: "Túi Huyết Thanh Warped"
    count: "1"
    chance: "100%"
    note: "Cúp Boss (dùng rèn / trưng bày)."
    icon: "/assets/icons/trophy/warped_mosco.png"
  - itemId: "item-hemolymph-bloodedge"
    label: "Găng Tay Huyết Tương Mosco"
    count: "1"
    chance: "25%"
    note: "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép)."
    icon: "/assets/weapons/hemolymph_bloodedge.png"
  - itemId: "eye-cursed-eye"
    label: "Mắt Nguyền Rủa"
    count: "1"
    icon: "/assets/icons/eyes/cursed_eye.png"
    note: "Mắt Ender 3D thuộc tiến trình 12/16 mở cổng The End."
gallery:
  - src: "/assets/media/arenas-v4/warped-mosco-inside.webp"
    caption: "Cột thân nấm và các lối vào (nhìn đêm) · V4 trên thế giới phẳng"
    alt: "Warped Mosco — Cột thân nấm và các lối vào (nhìn đêm)"
    kind: "gameplay"
    version: "26.3"
  - src: "/assets/media/arenas-v4/warped-mosco.webp"
    caption: "Tường thân nấm xanh · V4 trên thế giới phẳng"
    alt: "Warped Mosco — Tường thân nấm xanh"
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
  - "item-hemolymph-bloodedge"
  - "eye-cursed-eye"
  - "recipe-summon-warped-mosco"
sources:
  - title: "Dữ liệu trong game Trip Monogatari 26.3"
    type: "in-game"
    accessedAt: "2026-12-24"
updatedAt: "2026-12-24"
---

## Tổng Quan
**Warped Mosco** là Boss **WORLD_BOSS (Tier 3)** thuộc hệ thống **20 trận Boss (22 mô hình 3D)** của Trip Monogatari. Toàn bộ đòn đánh đều có tín hiệu cảnh báo rõ ràng (kỹ năng thường báo trước khoảng **0.8 giây**, tuyệt kỹ báo trước khoảng **1.4 giây**), sau mỗi tuyệt kỹ Boss sẽ có khoảng **3 giây nghỉ** để người chơi phản công.

## Vị Trí & Cách Gặp
Ném (Q) [Túi Máu Warped] lên Bàn Tế Triệu Hồi tại Tiền Đồn & Tháp Warped (Structory / DnT · Nether).

Không gian Nether rộng rãi giúp tránh được 5 tia huyết tương và quan sát vị trí túi máu dễ dàng.

## Diễn Biến Theo Giai Đoạn & Mẹo Chiến Đấu
- **Đổi mục tiêu thông minh (tổ đội):** Khi đánh nhiều người, Boss ưu tiên xoay sang mục tiêu khác còn trong tầm sau mỗi lượt chiêu — hãy luân phiên hút sự chú ý và giữ đội hình hợp lý.
- **Nhịp Phase:** Boss chuyển giai đoạn rõ rệt theo mốc máu (**Phase 2 < 65% HP**, mở khóa **Tuyệt Kỹ < 45% HP**, **Cuồng Nộ < 35% HP**).
- **Kinh nghiệm thực chiến:** Nếu để Mosco đánh trúng liên tiếp khi còn túi máu, trận đấu sẽ kéo dài rất lâu. Phá túi máu ngay khi nó xuất hiện là chiến thuật tối ưu nhất.

## Trang Bị & Chuẩn Bị Khuyên Dùng
- Thuốc Kháng Lửa, vũ khí **Hút Huyết / Đao Phủ** và cung tên để bắn vỡ túi máu từ xa.
- Để nhận phần thưởng tổ đội, mỗi thành viên cần đạt ít nhất **10% tổng điểm đóng góp** và tối thiểu **25 điểm** (tính cả sát thương, hồi máu và chặn đòn).
- Chú ý **cửa sổ hồi thế (Recovery)** sau các chiêu lớn — đây là lúc lý tưởng để dồn sát thương tối đa!
