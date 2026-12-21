---
id: "boss-luxtructosaurus"
title: "Luxtructosaurus"
slug: "bosses/luxtructosaurus"
type: "boss"
description: "WORLD_BOSS (Tier 5) (3,200 HP cơ bản) — chạy 100% Datapack Boss Engine (`dp_boss/*`). Ném (Q) [Hổ Phách Cổ Đại] lên Bàn Tế Triệu Hồi tại Bàn Tế Địa Ngục / Thành Cấm Địa / Lò Nether (Incendium)."
summary: "WORLD_BOSS (Tier 5)"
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
    description: "Bán kính tác động 12 block · telegraph chuẩn Datapack Boss Engine."
  - name: "LuxMeteorStomp"
    id: "LuxMeteorStomp"
    type: "Kỹ năng 2"
    damage: 26
    radius: 10
    cooldown: 12.0
    description: "Bán kính tác động 10 block · telegraph chuẩn Datapack Boss Engine."
  - name: "LuxExtinctionCataclysm"
    id: "LuxExtinctionCataclysm"
    type: "Tuyệt kỹ (<45% HP)"
    damage: 38
    radius: 16
    cooldown: 27.0
    description: "Kích hoạt khi HP giảm dưới ngưỡng 45% (Phase 2→3)."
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
  - title: "tools/build_step4_20_bosses.py"
    type: "source-code"
    accessedAt: "2026-12-19"
  - title: "STATUS.md — Single Source of Truth (Trip Monogatari)"
    type: "source-code"
    accessedAt: "2026-12-19"
updatedAt: "2026-12-19"
---

## Tổng Quan
**Luxtructosaurus** là Boss **WORLD_BOSS (Tier 5)** trong hệ thống **20 Boss Encounter (22 rig 3D `item_display`)** của Trip Monogatari. Từ bản 2.0.0, toàn bộ Boss chạy thuần **Datapack Boss Engine (`dp_boss/*` + `BossHitboxBridgeListener`)**, không còn phụ thuộc MythicMobs hay BetterModel.

## Vị Trí & Cách Gặp
Ném (Q) [Hổ Phách Cổ Đại] lên Bàn Tế Triệu Hồi tại Bàn Tế Địa Ngục / Thành Cấm Địa / Lò Nether (Incendium).

## Chiến Thuật Cơ Bản
- Tận dụng **cửa sổ Recovery / Stagger** sau các chiêu lớn hoặc chiêu Ultimate (sát thương nhận tăng `+15%` đến `+50%`).
- Ngưỡng chuyển phase được kẹp đồng bộ qua `BossMechanicsListener` (Phase 2 `<65%`, mở khóa Ultimate `<45%`, Enrage `<35%`).
- Để nhận loot tổ đội, cần đạt ít nhất **10% tổng điểm đóng góp** và **≥ 25.0 điểm** (sát thương, hồi máu hoặc chặn đòn).
