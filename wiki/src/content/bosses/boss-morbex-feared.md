---
id: "boss-morbex-feared"
title: "Morbex the Feared One"
slug: "bosses/morbex-feared"
type: "boss"
description: "DUNGEON_BOSS (Tier 3) (820 HP cơ bản) — tự thức tỉnh canh giữ công trình: Tháp Pháp Sư (Katter / Structory / Terralith) / Pale Residence (1 Boss / công trình)."
summary: "DUNGEON_BOSS (Tier 3)"
category:
  - "entities"
  - "bosses"
  - "combat"
tags:
  - "boss"
  - "dungeon_boss"
origin: "trip-monogatari"
aliases:
  - "morbex_feared"
  - "TRIP_BOSS_MORBEX"
  - "Morbex the Feared One"
icon: "/assets/bosses/morbex_feared.png"
image: "/assets/bosses/morbex_feared.png"
entityId: "trip_monogatari:morbex_feared"
modelId: "trip_morbex_feared"
bossTier: "DUNGEON_BOSS"
bossTierLabel: "DUNGEON_BOSS (Tier 3)"
tier: "DUNGEON"
health: 820
damage: 15
armor: 10
movementSpeed: 0.32
knockbackResistance: 0.8
fireImmune: true
arena: "Tháp Pháp Sư (Katter / Structory / Terralith) / Pale Residence"
spawnMode: "STRUCTURE_GUARDIAN"
summonMethod: "Tự thức tỉnh canh giữ công trình: Tháp Pháp Sư (Katter / Structory / Terralith) / Pale Residence (1 Boss / công trình)."
trophy: "Cổ Thư Hắc Ám Morbex"
eyeDropId: "eye-undead-eye"
signatureWeaponId: "item-morbex-magi-scythe"
v3Signature: "3 Quả Cầu Linh Hồn: Mỗi Orb còn sống giảm 18% sát thương (tối đa -54%). Đạn quạt 3 tia (ho=-15/0/+15) + Soul Harvest mở 3.0s ×1.25 Recovery."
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
  - name: "MorbexDreadBarrage"
    id: "MorbexDreadBarrage"
    type: "Kỹ năng 1"
    damage: 18
    radius: 14
    cooldown: 7.5
    description: "Bán kính tác động 14 block · có tín hiệu báo chiêu rõ ràng trước khi đánh."
  - name: "MorbexVoidRitual"
    id: "MorbexVoidRitual"
    type: "Kỹ năng 2"
    damage: 20
    radius: 9
    cooldown: 11.5
    description: "Bán kính tác động 9 block · có tín hiệu báo chiêu rõ ràng trước khi đánh."
  - name: "MorbexSoulHarvest"
    id: "MorbexSoulHarvest"
    type: "Tuyệt kỹ (<45% HP)"
    damage: 26
    radius: 13
    cooldown: 23.0
    description: "Kích hoạt khi HP giảm dưới ngưỡng 45% (Phase 2→3)."
lootTable:
  - itemId: "trophy-morbex-feared"
    label: "Cổ Thư Hắc Ám Morbex"
    count: "1"
    chance: "100%"
    note: "Cúp Boss (dùng rèn / trưng bày)."
    icon: "/assets/icons/trophy/morbex_feared.png"
  - itemId: "item-morbex-magi-scythe"
    label: "Ấn Ký Gặt Hồn Morbex"
    count: "1"
    chance: "25%"
    note: "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép)."
    icon: "/assets/weapons/morbex_magi_scythe.png"
  - itemId: "eye-undead-eye"
    label: "Mắt Bất Tử"
    count: "1"
    icon: "/assets/icons/eyes/undead_eye.png"
    note: "Mắt Ender 3D thuộc tiến trình 12/16 mở cổng The End."
gallery:
  - src: "/assets/media/arenas-v4/morbex-feared.webp"
    caption: "Tháp đá đen bên cây sồi nhợt · V4 trên thế giới phẳng"
    alt: "Morbex the Feared One — Tháp đá đen bên cây sồi nhợt"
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
  - "item-morbex-magi-scythe"
  - "eye-undead-eye"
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
**Morbex the Feared One** là Boss **DUNGEON_BOSS (Tier 3)** trong hệ thống **20 trận Boss (22 mô hình 3D)** của Trip Monogatari. Mỗi Boss sở hữu mô hình 3D riêng, hoạt ảnh ra đòn rõ ràng và nhiều vùng nhận sát thương khớp theo kích thước cơ thể.

## Vị Trí & Cách Gặp
Tự thức tỉnh canh giữ công trình: Tháp Pháp Sư (Katter / Structory / Terralith) / Pale Residence (1 Boss / công trình).

## Chiến Thuật Cơ Bản
- Tận dụng **cửa sổ Recovery / Stagger** sau các chiêu lớn hoặc chiêu Ultimate (sát thương nhận tăng `+15%` đến `+50%`).
- Boss chuyển pha rõ ràng theo mốc máu (Phase 2 `<65%`, mở khóa tuyệt kỹ `<45%`, Cuồng Nộ `<35%`) để không bị bỏ qua giai đoạn khi dồn sát thương.
- Để nhận loot tổ đội, cần đạt ít nhất **10% tổng điểm đóng góp** và **≥ 25.0 điểm** (sát thương, hồi máu hoặc chặn đòn).
