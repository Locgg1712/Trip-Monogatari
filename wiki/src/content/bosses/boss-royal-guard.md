---
id: "boss-royal-guard"
title: "Royal Guard"
slug: "bosses/royal-guard"
type: "boss"
description: "MINI_BOSS (Tier 2) (320 HP cơ bản) — tự thức tỉnh canh giữ công trình: Dinh Thự Illager Manor / Woodland Mansion / Doanh Trại (1 Boss / công trình)."
summary: "MINI_BOSS (Tier 2)"
category:
  - "entities"
  - "bosses"
  - "combat"
tags:
  - "boss"
  - "mini_boss"
origin: "trip-monogatari"
aliases:
  - "royal_guard"
  - "TRIP_BOSS_ROYAL_GUARD"
  - "Royal Guard"
icon: "/assets/bosses/royal_guard.png"
image: "/assets/bosses/royal_guard.png"
entityId: "trip_monogatari:royal_guard"
modelId: "trip_royal_guard"
bossTier: "MINI_BOSS"
bossTierLabel: "MINI_BOSS (Tier 2)"
tier: "MINI"
health: 320
damage: 10
armor: 10
movementSpeed: 0.28
knockbackResistance: 0.8
fireImmune: false
arena: "Dinh Thự Illager Manor / Woodland Mansion / Doanh Trại"
spawnMode: "STRUCTURE_GUARDIAN"
summonMethod: "Tự thức tỉnh canh giữ công trình: Dinh Thự Illager Manor / Woodland Mansion / Doanh Trại (1 Boss / công trình)."
trophy: "Mảnh Khiên Cận Vệ Hoàng Gia"
signatureWeaponId: "item-royal-guard-tyr-shield"
v3Signature: "Khiên Chính Diện: Đánh từ trước mặt (±60°) bị chặn 80% sát thương — vòng ra sau lưng hoặc dụ GuardShieldSpin360 để đánh xuyên trong 1.5s (×1.30 DMG)."
phases:
  - name: "Phase 1"
    trigger: "100% – 65% HP"
    description: "Bộ chiêu thức cơ bản và telegraph 0.8s."
  - name: "Phase 2"
    trigger: "< 65% HP"
    description: "Kháng sát thương 2.5s + đẩy lùi, mở khóa Ultimate ở mốc < 45% HP."
attacks:
  - name: "GuardSpearThrust"
    id: "GuardSpearThrust"
    type: "Kỹ năng 1"
    damage: 13
    radius: 5
    cooldown: 6.5
    description: "Tay phải rút thương dài về sau lấy đà rồi đâm thẳng thành đường hẹp về phía mục tiêu đã khóa. Trọng tâm dồn hết vào mũi thương trong 0.8 giây báo chiêu."
    counter: "Bước chéo sang sườn trái hoặc phải ngay khi Royal Guard kéo thương ra sau thay vì lùi thẳng."
  - name: "GuardPhalanxWall"
    id: "GuardPhalanxWall"
    type: "Kỹ năng 2"
    damage: 10
    radius: 5
    cooldown: 11.0
    description: "Royal Guard dựng khiên lớn bằng tay trái, hạ thấp vai rồi húc khiên tiến 4 bước liên tiếp gây đẩy lùi mạnh. Sau nhịp húc cuối, khiên hạ xuống để hồi thế."
    counter: "Không đứng trực diện hoặc áp sát tường; vòng ra sau lưng trong lúc húc rồi đánh mạnh ngay khi khiên hạ xuống."
lootTable:
  - itemId: "trophy-royal-guard"
    label: "Mảnh Khiên Cận Vệ Hoàng Gia"
    count: "1"
    chance: "100%"
    note: "Cúp Boss (dùng rèn / trưng bày)."
    icon: "/assets/icons/trophy/royal_guard.png"
  - itemId: "item-royal-guard-tyr-shield"
    label: "Đại Khiên Hoàng Gia Tyr"
    count: "1"
    chance: "25%"
    note: "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép)."
    icon: "/assets/weapons/royal_guard_tyr_shield.png"
gallery:
  - src: "/assets/media/arenas-v4/royal-guard.webp"
    caption: "Tường thành và cờ lam · V4 trên thế giới phẳng"
    alt: "Royal Guard — Tường thành và cờ lam"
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
  - "item-royal-guard-tyr-shield"
sources:
  - title: "Dữ liệu trong game Trip Monogatari 26.3"
    type: "in-game"
    accessedAt: "2026-12-24"
updatedAt: "2026-12-24"
---

## Tổng Quan
**Royal Guard** là Boss **MINI_BOSS (Tier 2)** thuộc hệ thống **20 trận Boss (22 mô hình 3D)** của Trip Monogatari. Toàn bộ đòn đánh đều có tín hiệu cảnh báo rõ ràng (kỹ năng thường báo trước khoảng **0.8 giây**, tuyệt kỹ báo trước khoảng **1.4 giây**), sau mỗi tuyệt kỹ Boss sẽ có khoảng **3 giây nghỉ** để người chơi phản công.

## Vị Trí & Cách Gặp
Tự thức tỉnh canh giữ công trình: Dinh Thự Illager Manor / Woodland Mansion / Doanh Trại (1 Boss / công trình).

Tự thức tỉnh canh giữ Dinh Thự Illager Manor, Woodland Mansion hoặc Doanh Trại (1 Boss mỗi công trình). Hành lang hẹp rất bất lợi trước cú húc khiên — hãy dẫn Boss ra sảnh rộng hoặc sân ngoài.

## Diễn Biến Theo Giai Đoạn & Mẹo Chiến Đấu
- **Đổi mục tiêu thông minh (tổ đội):** Khi đánh nhiều người, Boss ưu tiên xoay sang mục tiêu khác còn trong tầm sau mỗi lượt chiêu — hãy luân phiên hút sự chú ý và giữ đội hình hợp lý.
- **Nhịp Phase:** Boss chuyển giai đoạn rõ rệt theo mốc máu (**Phase 2 < 65% HP**, mở khóa **Tuyệt Kỹ < 45% HP**, **Cuồng Nộ < 35% HP**).
- **Kinh nghiệm thực chiến:** Royal Guard phòng thủ vững ở phía trước bằng khiên Phalanx nhưng khá chậm khi đổi hướng. Dưới 65% máu Boss ra đòn dồn dập hơn, hãy kiên nhẫn đợi hết 4 bước húc mới áp sát.

## Trang Bị & Chuẩn Bị Khuyên Dùng
- Rìu hoặc vũ khí xuyên giáp rất hữu dụng khi đánh vào cửa sổ hở sườn. Mang theo giáp bảo hộ ổn định và khiên để đỡ nhát đâm bất ngờ.
- Để nhận phần thưởng tổ đội, mỗi thành viên cần đạt ít nhất **10% tổng điểm đóng góp** và tối thiểu **25 điểm** (tính cả sát thương, hồi máu và chặn đòn).
- Chú ý **cửa sổ hồi thế (Recovery)** sau các chiêu lớn — đây là lúc lý tưởng để dồn sát thương tối đa!
