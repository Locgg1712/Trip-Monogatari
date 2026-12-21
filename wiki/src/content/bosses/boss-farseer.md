---
id: "boss-farseer"
title: "Farseer"
slug: "bosses/farseer"
type: "boss"
description: "MINI_BOSS (Tier 3) (420 HP cơ bản) — chạy 100% Datapack Boss Engine (`dp_boss/*`). Tự thức tỉnh canh giữ công trình: Hải Đăng The End / Tháp End / Nhà Nguyện Ánh Sáng (1 Boss / công trình)."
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
  - "farseer"
  - "TRIP_BOSS_FARSEER"
  - "Farseer"
icon: "/assets/bosses/farseer.png"
image: "/assets/bosses/farseer.png"
entityId: "trip_monogatari:farseer"
modelId: "trip_farseer"
bossTier: "MINI_BOSS"
bossTierLabel: "MINI_BOSS (Tier 3)"
tier: "MINI"
health: 420
damage: 12
armor: 8
movementSpeed: 0.34
knockbackResistance: 0.7
fireImmune: true
arena: "Hải Đăng The End / Tháp End / Nhà Nguyện Ánh Sáng"
spawnMode: "STRUCTURE_GUARDIAN"
summonMethod: "Tự thức tỉnh canh giữ công trình: Hải Đăng The End / Tháp End / Nhà Nguyện Ánh Sáng (1 Boss / công trình)."
trophy: "Nhãn Cầu Tiên Tri"
eyeDropId: "eye-cryptic-eye"
signatureWeaponId: "item-farseer-watcher-claymore"
v3Signature: "Ảo Ảnh Tiên Tri: <60% HP triệu hồi 2 Ảo Ảnh Farseer (18 HP); FarseerMindShatter mở 1.2s ×1.20 Recovery."
phases:
  - name: "Phase 1"
    trigger: "100% – 65% HP"
    description: "Bộ chiêu thức cơ bản và telegraph 0.8s."
  - name: "Phase 2"
    trigger: "< 65% HP"
    description: "Kháng sát thương 2.5s + đẩy lùi, mở khóa Ultimate ở mốc < 45% HP."
attacks:
  - name: "FarseerPsychicBeam"
    id: "FarseerPsychicBeam"
    type: "Kỹ năng 1"
    damage: 16
    radius: 14
    cooldown: 7.0
    description: "Bán kính tác động 14 block · telegraph chuẩn Datapack Boss Engine."
  - name: "FarseerMindShatter"
    id: "FarseerMindShatter"
    type: "Kỹ năng 2"
    damage: 15
    radius: 9
    cooldown: 11.0
    description: "Bán kính tác động 9 block · telegraph chuẩn Datapack Boss Engine."
lootTable:
  - itemId: "trophy-farseer"
    label: "Nhãn Cầu Tiên Tri"
    count: "1"
    chance: "100%"
    note: "Cúp Boss (dùng rèn / trưng bày)."
    icon: "/assets/icons/trophy/farseer.png"
  - itemId: "item-farseer-watcher-claymore"
    label: "Nhãn Cầu Tiên Tri Farseer"
    count: "1"
    chance: "25%"
    note: "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép)."
    icon: "/assets/weapons/farseer_watcher_claymore.png"
  - itemId: "eye-cryptic-eye"
    label: "Mắt Cổ Ngữ"
    count: "1"
    icon: "/assets/icons/eyes/cryptic_eye.png"
    note: "Mắt Ender 3D thuộc tiến trình 12/16 mở cổng The End."
gallery:
  - src: "/assets/media/arenas-v4/farseer.webp"
    caption: "Thấu kính tím trên đài quan sát · V4 trên thế giới phẳng"
    alt: "Farseer — Thấu kính tím trên đài quan sát"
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
  - "item-farseer-watcher-claymore"
  - "eye-cryptic-eye"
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
**Farseer** là Boss **MINI_BOSS (Tier 3)** trong hệ thống **20 Boss Encounter (22 rig 3D `item_display`)** của Trip Monogatari. Từ bản 2.0.0, toàn bộ Boss chạy thuần **Datapack Boss Engine (`dp_boss/*` + `BossHitboxBridgeListener`)**, không còn phụ thuộc MythicMobs hay BetterModel.

## Vị Trí & Cách Gặp
Tự thức tỉnh canh giữ công trình: Hải Đăng The End / Tháp End / Nhà Nguyện Ánh Sáng (1 Boss / công trình).

## Chiến Thuật Cơ Bản
- Tận dụng **cửa sổ Recovery / Stagger** sau các chiêu lớn hoặc chiêu Ultimate (sát thương nhận tăng `+15%` đến `+50%`).
- Ngưỡng chuyển phase được kẹp đồng bộ qua `BossMechanicsListener` (Phase 2 `<65%`, mở khóa Ultimate `<45%`, Enrage `<35%`).
- Để nhận loot tổ đội, cần đạt ít nhất **10% tổng điểm đóng góp** và **≥ 25.0 điểm** (sát thương, hồi máu hoặc chặn đòn).
