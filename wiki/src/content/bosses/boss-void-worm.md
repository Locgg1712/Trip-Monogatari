---
id: "boss-void-worm"
title: "Void Worm"
slug: "bosses/void-worm"
type: "boss"
description: "WORLD_BOSS (Tier 4) (2,600 HP cơ bản) — Ném (Q) [Ấu Trùng Hư Không] lên Bàn Tế Triệu Hồi tại Xương Rồng Hư Vô / Vết Nứt Nullscape / Lâu Đài End (The End)."
summary: "WORLD_BOSS (Tier 4)"
category:
  - "entities"
  - "bosses"
  - "combat"
tags:
  - "boss"
  - "world_boss"
origin: "trip-monogatari"
aliases:
  - "void_worm"
  - "TRIP_BOSS_VOID_WORM"
  - "Void Worm"
icon: "/assets/bosses/void_worm.png"
image: "/assets/bosses/void_worm.png"
entityId: "trip_monogatari:void_worm"
modelId: "trip_void_worm"
bossTier: "WORLD_BOSS"
bossTierLabel: "WORLD_BOSS (Tier 4)"
tier: "WORLD"
health: 2600
damage: 20
armor: 14
movementSpeed: 0.36
knockbackResistance: 1.0
fireImmune: true
arena: "Xương Rồng Hư Vô / Vết Nứt Nullscape / Lâu Đài End (The End)"
spawnMode: "SANCTUARY_ALTAR"
summonMethod: "Ném (Q) [Ấu Trùng Hư Không] lên Bàn Tế Triệu Hồi tại Xương Rồng Hư Vô / Vết Nứt Nullscape / Lâu Đài End (The End)."
summonRelic: "Trùng Hư Vô Bí Ẩn (Triệu Hồi Void Worm)"
summonRelicIcon: "/assets/icons/summon/mysterious_worm.png"
summonGrid:
  - id: "minecraft:ender_pearl"
    name: "Ngọc Ender"
    icon: "/assets/mc/ender_pearl.png"
    color: "#10b981"
    short: "NE"
  - id: "minecraft:popped_chorus_fruit"
    name: "Quả Điệp Khúc Nổ"
    icon: "/assets/mc/amethyst_shard.png"
    color: "#c084fc"
    short: "QĐ"
  - id: "minecraft:ender_pearl"
    name: "Ngọc Ender"
    icon: "/assets/mc/ender_pearl.png"
    color: "#10b981"
    short: "NE"
  - id: "minecraft:popped_chorus_fruit"
    name: "Quả Điệp Khúc Nổ"
    icon: "/assets/mc/amethyst_shard.png"
    color: "#c084fc"
    short: "QĐ"
  - id: "minecraft:nether_star"
    name: "Sao Địa Ngục"
    icon: "/assets/mc/glowstone_dust.png"
    color: "#fde047"
    short: "SĐ"
  - id: "minecraft:popped_chorus_fruit"
    name: "Quả Điệp Khúc Nổ"
    icon: "/assets/mc/amethyst_shard.png"
    color: "#c084fc"
    short: "QĐ"
  - id: "minecraft:ender_pearl"
    name: "Ngọc Ender"
    icon: "/assets/mc/ender_pearl.png"
    color: "#10b981"
    short: "NE"
  - id: "minecraft:popped_chorus_fruit"
    name: "Quả Điệp Khúc Nổ"
    icon: "/assets/mc/amethyst_shard.png"
    color: "#c084fc"
    short: "QĐ"
  - id: "minecraft:ender_pearl"
    name: "Ngọc Ender"
    icon: "/assets/mc/ender_pearl.png"
    color: "#10b981"
    short: "NE"
trophy: "Hàm Răng Cự Xà Hư Vô"
signatureWeaponId: "item-astral-void-blade"
v3Signature: "Hitbox Đầu (×1.25 đầu / ×0.75 thân): Vòng Siết Coil Crush chừa khe thoát 70° phía sau; Rift Collapse giới hạn kéo v=3.0, an toàn tâm r<=3.0b & 3.0s ×1.25 Recovery."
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
  - name: "VoidWormBeam"
    id: "VoidWormBeam"
    type: "Kỹ năng 1"
    damage: 26
    radius: 16
    cooldown: 8.0
    description: "Bán kính tác động 16 block · có tín hiệu báo chiêu rõ ràng trước khi đánh."
  - name: "VoidWormCoilCrush"
    id: "VoidWormCoilCrush"
    type: "Kỹ năng 2"
    damage: 24
    radius: 9
    cooldown: 11.5
    description: "Bán kính tác động 9 block · có tín hiệu báo chiêu rõ ràng trước khi đánh."
  - name: "VoidWormRiftCollapse"
    id: "VoidWormRiftCollapse"
    type: "Tuyệt kỹ (<45% HP)"
    damage: 34
    radius: 15
    cooldown: 25.0
    description: "Kích hoạt khi HP giảm dưới ngưỡng 45% (Phase 2→3)."
lootTable:
  - itemId: "trophy-void-worm"
    label: "Hàm Răng Cự Xà Hư Vô"
    count: "1"
    chance: "100%"
    note: "Cúp Boss (dùng rèn / trưng bày)."
    icon: "/assets/icons/trophy/void_worm.png"
  - itemId: "item-astral-void-blade"
    label: "Cầu Dẫn Khe Nứt Void"
    count: "1"
    chance: "25%"
    note: "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép)."
    icon: "/assets/weapons/astral_void_blade.png"
gallery:
  - src: "/assets/media/arenas-v4/void-worm.webp"
    caption: "Cầu thang xuống đảo End · V4 trên thế giới phẳng"
    alt: "Void Worm — Cầu thang xuống đảo End"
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
  - "item-astral-void-blade"
  - "recipe-summon-void-worm"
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
**Void Worm** là Boss **WORLD_BOSS (Tier 4)** trong hệ thống **20 trận Boss (22 mô hình 3D)** của Trip Monogatari. Mỗi Boss sở hữu mô hình 3D riêng, hoạt ảnh ra đòn rõ ràng và nhiều vùng nhận sát thương khớp theo kích thước cơ thể.

## Vị Trí & Cách Gặp
Ném (Q) [Ấu Trùng Hư Không] lên Bàn Tế Triệu Hồi tại Xương Rồng Hư Vô / Vết Nứt Nullscape / Lâu Đài End (The End).

## Chiến Thuật Cơ Bản
- Tận dụng **cửa sổ Recovery / Stagger** sau các chiêu lớn hoặc chiêu Ultimate (sát thương nhận tăng `+15%` đến `+50%`).
- Boss chuyển pha rõ ràng theo mốc máu (Phase 2 `<65%`, mở khóa tuyệt kỹ `<45%`, Cuồng Nộ `<35%`) để không bị bỏ qua giai đoạn khi dồn sát thương.
- Để nhận loot tổ đội, cần đạt ít nhất **10% tổng điểm đóng góp** và **≥ 25.0 điểm** (sát thương, hồi máu hoặc chặn đòn).
