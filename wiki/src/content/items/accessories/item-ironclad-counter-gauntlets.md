---
id: "item-ironclad-counter-gauntlets"
title: "Bao Tay Thiết Kỵ"
slug: "items/accessories/ironclad-counter-gauntlets"
type: "item"
description: "Di Vật Curios Tier 2 — Rèn từ Huy Hiệu Thiết Giáp (Mega Knight) trên nền Thỏi Sắt — chuyển từ giáp nặng sang lối chơi chịu đòn & phản công."
summary: "Di Vật Curios · Tier 2"
category:
  - "items"
  - "accessories"
  - "combat"
tags:
  - "boss-reward-v2"
  - "relic"
  - "tier-2"
origin: "trip-monogatari"
aliases:
  - "ironclad_counter_gauntlets"
  - "trip_monogatari:relic/ironclad_counter_gauntlets"
icon: "/assets/weapons/ironclad_counter_gauntlets.png"
itemId: "trip_monogatari:item/weapon/ironclad_counter_gauntlets"
itemCategory: "Di Vật Curios"
rarity: "uncommon"
tier: "2"
curioSlot: "hands"
baseMaterial: "minecraft:iron_ingot"
stackSize: 1
ability:
  name: "Thiết Giáp Tích Chấn → Phản Chấn Thiết Kỵ (10s CD)"
  trigger: "Đeo Curios / Tay Phụ"
  description: "Đeo ở ô HANDS (/trip curios). Nhận đòn hợp lệ từ quái/Boss tích Chấn Lực (tối đa 3 tầng, tồn tại 10s, tối đa 1 tầng/1.5s mỗi kẻ địch). Đủ 3 tầng: đòn cận chiến kế tiếp gây +3.0 Phép mục tiêu chính & sóng phản chấn 3b (+2.0 Phép + đẩy nhẹ tối đa 3 mục tiêu phụ, không choáng/ngắt phase Boss, hồi chiêu 10s)."
flavor: "❝ Chịu ba đòn thép, trả một nhịp chấn động. ❞"
obtaining:
  - method: "Rơi trực tiếp từ Boss"
    description: "Hạ Mega Knight"
    sourceId: "boss-mega-knight"
    chance: "25%"
  - method: "Bàn Tế Rèn 3D"
    description: "Rèn đảm bảo 100% (giữ nguyên Phù Phép)."
    chance: "100%"
gameVersions:
  - "26.3"
projectVersions:
  - "2.0.0"
status: "published"
verification: "implemented"
related:
  - "mechanic-boss-v3"
  - "block-forge-altar"
  - "guide-boss-combat-tier"
  - "boss-mega-knight"
  - "mechanic-curios-6-slots"
sources:
  - title: "tools/build_step5_weapons_artifacts.py"
    type: "source-code"
    accessedAt: "2026-12-19"
  - title: "STATUS.md — Single Source of Truth (Trip Monogatari)"
    type: "source-code"
    accessedAt: "2026-12-19"
updatedAt: "2026-12-19"
---

## Tổng Quan
**Bao Tay Thiết Kỵ** thuộc bộ **24 Phần Thưởng Boss V2** của Trip Monogatari (Găng Phản Công (HANDS · 10s CD)). Trang bị có thể nâng tối đa **Rank III** tại Bàn Tế Rèn 3D (`+4% DMG`/cấp).

## Lưu Ý Cân Bằng
- Không xung đột ô Curios: **Bao Tay Thiết Kỵ** là Di Vật gắn ô `HANDS`, còn **Găng Tay Huyết Tương Mosco** là Vũ Khí cầm tay chính.
- Xem bảng so sánh đầy đủ cùng trang bị Stellarity & Incendium tại [Hướng Dẫn Chiến Đấu & Tier List](/Trip-Monogatari/wiki/guides/boss-combat-va-tier-list/).
