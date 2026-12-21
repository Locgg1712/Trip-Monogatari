---
id: "boss-mimic"
title: "Mimic"
slug: "bosses/mimic"
type: "boss"
description: "MINI_BOSS (Tier 1) (220 HP cơ bản) — chạy 100% Datapack Boss Engine (`dp_boss/*`). Tự thức tỉnh canh giữ công trình: Đền Rừng / Di Tích Sa Mạc / Mimic Desert / Hầm Ngục (1 Boss / công trình)."
summary: "MINI_BOSS (Tier 1)"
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
  - "mimic"
  - "TRIP_BOSS_MIMIC"
  - "Mimic"
icon: "/assets/bosses/mimic.png"
image: "/assets/bosses/mimic.png"
entityId: "trip_monogatari:mimic"
modelId: "trip_mimic"
bossTier: "MINI_BOSS"
bossTierLabel: "MINI_BOSS (Tier 1)"
tier: "MINI"
health: 220
damage: 10
armor: 8
movementSpeed: 0.33
knockbackResistance: 0.6
fireImmune: false
arena: "Đền Rừng / Di Tích Sa Mạc / Mimic Desert / Hầm Ngục"
spawnMode: "STRUCTURE_GUARDIAN"
summonMethod: "Tự thức tỉnh canh giữ công trình: Đền Rừng / Di Tích Sa Mạc / Mimic Desert / Hầm Ngục (1 Boss / công trình)."
trophy: "Chiếc Răng Vàng Của Mimic"
eyeDropId: "eye-rogue-eye"
signatureWeaponId: "item-mimic-vampiric-needle"
v3Signature: "STAGGER_WINDOW: Né cú vồ MimicLeapingChomp khiến Boss kẹt nắp 2.5s (×1.50 DMG); <50% HP phân thân 2 Rương Mồi Nhử nổ 6 DMG khi vỡ."
phases:
  - name: "Phase 1"
    trigger: "100% – 65% HP"
    description: "Bộ chiêu thức cơ bản và telegraph 0.8s."
  - name: "Phase 2"
    trigger: "< 65% HP"
    description: "Kháng sát thương 2.5s + đẩy lùi, mở khóa Ultimate ở mốc < 45% HP."
attacks:
  - name: "MimicTongueLash"
    id: "MimicTongueLash"
    type: "Kỹ năng 1"
    damage: 12
    radius: 6
    cooldown: 5.5
    description: "Bán kính tác động 6 block · telegraph chuẩn Datapack Boss Engine."
  - name: "MimicLeapingChomp"
    id: "MimicLeapingChomp"
    type: "Kỹ năng 2"
    damage: 15
    radius: 5
    cooldown: 8.5
    description: "Bán kính tác động 5 block · telegraph chuẩn Datapack Boss Engine."
lootTable:
  - itemId: "trophy-mimic"
    label: "Chiếc Răng Vàng Của Mimic"
    count: "1"
    chance: "100%"
    note: "Cúp Boss (dùng rèn / trưng bày)."
    icon: "/assets/icons/trophy/mimic.png"
  - itemId: "item-mimic-vampiric-needle"
    label: "Đoản Kiếm Răng Vàng Mimic"
    count: "1"
    chance: "25%"
    note: "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép)."
    icon: "/assets/weapons/mimic_vampiric_needle.png"
  - itemId: "eye-rogue-eye"
    label: "Mắt Rừng Rậm"
    count: "1"
    icon: "/assets/icons/eyes/rogue_eye.png"
    note: "Mắt Ender 3D thuộc tiến trình 12/16 mở cổng The End."
gallery:
  - src: "/assets/media/arenas-v4/mimic.webp"
    caption: "Kho đá đổ nát giữa cây xanh · V4 trên thế giới phẳng"
    alt: "Mimic — Kho đá đổ nát giữa cây xanh"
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
  - "item-mimic-vampiric-needle"
  - "eye-rogue-eye"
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
**Mimic** là Boss **MINI_BOSS (Tier 1)** trong hệ thống **20 Boss Encounter (22 rig 3D `item_display`)** của Trip Monogatari. Từ bản 2.0.0, toàn bộ Boss chạy thuần **Datapack Boss Engine (`dp_boss/*` + `BossHitboxBridgeListener`)**, không còn phụ thuộc MythicMobs hay BetterModel.

## Vị Trí & Cách Gặp
Tự thức tỉnh canh giữ công trình: Đền Rừng / Di Tích Sa Mạc / Mimic Desert / Hầm Ngục (1 Boss / công trình).

## Chiến Thuật Cơ Bản
- Tận dụng **cửa sổ Recovery / Stagger** sau các chiêu lớn hoặc chiêu Ultimate (sát thương nhận tăng `+15%` đến `+50%`).
- Ngưỡng chuyển phase được kẹp đồng bộ qua `BossMechanicsListener` (Phase 2 `<65%`, mở khóa Ultimate `<45%`, Enrage `<35%`).
- Để nhận loot tổ đội, cần đạt ít nhất **10% tổng điểm đóng góp** và **≥ 25.0 điểm** (sát thương, hồi máu hoặc chặn đòn).
