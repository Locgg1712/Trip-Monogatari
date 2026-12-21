---
id: "boss-forsaken"
title: "The Forsaken"
slug: "bosses/forsaken"
type: "boss"
description: "DUNGEON_BOSS (Tier 4) (1,350 HP cơ bản) — chạy 100% Datapack Boss Engine (`dp_boss/*`). Tự thức tỉnh canh giữ công trình: Thành Cổ Ancient City (DnT Overhaul) / Đại Điện Phong Ấn (1 Boss / công trình)."
summary: "DUNGEON_BOSS (Tier 4)"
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
  - "forsaken"
  - "TRIP_BOSS_THE_FORSAKEN"
  - "The Forsaken"
icon: "/assets/bosses/forsaken.png"
image: "/assets/bosses/forsaken.png"
entityId: "trip_monogatari:forsaken"
modelId: "trip_forsaken"
bossTier: "DUNGEON_BOSS"
bossTierLabel: "DUNGEON_BOSS (Tier 4)"
tier: "DUNGEON"
health: 1350
damage: 19
armor: 14
movementSpeed: 0.36
knockbackResistance: 0.95
fireImmune: true
arena: "Thành Cổ Ancient City (DnT Overhaul) / Đại Điện Phong Ấn"
spawnMode: "STRUCTURE_GUARDIAN"
summonMethod: "Tự thức tỉnh canh giữ công trình: Thành Cổ Ancient City (DnT Overhaul) / Đại Điện Phong Ấn (1 Boss / công trình)."
trophy: "Tinh Chất Hắc Ám Thuần Khiết"
eyeDropId: "eye-wither-eye"
signatureWeaponId: "item-forsaken-sculk-scythe"
v3Signature: "Thính Giác Săn Mồi: Chạy nhanh (sprint), nhảy hoặc đập block sinh tiếng ồn thu hút Forsaken; đi lẻn (Shift) giảm ồn! Bỏ mù Darkness, đổi thành vòng an toàn tâm r<=3.0b."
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
  - name: "ForsakenSonicScreech"
    id: "ForsakenSonicScreech"
    type: "Kỹ năng 1"
    damage: 24
    radius: 15
    cooldown: 8.0
    description: "Bán kính tác động 15 block · telegraph chuẩn Datapack Boss Engine."
  - name: "ForsakenShadowPounce"
    id: "ForsakenShadowPounce"
    type: "Kỹ năng 2"
    damage: 22
    radius: 8
    cooldown: 10.5
    description: "Bán kính tác động 8 block · telegraph chuẩn Datapack Boss Engine."
  - name: "ForsakenAbyssalDarkness"
    id: "ForsakenAbyssalDarkness"
    type: "Tuyệt kỹ (<45% HP)"
    damage: 30
    radius: 14
    cooldown: 24.0
    description: "Kích hoạt khi HP giảm dưới ngưỡng 45% (Phase 2→3)."
lootTable:
  - itemId: "trophy-forsaken"
    label: "Tinh Chất Hắc Ám Thuần Khiết"
    count: "1"
    chance: "100%"
    note: "Cúp Boss (dùng rèn / trưng bày)."
    icon: "/assets/icons/trophy/forsaken.png"
  - itemId: "item-forsaken-sculk-scythe"
    label: "Lưỡi Hái Hắc Ám The Forsaken"
    count: "1"
    chance: "25%"
    note: "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép)."
    icon: "/assets/weapons/forsaken_sculk_scythe.png"
  - itemId: "eye-wither-eye"
    label: "Mắt Hắc Ám"
    count: "1"
    icon: "/assets/icons/eyes/wither_eye.png"
    note: "Mắt Ender 3D thuộc tiến trình 12/16 mở cổng The End."
gallery:
  - src: "/assets/media/arenas-v4/forsaken-inside.webp"
    caption: "Vòng đá giữa đại điện (nhìn đêm) · V4 trên thế giới phẳng"
    alt: "The Forsaken — Vòng đá giữa đại điện (nhìn đêm)"
    kind: "gameplay"
    version: "26.3"
  - src: "/assets/media/arenas-v4/forsaken.webp"
    caption: "Mái đá của đại điện · V4 trên thế giới phẳng"
    alt: "The Forsaken — Mái đá của đại điện"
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
  - "item-forsaken-sculk-scythe"
  - "eye-wither-eye"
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
**The Forsaken** là Boss **DUNGEON_BOSS (Tier 4)** trong hệ thống **20 Boss Encounter (22 rig 3D `item_display`)** của Trip Monogatari. Từ bản 2.0.0, toàn bộ Boss chạy thuần **Datapack Boss Engine (`dp_boss/*` + `BossHitboxBridgeListener`)**, không còn phụ thuộc MythicMobs hay BetterModel.

## Vị Trí & Cách Gặp
Tự thức tỉnh canh giữ công trình: Thành Cổ Ancient City (DnT Overhaul) / Đại Điện Phong Ấn (1 Boss / công trình).

## Chiến Thuật Cơ Bản
- Tận dụng **cửa sổ Recovery / Stagger** sau các chiêu lớn hoặc chiêu Ultimate (sát thương nhận tăng `+15%` đến `+50%`).
- Ngưỡng chuyển phase được kẹp đồng bộ qua `BossMechanicsListener` (Phase 2 `<65%`, mở khóa Ultimate `<45%`, Enrage `<35%`).
- Để nhận loot tổ đội, cần đạt ít nhất **10% tổng điểm đóng góp** và **≥ 25.0 điểm** (sát thương, hồi máu hoặc chặn đòn).
