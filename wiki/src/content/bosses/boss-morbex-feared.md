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
    description: "Vuốt của Morbex bắn giật phóng ra **5 đường đạn hình quạt** về phía trước."
    counter: "Lùi đủ xa để khe hở giữa 5 viên đạn mở rộng rồi luồn qua khoảng trống giữa hai đường đạn."
  - name: "MorbexVoidRitual"
    id: "MorbexVoidRitual"
    type: "Kỹ năng 2"
    damage: 20
    radius: 9
    cooldown: 11.5
    description: "Vòng xương xoay ngược tại chân mục tiêu đã khóa rồi phát nổ nghi lễ hư không."
    counter: "Di chuyển ngay khỏi vòng xương xoay dưới chân; nếu có **cầu linh hồn** xuất hiện, hãy ưu tiên phá hủy chúng."
  - name: "MorbexSoulHarvest"
    id: "MorbexSoulHarvest"
    type: "Tuyệt kỹ (<45% HP)"
    damage: 26
    radius: 13
    cooldown: 23.0
    description: "Tuyệt kỹ mở dưới 45% máu: lưỡi hái khổng lồ quét ra **4 lớp liên tiếp**, kéo thân Boss theo đường quét. Sau chiêu Boss nghỉ 3 giây."
    counter: "Chạy vòng lùi theo chiều quét của lưỡi hái và giữ khiên sẵn sàng cho lớp cuối; tranh thủ 3 giây nghỉ để dồn sát thương."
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
  - title: "Dữ liệu trong game Trip Monogatari 26.3"
    type: "in-game"
    accessedAt: "2026-12-24"
updatedAt: "2026-12-24"
---

## Tổng Quan
**Morbex the Feared One** là Boss **DUNGEON_BOSS (Tier 3)** thuộc hệ thống **20 trận Boss (22 mô hình 3D)** của Trip Monogatari. Toàn bộ đòn đánh đều có tín hiệu cảnh báo rõ ràng (kỹ năng thường báo trước khoảng **0.8 giây**, tuyệt kỹ báo trước khoảng **1.4 giây**), sau mỗi tuyệt kỹ Boss sẽ có khoảng **3 giây nghỉ** để người chơi phản công.

## Vị Trí & Cách Gặp
Tự thức tỉnh canh giữ công trình: Tháp Pháp Sư (Katter / Structory / Terralith) / Pale Residence (1 Boss / công trình).

Trận chiến rất nhạy về góc nhìn — giữ camera hướng về Morbex để nhìn thấy đồng thời cả vòng xương dưới chân lẫn lưỡi hái đang xoay.

## Diễn Biến Theo Giai Đoạn & Mẹo Chiến Đấu
- **Đổi mục tiêu thông minh (tổ đội):** Khi đánh nhiều người, Boss ưu tiên xoay sang mục tiêu khác còn trong tầm sau mỗi lượt chiêu — hãy luân phiên hút sự chú ý và giữ đội hình hợp lý.
- **Nhịp Phase:** Boss chuyển giai đoạn rõ rệt theo mốc máu (**Phase 2 < 65% HP**, mở khóa **Tuyệt Kỹ < 45% HP**, **Cuồng Nộ < 35% HP**).
- **Kinh nghiệm thực chiến:** Đừng bỏ quên các **cầu linh hồn** trong nghi lễ hư không. Dưới 45% máu luôn chừa thể lực/tốc chạy để né đủ 4 lớp của **Gặt Hái Linh Hồn**.

## Trang Bị & Chuẩn Bị Khuyên Dùng
- Táo vàng, thuốc hồi máu, cung/nỏ để bắn phá cầu linh hồn nhanh và giáp bảo hộ phép thuật.
- Để nhận phần thưởng tổ đội, mỗi thành viên cần đạt ít nhất **10% tổng điểm đóng góp** và tối thiểu **25 điểm** (tính cả sát thương, hồi máu và chặn đòn).
- Chú ý **cửa sổ hồi thế (Recovery)** sau các chiêu lớn — đây là lúc lý tưởng để dồn sát thương tối đa!
