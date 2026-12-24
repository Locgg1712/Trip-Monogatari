---
id: "boss-grimgar-bugbear"
title: "Grimgar"
slug: "bosses/grimgar-bugbear"
type: "boss"
description: "DUNGEON_BOSS (Tier 2) (680 HP cơ bản) — tự thức tỉnh canh giữ công trình: Trại Rừng Đen / Hang Độc Toxic Lair / Nhà Cây Illager (1 Boss / công trình)."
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
  - "grimgar_bugbear"
  - "TRIP_BOSS_GRIMGAR"
  - "Grimgar"
icon: "/assets/bosses/grimgar_bugbear.png"
image: "/assets/bosses/grimgar_bugbear.png"
entityId: "trip_monogatari:grimgar_bugbear"
modelId: "trip_grimgar_bugbear"
bossTier: "DUNGEON_BOSS"
bossTierLabel: "DUNGEON_BOSS (Tier 2)"
tier: "DUNGEON"
health: 680
damage: 14
armor: 10
movementSpeed: 0.3
knockbackResistance: 0.85
fireImmune: false
arena: "Trại Rừng Đen / Hang Độc Toxic Lair / Nhà Cây Illager"
spawnMode: "STRUCTURE_GUARDIAN"
summonMethod: "Tự thức tỉnh canh giữ công trình: Trại Rừng Đen / Hang Độc Toxic Lair / Nhà Cây Illager (1 Boss / công trình)."
trophy: "Nanh Chiến Tướng Grimgar"
eyeDropId: "eye-evil-eye"
signatureWeaponId: "item-grimgar-demonic-cleaver"
v3Signature: "Thanh Giận (0–100): Tích khi nhận sát thương → đầy 100 bật 6.0s Cuồng Nộ rồi tự kiệt sức 2.5s ×1.30! Địa Chấn đi theo khe nứt thẳng 8b."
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
  - name: "GrimgarEarthquakeSmash"
    id: "GrimgarEarthquakeSmash"
    type: "Kỹ năng 1"
    damage: 18
    radius: 7
    cooldown: 7.5
    description: "Grimgar đập chùy nặng xuống sàn tạo các **vết nứt phân nhánh** lan rộng và một đường chấn động ngang có độ trễ."
    counter: "Chạy lệch khỏi các nhánh nứt đang mở rộng và canh nhịp nhảy/né đường ngang trễ sau cú đập đầu."
  - name: "GrimgarFrenzyCleave"
    id: "GrimgarFrenzyCleave"
    type: "Kỹ năng 2"
    damage: 16
    radius: 6
    cooldown: 10.0
    description: "Hai nhát bổ rìu ngược hướng nhau liên tiếp với thân trên chuyển trọng lượng rõ rệt từ trái sang phải."
    counter: "Không lao vào ngay sau nhát bổ thứ nhất — hãy đợi đủ cả **2 nhát** qua đi rồi mới phản công."
  - name: "GrimgarWarlordRampage"
    id: "GrimgarWarlordRampage"
    type: "Tuyệt kỹ (<45% HP)"
    damage: 24
    radius: 10
    cooldown: 22.0
    description: "Tuyệt kỹ mở dưới 45% máu: giậm chân lấy đà rồi xông lên bổ rìu **3 nhịp** kèm 3 mốc âm thanh riêng biệt; xích hông văng theo hướng đổi đòn. Nghỉ 3 giây sau khi xong."
    counter: "Đếm đủ 3 tiếng giậm/bổ để né hết cơn cuồng nộ, tránh đứng sát tường để không bị ép góc khi đổi hướng."
lootTable:
  - itemId: "trophy-grimgar-bugbear"
    label: "Nanh Chiến Tướng Grimgar"
    count: "1"
    chance: "100%"
    note: "Cúp Boss (dùng rèn / trưng bày)."
    icon: "/assets/icons/trophy/grimgar_bugbear.png"
  - itemId: "item-grimgar-demonic-cleaver"
    label: "Chiến Phủ Cuồng Nộ Grimgar"
    count: "1"
    chance: "25%"
    note: "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép)."
    icon: "/assets/weapons/grimgar_demonic_cleaver.png"
  - itemId: "eye-evil-eye"
    label: "Mắt Tham Lam"
    count: "1"
    icon: "/assets/icons/eyes/evil_eye.png"
    note: "Mắt Ender 3D thuộc tiến trình 12/16 mở cổng The End."
gallery:
  - src: "/assets/media/arenas-v4/grimgar-bugbear.webp"
    caption: "Trại gỗ giữa rừng · V4 trên thế giới phẳng"
    alt: "Grimgar — Trại gỗ giữa rừng"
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
  - "item-grimgar-demonic-cleaver"
  - "eye-evil-eye"
sources:
  - title: "Dữ liệu trong game Trip Monogatari 26.3"
    type: "in-game"
    accessedAt: "2026-12-24"
updatedAt: "2026-12-24"
---

## Tổng Quan
**Grimgar** là Boss **DUNGEON_BOSS (Tier 2)** thuộc hệ thống **20 trận Boss (22 mô hình 3D)** của Trip Monogatari. Toàn bộ đòn đánh đều có tín hiệu cảnh báo rõ ràng (kỹ năng thường báo trước khoảng **0.8 giây**, tuyệt kỹ báo trước khoảng **1.4 giây**), sau mỗi tuyệt kỹ Boss sẽ có khoảng **3 giây nghỉ** để người chơi phản công.

## Vị Trí & Cách Gặp
Tự thức tỉnh canh giữ công trình: Trại Rừng Đen / Hang Độc Toxic Lair / Nhà Cây Illager (1 Boss / công trình).

Đấu trường mở nhiều không gian giúp bạn lùi xa khỏi chuỗi 3 nhịp bổ rìu của Chiến Tướng Càn Quét.

## Diễn Biến Theo Giai Đoạn & Mẹo Chiến Đấu
- **Đổi mục tiêu thông minh (tổ đội):** Khi đánh nhiều người, Boss ưu tiên xoay sang mục tiêu khác còn trong tầm sau mỗi lượt chiêu — hãy luân phiên hút sự chú ý và giữ đội hình hợp lý.
- **Nhịp Phase:** Boss chuyển giai đoạn rõ rệt theo mốc máu (**Phase 2 < 65% HP**, mở khóa **Tuyệt Kỹ < 45% HP**, **Cuồng Nộ < 35% HP**).
- **Kinh nghiệm thực chiến:** Hầu hết đòn của Grimgar đều chậm nhưng nặng và luôn có nhịp bồi thứ 2 hoặc thứ 3. Kiên nhẫn đếm nhịp trước khi vào đánh.

## Trang Bị & Chuẩn Bị Khuyên Dùng
- Giáp kháng vật lý cao, **Bất Khuất / Kiên Định** hoặc vũ khí tốc độ đánh nhanh để rút lui kịp giữa hai đợt bổ.
- Để nhận phần thưởng tổ đội, mỗi thành viên cần đạt ít nhất **10% tổng điểm đóng góp** và tối thiểu **25 điểm** (tính cả sát thương, hồi máu và chặn đòn).
- Chú ý **cửa sổ hồi thế (Recovery)** sau các chiêu lớn — đây là lúc lý tưởng để dồn sát thương tối đa!
