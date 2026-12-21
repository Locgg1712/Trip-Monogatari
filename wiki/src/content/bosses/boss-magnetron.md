---
id: "boss-magnetron"
title: "Magnetron"
slug: "bosses/magnetron"
type: "boss"
description: "MINI_BOSS (Tier 3) (460 HP cơ bản) — chạy 100% Datapack Boss Engine (`dp_boss/*`). Tự thức tỉnh canh giữ công trình: Hầm Mỏ Deepslate / Sulfur Hopo / Tiền Đồn Khai Mỏ (1 Boss / công trình)."
summary: "MINI_BOSS (Tier 3)"
category:
  - "entities"
  - "bosses"
  - "combat"
tags:
  - "boss"
  - "mini_boss"
  - "dp-boss"
origin: "trip-monogatari"
aliases:
  - "magnetron"
  - "TRIP_BOSS_MAGNETRON"
  - "Magnetron"
icon: "/assets/bosses/magnetron.png"
image: "/assets/bosses/magnetron.png"
entityId: "trip_monogatari:magnetron"
modelId: "trip_magnetron"
bossTier: "MINI_BOSS"
bossTierLabel: "MINI_BOSS (Tier 3)"
tier: "MINI"
health: 460
damage: 13
armor: 14
movementSpeed: 0.26
knockbackResistance: 0.9
fireImmune: true
arena: "Hầm Mỏ Deepslate / Sulfur Hopo / Tiền Đồn Khai Mỏ"
spawnMode: "STRUCTURE_GUARDIAN"
summonMethod: "Tự thức tỉnh canh giữ công trình: Hầm Mỏ Deepslate / Sulfur Hopo / Tiền Đồn Khai Mỏ (1 Boss / công trình)."
trophy: "Lõi Nam Châm Lưỡng Cực"
eyeDropId: "eye-lost-eye"
signatureWeaponId: "item-magnetron-mjolnir"
v3Signature: "Từ Trường Capped (v=3.5): <50% HP kích hoạt 2 Trụ Từ Trường hút nhẹ xung quanh; cả Polarity Beam & Pull đều mở 1.2s ×1.15 Recovery."
phases:
  - name: "Phase 1"
    trigger: "100% – 65% HP"
    description: "Bộ chiêu thức cơ bản và telegraph 0.8s."
  - name: "Phase 2"
    trigger: "< 65% HP"
    description: "Kháng sát thương 2.5s + đẩy lùi, mở khóa Ultimate ở mốc < 45% HP."
attacks:
  - name: "MagnetronMagneticPull"
    id: "MagnetronMagneticPull"
    type: "Kỹ năng 1"
    damage: 14
    radius: 10
    cooldown: 7.5
    description: "Bán kính tác động 10 block · telegraph chuẩn Datapack Boss Engine."
  - name: "MagnetronPolarityBeam"
    id: "MagnetronPolarityBeam"
    type: "Kỹ năng 2"
    damage: 18
    radius: 12
    cooldown: 11.0
    description: "Bán kính tác động 12 block · telegraph chuẩn Datapack Boss Engine."
lootTable:
  - itemId: "trophy-magnetron"
    label: "Lõi Nam Châm Lưỡng Cực"
    count: "1"
    chance: "100%"
    note: "Cúp Boss (dùng rèn / trưng bày)."
    icon: "/assets/icons/trophy/magnetron.png"
  - itemId: "item-magnetron-mjolnir"
    label: "Lôi Búa Từ Trường Mjolnir"
    count: "1"
    chance: "25%"
    note: "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép)."
    icon: "/assets/weapons/magnetron_mjolnir.png"
  - itemId: "eye-lost-eye"
    label: "Mắt Mỏ Cổ"
    count: "1"
    icon: "/assets/icons/eyes/lost_eye.png"
    note: "Mắt Ender 3D thuộc tiến trình 12/16 mở cổng The End."
gallery:
  - src: "/assets/media/arenas-v4/magnetron-inside.webp"
    caption: "Đường ray và giàn chống hầm mỏ (nhìn đêm) · V4 trên thế giới phẳng"
    alt: "Magnetron — Đường ray và giàn chống hầm mỏ (nhìn đêm)"
    kind: "gameplay"
    version: "26.3"
  - src: "/assets/media/arenas-v4/magnetron.webp"
    caption: "Vòm đá phủ kín khu mỏ · V4 trên thế giới phẳng"
    alt: "Magnetron — Vòm đá phủ kín khu mỏ"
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
  - "item-magnetron-mjolnir"
  - "eye-lost-eye"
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
**Magnetron** là Boss **MINI_BOSS (Tier 3)** trong hệ thống **20 Boss Encounter (22 rig 3D `item_display`)** của Trip Monogatari. Từ bản 2.0.0, toàn bộ Boss chạy thuần **Datapack Boss Engine (`dp_boss/*` + `BossHitboxBridgeListener`)**, không còn phụ thuộc MythicMobs hay BetterModel.

## Vị Trí & Cách Gặp
Tự thức tỉnh canh giữ công trình: Hầm Mỏ Deepslate / Sulfur Hopo / Tiền Đồn Khai Mỏ (1 Boss / công trình).

## Chiến Thuật Cơ Bản
- Tận dụng **cửa sổ Recovery / Stagger** sau các chiêu lớn hoặc chiêu Ultimate (sát thương nhận tăng `+15%` đến `+50%`).
- Ngưỡng chuyển phase được kẹp đồng bộ qua `BossMechanicsListener` (Phase 2 `<65%`, mở khóa Ultimate `<45%`, Enrage `<35%`).
- Để nhận loot tổ đội, cần đạt ít nhất **10% tổng điểm đóng góp** và **≥ 25.0 điểm** (sát thương, hồi máu hoặc chặn đòn).
