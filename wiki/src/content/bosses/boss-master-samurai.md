---
id: "boss-master-samurai"
title: "Shogun — Thánh Kiếm"
slug: "bosses/master-samurai"
type: "boss"
description: "RAID_BOSS (Tier 3) (1,150 HP cơ bản) — tự thức tỉnh canh giữ công trình: Đền Thánh Tích / Đền Chiến Đấu T6 / Tháp Phương Đông (1 Boss / công trình)."
summary: "RAID_BOSS (Tier 3)"
category:
  - "entities"
  - "bosses"
  - "combat"
tags:
  - "boss"
  - "raid_boss"
origin: "trip-monogatari"
aliases:
  - "master_samurai"
  - "TRIP_BOSS_SHOGUN"
  - "Shogun"
icon: "/assets/bosses/master_samurai.png"
image: "/assets/bosses/master_samurai.png"
entityId: "trip_monogatari:master_samurai"
modelId: "trip_master_samurai"
bossTier: "RAID_BOSS"
bossTierLabel: "RAID_BOSS (Tier 3)"
tier: "RAID"
health: 1150
damage: 16
armor: 12
movementSpeed: 0.35
knockbackResistance: 0.8
fireImmune: false
arena: "Đền Thánh Tích / Đền Chiến Đấu T6 / Tháp Phương Đông"
spawnMode: "STRUCTURE_GUARDIAN"
summonMethod: "Tự thức tỉnh canh giữ công trình: Đền Thánh Tích / Đền Chiến Đấu T6 / Tháp Phương Đông (1 Boss / công trình)."
trophy: "Ấn Tín Tướng Quân Shogun"
eyeDropId: "eye-magical-eye"
signatureWeaponId: "item-shogun-muramasa"
v3Signature: "Thế Thủ Shogun: Đánh chính diện trong ShogunParryCounter (1.2s) bị phản 6 DMG — đánh lén sau lưng phá thế 2.0s ×1.40! Crimson Storm (40s CD) mở 3.0s ×1.25 Recovery."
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
  - name: "ShogunIaidoDash"
    id: "ShogunIaidoDash"
    type: "Kỹ năng 1"
    damage: 20
    radius: 6
    cooldown: 7.0
    description: "Shogun rút kiếm từ hông rồi **lướt Cư Hợp đi 6 block**, gây **20 sát thương** dọc đường lướt (hồi chiêu 7.5 giây)."
    counter: "Quan sát động tác tra/rút kiếm bên hông để né ngang trước đường chém 6 block."
  - name: "ShogunParryCounter"
    id: "ShogunParryCounter"
    type: "Kỹ năng 2"
    damage: 18
    radius: 5
    cooldown: 11.0
    description: "Shogun khóa tay đỡ kiếm trước ngực trong thế phòng thủ. Đánh chính diện trong phạm vi **5 block** sẽ kích hoạt **phản đòn 18 sát thương** một lần (hồi chiêu 11 giây)."
    counter: "Ngừng tấn công chính diện khi kiếm dựng trước ngực; đợi thế đỡ kết thúc hoặc vòng ra sau để không ăn phản đòn 18 sát thương."
  - name: "ShogunCrimsonStorm"
    id: "ShogunCrimsonStorm"
    type: "Tuyệt kỹ (<45% HP)"
    damage: 28
    radius: 11
    cooldown: 23.0
    description: "Tuyệt kỹ mở dưới 45% máu (hồi chiêu 24 giây): Shogun điều khiển **6 thanh kiếm bay 11 block** theo 3 cặp rồi lao chém xuyên tâm (mỗi người chơi chịu tối đa **28 sát thương** cho toàn chiêu). Nghỉ 3 giây sau chiêu."
    counter: "Chạy vào **1 trong 2 hành lang né** giữa các cặp kiếm bay và tránh trục chém xuyên tâm cuối cùng; dồn sát thương trong 3 giây hồi thế."
