---
id: "boss-tremorzilla"
title: "Tremorzilla"
slug: "bosses/tremorzilla"
type: "boss"
description: "WORLD_BOSS (Tier 4) (2,500 HP cơ bản) — chạy 100% Datapack Boss Engine (`dp_boss/*`). Ném (Q) [Lõi Hạt Nhân Sơ Khai] lên Bàn Tế Triệu Hồi tại Đấu Trường La Mã Cổ Đại Tremorzilla (51×23×37)."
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
  - "tremorzilla"
  - "TRIP_BOSS_TREMORZILLA"
  - "Tremorzilla"
icon: "/assets/bosses/tremorzilla.png"
image: "/assets/bosses/tremorzilla.png"
entityId: "trip_monogatari:tremorzilla"
modelId: "trip_tremorzilla"
bossTier: "WORLD_BOSS"
bossTierLabel: "WORLD_BOSS (Tier 4)"
tier: "WORLD"
health: 2500
damage: 22
armor: 16
movementSpeed: 0.28
knockbackResistance: 1.0
fireImmune: true
arena: "Đấu Trường La Mã Cổ Đại Tremorzilla (51×23×37)"
spawnMode: "SANCTUARY_ALTAR"
summonMethod: "Ném (Q) [Lõi Hạt Nhân Sơ Khai] lên Bàn Tế Triệu Hồi tại Đấu Trường La Mã Cổ Đại Tremorzilla (51×23×37)."
summonRelic: "Thanh Nhiên Liệu Uranium (Triệu Hồi Tremorzilla)"
summonRelicIcon: "/assets/icons/summon/nuclear_core_summon.png"
summonGrid:
  - id: "minecraft:emerald"
    name: "Ngọc Lục Bảo"
    icon: "/assets/mc/emerald.png"
    color: "#22c55e"
    short: "NL"
  - id: "minecraft:glowstone_dust"
    name: "Bụi Đá Sáng"
    icon: "/assets/mc/glowstone_dust.png"
    color: "#facc15"
    short: "BĐ"
  - id: "minecraft:emerald"
    name: "Ngọc Lục Bảo"
    icon: "/assets/mc/emerald.png"
    color: "#22c55e"
    short: "NL"
  - id: "minecraft:glowstone_dust"
    name: "Bụi Đá Sáng"
    icon: "/assets/mc/glowstone_dust.png"
    color: "#facc15"
    short: "BĐ"
  - id: "minecraft:diamond_block"
    name: "Khối Kim Cương"
    icon: "/assets/mc/diamond.png"
    color: "#38bdf8"
    short: "KK"
  - id: "minecraft:glowstone_dust"
    name: "Bụi Đá Sáng"
    icon: "/assets/mc/glowstone_dust.png"
    color: "#facc15"
    short: "BĐ"
  - id: "minecraft:emerald"
    name: "Ngọc Lục Bảo"
    icon: "/assets/mc/emerald.png"
    color: "#22c55e"
    short: "NL"
  - id: "minecraft:glowstone_dust"
    name: "Bụi Đá Sáng"
    icon: "/assets/mc/glowstone_dust.png"
    color: "#facc15"
    short: "BĐ"
  - id: "minecraft:emerald"
    name: "Ngọc Lục Bảo"
    icon: "/assets/mc/emerald.png"
    color: "#22c55e"
    short: "NL"
trophy: "Lõi Phản Ứng Hạt Nhân"
eyeDropId: "eye-exotic-eye"
signatureWeaponId: "item-tremor-creation-splitter"
v3Signature: "Pilot Kaiju V3: Meltdown 40s CD với 2-stage telegraph 2.0s & VÒNG XANH AN TOÀN DONUT (r=5..7b); Atomic Breath, Tail Quake & Meltdown đều có Recovery Window."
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
  - name: "TremorAtomicBreath"
    id: "TremorAtomicBreath"
    type: "Kỹ năng 1"
    damage: 28
    radius: 18
    cooldown: 9.0
    description: "Bán kính tác động 18 block · telegraph chuẩn Datapack Boss Engine."
  - name: "TremorTailQuake"
    id: "TremorTailQuake"
    type: "Kỹ năng 2"
    damage: 24
    radius: 10
    cooldown: 12.0
    description: "Bán kính tác động 10 block · telegraph chuẩn Datapack Boss Engine."
  - name: "TremorNuclearMeltdown"
    id: "TremorNuclearMeltdown"
    type: "Tuyệt kỹ (<45% HP)"
    damage: 36
    radius: 15
    cooldown: 27.0
    description: "Kích hoạt khi HP giảm dưới ngưỡng 45% (Phase 2→3)."
lootTable:
  - itemId: "trophy-tremorzilla"
    label: "Lõi Phản Ứng Hạt Nhân"
    count: "1"
    chance: "100%"
    note: "Cúp Boss (dùng rèn / trưng bày)."
    icon: "/assets/icons/trophy/tremorzilla.png"
  - itemId: "item-tremor-creation-splitter"
    label: "Lõi Phản Ứng Sơ Khai Tremor"
    count: "1"
    chance: "25%"
    note: "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép)."
    icon: "/assets/weapons/tremor_creation_splitter.png"
  - itemId: "eye-exotic-eye"
    label: "Mắt Kỳ Dị"
    count: "1"
    icon: "/assets/icons/eyes/exotic_eye.png"
    note: "Mắt Ender 3D thuộc tiến trình 12/16 mở cổng The End."
gallery:
  - src: "/assets/media/arenas-v4/tremorzilla.webp"
    caption: "Hai tầng khán đài quanh sân cát · V4 trên thế giới phẳng"
    alt: "Tremorzilla — Hai tầng khán đài quanh sân cát"
    kind: "gameplay"
    version: "26.3"
  - src: "/assets/media/arenas-v4/tremorzilla-inside.webp"
    caption: "Góc nhìn từ khán đài xuống sân cát (nhìn đêm) · V4 trên thế giới phẳng"
    alt: "Tremorzilla — Góc nhìn từ khán đài xuống sân cát (nhìn đêm)"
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
  - "item-tremor-creation-splitter"
  - "eye-exotic-eye"
  - "structure-tremorzilla-arena"
  - "recipe-summon-tremorzilla"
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
**Tremorzilla** là Boss **WORLD_BOSS (Tier 4)** trong hệ thống **20 Boss Encounter (22 rig 3D `item_display`)** của Trip Monogatari. Từ bản 2.0.0, toàn bộ Boss chạy thuần **Datapack Boss Engine (`dp_boss/*` + `BossHitboxBridgeListener`)**, không còn phụ thuộc MythicMobs hay BetterModel.

## Vị Trí & Cách Gặp
Ném (Q) [Lõi Hạt Nhân Sơ Khai] lên Bàn Tế Triệu Hồi tại Đấu Trường La Mã Cổ Đại Tremorzilla (51×23×37).

## Chiến Thuật Cơ Bản
- Tận dụng **cửa sổ Recovery / Stagger** sau các chiêu lớn hoặc chiêu Ultimate (sát thương nhận tăng `+15%` đến `+50%`).
- Ngưỡng chuyển phase được kẹp đồng bộ qua `BossMechanicsListener` (Phase 2 `<65%`, mở khóa Ultimate `<45%`, Enrage `<35%`).
- Để nhận loot tổ đội, cần đạt ít nhất **10% tổng điểm đóng góp** và **≥ 25.0 điểm** (sát thương, hồi máu hoặc chặn đòn).
