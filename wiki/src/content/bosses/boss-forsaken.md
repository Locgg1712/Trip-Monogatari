---
id: "boss-forsaken"
title: "The Forsaken"
slug: "bosses/forsaken"
type: "boss"
description: "DUNGEON_BOSS (Tier 4) (1,350 HP cơ bản) — tự thức tỉnh canh giữ công trình: Thành Cổ Ancient City (DnT Overhaul) / Đại Điện Phong Ấn (1 Boss / công trình)."
summary: "DUNGEON_BOSS (Tier 4)"
category:
  - "entities"
  - "bosses"
  - "combat"
tags:
  - "boss"
  - "dungeon_boss"
origin: "trip-monogatari"
aliases:
  - "forsaken"
  - "TRIP_BOSS_THE_FORSAKEN"
  - "The Forsaken"
icon: "/assets/bosses/forsaken.png"
image: "/assets/bosses/forsaken.png"
entityId: "trip_monogatari:forsaken"
modelId: "trip_forsaken"
bossTier: "DUNGEON_BOSS"
bossTierLabel: "DUNGEON_BOSS (Tier 4)"
tier: "DUNGEON"
health: 1350
damage: 19
armor: 14
movementSpeed: 0.36
knockbackResistance: 0.95
fireImmune: true
arena: "Thành Cổ Ancient City (DnT Overhaul) / Đại Điện Phong Ấn"
spawnMode: "STRUCTURE_GUARDIAN"
summonMethod: "Tự thức tỉnh canh giữ công trình: Thành Cổ Ancient City (DnT Overhaul) / Đại Điện Phong Ấn (1 Boss / công trình)."
trophy: "Tinh Chất Hắc Ám Thuần Khiết"
eyeDropId: "eye-wither-eye"
signatureWeaponId: "item-forsaken-sculk-scythe"
v3Signature: "Thính Giác Săn Mồi: Chạy nhanh (sprint), nhảy hoặc đập block sinh tiếng ồn thu hút Forsaken; đi lẻn (Shift) giảm ồn! Bỏ mù Darkness, đổi thành vòng an toàn tâm r<=3.0b."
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
  - name: "ForsakenSonicScreech"
    id: "ForsakenSonicScreech"
    type: "Kỹ năng 1"
    damage: 24
    radius: 15
    cooldown: 8.0
    description: "Ngực dồn về phía trước, hàm rung rồi phóng **sóng âm hình nón** cực mạnh. Đặc biệt: Boss sẽ **bỏ qua người chơi đang đi khom (Sneak)** khi chọn mục tiêu cho chiêu này!"
    counter: "Chủ động **đi khom (Shift)** hoặc đứng sau tường dày để tránh bị nhắm làm mục tiêu; nếu đang nằm trong vùng hình nón thì vẫn phải lách ra ngoài."
  - name: "ForsakenShadowPounce"
    id: "ForsakenShadowPounce"
    type: "Kỹ năng 2"
    damage: 22
    radius: 8
    cooldown: 10.5
    description: "Vồ theo đường vòng cung rồi vung móng cào tầm gần khi tiếp đất."
    counter: "Nghe tiếng chuẩn bị bật nhảy và chạy chéo sang bên cạnh để dụ cú cào hụt."
  - name: "ForsakenAbyssalDarkness"
    id: "ForsakenAbyssalDarkness"
    type: "Tuyệt kỹ (<45% HP)"
    damage: 30
    radius: 14
    cooldown: 24.0
    description: "Tuyệt kỹ mở dưới 45% máu: lõi nâng lên, hai tầng cánh khép lại rồi bung rộng tạo **vùng tối co dần** gây mù lòa (Darkness). Boss nghỉ 3 giây sau chiêu."
    counter: "Chạy thoát khỏi rìa vùng tối khi cánh vừa khép, giữ hướng nhìn bằng âm thanh và sẵn sàng phản công khi ánh sáng quay lại."
