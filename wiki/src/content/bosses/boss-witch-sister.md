---
id: "boss-witch-sister"
title: "Witch Sisters (Kaidaia, Malificaia, Sylvanaia)"
slug: "bosses/witch-sister"
type: "boss"
description: "MINI_BOSS (Tier 2) (320 HP cơ bản) — Ném (Q) [Chén Độc Tam Tỷ] lên Bàn Tế Triệu Hồi tại Biệt Thự / Vòng Tròn Phù Thủy (DnT / Katter)."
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
  - "witch_sister"
  - "TRIP_BOSS_WITCH_KAIDAIA"
  - "Witch Sisters (Kaidaia, Malificaia, Sylvanaia)"
icon: "/assets/bosses/witch_sister.png"
image: "/assets/bosses/witch_sister.png"
entityId: "trip_monogatari:witch_sister"
modelId: "trip_witch_kaidaia + malificaia + sylvanaia"
bossTier: "MINI_BOSS"
bossTierLabel: "MINI_BOSS (Tier 2)"
tier: "MINI"
health: 320
damage: 10
armor: 6
movementSpeed: 0.3
knockbackResistance: 0.65
fireImmune: false
arena: "Biệt Thự / Vòng Tròn Phù Thủy (DnT / Katter)"
spawnMode: "SANCTUARY_ALTAR"
summonMethod: "Ném (Q) [Chén Độc Tam Tỷ] lên Bàn Tế Triệu Hồi tại Biệt Thự / Vòng Tròn Phù Thủy (DnT / Katter)."
summonRelic: "Chén Độc Tam Tỷ (Triệu Hồi Witch Sisters)"
summonRelicIcon: "/assets/icons/summon/coven_chalice_summon.png"
summonGrid:
  - id: "minecraft:amethyst_shard"
    name: "Mảnh Thạch Anh Tím"
    icon: "/assets/mc/amethyst_shard.png"
    color: "#c084fc"
    short: "MT"
  - id: "minecraft:glowstone_dust"
    name: "Bụi Đá Sáng"
    icon: "/assets/mc/glowstone_dust.png"
    color: "#facc15"
    short: "BĐ"
  - id: "minecraft:amethyst_shard"
    name: "Mảnh Thạch Anh Tím"
    icon: "/assets/mc/amethyst_shard.png"
    color: "#c084fc"
    short: "MT"
  - id: "minecraft:glowstone_dust"
    name: "Bụi Đá Sáng"
    icon: "/assets/mc/glowstone_dust.png"
    color: "#facc15"
    short: "BĐ"
  - id: "minecraft:fermented_spider_eye"
    name: "Mắt Nhện Lên Men"
    icon: "/assets/mc/fermented_spider_eye.png"
    color: "#a855f7"
    short: "MN"
  - id: "minecraft:glowstone_dust"
    name: "Bụi Đá Sáng"
    icon: "/assets/mc/glowstone_dust.png"
    color: "#facc15"
    short: "BĐ"
  - id: "minecraft:amethyst_shard"
    name: "Mảnh Thạch Anh Tím"
    icon: "/assets/mc/amethyst_shard.png"
    color: "#c084fc"
    short: "MT"
  - id: "minecraft:glowstone_dust"
    name: "Bụi Đá Sáng"
    icon: "/assets/mc/glowstone_dust.png"
    color: "#facc15"
    short: "BĐ"
  - id: "minecraft:amethyst_shard"
    name: "Mảnh Thạch Anh Tím"
    icon: "/assets/mc/amethyst_shard.png"
    color: "#c084fc"
    short: "MT"
trophy: "Bùa Nguyền Tam Tỷ Phù Thủy"
eyeDropId: "eye-witch-eye"
signatureWeaponId: "item-witch-coven-loki-staff"
v3Signature: "Coven Link: Khi >=2 chị em đứng trong 8 block nhận -35% DMG; mỗi chị ngã xuống buff Speed II + Strength I cho đồng đội còn sống; WitchCovenRitual vẽ Ngũ Mang Tinh với tâm an toàn r<=2.5b."
phases:
  - name: "Phase 1"
    trigger: "100% – 65% HP"
    description: "Bộ chiêu thức cơ bản và telegraph 0.8s."
  - name: "Phase 2"
    trigger: "< 65% HP"
    description: "Kháng sát thương 2.5s + đẩy lùi, mở khóa Ultimate ở mốc < 45% HP."