lootTable:
  - itemId: "trophy-master-samurai"
    label: "Ấn Tín Tướng Quân Shogun"
    count: "1"
    chance: "100%"
    note: "Cúp Boss (dùng rèn / trưng bày)."
    icon: "/assets/icons/trophy/master_samurai.png"
  - itemId: "item-shogun-muramasa"
    label: "Yêu Đao Muramasa"
    count: "1"
    chance: "25%"
    note: "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép)."
    icon: "/assets/weapons/shogun_muramasa.png"
  - itemId: "eye-magical-eye"
    label: "Mắt Huyền Thuật"
    count: "1"
    icon: "/assets/icons/eyes/magical_eye.png"
    note: "Mắt Ender 3D thuộc tiến trình 12/16 mở cổng The End."
gallery:
  - src: "/assets/media/arenas-v4/master-samurai.webp"
    caption: "Cổng torii và hai cây anh đào · V4 trên thế giới phẳng"
    alt: "Shogun — Thánh Kiếm — Cổng torii và hai cây anh đào"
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
  - "item-shogun-muramasa"
  - "eye-magical-eye"
sources:
  - title: "Dữ liệu trong game Trip Monogatari 26.3"
    type: "in-game"
    accessedAt: "2026-12-24"
updatedAt: "2026-12-24"
---

## Tổng Quan
**Shogun — Thánh Kiếm** là Boss **RAID_BOSS (Tier 3)** thuộc hệ thống **20 trận Boss (22 mô hình 3D)** của Trip Monogatari. Toàn bộ đòn đánh đều có tín hiệu cảnh báo rõ ràng (kỹ năng thường báo trước khoảng **0.8 giây**, tuyệt kỹ báo trước khoảng **1.4 giây**), sau mỗi tuyệt kỹ Boss sẽ có khoảng **3 giây nghỉ** để người chơi phản công.

## Vị Trí & Cách Gặp
Tự thức tỉnh canh giữ công trình: Đền Thánh Tích / Đền Chiến Đấu T6 / Tháp Phương Đông (1 Boss / công trình).

Sân đấu rộng thoáng giúp bạn đọc rõ 3 cặp kiếm bay và 2 hành lang né của **Huyết Phong Bão Kiếm**.

## Diễn Biến Theo Giai Đoạn & Mẹo Chiến Đấu
- **Đổi mục tiêu thông minh (tổ đội):** Khi đánh nhiều người, Boss ưu tiên xoay sang mục tiêu khác còn trong tầm sau mỗi lượt chiêu — hãy luân phiên hút sự chú ý và giữ đội hình hợp lý.
- **Nhịp Phase:** Boss chuyển giai đoạn rõ rệt theo mốc máu (**Phase 2 < 65% HP**, mở khóa **Tuyệt Kỹ < 45% HP**, **Cuồng Nộ < 35% HP**).
- **Kinh nghiệm thực chiến:** Mỗi chiêu của Shogun đều có hồi riêng rõ ràng (Lướt 7.5s · Phản Đòn 11s · Bão Kiếm 24s). Ngoài 3 tuyệt kỹ, Shogun vẫn có chuỗi chém cơ bản — hãy giữ kỷ luật không đánh vào thế đỡ!

## Trang Bị & Chuẩn Bị Khuyên Dùng
- Khiên chắc chắn, táo vàng/thuốc hồi máu nhanh và giáp bảo vệ vật lý cao. Chú ý kiểm tra thanh máu luôn trên 28 HP trước mốc tuyệt kỹ <45%.
- Để nhận phần thưởng tổ đội, mỗi thành viên cần đạt ít nhất **10% tổng điểm đóng góp** và tối thiểu **25 điểm** (tính cả sát thương, hồi máu và chặn đòn).
- Chú ý **cửa sổ hồi thế (Recovery)** sau các chiêu lớn — đây là lúc lý tưởng để dồn sát thương tối đa!
