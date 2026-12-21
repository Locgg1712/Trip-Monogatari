---
id: "boss-the-immortal"
title: "The Immortal"
slug: "bosses/the-immortal"
type: "boss"
description: "DUNGEON_BOSS (Tier 2) (620 HP cơ bản) — chạy 100% Datapack Boss Engine (`dp_boss/*`). Tự thức tỉnh canh giữ công trình: Hầm Mộ Catacomb / Undead Crypt / Lăng Mộ Mausoleum (1 Boss / công trình)."
summary: "DUNGEON_BOSS (Tier 2)"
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
  - "the_immortal"
  - "TRIP_BOSS_THE_IMMORTAL"
  - "The Immortal"
icon: "/assets/bosses/the_immortal.png"
image: "/assets/bosses/the_immortal.png"
entityId: "trip_monogatari:the_immortal"
modelId: "trip_the_immortal"
bossTier: "DUNGEON_BOSS"
bossTierLabel: "DUNGEON_BOSS (Tier 2)"
tier: "DUNGEON"
health: 620
damage: 12
armor: 8
movementSpeed: 0.3
knockbackResistance: 0.75
fireImmune: false
arena: "Hầm Mộ Catacomb / Undead Crypt / Lăng Mộ Mausoleum"
spawnMode: "STRUCTURE_GUARDIAN"
summonMethod: "Tự thức tỉnh canh giữ công trình: Hầm Mộ Catacomb / Undead Crypt / Lăng Mộ Mausoleum (1 Boss / công trình)."
trophy: "Trái Tim Bất Tử"
eyeDropId: "eye-undead-eye"
signatureWeaponId: "item-immortal-lichblade"
v3Signature: "Phylactery (<65% HP): Gọi 3 Đèn Linh Hồn (80 HP); nếu vẫn còn đèn khi HP <=20%, Immortal tự hồi +35% HP 1 lần duy nhất! Undying Surge có tâm an toàn r<=2.4b."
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
  - name: "ImmortalBurrowAmbush"
    id: "ImmortalBurrowAmbush"
    type: "Kỹ năng 1"
    damage: 15
    radius: 6
    cooldown: 8.5
    description: "Bán kính tác động 6 block · telegraph chuẩn Datapack Boss Engine."
  - name: "ImmortalSoulBite"
    id: "ImmortalSoulBite"
    type: "Kỹ năng 2"
    damage: 17
    radius: 5
    cooldown: 11.5
    description: "Bán kính tác động 5 block · telegraph chuẩn Datapack Boss Engine."
  - name: "ImmortalUndyingSurge"
    id: "ImmortalUndyingSurge"
    type: "Tuyệt kỹ (<45% HP)"
    damage: 22
    radius: 10
    cooldown: 24.0
    description: "Kích hoạt khi HP giảm dưới ngưỡng 45% (Phase 2→3)."
lootTable:
  - itemId: "trophy-the-immortal"
    label: "Trái Tim Bất Tử"
    count: "1"
    chance: "100%"
    note: "Cúp Boss (dùng rèn / trưng bày)."
    icon: "/assets/icons/trophy/the_immortal.png"
  - itemId: "item-immortal-lichblade"
    label: "Lõi Linh Hồn Bất Tử"
    count: "1"
    chance: "25%"
    note: "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép)."
    icon: "/assets/weapons/immortal_lichblade.png"
  - itemId: "eye-undead-eye"
    label: "Mắt Bất Tử"
    count: "1"
    icon: "/assets/icons/eyes/undead_eye.png"
    note: "Mắt Ender 3D thuộc tiến trình 12/16 mở cổng The End."
gallery:
  - src: "/assets/media/arenas-v4/the-immortal.webp"
    caption: "Lăng mộ và đường rước · V4 trên thế giới phẳng"
    alt: "The Immortal — Lăng mộ và đường rước"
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
  - "item-immortal-lichblade"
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
**The Immortal** là Boss **DUNGEON_BOSS (Tier 2)** trong hệ thống **20 Boss Encounter (22 rig 3D `item_display`)** của Trip Monogatari. Từ bản 2.0.0, toàn bộ Boss chạy thuần **Datapack Boss Engine (`dp_boss/*` + `BossHitboxBridgeListener`)**, không còn phụ thuộc MythicMobs hay BetterModel.

## Vị Trí & Cách Gặp
Tự thức tỉnh canh giữ công trình: Hầm Mộ Catacomb / Undead Crypt / Lăng Mộ Mausoleum (1 Boss / công trình).

## Chiến Thuật Cơ Bản
- Tận dụng **cửa sổ Recovery / Stagger** sau các chiêu lớn hoặc chiêu Ultimate (sát thương nhận tăng `+15%` đến `+50%`).
- Ngưỡng chuyển phase được kẹp đồng bộ qua `BossMechanicsListener` (Phase 2 `<65%`, mở khóa Ultimate `<45%`, Enrage `<35%`).
- Để nhận loot tổ đội, cần đạt ít nhất **10% tổng điểm đóng góp** và **≥ 25.0 điểm** (sát thương, hồi máu hoặc chặn đòn).