attacks:
  - name: "WitchHexPotion"
    id: "WitchHexPotion"
    type: "Kỹ năng 1"
    damage: 13
    radius: 12
    cooldown: 6.5
    description: "Malificaia ném lọ độc nguyền theo hình vòng cung tới vị trí mục tiêu. Khi lọ vỡ phát tiếng động rõ rệt và nở vòng độc trên mặt đất."
    counter: "Di chuyển liên tục để né điểm rơi của lọ độc và tránh đứng chồng lên nhau khi đi tổ đội."
  - name: "WitchCovenRitual"
    id: "WitchCovenRitual"
    type: "Kỹ năng 2"
    damage: 15
    radius: 10
    cooldown: 11.0
    description: "Sylvanaia niệm vòng phép xoay tại chỗ đã khóa rồi phát nổ ở tâm. Ngoài ra Kaidaia triệu hồi đúng hai chị em một lần khi vào trận và hỗ trợ bằng đòn ngôi sao năm cánh."
    counter: "Khi thấy chị em bắt đầu niệm phép, gây ít nhất **6 sát thương** để ngắt nghi lễ — mục tiêu bị ngắt sẽ tạm mất giảm sát thương để cả đội dồn đòn!"
lootTable:
  - itemId: "trophy-witch-sister"
    label: "Bùa Nguyền Tam Tỷ Phù Thủy"
    count: "1"
    chance: "100%"
    note: "Cúp Boss (dùng rèn / trưng bày)."
    icon: "/assets/icons/trophy/witch_sister.png"
  - itemId: "item-witch-coven-loki-staff"
    label: "Quyền Trượng Tam Tỷ Phù Thủy"
    count: "1"
    chance: "25%"
    note: "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép)."
    icon: "/assets/weapons/witch_coven_loki_staff.png"
  - itemId: "eye-witch-eye"
    label: "Mắt Phù Thủy"
    count: "1"
    icon: "/assets/icons/eyes/witch_eye.png"
    note: "Mắt Ender 3D thuộc tiến trình 12/16 mở cổng The End."
gallery:
  - src: "/assets/media/arenas-v4/witch-sister.webp"
    caption: "Ba am quanh sân nghi lễ · V4 trên thế giới phẳng"
    alt: "Witch Sisters (Kaidaia, Malificaia, Sylvanaia) — Ba am quanh sân nghi lễ"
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
  - "item-witch-coven-loki-staff"
  - "eye-witch-eye"
  - "recipe-summon-witch-sister"
sources:
  - title: "Dữ liệu trong game Trip Monogatari 26.3"
    type: "in-game"
    accessedAt: "2026-12-24"
updatedAt: "2026-12-24"
---

## Tổng Quan
**Witch Sisters (Kaidaia, Malificaia, Sylvanaia)** là Boss **MINI_BOSS (Tier 2)** thuộc hệ thống **20 trận Boss (22 mô hình 3D)** của Trip Monogatari. Toàn bộ đòn đánh đều có tín hiệu cảnh báo rõ ràng (kỹ năng thường báo trước khoảng **0.8 giây**, tuyệt kỹ báo trước khoảng **1.4 giây**), sau mỗi tuyệt kỹ Boss sẽ có khoảng **3 giây nghỉ** để người chơi phản công.

## Vị Trí & Cách Gặp
Ném (Q) [Chén Độc Tam Tỷ] lên Bàn Tế Triệu Hồi tại Biệt Thự / Vòng Tròn Phù Thủy (DnT / Katter).

Trận chiến gồm **3 chị em phù thủy**: **Kaidaia** (chủ lễ gọi chị em & ngôi sao năm cánh), **Malificaia** (ném lọ độc), và **Sylvanaia** (niệm vòng nổ tâm).

## Diễn Biến Theo Giai Đoạn & Mẹo Chiến Đấu
- **Đổi mục tiêu thông minh (tổ đội):** Khi đánh nhiều người, Boss ưu tiên xoay sang mục tiêu khác còn trong tầm sau mỗi lượt chiêu — hãy luân phiên hút sự chú ý và giữ đội hình hợp lý.
- **Nhịp Phase:** Boss chuyển giai đoạn rõ rệt theo mốc máu (**Phase 2 < 65% HP**, mở khóa **Tuyệt Kỹ < 45% HP**, **Cuồng Nộ < 35% HP**).
- **Kinh nghiệm thực chiến:** Đừng dồn sát thương mù quáng vào một người khi Sylvanaia đang niệm **Nghi Lễ Hắc Ám**. Hãy chia nhau canh chừng để ngắt phép (≥ 6 sát thương) và ưu tiên hạ dần từng chị em.

## Trang Bị & Chuẩn Bị Khuyên Dùng
- Mang **Thuốc Kháng Độc** hoặc phù phép **Kháng Độc (Venom Protection)**, kèm cung/nỏ để ngắt phép từ xa khi dưới chân đang đầy vũng độc.
- Để nhận phần thưởng tổ đội, mỗi thành viên cần đạt ít nhất **10% tổng điểm đóng góp** và tối thiểu **25 điểm** (tính cả sát thương, hồi máu và chặn đòn).
- Chú ý **cửa sổ hồi thế (Recovery)** sau các chiêu lớn — đây là lúc lý tưởng để dồn sát thương tối đa!
