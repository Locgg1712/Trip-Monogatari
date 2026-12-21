---
id: "boss-witch-sister"
title: "Witch Sisters (Kaidaia, Malificaia, Sylvanaia)"
slug: "bosses/witch-sister"
type: "boss"
description: "MINI_BOSS (Tier 2) (320 HP cơ bản) — chạy 100% Datapack Boss Engine (`dp_boss/*`). Ném (Q) [Chén Độc Tam Tỷ] lên Bàn Tế Triệu Hồi tại Biệt Thự / Vòng Tròn Phù Thủy (DnT / Katter)."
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
  - "witch_sister"
  - "TRIP_BOSS_WITCH_KAIDAIA"
  - "Witch Sisters (Kaidaia, Malificaia, Sylvanaia)"
icon: "/assets/bosses/witch_sister.png"
image: "/assets/bosses/witch_sister.png"
entityId: "trip_monogatari:witch_sister"
modelId: "trip_witch_kaidaia + malificaia + sylvanaia"
bossTier: "MINI_BOSS"
bossTierLabel: "MINI_BOSS (Tier 2)"
tier: "MINI"
health: 320
damage: 10
armor: 6
movementSpeed: 0.3
knockbackResistance: 0.65
fireImmune: false
arena: "Biệt Thự / Vòng Tròn Phù Thủy (DnT / Katter)"
spawnMode: "SANCTUARY_ALTAR"
summonMethod: "Ném (Q) [Chén Độc Tam Tỷ] lên Bàn Tế Triệu Hồi tại Biệt Thự / Vòng Tròn Phù Thủy (DnT / Katter)."
summonRelic: "Chén Độc Tam Tỷ (Triệu Hồi Witch Sisters)"
summonRelicIcon: "/assets/icons/summon/coven_chalice_summon.png"
summonGrid:
  - id: "minecraft:amethyst_shard"
    name: "Mảnh Thạch Anh Tím"
    icon: "/assets/mc/amethyst_shard.png"
    color: "#c084fc"
    short: "MT"
  - id: "minecraft:glowstone_dust"
    name: "Bụi Đá Sáng"
    icon: "/assets/mc/glowstone_dust.png"
    color: "#facc15"
    short: "BĐ"
  - id: "minecraft:amethyst_shard"
    name: "Mảnh Thạch Anh Tím"
    icon: "/assets/mc/amethyst_shard.png"
    color: "#c084fc"
    short: "MT"
  - id: "minecraft:glowstone_dust"
    name: "Bụi Đá Sáng"
    icon: "/assets/mc/glowstone_dust.png"
    color: "#facc15"
    short: "BĐ"
  - id: "minecraft:fermented_spider_eye"
    name: "Mắt Nhện Lên Men"
    icon: "/assets/mc/fermented_spider_eye.png"
    color: "#a855f7"
    short: "MN"
  - id: "minecraft:glowstone_dust"
    name: "Bụi Đá Sáng"
    icon: "/assets/mc/glowstone_dust.png"
    color: "#facc15"
    short: "BĐ"
  - id: "minecraft:amethyst_shard"
    name: "Mảnh Thạch Anh Tím"
    icon: "/assets/mc/amethyst_shard.png"
    color: "#c084fc"
    short: "MT"
  - id: "minecraft:glowstone_dust"
    name: "Bụi Đá Sáng"
    icon: "/assets/mc/glowstone_dust.png"
    color: "#facc15"
    short: "BĐ"
  - id: "minecraft:amethyst_shard"
    name: "Mảnh Thạch Anh Tím"
    icon: "/assets/mc/amethyst_shard.png"
    color: "#c084fc"
    short: "MT"
trophy: "Bùa Nguyền Tam Tỷ Phù Thủy"
eyeDropId: "eye-witch-eye"
signatureWeaponId: "item-witch-coven-loki-staff"
v3Signature: "Coven Link: Khi >=2 chị em đứng trong 8 block nhận -35% DMG; mỗi chị ngã xuống buff Speed II + Strength I cho đồng đội còn sống; WitchCovenRitual vẽ Ngũ Mang Tinh với tâm an toàn r<=2.5b."
phases:
  - name: "Phase 1"
    trigger: "100% – 65% HP"
    description: "Bộ chiêu thức cơ bản và telegraph 0.8s."
  - name: "Phase 2"
    trigger: "< 65% HP"
    description: "Kháng sát thương 2.5s + đẩy lùi, mở khóa Ultimate ở mốc < 45% HP."
attacks:
  - name: "WitchHexPotion"
    id: "WitchHexPotion"
    type: "Kỹ năng 1"
    damage: 13
    radius: 12
    cooldown: 6.5
    description: "Bán kính tác động 12 block · telegraph chuẩn Datapack Boss Engine."
  - name: "WitchCovenRitual"
    id: "WitchCovenRitual"
    type: "Kỹ năng 2"
    damage: 15
    radius: 10
    cooldown: 11.0
    description: "Bán kính tác động 10 block · telegraph chuẩn Datapack Boss Engine."
lootTable:
  - itemId: "trophy-witch-sister"
    label: "Bùa Nguyền Tam Tỷ Phù Thủy"
    count: "1"
    chance: "100%"
    note: "Cúp Boss (dùng rèn / trưng bày)."
    icon: "/assets/icons/trophy/witch_sister.png"
  - itemId: "item-witch-coven-loki-staff"
    label: "Quyền Trượng Tam Tỷ Phù Thủy"
    count: "1"
    chance: "25%"
    note: "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép)."
    icon: "/assets/weapons/witch_coven_loki_staff.png"
  - itemId: "eye-witch-eye"
    label: "Mắt Phù Thủy"
    count: "1"
    icon: "/assets/icons/eyes/witch_eye.png"
    note: "Mắt Ender 3D thuộc tiến trình 12/16 mở cổng The End."
gallery:
  - src: "/assets/media/arenas-v4/witch-sister.webp"
    caption: "Ba am quanh sân nghi lễ · V4 trên thế giới phẳng"
    alt: "Witch Sisters (Kaidaia, Malificaia, Sylvanaia) — Ba am quanh sân nghi lễ"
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
  - "item-witch-coven-loki-staff"
  - "eye-witch-eye"
  - "recipe-summon-witch-sister"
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
**Witch Sisters (Kaidaia, Malificaia, Sylvanaia)** là Boss **MINI_BOSS (Tier 2)** trong hệ thống **20 Boss Encounter (22 rig 3D `item_display`)** của Trip Monogatari. Từ bản 2.0.0, toàn bộ Boss chạy thuần **Datapack Boss Engine (`dp_boss/*` + `BossHitboxBridgeListener`)**, không còn phụ thuộc MythicMobs hay BetterModel.

## Vị Trí & Cách Gặp
Ném (Q) [Chén Độc Tam Tỷ] lên Bàn Tế Triệu Hồi tại Biệt Thự / Vòng Tròn Phù Thủy (DnT / Katter).

## Chiến Thuật Cơ Bản
- Tận dụng **cửa sổ Recovery / Stagger** sau các chiêu lớn hoặc chiêu Ultimate (sát thương nhận tăng `+15%` đến `+50%`).
- Ngưỡng chuyển phase được kẹp đồng bộ qua `BossMechanicsListener` (Phase 2 `<65%`, mở khóa Ultimate `<45%`, Enrage `<35%`).
- Để nhận loot tổ đội, cần đạt ít nhất **10% tổng điểm đóng góp** và **≥ 25.0 điểm** (sát thương, hồi máu hoặc chặn đòn).