lootTable:
  - itemId: "trophy-forsaken"
    label: "Tinh Chất Hắc Ám Thuần Khiết"
    count: "1"
    chance: "100%"
    note: "Cúp Boss (dùng rèn / trưng bày)."
    icon: "/assets/icons/trophy/forsaken.png"
  - itemId: "item-forsaken-sculk-scythe"
    label: "Lưỡi Hái Hắc Ám The Forsaken"
    count: "1"
    chance: "25%"
    note: "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép)."
    icon: "/assets/weapons/forsaken_sculk_scythe.png"
  - itemId: "eye-wither-eye"
    label: "Mắt Hắc Ám"
    count: "1"
    icon: "/assets/icons/eyes/wither_eye.png"
    note: "Mắt Ender 3D thuộc tiến trình 12/16 mở cổng The End."
gallery:
  - src: "/assets/media/arenas-v4/forsaken-inside.webp"
    caption: "Vòng đá giữa đại điện (nhìn đêm) · V4 trên thế giới phẳng"
    alt: "The Forsaken — Vòng đá giữa đại điện (nhìn đêm)"
    kind: "gameplay"
    version: "26.3"
  - src: "/assets/media/arenas-v4/forsaken.webp"
    caption: "Mái đá của đại điện · V4 trên thế giới phẳng"
    alt: "The Forsaken — Mái đá của đại điện"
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
  - "item-forsaken-sculk-scythe"
  - "eye-wither-eye"
sources:
  - title: "Dữ liệu trong game Trip Monogatari 26.3"
    type: "in-game"
    accessedAt: "2026-12-24"
updatedAt: "2026-12-24"
---

## Tổng Quan
**The Forsaken** là Boss **DUNGEON_BOSS (Tier 4)** thuộc hệ thống **20 trận Boss (22 mô hình 3D)** của Trip Monogatari. Toàn bộ đòn đánh đều có tín hiệu cảnh báo rõ ràng (kỹ năng thường báo trước khoảng **0.8 giây**, tuyệt kỹ báo trước khoảng **1.4 giây**), sau mỗi tuyệt kỹ Boss sẽ có khoảng **3 giây nghỉ** để người chơi phản công.

## Vị Trí & Cách Gặp
Tự thức tỉnh canh giữ công trình: Thành Cổ Ancient City (DnT Overhaul) / Đại Điện Phong Ấn (1 Boss / công trình).

Sử dụng **tường chắn và chế độ đi khom (Shift)** một cách chiến thuật — Forsaken có cơ chế phát hiện mục tiêu rất nhạy với âm thanh.

## Diễn Biến Theo Giai Đoạn & Mẹo Chiến Đấu
- **Đổi mục tiêu thông minh (tổ đội):** Khi đánh nhiều người, Boss ưu tiên xoay sang mục tiêu khác còn trong tầm sau mỗi lượt chiêu — hãy luân phiên hút sự chú ý và giữ đội hình hợp lý.
- **Nhịp Phase:** Boss chuyển giai đoạn rõ rệt theo mốc máu (**Phase 2 < 65% HP**, mở khóa **Tuyệt Kỹ < 45% HP**, **Cuồng Nộ < 35% HP**).
- **Kinh nghiệm thực chiến:** Khi đi tổ đội, một người có thể dụ Boss quay đi bằng đòn đánh còn người khác đi khom vòng sườn để tránh **Tiếng Thét Sóng Âm**.

## Trang Bị & Chuẩn Bị Khuyên Dùng
- Mũ có **Dạ Quang / Đèn Thợ Mỏ**, giày êm bước nhẹ và thuốc hồi máu tức thì (phòng mất tầm nhìn trong Darkness).
- Để nhận phần thưởng tổ đội, mỗi thành viên cần đạt ít nhất **10% tổng điểm đóng góp** và tối thiểu **25 điểm** (tính cả sát thương, hồi máu và chặn đòn).
- Chú ý **cửa sổ hồi thế (Recovery)** sau các chiêu lớn — đây là lúc lý tưởng để dồn sát thương tối đa!
