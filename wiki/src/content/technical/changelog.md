---
id: "technical-changelog"
title: "Lịch Sử Phiên Bản (Changelog)"
slug: "technical/changelog"
type: "guide"
description: "Nhật ký thay đổi chính thức của dự án Trip Monogatari và hệ thống Wiki."
category:
  - "technical"
tags:
  - "changelog"
  - "versioning"
origin: "trip-monogatari"
gameVersions:
  - "26.3"
projectVersions:
  - "2.0.0"
status: "published"
verification: "implemented"
related:
  - "mechanic-datapack-first"
  - "mechanic-whq-v2"
  - "mechanic-four-elements"
  - "mechanic-mod-waves"
sources:
  - title: "STATUS.md — Single Source of Truth (Trip Monogatari)"
    type: "source-code"
    accessedAt: "2026-12-19"
updatedAt: "2026-12-19"
---

## v2.0.0 — 2026-12-19
- **Kiến trúc Wiki Mới:** Chuyển đổi hoàn toàn sang **Astro + TypeScript + Content Collections (Zod) + MDX + Pagefind** (static-first, light/dark mode, tìm kiếm toàn văn, liên kết hai chiều, kiểm tra link & asset tự động).
- **Gỡ bỏ hoàn toàn** hệ thống **8 Tộc & 9 Nguyên Tố** cũ (`function/character/*`, `dialog/{character,race_select,element_awaken}.json`, `tm_char`/`tm_skill`/`tm.race_id`) — thay thế bằng **Tứ Nguyên Tố V3.0 (Linh Giới)** & **5 Chức Nghiệp**.
- **Vẽ lại 13 icon 16×16 chuẩn Vanilla Minecraft Jappa-style bằng Nano Banana:** 3 Totem bảo hộ (`totem_of_void`, `totem_of_inferno`, `totem_of_gale`), 4 Mũi tên đặc biệt (`frost`, `lightning`, `blaze`, `piercing`), và 6 Vật phẩm triệu hồi Boss (`abyssal_pearl_summon`, `amber_curiosity_summon`, `coven_chalice_summon`, `hemolymph_sac`, `mysterious_worm`, `nuclear_core_summon`).
- **Wiki Astro 5:** Khôi phục giao diện **Dark Fantasy Wiki.gg (viền đỏ rượu vang & vàng đồng cổ, chế độ tối mặc định + Light Parchment)** và đồng bộ ảnh render 3D thật cho 8 Linh Thể/Hộ Vệ, 8 Wildlife/Ribbits và 6 Ba Lô 3D.
- **Gỡ bỏ vĩnh viễn** `BetterModel 3.8`, `MythicMobs 5.14`, `Oraxen` — 22 Boss rig chạy 100% Datapack Boss Engine (`dp_boss/*` + `BossHitboxBridgeListener`).
- **Four Elements V3.0:** 8 heroic rigs, 20 giai đoạn thử thách A–E, 32 dialogs, Zero-Shader Bitmap Font Skill HUD.
- **WHQ Equipment V2:** 3 bộ giáp đồng nhất `20/12/40% KB`, 11 vũ khí/công cụ V2, Bàn Tế Rèn 3D giữ 100% Phù Phép.
- **Mod Recreation Wave 1 & Wave 2:** Archer's Paradox, Better Tridents, More Totems, XP Tome, Biome Variants, Nature's Compass, Traveler's Titles, Scuba Gear & Deeper Oceans.
- **Quirky Wildlife & Ribbits (Option B):** Raccoon, Seagull, Crow & 5 nghề Ếch Ribbits kèm Làng Ếch worldgen `ribbit_swamp_village.nbt`.
