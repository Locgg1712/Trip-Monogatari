---
id: "mechanic-four-elements"
title: "Tứ Nguyên Tố V3.0 & Linh Giới"
slug: "mechanics/four-elements"
type: "mechanic"
description: "Hệ thống 4 Nguyên Tố (Hỏa, Thủy, Phong, Thổ) với 8 heroic multi-part rigs, 20 giai đoạn thử thách (A–E), 32 dialog phân nhánh và Zero-Shader Skill HUD."
category:
  - "mechanics"
tags:
  - "mechanic"
  - "datapack"
origin: "trip-monogatari"
icon: "/assets/icons/spirit/spirit_soul_flame.png"
pixelArt: true
systemOwner: "datapack"
keyStats:
  - label: "Thử thách"
    value: "4×5 = 20 giai đoạn (A–E)"
  - label: "Dialogs"
    value: "32 phân nhánh"
  - label: "Skill HUD"
    value: "45 glyph bitmap Zero-Shader"
commands:
  - command: "/trigger tm_spirit"
    description: "Mở Nhật Ký Linh Giới (Spirit Realm)."
  - command: "/trigger tm_skill_cfg"
    description: "Mở Bảng Chỉnh Kỹ Năng (3 chế độ Cast + 3 kiểu HUD)."
gameVersions:
  - "26.3"
projectVersions:
  - "2.0.0"
status: "published"
verification: "implemented"
related:
  - "biome-spirit-realm"
  - "mob-spirit-eternal-flame"
  - "mob-spirit-ignis-warden"
  - "mob-spirit-nymara"
  - "mob-spirit-tideborn-warden"
  - "mob-spirit-zephyra"
  - "mob-spirit-gale-sentinel"
  - "mob-spirit-terrava"
  - "mob-spirit-rootwarden"
sources:
  - title: "STATUS.md — Single Source of Truth (Trip Monogatari)"
    type: "source-code"
    accessedAt: "2026-12-19"
  - title: "Trip Monogatari Datapack & Resource Pack (Paper 26.3)"
    type: "source-code"
    accessedAt: "2026-12-19"
updatedAt: "2026-12-19"
---

## 4 Cặp Linh Thể & Hộ Vệ
| Nguyên Tố | Linh Thể (0 combat) | Hộ Vệ (Trial) | Thánh Địa | Spirit Soul |
|---|---|---|---|---|
| **Hỏa (Fire)** | Eternal Flame | Ignis Warden | Verdant Ember Sanctum | Spirit Soul: Flame |
| **Thủy (Water)** | Nymara | Tideborn Warden | Moonwell Sanctuary | Spirit Soul: Tide |
| **Phong (Air)** | Zephyra | Gale Sentinel | Skyborne Monastery | Spirit Soul: Gale |
| **Thổ (Earth)** | Terrava | Rootwarden | Rootbound Citadel | Spirit Soul: Stone |

## 4 Sự Kiện Thiên Văn
- `Solar Eclipse` · `Full Moon` · `Lunar Eclipse` · `Sozin's Comet`

## Bảo Vệ Spirit Soul (SQLite v5)
`SpiritProfileManager` thực hiện gắn kết nguyên tử (DB transaction trước, trừ vật phẩm sau), giữ khi chết tương thích `GravesX`, chặn vứt/cháy/trade villager.
