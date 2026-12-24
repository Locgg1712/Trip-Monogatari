---
id: "mechanic-boss-v3"
title: "Cơ Chế Boss V3, Scaling V1 & Đóng Góp"
slug: "mechanics/boss-v3"
type: "mechanic"
description: "Toàn bộ 20 trận Boss (22 mô hình 3D) đều có báo chiêu rõ ràng, ngưỡng chuyển pha, cửa sổ phản công, scaling tổ đội và cơ chế chống farm 24h."
category:
  - "mechanics"
tags:
  - "mechanic"
  - "boss"
origin: "trip-monogatari"
icon: "/assets/bosses/luxtructosaurus.png"
pixelArt: false
systemOwner: "hybrid"
keyStats:
  - label: "Ngưỡng Phase"
    value: "65% / 45% / 35% HP"
  - label: "Đóng góp tối thiểu"
    value: "≥10% & ≥25đ"
  - label: "World Boss Solo"
    value: "×0.75 HP · ×0.85 DMG"
commands:
  - command: "/tmtest"
    role: "QA / Admin"
    description: "Dịch tới Đền thật, spawn nhanh, xem VFX và dọn dẹp Boss."
gameVersions:
  - "26.3"
projectVersions:
  - "2.0.0"
status: "published"
verification: "implemented"
related:
  - "guide-boss-combat-tier"
  - "boss-luxtructosaurus"
  - "boss-tremorzilla"
sources:
  - title: "STATUS.md — Single Source of Truth (Trip Monogatari)"
    type: "source-code"
    accessedAt: "2026-12-19"
  - title: "Trip Monogatari Datapack & Resource Pack (Paper 26.3)"
    type: "source-code"
    accessedAt: "2026-12-19"
updatedAt: "2026-12-24"
---

## Chuyển Pha & Cửa Sổ Phản Công
- **Ngưỡng chuyển pha:** Phase 2 ở **`<65%` HP** (kháng sát thương tạm thời `2.5s` + đẩy lùi), mở khóa tuyệt kỹ Ultimate ở **`<45%` HP**, Phase 3 Cuồng Nộ ở **`<35%` HP** *(riêng Mini-Boss dùng mốc `50%`)*.
- **Thời gian báo chiêu:** Chiêu thường báo trước khoảng `0.8s` (16 tick); tuyệt kỹ báo `1.4s` (28 tick) kèm vùng cảnh báo rõ ràng trước khi gây sát thương.
- **Cửa sổ phản công:** Sau mỗi chiêu lớn hoặc tuyệt kỹ, Boss sẽ nghỉ ngắn để bạn phản công (`+15%` đến `+50%` sát thương nhận vào tùy Boss).
- **Chặn thưởng giả:** Chỉ khi người chơi **Survival** trực tiếp kết liễu Boss thì mới phát phần thưởng và EXP (mỗi Boss chỉ trả thưởng 1 lần; Boss tự biến mất hoặc rơi địa hình sẽ không phát đồ).
- **Hồi sinh sân đấu:** Sau khi hạ Boss ở sân thủ hộ V4, sân sẽ tự mở lại sau khi hết thời gian chờ (`6.000 tick` = 5 phút khi khu vực đang được tải).

## Scaling Máu & Sát Thương Tổ Đội
`HP cuối = HP cơ bản × (1 + a × (min(N, 10) − 1)^b)` *(tính theo số người tham gia cao nhất, tối đa 10 người)*:
- **Mini-Boss:** `a=0.35, b=0.70`, sát thương `+6%`/người (trần `+36%`)
- **Dungeon Boss:** `a=0.50, b=0.72`, sát thương `+8%`/người (trần `+48%`)
- **Raid Boss:** `a=0.55, b=0.72`, sát thương `+8%`/người (trần `+48%`)
- **World Boss:** `a=0.65, b=0.75`, sát thương `+8%`/người (trần `+48%`; **đi solo 1 người**: giảm còn **`×0.75` HP** và **`×0.85` DMG**)

## Tính Điểm Đóng Góp Tổ Đội
Mỗi thành viên cần đạt **ít nhất `10%` tổng điểm** và **`≥ 25.0` điểm** để đủ điều kiện nhận thưởng:
- **Sát thương gây ra:** hệ số `1.0`
- **Hồi máu cho đồng đội:** hệ số `0.65` (chỉ tính máu thiếu thật, giới hạn `35%` HP cơ bản của Boss)
- **Chặn đòn / hấp thụ sát thương:** hệ số `0.55` (giới hạn `30%` HP cơ bản của Boss)

## Giới Hạn Chống Farm 24 Giờ
- **Lần 1–2 trong ngày:** nhận `100%` thưởng
- **Lần 3–4:** giảm `50%` EXP đóng góp
- **Lần 5 trở đi:** giảm `50%` tỉ lệ Trophy & `75%` EXP đóng góp
