---
id: "boss-the-immortal"
title: "The Immortal"
slug: "bosses/the-immortal"
type: "boss"
description: "DUNGEON_BOSS (Tier 2) (620 HP cơ bản) — tự thức tỉnh canh giữ công trình: Hầm Mộ Catacomb / Undead Crypt / Lăng Mộ Mausoleum (1 Boss / công trình)."
summary: "DUNGEON_BOSS (Tier 2)"
category:
  - "entities"
  - "bosses"
  - "combat"
tags:
  - "boss"
  - "dungeon_boss"
origin: "trip-monogatari"
aliases:
  - "the_immortal"
  - "TRIP_BOSS_THE_IMMORTAL"
  - "The Immortal"
icon: "/assets/bosses/the_immortal.png"
image: "/assets/bosses/the_immortal.png"
entityId: "trip_monogatari:the_immortal"
modelId: "trip_the_immortal"
bossTier: "DUNGEON_BOSS"
bossTierLabel: "DUNGEON_BOSS (Tier 2)"
tier: "DUNGEON"
health: 620
damage: 12
armor: 8
movementSpeed: 0.3
knockbackResistance: 0.75
fireImmune: false
arena: "Hầm Mộ Catacomb / Undead Crypt / Lăng Mộ Mausoleum"
spawnMode: "STRUCTURE_GUARDIAN"
summonMethod: "Tự thức tỉnh canh giữ công trình: Hầm Mộ Catacomb / Undead Crypt / Lăng Mộ Mausoleum (1 Boss / công trình)."
trophy: "Trái Tim Bất Tử"
eyeDropId: "eye-undead-eye"
signatureWeaponId: "item-immortal-lichblade"
v3Signature: "Phylactery (<65% HP): Gọi 3 Đèn Linh Hồn (80 HP); nếu vẫn còn đèn khi HP <=20%, Immortal tự hồi +35% HP 1 lần duy nhất! Undying Surge có tâm an toàn r<=2.4b."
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
  - name: "ImmortalBurrowAmbush"
    id: "ImmortalBurrowAmbush"
    type: "Kỹ năng 1"
    damage: 15
    radius: 6
    cooldown: 8.5
    description: "The Immortal lặn xuống đất, **ẩn cả mô hình lẫn vùng nhận đòn trong 10 tick (0.5s)** rồi di chuyển để trồi lên đánh úp. Vệt linh hồn trên mặt đất báo trước điểm trồi lên."
    counter: "Theo dõi kỹ **vệt linh hồn** chạy dưới mặt đất và bước né khỏi điểm dừng trước khi Boss bật lên."
  - name: "ImmortalSoulBite"
    id: "ImmortalSoulBite"
    type: "Kỹ năng 2"
    damage: 17
    radius: 5
    cooldown: 11.5
    description: "Cú cắn xé linh hồn tầm gần phía trước mặt kèm chuyển động áo choàng và hào quang rõ rệt."
    counter: "Giữ khoảng cách ngoài tầm hàm phía trước và đánh trả vào hai bên hông sau nhịp cắn."
  - name: "ImmortalUndyingSurge"
    id: "ImmortalUndyingSurge"
    type: "Tuyệt kỹ (<45% HP)"
    damage: 22
    radius: 10
    cooldown: 24.0
    description: "Tuyệt kỹ mở dưới 45% máu: phóng **Sóng Bất Tử** đẩy lùi xung quanh rồi mở cửa sổ nghỉ 3 giây."
    counter: "Lùi khỏi tầm sóng khi Boss tụ hào quang. Quan trọng nhất: **phá 2 đèn hồi sinh** trước khi máu tụt xuống dưới **20%** để chặn hồi sinh!"
lootTable:
  - itemId: "trophy-the-immortal"
    label: "Trái Tim Bất Tử"
    count: "1"
    chance: "100%"
    note: "Cúp Boss (dùng rèn / trưng bày)."
    icon: "/assets/icons/trophy/the_immortal.png"
  - itemId: "item-immortal-lichblade"
    label: "Lõi Linh Hồn Bất Tử"
    count: "1"
    chance: "25%"
    note: "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép)."
    icon: "/assets/weapons/immortal_lichblade.png"
  - itemId: "eye-undead-eye"
    label: "Mắt Bất Tử"
    count: "1"
    icon: "/assets/icons/eyes/undead_eye.png"
    note: "Mắt Ender 3D thuộc tiến trình 12/16 mở cổng The End."
gallery:
  - src: "/assets/media/arenas-v4/the-immortal.webp"
    caption: "Lăng mộ và đường rước · V4 trên thế giới phẳng"
    alt: "The Immortal — Lăng mộ và đường rước"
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
  - "item-immortal-lichblade"
  - "eye-undead-eye"
sources:
  - title: "Dữ liệu trong game Trip Monogatari 26.3"
    type: "in-game"
    accessedAt: "2026-12-24"
updatedAt: "2026-12-24"
---

## Tổng Quan
**The Immortal** là Boss **DUNGEON_BOSS (Tier 2)** thuộc hệ thống **20 trận Boss (22 mô hình 3D)** của Trip Monogatari. Toàn bộ đòn đánh đều có tín hiệu cảnh báo rõ ràng (kỹ năng thường báo trước khoảng **0.8 giây**, tuyệt kỹ báo trước khoảng **1.4 giây**), sau mỗi tuyệt kỹ Boss sẽ có khoảng **3 giây nghỉ** để người chơi phản công.

## Vị Trí & Cách Gặp
Tự thức tỉnh canh giữ công trình: Hầm Mộ Catacomb / Undead Crypt / Lăng Mộ Mausoleum (1 Boss / công trình).

Chú ý quan sát **2 chiếc đèn hồi sinh** trong đấu trường ngay khi mới bước vào trận — đừng để tới lúc máu Boss xuống 20% mới bắt đầu đi tìm.

## Diễn Biến Theo Giai Đoạn & Mẹo Chiến Đấu
- **Đổi mục tiêu thông minh (tổ đội):** Khi đánh nhiều người, Boss ưu tiên xoay sang mục tiêu khác còn trong tầm sau mỗi lượt chiêu — hãy luân phiên hút sự chú ý và giữ đội hình hợp lý.
- **Nhịp Phase:** Boss chuyển giai đoạn rõ rệt theo mốc máu (**Phase 2 < 65% HP**, mở khóa **Tuyệt Kỹ < 45% HP**, **Cuồng Nộ < 35% HP**).
- **Kinh nghiệm thực chiến:** Khi Boss độn thổ (ẩn hoàn toàn 0.5s), đừng tốn kỹ năng hay mũi tên. Đợi vệt linh hồn trồi lên rồi giữ áp lực hạ 2 đèn trước mốc 20% máu.

## Trang Bị & Chuẩn Bị Khuyên Dùng
- Vũ khí tầm xa (Cung/Nỏ) rất lợi thế để phá 2 đèn hồi sinh nhanh chóng mà không phải áp sát Boss.
- Để nhận phần thưởng tổ đội, mỗi thành viên cần đạt ít nhất **10% tổng điểm đóng góp** và tối thiểu **25 điểm** (tính cả sát thương, hồi máu và chặn đòn).
- Chú ý **cửa sổ hồi thế (Recovery)** sau các chiêu lớn — đây là lúc lý tưởng để dồn sát thương tối đa!
