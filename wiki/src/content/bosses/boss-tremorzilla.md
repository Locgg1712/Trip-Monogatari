---
id: "boss-tremorzilla"
title: "Tremorzilla"
slug: "bosses/tremorzilla"
type: "boss"
description: "WORLD_BOSS (Tier 4) (2,500 HP cơ bản) — Ném (Q) [Lõi Hạt Nhân Sơ Khai] lên Bàn Tế Triệu Hồi tại Đấu Trường La Mã Cổ Đại Tremorzilla (51×23×37)."
summary: "WORLD_BOSS (Tier 4)"
category:
  - "entities"
  - "bosses"
  - "combat"
tags:
  - "boss"
  - "world_boss"
origin: "trip-monogatari"
aliases:
  - "tremorzilla"
  - "TRIP_BOSS_TREMORZILLA"
  - "Tremorzilla"
icon: "/assets/bosses/tremorzilla.png"
image: "/assets/bosses/tremorzilla.png"
entityId: "trip_monogatari:tremorzilla"
modelId: "trip_tremorzilla"
bossTier: "WORLD_BOSS"
bossTierLabel: "WORLD_BOSS (Tier 4)"
tier: "WORLD"
health: 2500
damage: 22
armor: 16
movementSpeed: 0.28
knockbackResistance: 1.0
fireImmune: true
arena: "Đấu Trường La Mã Cổ Đại Tremorzilla (51×23×37)"
spawnMode: "SANCTUARY_ALTAR"
summonMethod: "Ném (Q) [Lõi Hạt Nhân Sơ Khai] lên Bàn Tế Triệu Hồi tại Đấu Trường La Mã Cổ Đại Tremorzilla (51×23×37)."
summonRelic: "Thanh Nhiên Liệu Uranium (Triệu Hồi Tremorzilla)"
summonRelicIcon: "/assets/icons/summon/nuclear_core_summon.png"
summonGrid:
  - id: "minecraft:emerald"
    name: "Ngọc Lục Bảo"
    icon: "/assets/mc/emerald.png"
    color: "#22c55e"
    short: "NL"
  - id: "minecraft:glowstone_dust"
    name: "Bụi Đá Sáng"
    icon: "/assets/mc/glowstone_dust.png"
    color: "#facc15"
    short: "BĐ"
  - id: "minecraft:emerald"
    name: "Ngọc Lục Bảo"
    icon: "/assets/mc/emerald.png"
    color: "#22c55e"
    short: "NL"
  - id: "minecraft:glowstone_dust"
    name: "Bụi Đá Sáng"
    icon: "/assets/mc/glowstone_dust.png"
    color: "#facc15"
    short: "BĐ"
  - id: "minecraft:diamond_block"
    name: "Khối Kim Cương"
    icon: "/assets/mc/diamond.png"
    color: "#38bdf8"
    short: "KK"
  - id: "minecraft:glowstone_dust"
    name: "Bụi Đá Sáng"
    icon: "/assets/mc/glowstone_dust.png"
    color: "#facc15"
    short: "BĐ"
  - id: "minecraft:emerald"
    name: "Ngọc Lục Bảo"
    icon: "/assets/mc/emerald.png"
    color: "#22c55e"
    short: "NL"
  - id: "minecraft:glowstone_dust"
    name: "Bụi Đá Sáng"
    icon: "/assets/mc/glowstone_dust.png"
    color: "#facc15"
    short: "BĐ"
  - id: "minecraft:emerald"
    name: "Ngọc Lục Bảo"
    icon: "/assets/mc/emerald.png"
    color: "#22c55e"
    short: "NL"
trophy: "Lõi Phản Ứng Hạt Nhân"
eyeDropId: "eye-exotic-eye"
signatureWeaponId: "item-tremor-creation-splitter"
v3Signature: "Pilot Kaiju V3: Meltdown 40s CD với 2-stage telegraph 2.0s & VÒNG XANH AN TOÀN DONUT (r=5..7b); Atomic Breath, Tail Quake & Meltdown đều có Recovery Window."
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
  - name: "TremorAtomicBreath"
    id: "TremorAtomicBreath"
    type: "Kỹ năng 1"
    damage: 28
    radius: 18
    cooldown: 9.0
    description: "Vệt sáng năng lượng chạy từ đuôi lên cổ trước khi Boss phóng **Hơi Thở Nguyên Tử quét qua 3 hướng**, đầu và cổ bám theo chùm tia."
    counter: "Nhìn vệt sáng chạy dọc sống lưng để chuẩn bị chạy ngang **ngược chiều quét** của tia nguyên tử."
  - name: "TremorTailQuake"
    id: "TremorTailQuake"
    type: "Kỹ năng 2"
    damage: 24
    radius: 10
    cooldown: 12.0
    description: "Đuôi khổng lồ quật thành hình cung theo từng đốt nối tiếp kèm sóng chấn động truyền ngược về thân."
    counter: "Không đứng sau đuôi ở tầm gần — hãy tiến về hai bên hông trước hoặc giữ cự ly ngoài **10 block** khi thấy đuôi cuộn sang bên."
  - name: "TremorNuclearMeltdown"
    id: "TremorNuclearMeltdown"
    type: "Tuyệt kỹ (<45% HP)"
    damage: 36
    radius: 15
    cooldown: 27.0
    description: "Tuyệt kỹ mở dưới 45% máu: thân hạ thấp, lõi phản ứng phát nổ tạo **vành ngoài cực rộng nhưng chừa VÒNG AN TOÀN DONUT ở cự ly 5–7 block**. Sau chiêu Boss nghỉ 3 giây."
    counter: "Ngay khi thấy tín hiệu 2 giây của **Tan Chảy Lò Phản Ứng**, chạy thẳng vào **vòng xanh an toàn (5–7 block quanh Boss)** rồi dồn toàn lực phản công trong 3 giây Boss nghỉ!"
