---
id: "boss-warped-mosco"
title: "Warped Mosco"
slug: "bosses/warped-mosco"
type: "boss"
description: "WORLD_BOSS (Tier 3) (1,450 HP cơ bản) — chạy 100% Datapack Boss Engine (`dp_boss/*`). Ném (Q) [Túi Máu Warped] lên Bàn Tế Triệu Hồi tại Tiền Đồn & Tháp Warped (Structory / DnT · Nether)."
summary: "WORLD_BOSS (Tier 3)"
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
  - "warped_mosco"
  - "TRIP_BOSS_WARPED_MOSCO"
  - "Warped Mosco"
icon: "/assets/bosses/warped_mosco.png"
image: "/assets/bosses/warped_mosco.png"
entityId: "trip_monogatari:warped_mosco"
modelId: "trip_warped_mosco"
bossTier: "WORLD_BOSS"
bossTierLabel: "WORLD_BOSS (Tier 3)"
tier: "WORLD"
health: 1450
damage: 16
armor: 11
movementSpeed: 0.34
knockbackResistance: 0.9
fireImmune: true
arena: "Tiền Đồn & Tháp Warped (Structory / DnT · Nether)"
spawnMode: "SANCTUARY_ALTAR"
summonMethod: "Ném (Q) [Túi Máu Warped] lên Bàn Tế Triệu Hồi tại Tiền Đồn & Tháp Warped (Structory / DnT · Nether)."
summonRelic: "Bọc Huyết Tương Biến Dị (Triệu Hồi Warped Mosco)"
summonRelicIcon: "/assets/icons/summon/hemolymph_sac.png"
summonGrid:
  - id: "minecraft:warped_fungus"
    name: "Nấm Warped"
    icon: "/assets/mc/emerald.png"
    color: "#14b8a6"
    short: "NW"
  - id: "minecraft:crimson_fungus"
    name: "Nấm Crimson"
    icon: "/assets/mc/redstone_block.png"
    color: "#ef4444"
    short: "NC"
  - id: "minecraft:warped_fungus"
    name: "Nấm Warped"
    icon: "/assets/mc/emerald.png"
    color: "#14b8a6"
    short: "NW"
  - id: "minecraft:crimson_fungus"
    name: "Nấm Crimson"
    icon: "/assets/mc/redstone_block.png"
    color: "#ef4444"
    short: "NC"
  - id: "minecraft:blaze_rod"
    name: "Que Quỷ Lửa"
    icon: "/assets/mc/blaze_powder.png"
    color: "#f97316"
    short: "QQ"
  - id: "minecraft:crimson_fungus"
    name: "Nấm Crimson"
    icon: "/assets/mc/redstone_block.png"
    color: "#ef4444"
    short: "NC"
  - id: "minecraft:warped_fungus"
    name: "Nấm Warped"
    icon: "/assets/mc/emerald.png"
    color: "#14b8a6"
    short: "NW"
  - id: "minecraft:crimson_fungus"
    name: "Nấm Crimson"
    icon: "/assets/mc/redstone_block.png"
    color: "#ef4444"
    short: "NC"
  - id: "minecraft:warped_fungus"
    name: "Nấm Warped"
    icon: "/assets/mc/emerald.png"
    color: "#14b8a6"
    short: "NW"
trophy: "Túi Huyết Thanh Warped"
eyeDropId: "eye-cursed-eye"
signatureWeaponId: "item-hemolymph-bloodedge"
v3Signature: "Lộ Vòi Hút 3.0s (×1.50 DMG) ngay sau khi phun Huyết Tương; <50% HP mọc 4 Túi Huyết (-10%/túi, phá hết choáng 2.5s ×1.35)."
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
  - name: "MoscoPounceSlam"
    id: "MoscoPounceSlam"
    type: "Kỹ năng 1"
    damage: 20
    radius: 7
    cooldown: 7.5
    description: "Bán kính tác động 7 block · telegraph chuẩn Datapack Boss Engine."
  - name: "MoscoHemolymphSpray"
    id: "MoscoHemolymphSpray"
    type: "Kỹ năng 2"
    damage: 18
    radius: 12
    cooldown: 11.0
    description: "Bán kính tác động 12 block · telegraph chuẩn Datapack Boss Engine."
  - name: "MoscoBloodFrenzy"
    id: "MoscoBloodFrenzy"
    type: "Tuyệt kỹ (<45% HP)"
    damage: 28
    radius: 11
    cooldown: 23.0
    description: "Kích hoạt khi HP giảm dưới ngưỡng 45% (Phase 2→3)."
lootTable:
  - itemId: "trophy-warped-mosco"
    label: "Túi Huyết Thanh Warped"
    count: "1"
    chance: "100%"
    note: "Cúp Boss (dùng rèn / trưng bày)."
    icon: "/assets/icons/trophy/warped_mosco.png"
  - itemId: "item-hemolymph-bloodedge"
    label: "Găng Tay Huyết Tương Mosco"
    count: "1"
    chance: "25%"
    note: "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép)."
    icon: "/assets/weapons/hemolymph_bloodedge.png"
  - itemId: "eye-cursed-eye"
    label: "Mắt Nguyền Rủa"
    count: "1"
    icon: "/assets/icons/eyes/cursed_eye.png"
    note: "Mắt Ender 3D thuộc tiến trình 12/16 mở cổng The End."
gallery:
  - src: "/assets/media/arenas-v4/warped-mosco-inside.webp"
    caption: "Cột thân nấm và các lối vào (nhìn đêm) · V4 trên thế giới phẳng"
    alt: "Warped Mosco — Cột thân nấm và các lối vào (nhìn đêm)"
    kind: "gameplay"
    version: "26.3"
  - src: "/assets/media/arenas-v4/warped-mosco.webp"
    caption: "Tường thân nấm xanh · V4 trên thế giới phẳng"
    alt: "Warped Mosco — Tường thân nấm xanh"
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
  - "item-hemolymph-bloodedge"
  - "eye-cursed-eye"
  - "recipe-summon-warped-mosco"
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
**Warped Mosco** là Boss **WORLD_BOSS (Tier 3)** trong hệ thống **20 Boss Encounter (22 rig 3D `item_display`)** của Trip Monogatari. Từ bản 2.0.0, toàn bộ Boss chạy thuần **Datapack Boss Engine (`dp_boss/*` + `BossHitboxBridgeListener`)**, không còn phụ thuộc MythicMobs hay BetterModel.

## Vị Trí & Cách Gặp
Ném (Q) [Túi Máu Warped] lên Bàn Tế Triệu Hồi tại Tiền Đồn & Tháp Warped (Structory / DnT · Nether).

## Chiến Thuật Cơ Bản
- Tận dụng **cửa sổ Recovery / Stagger** sau các chiêu lớn hoặc chiêu Ultimate (sát thương nhận tăng `+15%` đến `+50%`).
- Ngưỡng chuyển phase được kẹp đồng bộ qua `BossMechanicsListener` (Phase 2 `<65%`, mở khóa Ultimate `<45%`, Enrage `<35%`).
- Để nhận loot tổ đội, cần đạt ít nhất **10% tổng điểm đóng góp** và **≥ 25.0 điểm** (sát thương, hồi máu hoặc chặn đòn).
