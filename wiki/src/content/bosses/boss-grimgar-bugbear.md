---
id: "boss-grimgar-bugbear"
title: "Grimgar"
slug: "bosses/grimgar-bugbear"
type: "boss"
description: "DUNGEON_BOSS (Tier 2) (680 HP cơ bản) — tự thức tỉnh canh giữ công trình: Trại Rừng Đen / Hang Độc Toxic Lair / Nhà Cây Illager (1 Boss / công trình)."
summary: "DUNGEON_BOSS (Tier 2)"
category:
  - "entities"
  - "bosses"
  - "combat"
tags:
  - "boss"
  - "dungeon_boss"
origin: "trip-monogatari"
aliases:
  - "grimgar_bugbear"
  - "TRIP_BOSS_GRIMGAR"
  - "Grimgar"
icon: "/assets/bosses/grimgar_bugbear.png"
image: "/assets/bosses/grimgar_bugbear.png"
entityId: "trip_monogatari:grimgar_bugbear"
modelId: "trip_grimgar_bugbear"
bossTier: "DUNGEON_BOSS"
bossTierLabel: "DUNGEON_BOSS (Tier 2)"
tier: "DUNGEON"
health: 680
damage: 14
armor: 10
movementSpeed: 0.3
knockbackResistance: 0.85
fireImmune: false
arena: "Trại Rừng Đen / Hang Độc Toxic Lair / Nhà Cây Illager"
spawnMode: "STRUCTURE_GUARDIAN"
summonMethod: "Tự thức tỉnh canh giữ công trình: Trại Rừng Đen / Hang Độc Toxic Lair / Nhà Cây Illager (1 Boss / công trình)."
trophy: "Nanh Chiến Tướng Grimgar"
eyeDropId: "eye-evil-eye"
signatureWeaponId: "item-grimgar-demonic-cleaver"
v3Signature: "Thanh Giận (0–100): Tích khi nhận sát thương → đầy 100 bật 6.0s Cuồng Nộ rồi tự kiệt sức 2.5s ×1.30! Địa Chấn đi theo khe nứt thẳng 8b."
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
  - name: "GrimgarEarthquakeSmash"
    id: "GrimgarEarthquakeSmash"
    type: "Kỹ năng 1"
    damage: 18
    radius: 7
    cooldown: 7.5
    description: "Bán kính tác động 7 block · có tín hiệu báo chiêu rõ ràng trước khi đánh."
  - name: "GrimgarFrenzyCleave"
    id: "GrimgarFrenzyCleave"
    type: "Kỹ năng 2"
    damage: 16
    radius: 6
    cooldown: 10.0
    description: "Bán kính tác động 6 block · có tín hiệu báo chiêu rõ ràng trước khi đánh."
  - name: "GrimgarWarlordRampage"
    id: "GrimgarWarlordRampage"
    type: "Tuyệt kỹ (<45% HP)"
    damage: 24
    radius: 10
    cooldown: 22.0
    description: "Kích hoạt khi HP giảm dưới ngưỡng 45% (Phase 2→3)."
lootTable:
  - itemId: "trophy-grimgar-bugbear"
    label: "Nanh Chiến Tướng Grimgar"
    count: "1"
    chance: "100%"
    note: "Cúp Boss (dùng rèn / trưng bày)."
    icon: "/assets/icons/trophy/grimgar_bugbear.png"
  - itemId: "item-grimgar-demonic-cleaver"
    label: "Chiến Phủ Cuồng Nộ Grimgar"
    count: "1"
    chance: "25%"
    note: "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép)."
    icon: "/assets/weapons/grimgar_demonic_cleaver.png"
  - itemId: "eye-evil-eye"
    label: "Mắt Tham Lam"
    count: "1"
    icon: "/assets/icons/eyes/evil_eye.png"
    note: "Mắt Ender 3D thuộc tiến trình 12/16 mở cổng The End."
gallery:
  - src: "/assets/media/arenas-v4/grimgar-bugbear.webp"
    caption: "Trại gỗ giữa rừng · V4 trên thế giới phẳng"
    alt: "Grimgar — Trại gỗ giữa rừng"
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
  - "item-grimgar-demonic-cleaver"
  - "eye-evil-eye"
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
**Grimgar** là Boss **DUNGEON_BOSS (Tier 2)** trong hệ thống **20 trận Boss (22 mô hình 3D)** của Trip Monogatari. Mỗi Boss sở hữu mô hình 3D riêng, hoạt ảnh ra đòn rõ ràng và nhiều vùng nhận sát thương khớp theo kích thước cơ thể.

## Vị Trí & Cách Gặp
Tự thức tỉnh canh giữ công trình: Trại Rừng Đen / Hang Độc Toxic Lair / Nhà Cây Illager (1 Boss / công trình).

## Chiến Thuật Cơ Bản
- Tận dụng **cửa sổ Recovery / Stagger** sau các chiêu lớn hoặc chiêu Ultimate (sát thương nhận tăng `+15%` đến `+50%`).
- Boss chuyển pha rõ ràng theo mốc máu (Phase 2 `<65%`, mở khóa tuyệt kỹ `<45%`, Cuồng Nộ `<35%`) để không bị bỏ qua giai đoạn khi dồn sát thương.
- Để nhận loot tổ đội, cần đạt ít nhất **10% tổng điểm đóng góp** và **≥ 25.0 điểm** (sát thương, hồi máu hoặc chặn đòn).
