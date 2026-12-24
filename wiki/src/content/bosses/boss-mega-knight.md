---
id: "boss-mega-knight"
title: "Mega Knight"
slug: "bosses/mega-knight"
type: "boss"
description: "RAID_BOSS (Tier 2) (680 HP cơ bản) — tự thức tỉnh canh giữ công trình: Pháo Đài Mây Skyhold / Căn Cứ Illager Hideout / Lâu Đài Taiga (1 Boss / công trình)."
summary: "RAID_BOSS (Tier 2)"
category:
  - "entities"
  - "bosses"
  - "combat"
tags:
  - "boss"
  - "raid_boss"
origin: "trip-monogatari"
aliases:
  - "mega_knight"
  - "TRIP_BOSS_MEGA_KNIGHT"
  - "Mega Knight"
icon: "/assets/bosses/mega_knight.png"
image: "/assets/bosses/mega_knight.png"
entityId: "trip_monogatari:mega_knight"
modelId: "trip_mega_knight"
bossTier: "RAID_BOSS"
bossTierLabel: "RAID_BOSS (Tier 2)"
tier: "RAID"
health: 680
damage: 13
armor: 12
movementSpeed: 0.28
knockbackResistance: 0.85
fireImmune: false
arena: "Pháo Đài Mây Skyhold / Căn Cứ Illager Hideout / Lâu Đài Taiga"
spawnMode: "STRUCTURE_GUARDIAN"
summonMethod: "Tự thức tỉnh canh giữ công trình: Pháo Đài Mây Skyhold / Căn Cứ Illager Hideout / Lâu Đài Taiga (1 Boss / công trình)."
trophy: "Huy Hiệu Hắc Kỵ Sĩ"
eyeDropId: "eye-corrupted-eye"
signatureWeaponId: "item-ironclad-counter-gauntlets"
v3Signature: "Hở Giáp Sau Chiêu: MegaIronCharge (2.0s ×1.30) & MegaQuakeCombo (2.0s ×1.25) tạo cửa sổ phản công rõ sau khi húc hoặc dậm xong 3 nhịp."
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
  - name: "MegaLeapSlam"
    id: "MegaLeapSlam"
    type: "Kỹ năng 1"
    damage: 18
    radius: 6
    cooldown: 8.5
    description: "Mega Knight giơ búa cao rồi nhảy theo quỹ đạo vòng cung đập xuống điểm được đánh dấu bằng cột tia lửa sáng."
    counter: "Rời ngay khỏi cột tia lửa đánh dấu điểm đáp; đừng chạy ngược lại khi Boss vừa chạm đất vì còn dư chấn."
  - name: "MegaIronCharge"
    id: "MegaIronCharge"
    type: "Kỹ năng 2"
    damage: 16
    radius: 5
    cooldown: 12.0
    description: "Boss ghì thấp vai rồi xung phong thiết giáp theo đường thẳng, đẩy lùi mạnh bất kỳ ai chắn đường."
    counter: "Né ngang vuông góc với hướng vai Boss hướng tới rồi truy kích từ phía sau khi cú lao kết thúc."
  - name: "MegaQuakeCombo"
    id: "MegaQuakeCombo"
    type: "Tuyệt kỹ (<45% HP)"
    damage: 24
    radius: 10
    cooldown: 24.0
    description: "Tuyệt kỹ mở dưới 45% máu: chuỗi **3 nhịp địa chấn đổi hướng** liên tiếp — vòng gần → cung quét → sóng xa — mỗi nhịp đều có âm báo riêng. Sau chiêu Boss nghỉ 3 giây."
    counter: "Lắng nghe âm báo từng nhịp: lùi khỏi vòng gần, bước lách qua khe thoát của cung quét rồi nhảy/chạy xa trước sóng thứ ba; quay lại dồn sát thương trong 3 giây Boss nghỉ."
lootTable:
  - itemId: "trophy-mega-knight"
    label: "Huy Hiệu Hắc Kỵ Sĩ"
    count: "1"
    chance: "100%"
    note: "Cúp Boss (dùng rèn / trưng bày)."
    icon: "/assets/icons/trophy/mega_knight.png"
  - itemId: "item-ironclad-counter-gauntlets"
    label: "Bao Tay Thiết Kỵ"
    count: "1"
    chance: "25%"
    note: "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép)."
    icon: "/assets/weapons/ironclad_counter_gauntlets.png"
  - itemId: "eye-corrupted-eye"
    label: "Mắt Tha Hóa"
    count: "1"
    icon: "/assets/icons/eyes/corrupted_eye.png"
    note: "Mắt Ender 3D thuộc tiến trình 12/16 mở cổng The End."
gallery:
  - src: "/assets/media/arenas-v4/mega-knight.webp"
    caption: "Tháp canh và sân tập · V4 trên thế giới phẳng"
    alt: "Mega Knight — Tháp canh và sân tập"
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
  - "item-ironclad-counter-gauntlets"
  - "eye-corrupted-eye"
sources:
  - title: "Dữ liệu trong game Trip Monogatari 26.3"
    type: "in-game"
    accessedAt: "2026-12-24"
updatedAt: "2026-12-24"
---

## Tổng Quan
**Mega Knight** là Boss **RAID_BOSS (Tier 2)** thuộc hệ thống **20 trận Boss (22 mô hình 3D)** của Trip Monogatari. Toàn bộ đòn đánh đều có tín hiệu cảnh báo rõ ràng (kỹ năng thường báo trước khoảng **0.8 giây**, tuyệt kỹ báo trước khoảng **1.4 giây**), sau mỗi tuyệt kỹ Boss sẽ có khoảng **3 giây nghỉ** để người chơi phản công.

## Vị Trí & Cách Gặp
Tự thức tỉnh canh giữ công trình: Pháo Đài Mây Skyhold / Căn Cứ Illager Hideout / Lâu Đài Taiga (1 Boss / công trình).

Nên giữ trận đấu ở khu vực trần cao, nền phẳng để dễ quan sát cột tia lửa điểm đáp và khe thoát của combo địa chấn.

## Diễn Biến Theo Giai Đoạn & Mẹo Chiến Đấu
- **Đổi mục tiêu thông minh (tổ đội):** Khi đánh nhiều người, Boss ưu tiên xoay sang mục tiêu khác còn trong tầm sau mỗi lượt chiêu — hãy luân phiên hút sự chú ý và giữ đội hình hợp lý.
- **Nhịp Phase:** Boss chuyển giai đoạn rõ rệt theo mốc máu (**Phase 2 < 65% HP**, mở khóa **Tuyệt Kỹ < 45% HP**, **Cuồng Nộ < 35% HP**).
- **Kinh nghiệm thực chiến:** Dưới 65% máu Boss gia tăng tần suất xung phong; dưới 45% máu mở khóa **Liên Hoàn Địa Chấn** 3 nhịp. Nếu đánh trên địa hình dốc, hãy ưu tiên đứng ở mặt phẳng rộng để không vướng khe thoát.

## Trang Bị & Chuẩn Bị Khuyên Dùng
- Giáp Kim Cương/Netherite, kháng đẩy lùi tốt và **Bùa Hộ Mệnh (Totem)** phòng trường hợp dính trọn combo 3 nhịp.
- Để nhận phần thưởng tổ đội, mỗi thành viên cần đạt ít nhất **10% tổng điểm đóng góp** và tối thiểu **25 điểm** (tính cả sát thương, hồi máu và chặn đòn).
- Chú ý **cửa sổ hồi thế (Recovery)** sau các chiêu lớn — đây là lúc lý tưởng để dồn sát thương tối đa!
