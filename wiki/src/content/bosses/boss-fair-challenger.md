---
id: "boss-fair-challenger"
title: "Fair Challenger"
slug: "bosses/fair-challenger"
type: "boss"
description: "MINI_BOSS (Tier 2) (360 HP cơ bản) — tự thức tỉnh canh giữ công trình: Thành Cổ Cô Độc Tuyết (Lone Citadel) / Pháo Đài Tuyết (1 Boss / công trình)."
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
  - "fair_challenger"
  - "TRIP_BOSS_FAIR_CHALLENGER"
  - "Fair Challenger"
icon: "/assets/bosses/fair_challenger.png"
image: "/assets/bosses/fair_challenger.png"
entityId: "trip_monogatari:fair_challenger"
modelId: "trip_fair_challenger"
bossTier: "MINI_BOSS"
bossTierLabel: "MINI_BOSS (Tier 2)"
tier: "MINI"
health: 360
damage: 11
armor: 10
movementSpeed: 0.32
knockbackResistance: 0.7
fireImmune: false
arena: "Thành Cổ Cô Độc Tuyết (Lone Citadel) / Pháo Đài Tuyết"
spawnMode: "STRUCTURE_GUARDIAN"
summonMethod: "Tự thức tỉnh canh giữ công trình: Thành Cổ Cô Độc Tuyết (Lone Citadel) / Pháo Đài Tuyết (1 Boss / công trình)."
trophy: "Vương Miện Vị Vua Sa Ngã"
eyeDropId: "eye-cold-eye"
signatureWeaponId: "item-challenger-royal-greatsword"
v3Signature: "MARK Đấu Tay Đôi (20s): Người ngoài MARK gây 40% DMG. Trong FairChallengerShieldParry (1.5s), đánh sau lưng hoặc đòn >=14 DMG phá thế choáng 1.5s (×1.35 DMG)."
phases:
  - name: "Phase 1"
    trigger: "100% – 65% HP"
    description: "Bộ chiêu thức cơ bản và telegraph 0.8s."
  - name: "Phase 2"
    trigger: "< 65% HP"
    description: "Kháng sát thương 2.5s + đẩy lùi, mở khóa Ultimate ở mốc < 45% HP."
attacks:
  - name: "ChallengerRoyalCleave"
    id: "ChallengerRoyalCleave"
    type: "Kỹ năng 1"
    damage: 14
    radius: 5
    cooldown: 6.5
    description: "Fair Challenger xoay vai vung nhát trảm hình quạt lệch phía trước kèm chuyển động thân ngang rõ rệt trước khi chém xuống."
    counter: "Lùi khỏi rìa quạt hoặc né vòng hẳn ra phía sau lưng để tránh toàn bộ vùng chém."
  - name: "ChallengerJudgmentThrust"
    id: "ChallengerJudgmentThrust"
    type: "Kỹ năng 2"
    damage: 16
    radius: 7
    cooldown: 10.0
    description: "Boss nghiêng người tới trước, giữ thế phản đòn rồi lao đâm thẳng về mục tiêu. Tay trái giơ ra giữ thăng bằng là dấu hiệu sắp xuất chiêu."
    counter: "Đánh từ sau lưng hoặc tung đòn mạnh khi Boss đang giữ thế để phá phản đòn, tuyệt đối không spam đánh thường trực diện."
lootTable:
  - itemId: "trophy-fair-challenger"
    label: "Vương Miện Vị Vua Sa Ngã"
    count: "1"
    chance: "100%"
    note: "Cúp Boss (dùng rèn / trưng bày)."
    icon: "/assets/icons/trophy/fair_challenger.png"
  - itemId: "item-challenger-royal-greatsword"
    label: "Ấn Tín Đấu Trường Sa Ngã"
    count: "1"
    chance: "25%"
    note: "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép)."
    icon: "/assets/weapons/challenger_royal_greatsword.png"
  - itemId: "eye-cold-eye"
    label: "Mắt Băng Giá"
    count: "1"
    icon: "/assets/icons/eyes/cold_eye.png"
    note: "Mắt Ender 3D thuộc tiến trình 12/16 mở cổng The End."
gallery:
  - src: "/assets/media/arenas-v4/fair-challenger.webp"
    caption: "Vòng đấu trên nền băng · V4 trên thế giới phẳng"
    alt: "Fair Challenger — Vòng đấu trên nền băng"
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
  - "item-challenger-royal-greatsword"
  - "eye-cold-eye"
sources:
  - title: "Dữ liệu trong game Trip Monogatari 26.3"
    type: "in-game"
    accessedAt: "2026-12-24"
updatedAt: "2026-12-24"
---

## Tổng Quan
**Fair Challenger** là Boss **MINI_BOSS (Tier 2)** thuộc hệ thống **20 trận Boss (22 mô hình 3D)** của Trip Monogatari. Toàn bộ đòn đánh đều có tín hiệu cảnh báo rõ ràng (kỹ năng thường báo trước khoảng **0.8 giây**, tuyệt kỹ báo trước khoảng **1.4 giây**), sau mỗi tuyệt kỹ Boss sẽ có khoảng **3 giây nghỉ** để người chơi phản công.

## Vị Trí & Cách Gặp
Tự thức tỉnh canh giữ công trình: Thành Cổ Cô Độc Tuyết (Lone Citadel) / Pháo Đài Tuyết (1 Boss / công trình).

Canh giữ đấu trường danh dự với mặt sàn thoáng rộng — không gian này rất thuận lợi để giữ nhịp di chuyển ngang và vòng ra sau lưng Boss.

## Diễn Biến Theo Giai Đoạn & Mẹo Chiến Đấu
- **Đổi mục tiêu thông minh (tổ đội):** Khi đánh nhiều người, Boss ưu tiên xoay sang mục tiêu khác còn trong tầm sau mỗi lượt chiêu — hãy luân phiên hút sự chú ý và giữ đội hình hợp lý.
- **Nhịp Phase:** Boss chuyển giai đoạn rõ rệt theo mốc máu (**Phase 2 < 65% HP**, mở khóa **Tuyệt Kỹ < 45% HP**, **Cuồng Nộ < 35% HP**).
- **Kinh nghiệm thực chiến:** Fair Challenger trừng phạt người chơi thiếu kiên nhẫn spam đánh. Đợi Boss kết thúc **Trảm Vương Quyền** hoặc phá thế **Đâm Phán Quyết** từ phía sau rồi mới combo.

## Trang Bị & Chuẩn Bị Khuyên Dùng
- Khiên tốt, vũ khí sát thương mỗi nhát cao (Rìu hoặc Kiếm trọng kích) và giày có phù phép **Linh Hoạt (Agility)** giúp đổi góc nhanh.
- Để nhận phần thưởng tổ đội, mỗi thành viên cần đạt ít nhất **10% tổng điểm đóng góp** và tối thiểu **25 điểm** (tính cả sát thương, hồi máu và chặn đòn).
- Chú ý **cửa sổ hồi thế (Recovery)** sau các chiêu lớn — đây là lúc lý tưởng để dồn sát thương tối đa!
