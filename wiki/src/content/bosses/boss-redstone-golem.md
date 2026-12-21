---
id: "boss-redstone-golem"
title: "Redstone Golem"
slug: "bosses/redstone-golem"
type: "boss"
description: "RAID_BOSS (Tier 2) (900 HP cơ bản) — chạy 100% Datapack Boss Engine (`dp_boss/*`). Tự thức tỉnh canh giữ công trình: Phòng Thí Nghiệm Biển Sâu / Tháp Kỹ Sư / Đền Chiến Đấu T4–T5 (1 Boss / công trình)."
summary: "RAID_BOSS (Tier 2)"
category:
  - "entities"
  - "bosses"
  - "combat"
tags:
  - "boss"
  - "raid_boss"
  - "dp-boss"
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
    description: "Bán kính tác động 6 block · telegraph chuẩn Datapack Boss Engine."
  - name: "RedstoneMineField"
    id: "RedstoneMineField"
    type: "Kỹ năng 2"
    damage: 18
    radius: 9
    cooldown: 13.0
    description: "Bán kính tác động 9 block · telegraph chuẩn Datapack Boss Engine."
  - name: "RedstoneOverload"
    id: "RedstoneOverload"
    type: "Tuyệt kỹ (<45% HP)"
    damage: 26
    radius: 12
    cooldown: 26.0
    description: "Kích hoạt khi HP giảm dưới ngưỡng 45% (Phase 2→3)."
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
  - title: "tools/build_step4_20_bosses.py"
    type: "source-code"
    accessedAt: "2026-12-19"
  - title: "STATUS.md — Single Source of Truth (Trip Monogatari)"
    type: "source-code"
    accessedAt: "2026-12-19"
updatedAt: "2026-12-19"
---

## Tổng Quan
**Redstone Golem** là Boss **RAID_BOSS (Tier 2)** trong hệ thống **20 Boss Encounter (22 rig 3D `item_display`)** của Trip Monogatari. Từ bản 2.0.0, toàn bộ Boss chạy thuần **Datapack Boss Engine (`dp_boss/*` + `BossHitboxBridgeListener`)**, không còn phụ thuộc MythicMobs hay BetterModel.

## Vị Trí & Cách Gặp
Tự thức tỉnh canh giữ công trình: Phòng Thí Nghiệm Biển Sâu / Tháp Kỹ Sư / Đền Chiến Đấu T4–T5 (1 Boss / công trình).

## Chiến Thuật Cơ Bản
- Tận dụng **cửa sổ Recovery / Stagger** sau các chiêu lớn hoặc chiêu Ultimate (sát thương nhận tăng `+15%` đến `+50%`).
- Ngưỡng chuyển phase được kẹp đồng bộ qua `BossMechanicsListener` (Phase 2 `<65%`, mở khóa Ultimate `<45%`, Enrage `<35%`).
- Để nhận loot tổ đội, cần đạt ít nhất **10% tổng điểm đóng góp** và **≥ 25.0 điểm** (sát thương, hồi máu hoặc chặn đòn).
