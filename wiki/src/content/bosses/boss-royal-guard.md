---
id: "boss-royal-guard"
title: "Royal Guard"
slug: "bosses/royal-guard"
type: "boss"
description: "MINI_BOSS (Tier 2) (320 HP cơ bản) — chạy 100% Datapack Boss Engine (`dp_boss/*`). Tự thức tỉnh canh giữ công trình: Dinh Thự Illager Manor / Woodland Mansion / Doanh Trại (1 Boss / công trình)."
summary: "MINI_BOSS (Tier 2)"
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
  - "royal_guard"
  - "TRIP_BOSS_ROYAL_GUARD"
  - "Royal Guard"
icon: "/assets/bosses/royal_guard.png"
image: "/assets/bosses/royal_guard.png"
entityId: "trip_monogatari:royal_guard"
modelId: "trip_royal_guard"
bossTier: "MINI_BOSS"
bossTierLabel: "MINI_BOSS (Tier 2)"
tier: "MINI"
health: 320
damage: 10
armor: 10
movementSpeed: 0.28
knockbackResistance: 0.8
fireImmune: false
arena: "Dinh Thự Illager Manor / Woodland Mansion / Doanh Trại"
spawnMode: "STRUCTURE_GUARDIAN"
summonMethod: "Tự thức tỉnh canh giữ công trình: Dinh Thự Illager Manor / Woodland Mansion / Doanh Trại (1 Boss / công trình)."
trophy: "Mảnh Khiên Cận Vệ Hoàng Gia"
signatureWeaponId: "item-royal-guard-tyr-shield"
v3Signature: "Khiên Chính Diện: Đánh từ trước mặt (±60°) bị chặn 80% sát thương — vòng ra sau lưng hoặc dụ GuardShieldSpin360 để đánh xuyên trong 1.5s (×1.30 DMG)."
phases:
  - name: "Phase 1"
    trigger: "100% – 65% HP"
    description: "Bộ chiêu thức cơ bản và telegraph 0.8s."
  - name: "Phase 2"
    trigger: "< 65% HP"
    description: "Kháng sát thương 2.5s + đẩy lùi, mở khóa Ultimate ở mốc < 45% HP."
attacks:
  - name: "GuardSpearThrust"
    id: "GuardSpearThrust"
    type: "Kỹ năng 1"
    damage: 13
    radius: 5
    cooldown: 6.5
    description: "Bán kính tác động 5 block · telegraph chuẩn Datapack Boss Engine."
  - name: "GuardPhalanxWall"
    id: "GuardPhalanxWall"
    type: "Kỹ năng 2"
    damage: 10
    radius: 5
    cooldown: 11.0
    description: "Bán kính tác động 5 block · telegraph chuẩn Datapack Boss Engine."
lootTable:
  - itemId: "trophy-royal-guard"
    label: "Mảnh Khiên Cận Vệ Hoàng Gia"
    count: "1"
    chance: "100%"
    note: "Cúp Boss (dùng rèn / trưng bày)."
    icon: "/assets/icons/trophy/royal_guard.png"
  - itemId: "item-royal-guard-tyr-shield"
    label: "Đại Khiên Hoàng Gia Tyr"
    count: "1"
    chance: "25%"
    note: "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép)."
    icon: "/assets/weapons/royal_guard_tyr_shield.png"
gallery:
  - src: "/assets/media/arenas-v4/royal-guard.webp"
    caption: "Tường thành và cờ lam · V4 trên thế giới phẳng"
    alt: "Royal Guard — Tường thành và cờ lam"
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
  - "item-royal-guard-tyr-shield"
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
**Royal Guard** là Boss **MINI_BOSS (Tier 2)** trong hệ thống **20 Boss Encounter (22 rig 3D `item_display`)** của Trip Monogatari. Từ bản 2.0.0, toàn bộ Boss chạy thuần **Datapack Boss Engine (`dp_boss/*` + `BossHitboxBridgeListener`)**, không còn phụ thuộc MythicMobs hay BetterModel.

## Vị Trí & Cách Gặp
Tự thức tỉnh canh giữ công trình: Dinh Thự Illager Manor / Woodland Mansion / Doanh Trại (1 Boss / công trình).

## Chiến Thuật Cơ Bản
- Tận dụng **cửa sổ Recovery / Stagger** sau các chiêu lớn hoặc chiêu Ultimate (sát thương nhận tăng `+15%` đến `+50%`).
- Ngưỡng chuyển phase được kẹp đồng bộ qua `BossMechanicsListener` (Phase 2 `<65%`, mở khóa Ultimate `<45%`, Enrage `<35%`).
- Để nhận loot tổ đội, cần đạt ít nhất **10% tổng điểm đóng góp** và **≥ 25.0 điểm** (sát thương, hồi máu hoặc chặn đòn).
