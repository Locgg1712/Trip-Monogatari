---
id: "boss-mega-knight"
title: "Mega Knight"
slug: "bosses/mega-knight"
type: "boss"
description: "RAID_BOSS (Tier 2) (680 HP cơ bản) — chạy 100% Datapack Boss Engine (`dp_boss/*`). Tự thức tỉnh canh giữ công trình: Pháo Đài Mây Skyhold / Căn Cứ Illager Hideout / Lâu Đài Taiga (1 Boss / công trình)."
summary: "RAID_BOSS (Tier 2)"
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
  - "mega_knight"
  - "TRIP_BOSS_MEGA_KNIGHT"
  - "Mega Knight"
icon: "/assets/bosses/mega_knight.png"
image: "/assets/bosses/mega_knight.png"
entityId: "trip_monogatari:mega_knight"
modelId: "trip_mega_knight"
bossTier: "RAID_BOSS"
bossTierLabel: "RAID_BOSS (Tier 2)"
tier: "RAID"
health: 680
damage: 13
armor: 12
movementSpeed: 0.28
knockbackResistance: 0.85
fireImmune: false
arena: "Pháo Đài Mây Skyhold / Căn Cứ Illager Hideout / Lâu Đài Taiga"
spawnMode: "STRUCTURE_GUARDIAN"
summonMethod: "Tự thức tỉnh canh giữ công trình: Pháo Đài Mây Skyhold / Căn Cứ Illager Hideout / Lâu Đài Taiga (1 Boss / công trình)."
trophy: "Huy Hiệu Hắc Kỵ Sĩ"
eyeDropId: "eye-corrupted-eye"
signatureWeaponId: "item-ironclad-counter-gauntlets"
v3Signature: "Hở Giáp Sau Chiêu: MegaIronCharge (2.0s ×1.30) & MegaQuakeCombo (2.0s ×1.25) tạo cửa sổ phản công rõ sau khi húc hoặc dậm xong 3 nhịp."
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
  - name: "MegaLeapSlam"
    id: "MegaLeapSlam"
    type: "Kỹ năng 1"
    damage: 18
    radius: 6
    cooldown: 8.5
    description: "Bán kính tác động 6 block · telegraph chuẩn Datapack Boss Engine."
  - name: "MegaIronCharge"
    id: "MegaIronCharge"
    type: "Kỹ năng 2"
    damage: 16
    radius: 5
    cooldown: 12.0
    description: "Bán kính tác động 5 block · telegraph chuẩn Datapack Boss Engine."
  - name: "MegaQuakeCombo"
    id: "MegaQuakeCombo"
    type: "Tuyệt kỹ (<45% HP)"
    damage: 24
    radius: 10
    cooldown: 24.0
    description: "Kích hoạt khi HP giảm dưới ngưỡng 45% (Phase 2→3)."
lootTable:
  - itemId: "trophy-mega-knight"
    label: "Huy Hiệu Hắc Kỵ Sĩ"
    count: "1"
    chance: "100%"
    note: "Cúp Boss (dùng rèn / trưng bày)."
    icon: "/assets/icons/trophy/mega_knight.png"
  - itemId: "item-ironclad-counter-gauntlets"
    label: "Bao Tay Thiết Kỵ"
    count: "1"
    chance: "25%"
    note: "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép)."
    icon: "/assets/weapons/ironclad_counter_gauntlets.png"
  - itemId: "eye-corrupted-eye"
    label: "Mắt Tha Hóa"
    count: "1"
    icon: "/assets/icons/eyes/corrupted_eye.png"
    note: "Mắt Ender 3D thuộc tiến trình 12/16 mở cổng The End."
gallery:
  - src: "/assets/media/arenas-v4/mega-knight.webp"
    caption: "Tháp canh và sân tập · V4 trên thế giới phẳng"
    alt: "Mega Knight — Tháp canh và sân tập"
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
  - "item-ironclad-counter-gauntlets"
  - "eye-corrupted-eye"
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
**Mega Knight** là Boss **RAID_BOSS (Tier 2)** trong hệ thống **20 Boss Encounter (22 rig 3D `item_display`)** của Trip Monogatari. Từ bản 2.0.0, toàn bộ Boss chạy thuần **Datapack Boss Engine (`dp_boss/*` + `BossHitboxBridgeListener`)**, không còn phụ thuộc MythicMobs hay BetterModel.

## Vị Trí & Cách Gặp
Tự thức tỉnh canh giữ công trình: Pháo Đài Mây Skyhold / Căn Cứ Illager Hideout / Lâu Đài Taiga (1 Boss / công trình).

## Chiến Thuật Cơ Bản
- Tận dụng **cửa sổ Recovery / Stagger** sau các chiêu lớn hoặc chiêu Ultimate (sát thương nhận tăng `+15%` đến `+50%`).
- Ngưỡng chuyển phase được kẹp đồng bộ qua `BossMechanicsListener` (Phase 2 `<65%`, mở khóa Ultimate `<45%`, Enrage `<35%`).
- Để nhận loot tổ đội, cần đạt ít nhất **10% tổng điểm đóng góp** và **≥ 25.0 điểm** (sát thương, hồi máu hoặc chặn đòn).
