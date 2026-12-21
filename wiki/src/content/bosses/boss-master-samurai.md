---
id: "boss-master-samurai"
title: "Shogun — Thánh Kiếm"
slug: "bosses/master-samurai"
type: "boss"
description: "RAID_BOSS (Tier 3) (1,150 HP cơ bản) — chạy 100% Datapack Boss Engine (`dp_boss/*`). Tự thức tỉnh canh giữ công trình: Đền Thánh Tích / Đền Chiến Đấu T6 / Tháp Phương Đông (1 Boss / công trình)."
summary: "RAID_BOSS (Tier 3)"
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
  - "master_samurai"
  - "TRIP_BOSS_SHOGUN"
  - "Shogun"
icon: "/assets/bosses/master_samurai.png"
image: "/assets/bosses/master_samurai.png"
entityId: "trip_monogatari:master_samurai"
modelId: "trip_master_samurai"
bossTier: "RAID_BOSS"
bossTierLabel: "RAID_BOSS (Tier 3)"
tier: "RAID"
health: 1150
damage: 16
armor: 12
movementSpeed: 0.35
knockbackResistance: 0.8
fireImmune: false
arena: "Đền Thánh Tích / Đền Chiến Đấu T6 / Tháp Phương Đông"
spawnMode: "STRUCTURE_GUARDIAN"
summonMethod: "Tự thức tỉnh canh giữ công trình: Đền Thánh Tích / Đền Chiến Đấu T6 / Tháp Phương Đông (1 Boss / công trình)."
trophy: "Ấn Tín Tướng Quân Shogun"
eyeDropId: "eye-magical-eye"
signatureWeaponId: "item-shogun-muramasa"
v3Signature: "Thế Thủ Shogun: Đánh chính diện trong ShogunParryCounter (1.2s) bị phản 6 DMG — đánh lén sau lưng phá thế 2.0s ×1.40! Crimson Storm (40s CD) mở 3.0s ×1.25 Recovery."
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
  - name: "ShogunIaidoDash"
    id: "ShogunIaidoDash"
    type: "Kỹ năng 1"
    damage: 20
    radius: 6
    cooldown: 7.0
    description: "Bán kính tác động 6 block · telegraph chuẩn Datapack Boss Engine."
  - name: "ShogunParryCounter"
    id: "ShogunParryCounter"
    type: "Kỹ năng 2"
    damage: 18
    radius: 5
    cooldown: 11.0
    description: "Bán kính tác động 5 block · telegraph chuẩn Datapack Boss Engine."
  - name: "ShogunCrimsonStorm"
    id: "ShogunCrimsonStorm"
    type: "Tuyệt kỹ (<45% HP)"
    damage: 28
    radius: 11
    cooldown: 23.0
    description: "Kích hoạt khi HP giảm dưới ngưỡng 45% (Phase 2→3)."
lootTable:
  - itemId: "trophy-master-samurai"
    label: "Ấn Tín Tướng Quân Shogun"
    count: "1"
    chance: "100%"
    note: "Cúp Boss (dùng rèn / trưng bày)."
    icon: "/assets/icons/trophy/master_samurai.png"
  - itemId: "item-shogun-muramasa"
    label: "Yêu Đao Muramasa"
    count: "1"
    chance: "25%"
    note: "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép)."
    icon: "/assets/weapons/shogun_muramasa.png"
  - itemId: "eye-magical-eye"
    label: "Mắt Huyền Thuật"
    count: "1"
    icon: "/assets/icons/eyes/magical_eye.png"
    note: "Mắt Ender 3D thuộc tiến trình 12/16 mở cổng The End."
gallery:
  - src: "/assets/media/arenas-v4/master-samurai.webp"
    caption: "Cổng torii và hai cây anh đào · V4 trên thế giới phẳng"
    alt: "Shogun — Thánh Kiếm — Cổng torii và hai cây anh đào"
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
  - "item-shogun-muramasa"
  - "eye-magical-eye"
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
**Shogun — Thánh Kiếm** là Boss **RAID_BOSS (Tier 3)** trong hệ thống **20 Boss Encounter (22 rig 3D `item_display`)** của Trip Monogatari. Từ bản 2.0.0, toàn bộ Boss chạy thuần **Datapack Boss Engine (`dp_boss/*` + `BossHitboxBridgeListener`)**, không còn phụ thuộc MythicMobs hay BetterModel.

## Vị Trí & Cách Gặp
Tự thức tỉnh canh giữ công trình: Đền Thánh Tích / Đền Chiến Đấu T6 / Tháp Phương Đông (1 Boss / công trình).

## Chiến Thuật Cơ Bản
- Tận dụng **cửa sổ Recovery / Stagger** sau các chiêu lớn hoặc chiêu Ultimate (sát thương nhận tăng `+15%` đến `+50%`).
- Ngưỡng chuyển phase được kẹp đồng bộ qua `BossMechanicsListener` (Phase 2 `<65%`, mở khóa Ultimate `<45%`, Enrage `<35%`).
- Để nhận loot tổ đội, cần đạt ít nhất **10% tổng điểm đóng góp** và **≥ 25.0 điểm** (sát thương, hồi máu hoặc chặn đòn).
