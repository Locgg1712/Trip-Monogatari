---
id: "boss-blazing-devil"
title: "Blazing Devil"
slug: "bosses/blazing-devil"
type: "boss"
description: "DUNGEON_BOSS (Tier 3) (920 HP cơ bản) — chạy 100% Datapack Boss Engine (`dp_boss/*`). Tự thức tỉnh canh giữ công trình: Pháo Đài Nether / Nether Keep / Sanctum Incendium (1 Boss / công trình)."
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
    description: "Bán kính tác động 12 block · telegraph chuẩn Datapack Boss Engine."
  - name: "DevilInfernoDive"
    id: "DevilInfernoDive"
    type: "Kỹ năng 2"
    damage: 20
    radius: 8
    cooldown: 11.0
    description: "Bán kính tác động 8 block · telegraph chuẩn Datapack Boss Engine."
  - name: "DevilBrimstoneNova"
    id: "DevilBrimstoneNova"
    type: "Tuyệt kỹ (<45% HP)"
    damage: 27
    radius: 13
    cooldown: 23.0
    description: "Kích hoạt khi HP giảm dưới ngưỡng 45% (Phase 2→3)."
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
  - title: "tools/build_step4_20_bosses.py"
    type: "source-code"
    accessedAt: "2026-12-19"
  - title: "STATUS.md — Single Source of Truth (Trip Monogatari)"
    type: "source-code"
    accessedAt: "2026-12-19"
updatedAt: "2026-12-19"
---

## Tổng Quan
**Blazing Devil** là Boss **DUNGEON_BOSS (Tier 3)** trong hệ thống **20 Boss Encounter (22 rig 3D `item_display`)** của Trip Monogatari. Từ bản 2.0.0, toàn bộ Boss chạy thuần **Datapack Boss Engine (`dp_boss/*` + `BossHitboxBridgeListener`)**, không còn phụ thuộc MythicMobs hay BetterModel.

## Vị Trí & Cách Gặp
Tự thức tỉnh canh giữ công trình: Pháo Đài Nether / Nether Keep / Sanctum Incendium (1 Boss / công trình).

## Chiến Thuật Cơ Bản
- Tận dụng **cửa sổ Recovery / Stagger** sau các chiêu lớn hoặc chiêu Ultimate (sát thương nhận tăng `+15%` đến `+50%`).
- Ngưỡng chuyển phase được kẹp đồng bộ qua `BossMechanicsListener` (Phase 2 `<65%`, mở khóa Ultimate `<45%`, Enrage `<35%`).
- Để nhận loot tổ đội, cần đạt ít nhất **10% tổng điểm đóng góp** và **≥ 25.0 điểm** (sát thương, hồi máu hoặc chặn đòn).
