---
id: "boss-fair-challenger"
title: "Fair Challenger"
slug: "bosses/fair-challenger"
type: "boss"
description: "MINI_BOSS (Tier 2) (360 HP cơ bản) — chạy 100% Datapack Boss Engine (`dp_boss/*`). Tự thức tỉnh canh giữ công trình: Thành Cổ Cô Độc Tuyết (Lone Citadel) / Pháo Đài Tuyết (1 Boss / công trình)."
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
  - "fair_challenger"
  - "TRIP_BOSS_FAIR_CHALLENGER"
  - "Fair Challenger"
icon: "/assets/bosses/fair_challenger.png"
image: "/assets/bosses/fair_challenger.png"
entityId: "trip_monogatari:fair_challenger"
modelId: "trip_fair_challenger"
bossTier: "MINI_BOSS"
bossTierLabel: "MINI_BOSS (Tier 2)"
tier: "MINI"
health: 360
damage: 11
armor: 10
movementSpeed: 0.32
knockbackResistance: 0.7
fireImmune: false
arena: "Thành Cổ Cô Độc Tuyết (Lone Citadel) / Pháo Đài Tuyết"
spawnMode: "STRUCTURE_GUARDIAN"
summonMethod: "Tự thức tỉnh canh giữ công trình: Thành Cổ Cô Độc Tuyết (Lone Citadel) / Pháo Đài Tuyết (1 Boss / công trình)."
trophy: "Vương Miện Vị Vua Sa Ngã"
eyeDropId: "eye-cold-eye"
signatureWeaponId: "item-challenger-royal-greatsword"
v3Signature: "MARK Đấu Tay Đôi (20s): Người ngoài MARK gây 40% DMG. Trong FairChallengerShieldParry (1.5s), đánh sau lưng hoặc đòn >=14 DMG phá thế choáng 1.5s (×1.35 DMG)."
phases:
  - name: "Phase 1"
    trigger: "100% – 65% HP"
    description: "Bộ chiêu thức cơ bản và telegraph 0.8s."
  - name: "Phase 2"
    trigger: "< 65% HP"
    description: "Kháng sát thương 2.5s + đẩy lùi, mở khóa Ultimate ở mốc < 45% HP."
attacks:
  - name: "ChallengerRoyalCleave"
    id: "ChallengerRoyalCleave"
    type: "Kỹ năng 1"
    damage: 14
    radius: 5
    cooldown: 6.5
    description: "Bán kính tác động 5 block · telegraph chuẩn Datapack Boss Engine."
  - name: "ChallengerJudgmentThrust"
    id: "ChallengerJudgmentThrust"
    type: "Kỹ năng 2"
    damage: 16
    radius: 7
    cooldown: 10.0
    description: "Bán kính tác động 7 block · telegraph chuẩn Datapack Boss Engine."
lootTable:
  - itemId: "trophy-fair-challenger"
    label: "Vương Miện Vị Vua Sa Ngã"
    count: "1"
    chance: "100%"
    note: "Cúp Boss (dùng rèn / trưng bày)."
    icon: "/assets/icons/trophy/fair_challenger.png"
  - itemId: "item-challenger-royal-greatsword"
    label: "Ấn Tín Đấu Trường Sa Ngã"
    count: "1"
    chance: "25%"
    note: "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép)."
    icon: "/assets/weapons/challenger_royal_greatsword.png"
  - itemId: "eye-cold-eye"
    label: "Mắt Băng Giá"
    count: "1"
    icon: "/assets/icons/eyes/cold_eye.png"
    note: "Mắt Ender 3D thuộc tiến trình 12/16 mở cổng The End."
gallery:
  - src: "/assets/media/arenas-v4/fair-challenger.webp"
    caption: "Vòng đấu trên nền băng · V4 trên thế giới phẳng"
    alt: "Fair Challenger — Vòng đấu trên nền băng"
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
  - "item-challenger-royal-greatsword"
  - "eye-cold-eye"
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
**Fair Challenger** là Boss **MINI_BOSS (Tier 2)** trong hệ thống **20 Boss Encounter (22 rig 3D `item_display`)** của Trip Monogatari. Từ bản 2.0.0, toàn bộ Boss chạy thuần **Datapack Boss Engine (`dp_boss/*` + `BossHitboxBridgeListener`)**, không còn phụ thuộc MythicMobs hay BetterModel.

## Vị Trí & Cách Gặp
Tự thức tỉnh canh giữ công trình: Thành Cổ Cô Độc Tuyết (Lone Citadel) / Pháo Đài Tuyết (1 Boss / công trình).

## Chiến Thuật Cơ Bản
- Tận dụng **cửa sổ Recovery / Stagger** sau các chiêu lớn hoặc chiêu Ultimate (sát thương nhận tăng `+15%` đến `+50%`).
- Ngưỡng chuyển phase được kẹp đồng bộ qua `BossMechanicsListener` (Phase 2 `<65%`, mở khóa Ultimate `<45%`, Enrage `<35%`).
- Để nhận loot tổ đội, cần đạt ít nhất **10% tổng điểm đóng góp** và **≥ 25.0 điểm** (sát thương, hồi máu hoặc chặn đòn).
