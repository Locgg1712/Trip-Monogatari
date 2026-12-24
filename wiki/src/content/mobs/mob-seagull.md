---
id: "mob-seagull"
title: "Mòng Biển (Seagull)"
slug: "mobs/seagull"
type: "mob"
description: "Chim biển vui nhộn sống dọc bãi cát và đại dương: thích sà xuống giật đồ ăn thường trên tay nhưng có thể hối lộ bằng Cá để nhận quà biển."
category:
  - "entities"
  - "mobs"
tags:
  - "mob"
  - "neutral"
  - "wildlife"
origin: "trip-monogatari"
icon: "/assets/wildlife/seagull.png"
image: "/assets/wildlife/seagull.png"
pixelArt: false
entityId: "trip_monogatari:seagull"
hostility: "neutral"
spawnLocations:
  - "Beach / Ocean / Shore / River"
taming: "Hối lộ bằng Cá (miễn bị cướp 120s + quà biển)"
abilities:
  - "Có thể sà xuống lấy 1 món đồ ăn thường bạn đang cầm trên tay (mỗi người được miễn lại trong 30 giây sau khi bị trộm)."
  - "Tự động tránh xa các trận đánh Boss (ngoài bán kính 48 block) để không làm phiền."
  - "Không bao giờ lấy vật phẩm đặc biệt hoặc Táo Vàng."
gameVersions:
  - "26.3"
projectVersions:
  - "2.0.0"
status: "published"
verification: "implemented"
related:
  - "mechanic-fishing-v2-sol"
sources:
  - title: "Dữ liệu trong game Trip Monogatari 26.3"
    type: "in-game"
    accessedAt: "2026-12-24"
updatedAt: "2026-12-24"
---

## Hành Vi Ven Biển
- **Nơi sinh sống:** Bãi biển, Bờ sông và vùng Đại dương.
- **Đứng gần bãi biển đừng cầm bánh mì lâu!** Mòng biển có thể sà xuống lấy **1 đồ ăn vanilla thường** trên tay bạn (tuy nhiên **không bao giờ lấy Táo Vàng hay vật phẩm đặc biệt**).
- **Hối lộ thông minh:** Đưa **Cá** cho mòng biển để được **miễn bị cướp trong 120 giây** và nhận lại một món **quà biển** nhỏ.
- Khi có Boss đang giao tranh gần đó (trong **48 block**), mòng biển sẽ tự động bay tránh để không cản trở trận đấu.
