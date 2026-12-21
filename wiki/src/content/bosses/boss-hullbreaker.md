---
id: "boss-hullbreaker"
title: "Hullbreaker"
slug: "bosses/hullbreaker"
type: "boss"
description: "WORLD_BOSS (Tier 4) (2,200 HP cơ bản) — chạy 100% Datapack Boss Engine (`dp_boss/*`). Ném (Q) [Ngọc Trai Vực Thẳm] lên Bàn Tế Triệu Hồi tại Đền Đinh Ba / Thành Phố Biển Sâu (DnT / Hopo / Katter)."
summary: "WORLD_BOSS (Tier 4)"
category:
  - "entities"
  - "bosses"
  - "combat"
tags:
  - "boss"
  - "world_boss"
  - "dp-boss"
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
    description: "Bán kính tác động 12 block · telegraph chuẩn Datapack Boss Engine."
  - name: "HullbreakerMaelstrom"
    id: "HullbreakerMaelstrom"
    type: "Kỹ năng 2"
    damage: 20
    radius: 10
    cooldown: 11.0
    description: "Bán kính tác động 10 block · telegraph chuẩn Datapack Boss Engine."
  - name: "HullbreakerDepthCrush"
    id: "HullbreakerDepthCrush"
    type: "Tuyệt kỹ (<45% HP)"
    damage: 30
    radius: 14
    cooldown: 25.0
    description: "Kích hoạt khi HP giảm dưới ngưỡng 45% (Phase 2→3)."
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
  - title: "tools/build_step4_20_bosses.py"
    type: "source-code"
    accessedAt: "2026-12-19"
  - title: "STATUS.md — Single Source of Truth (Trip Monogatari)"
    type: "source-code"
    accessedAt: "2026-12-19"
updatedAt: "2026-12-19"
---

## Tổng Quan
**Hullbreaker** là Boss **WORLD_BOSS (Tier 4)** trong hệ thống **20 Boss Encounter (22 rig 3D `item_display`)** của Trip Monogatari. Từ bản 2.0.0, toàn bộ Boss chạy thuần **Datapack Boss Engine (`dp_boss/*` + `BossHitboxBridgeListener`)**, không còn phụ thuộc MythicMobs hay BetterModel.

## Vị Trí & Cách Gặp
Ném (Q) [Ngọc Trai Vực Thẳm] lên Bàn Tế Triệu Hồi tại Đền Đinh Ba / Thành Phố Biển Sâu (DnT / Hopo / Katter).

## Chiến Thuật Cơ Bản
- Tận dụng **cửa sổ Recovery / Stagger** sau các chiêu lớn hoặc chiêu Ultimate (sát thương nhận tăng `+15%` đến `+50%`).
- Ngưỡng chuyển phase được kẹp đồng bộ qua `BossMechanicsListener` (Phase 2 `<65%`, mở khóa Ultimate `<45%`, Enrage `<35%`).
- Để nhận loot tổ đội, cần đạt ít nhất **10% tổng điểm đóng góp** và **≥ 25.0 điểm** (sát thương, hồi máu hoặc chặn đòn).
