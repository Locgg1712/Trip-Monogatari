---
id: "boss-blighted-marrow"
title: "The Blighted Marrow"
slug: "bosses/blighted-marrow"
type: "boss"
description: "DUNGEON_BOSS (Tier 3) (860 HP cơ bản) — chạy 100% Datapack Boss Engine (`dp_boss/*`). Tự thức tỉnh canh giữ công trình: Hầm Mộ Dịch Bệnh (Creeping Crypt) / Stronghold / Trại Đầm Lầy (1 Boss / công trình)."
summary: "DUNGEON_BOSS (Tier 3)"
category:
  - "entities"
  - "bosses"
  - "combat"
tags:
  - "boss"
  - "dungeon_boss"
  - "dp-boss"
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
    description: "Bán kính tác động 8 block · telegraph chuẩn Datapack Boss Engine."
  - name: "MarrowBlightCleave"
    id: "MarrowBlightCleave"
    type: "Kỹ năng 2"
    damage: 18
    radius: 6
    cooldown: 10.5
    description: "Bán kính tác động 6 block · telegraph chuẩn Datapack Boss Engine."
  - name: "MarrowPestilenceStorm"
    id: "MarrowPestilenceStorm"
    type: "Tuyệt kỹ (<45% HP)"
    damage: 25
    radius: 12
    cooldown: 23.0
    description: "Kích hoạt khi HP giảm dưới ngưỡng 45% (Phase 2→3)."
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
  - title: "tools/build_step4_20_bosses.py"
    type: "source-code"
    accessedAt: "2026-12-19"
  - title: "STATUS.md — Single Source of Truth (Trip Monogatari)"
    type: "source-code"
    accessedAt: "2026-12-19"
updatedAt: "2026-12-19"
---

## Tổng Quan
**The Blighted Marrow** là Boss **DUNGEON_BOSS (Tier 3)** trong hệ thống **20 Boss Encounter (22 rig 3D `item_display`)** của Trip Monogatari. Từ bản 2.0.0, toàn bộ Boss chạy thuần **Datapack Boss Engine (`dp_boss/*` + `BossHitboxBridgeListener`)**, không còn phụ thuộc MythicMobs hay BetterModel.

## Vị Trí & Cách Gặp
Tự thức tỉnh canh giữ công trình: Hầm Mộ Dịch Bệnh (Creeping Crypt) / Stronghold / Trại Đầm Lầy (1 Boss / công trình).

## Chiến Thuật Cơ Bản
- Tận dụng **cửa sổ Recovery / Stagger** sau các chiêu lớn hoặc chiêu Ultimate (sát thương nhận tăng `+15%` đến `+50%`).
- Ngưỡng chuyển phase được kẹp đồng bộ qua `BossMechanicsListener` (Phase 2 `<65%`, mở khóa Ultimate `<45%`, Enrage `<35%`).
- Để nhận loot tổ đội, cần đạt ít nhất **10% tổng điểm đóng góp** và **≥ 25.0 điểm** (sát thương, hồi máu hoặc chặn đòn).