lootTable:
  - itemId: "trophy-tremorzilla"
    label: "Lõi Phản Ứng Hạt Nhân"
    count: "1"
    chance: "100%"
    note: "Cúp Boss (dùng rèn / trưng bày)."
    icon: "/assets/icons/trophy/tremorzilla.png"
  - itemId: "item-tremor-creation-splitter"
    label: "Lõi Phản Ứng Sơ Khai Tremor"
    count: "1"
    chance: "25%"
    note: "Hoặc rèn 100% tại Bàn Tế Rèn 3D (giữ nguyên Phù Phép)."
    icon: "/assets/weapons/tremor_creation_splitter.png"
  - itemId: "eye-exotic-eye"
    label: "Mắt Kỳ Dị"
    count: "1"
    icon: "/assets/icons/eyes/exotic_eye.png"
    note: "Mắt Ender 3D thuộc tiến trình 12/16 mở cổng The End."
gallery:
  - src: "/assets/media/arenas-v4/tremorzilla.webp"
    caption: "Hai tầng khán đài quanh sân cát · V4 trên thế giới phẳng"
    alt: "Tremorzilla — Hai tầng khán đài quanh sân cát"
    kind: "gameplay"
    version: "26.3"
  - src: "/assets/media/arenas-v4/tremorzilla-inside.webp"
    caption: "Góc nhìn từ khán đài xuống sân cát (nhìn đêm) · V4 trên thế giới phẳng"
    alt: "Tremorzilla — Góc nhìn từ khán đài xuống sân cát (nhìn đêm)"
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
  - "item-tremor-creation-splitter"
  - "eye-exotic-eye"
  - "structure-tremorzilla-arena"
  - "recipe-summon-tremorzilla"
sources:
  - title: "Dữ liệu trong game Trip Monogatari 26.3"
    type: "in-game"
    accessedAt: "2026-12-24"
updatedAt: "2026-12-24"
---

## Tổng Quan
**Tremorzilla** là Boss **WORLD_BOSS (Tier 4)** thuộc hệ thống **20 trận Boss (22 mô hình 3D)** của Trip Monogatari. Toàn bộ đòn đánh đều có tín hiệu cảnh báo rõ ràng (kỹ năng thường báo trước khoảng **0.8 giây**, tuyệt kỹ báo trước khoảng **1.4 giây**), sau mỗi tuyệt kỹ Boss sẽ có khoảng **3 giây nghỉ** để người chơi phản công.

## Vị Trí & Cách Gặp
Ném (Q) [Lõi Hạt Nhân Sơ Khai] lên Bàn Tế Triệu Hồi tại Đấu Trường La Mã Cổ Đại Tremorzilla (51×23×37).

Triệu hồi bằng cách ném **Thanh Nhiên Liệu Uranium** lên Bàn Tế tại **Đấu Trường La Mã Cổ Đại Tremorzilla** (2 tầng khán đài rộng quanh sân cát).

## Diễn Biến Theo Giai Đoạn & Mẹo Chiến Đấu
- **Đổi mục tiêu thông minh (tổ đội):** Khi đánh nhiều người, Boss ưu tiên xoay sang mục tiêu khác còn trong tầm sau mỗi lượt chiêu — hãy luân phiên hút sự chú ý và giữ đội hình hợp lý.
- **Nhịp Phase:** Boss chuyển giai đoạn rõ rệt theo mốc máu (**Phase 2 < 65% HP**, mở khóa **Tuyệt Kỹ < 45% HP**, **Cuồng Nộ < 35% HP**).
- **Kinh nghiệm thực chiến:** Tremorzilla là bài kiểm tra đọc tín hiệu đỉnh cao: thuộc lòng vệt sáng dọc đuôi (Hơi Thở) và vòng xanh **5–7 block** (Tan Chảy Lò Phản Ứng) sẽ biến trận đấu thành màn múa né cực mãn nhãn.

## Trang Bị & Chuẩn Bị Khuyên Dùng
- Bộ giáp cuối game (WHQ V2 / Netherite phù phép tối đa), **Bùa Hộ Mệnh** dự phòng và thuốc Kháng Lửa + Tốc Độ.
- Để nhận phần thưởng tổ đội, mỗi thành viên cần đạt ít nhất **10% tổng điểm đóng góp** và tối thiểu **25 điểm** (tính cả sát thương, hồi máu và chặn đòn).
- Chú ý **cửa sổ hồi thế (Recovery)** sau các chiêu lớn — đây là lúc lý tưởng để dồn sát thương tối đa!
