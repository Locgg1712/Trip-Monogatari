---
id: "boss-farseer"
title: "Farseer"
slug: "bosses/farseer"
type: "boss"
description: "MINI_BOSS (Tier 3) (420 HP cơ bản) — tự thức tỉnh canh giữ công trình: Hải Đăng The End / Tháp End / Nhà Nguyện Ánh Sáng (1 Boss / công trình)."
summary: "MINI_BOSS (Tier 3)"
category:
  - "entities"
  - "bosses"
  - "combat"
tags:
  - "boss"
  - "mini_boss"
origin: "trip-monogatari"
aliases:
  - "farseer"
  - "TRIP_BOSS_FARSEER"
  - "Farseer"
icon: "/assets/bosses/farseer.png"
image: "/assets/bosses/farseer.png"
entityId: "trip_monogatari:farseer"
modelId: "trip_farseer"
bossTier: "MINI_BOSS"
bossTierLabel: "MINI_BOSS (Tier 3)"
tier: "MINI"
health: 420
damage: 12
armor: 8
movementSpeed: 0.34
knockbackResistance: 0.7
fireImmune: true
arena: "Hải Đăng The End / Tháp End / Nhà Nguyện Ánh Sáng"
spawnMode: "STRUCTURE_GUARDIAN"
summonMethod: "Tự thức tỉnh canh giữ công trình: Hải Đăng The End / Tháp End / Nhà Nguyện Ánh Sáng (1 Boss / công trình)."
trophy: "Nhãn Cầu Tiên Tri"
eyeDropId: "eye-cryptic-eye"
signatureWeaponId: "item-farseer-watcher-claymore"
v3Signature: "Ảo Ảnh Tiên Tri: <60% HP triệu hồi 2 Ảo Ảnh Farseer (18 HP); FarseerMindShatter mở 1.2s ×1.20 Recovery."
phases:
  - name: "Phase 1"
    trigger: "100% – 65% HP"
    description: "Bộ chiêu thức cơ bản và telegraph 0.8s."
  - name: "Phase 2"
    trigger: "< 65% HP"
    description: "Kháng sát thương 2.5s + đẩy lùi, mở khóa Ultimate ở mốc < 45% HP."
attacks:
  - name: "FarseerPsychicBeam"
    id: "FarseerPsychicBeam"
    type: "Kỹ năng 1"
    damage: 16
    radius: 14
    cooldown: 7.0
    description: "Con mắt giữa có đồng tử dọc khóa mục tiêu, hai vành xoay ngược chiều để tụ lực rồi phóng tia tâm linh thẳng kèm độ giật rõ rệt."
    counter: "Nấp sau trụ/tường che khuất hoặc di chuyển vuông góc ngay trước khi tia phát ra sau thời gian tụ lực."
  - name: "FarseerMindShatter"
    id: "FarseerMindShatter"
    type: "Kỹ năng 2"
    damage: 15
    radius: 9
    cooldown: 11.0
    description: "Cụm sao quanh Boss rung lắc mạnh rồi phát ra xung tròn lan rộng qua **5 nhịp liên tiếp** từ tâm ra ngoài."
    counter: "Giữ khoảng cách gần rìa đấu trường hoặc đứng sau vật cản và canh nhịp bước giữa các đợt xung lan."
lootTable:
  - itemId: "trophy-farseer"
    label: "Nhãn Cầu Tiên Tri"
    count: "1"
    chance: "100%"
    note: "Cúp Boss (dùng rèn / trưng bày)."
    icon: "/assets/icons/trophy/farseer.png"
  - itemId: "item-farseer-watcher-claymore"
    label: "Nhãn Cầu Tiên Tri Farseer"
    count: "1"
    chance: "25%"
    note: "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép)."
    icon: "/assets/weapons/farseer_watcher_claymore.png"
  - itemId: "eye-cryptic-eye"
    label: "Mắt Cổ Ngữ"
    count: "1"
    icon: "/assets/icons/eyes/cryptic_eye.png"
    note: "Mắt Ender 3D thuộc tiến trình 12/16 mở cổng The End."
gallery:
  - src: "/assets/media/arenas-v4/farseer.webp"
    caption: "Thấu kính tím trên đài quan sát · V4 trên thế giới phẳng"
    alt: "Farseer — Thấu kính tím trên đài quan sát"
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
  - "item-farseer-watcher-claymore"
  - "eye-cryptic-eye"
sources:
  - title: "Dữ liệu trong game Trip Monogatari 26.3"
    type: "in-game"
    accessedAt: "2026-12-24"
updatedAt: "2026-12-24"
---

## Tổng Quan
**Farseer** là Boss **MINI_BOSS (Tier 3)** thuộc hệ thống **20 trận Boss (22 mô hình 3D)** của Trip Monogatari. Toàn bộ đòn đánh đều có tín hiệu cảnh báo rõ ràng (kỹ năng thường báo trước khoảng **0.8 giây**, tuyệt kỹ báo trước khoảng **1.4 giây**), sau mỗi tuyệt kỹ Boss sẽ có khoảng **3 giây nghỉ** để người chơi phản công.

## Vị Trí & Cách Gặp
Tự thức tỉnh canh giữ công trình: Hải Đăng The End / Tháp End / Nhà Nguyện Ánh Sáng (1 Boss / công trình).

Chiến đấu tốt nhất khi biết tận dụng cột trụ hoặc vật chắn địa hình để ngắt đường nhìn tia tâm linh của Farseer.

## Diễn Biến Theo Giai Đoạn & Mẹo Chiến Đấu
- **Đổi mục tiêu thông minh (tổ đội):** Khi đánh nhiều người, Boss ưu tiên xoay sang mục tiêu khác còn trong tầm sau mỗi lượt chiêu — hãy luân phiên hút sự chú ý và giữ đội hình hợp lý.
- **Nhịp Phase:** Boss chuyển giai đoạn rõ rệt theo mốc máu (**Phase 2 < 65% HP**, mở khóa **Tuyệt Kỹ < 45% HP**, **Cuồng Nộ < 35% HP**).
- **Kinh nghiệm thực chiến:** Quan sát đồng tử dọc ở mắt giữa và tốc độ xoay của hai vành bên ngoài để phân biệt nhanh giữa tia thẳng và 5 nhịp xung tròn.

## Trang Bị & Chuẩn Bị Khuyên Dùng
- Ưu tiên cung/nỏ hoặc vũ khí tầm xa kết hợp tốc chạy cao. Phù phép **Kiên Định (Steadfast)** giúp hạn chế bị đẩy lùi khi dính sóng.
- Để nhận phần thưởng tổ đội, mỗi thành viên cần đạt ít nhất **10% tổng điểm đóng góp** và tối thiểu **25 điểm** (tính cả sát thương, hồi máu và chặn đòn).
- Chú ý **cửa sổ hồi thế (Recovery)** sau các chiêu lớn — đây là lúc lý tưởng để dồn sát thương tối đa!
