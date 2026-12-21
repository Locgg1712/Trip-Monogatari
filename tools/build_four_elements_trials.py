#!/usr/bin/env python3
"""
Trip Monogatari (Paper 26.3 · 100% Datapack-First)
Four Elements V3.0 — Complete Branching Dialogues, 4x5=20 Trial Stages & Recognition Rituals.

Strictly implements specs/four_elements/00..04:
  - Strict Role Lock:
      * 4 Spirits (Eternal Flame, Nymara, Zephyra, Terrava): ZERO combat/damage/death; conduct
        Ancient Turtles lore & philosophy dialogues, direct seekers to Sentinels, conduct Recognition
        Rituals, and SOLELY grant Spirit Souls.
      * 4 Sentinels (Ignis Warden, Tideborn Warden, Gale Sentinel, Rootwarden): Immortal, NEVER grant
        Spirit Souls; conduct fair 5-stage (A..E) non-destructive trials with checkpoints (0..5),
        auto-hints (L1 at 2 fails, L2 at 4 fails), and set SENTINEL_CONFIRMED (state=5).
  - Full 20 distinct interactive trial stages (A..E x 4 elements), multiplayer-isolated by tm.pid.
  - Native MC 26.3 dialog trees (spirit_<el>_*.json & sentinel_<el>_*.json).
  - Seamless bridge to TripMonogatariCore SQLite v5 (tm.spirit_sentinel_confirmed.<EL>,
    tm.spirit_trial_done.<EL>, tm.spirit_soul_granted.<EL>).
"""
from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DP = ROOT / "datapack" / "trip_monogatari" / "data" / "trip_monogatari"
DP_FN = DP / "function"
DP_DLG = DP / "dialog"


def write_fn(path: Path, lines: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def write_json(path: Path, obj: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


@dataclass(frozen=True)
class ElemSpec:
    idx: int                 # 1=fire, 2=water, 3=air, 4=earth
    el: str                  # fire | water | air | earth
    el_upper: str            # FIRE | WATER | AIR | EARTH
    el_vi: str
    color: str
    spirit_id: str           # eternal_flame | nymara | zephyra | terrava
    spirit_name: str
    spirit_title: str
    sentinel_id: str         # ignis_warden | tideborn_warden | gale_sentinel | rootwarden
    sentinel_name: str
    region_name: str
    spirit_point: str
    trial_zone: str
    trial_title: str
    soul_loot: str           # spirit_soul_flame | tide | gale | stone
    soul_name: str
    legacy_done_obj: str     # tm.sr_cinder_done etc.
    turtles_lore: str
    philosophy: str
    blessing_quote: str
    particle: str
    sound_chime: str
    stages: tuple[tuple[str, str, str, str, str], ...]  # (code a..e, name, intro, hint1, hint2)


ELEMS: tuple[ElemSpec, ...] = (
    ElemSpec(
        1, "fire", "FIRE", "Hỏa", "#FF9638",
        "eternal_flame", "Eternal Flame", "Ngọn Lửa Sơ Khai — Linh Thể Hỏa",
        "ignis_warden", "Ignis Warden", "Verdant Ember Sanctum", "Ember Altar", "The Crucible of Resolve",
        "The Trial of Resolve (Thử Thách Ý Chí)", "spirit_soul_flame", "Spirit Soul: Flame", "tm.sr_cinder_done",
        "Thuở xa xưa, loài người sống dưới sự che chở của các Cổ Quy (Ancient Turtles) và được ban cho khả năng kết nối với dòng chảy nguyên tố. Khi trưởng thành, nhân loại dần rời đi để tự dựng nên nền văn minh của riêng mình (Cuộc Rời Đi Lớn), mang theo hơi ấm bếp lửa đầu tiên. Ta — Eternal Flame — lưu giữ ký ức về ngọn lửa sơ khai ấy trong Linh Giới.",
        "Ngọn lửa mạnh nhất không phải ngọn lửa thiêu rụi tất cả, mà là ngọn lửa biết mình cần bảo vệ điều gì. Sức mạnh thiếu kiểm soát chỉ còn tro tàn. Ta không chiến đấu với người tìm đường — hãy đến gặp Ignis Warden tại The Crucible of Resolve để chứng minh ý chí và sự điềm tĩnh của ngươi.",
        "Ngọn lửa của ngươi không còn cuồng nộ vô định — nó đã biết sưởi ấm và bảo hộ. Hãy đón nhận Spirit Soul: Flame và mang tới Điện Tâm Linh (Heart of Spirits).",
        "minecraft:flame", "minecraft:block.bell.resonate",
        (
            ("a", "Walk Through Ash", "Băng qua Hành Lang Tro Nóng: quan sát 3 lỗ thông nhiệt (tro bay ngược + tiếng lửa nổ 1.5s trước khi phun), nấp ở hốc an toàn rồi chạm Bếp Lò Cuối.", "Chờ tiếng lửa nổ và đợt phun đi qua rồi hãy tiến tới hốc trú ẩn kế tiếp.", "Chạm vào 3 hốc an toàn hoặc đi thẳng tới Bếp Lò cuối hành lang khi lỗ nhiệt đang ở pha tắt!"),
            ("b", "The Fading Flame", "Phân biệt 3 Lõi Than Thật (ánh lửa vàng dịu + tiếng chuông nhẹ) giữa 5 lõi trong phòng; tránh 2 lõi giả (khói đỏ hỗn loạn).", "Lõi thật tỏa hạt FLAME vàng đều đặn; lõi giả bốc khói LAVA/LARGE_SMOKE thất thường.", "Quan sát tên lõi lấp lánh vàng dịu và chạm đúng 3 Lõi Thật để đặt lên bệ."),
            ("c", "The Three Hearths", "Đọc phù điêu trên tường (Ấm Áp → Rèn Luyện → Tái Sinh) và thắp 3 Lò Hỏa đúng thứ tự đó.", "Thứ tự chuẩn: [1] Bếp Ấm Áp → [2] Lò Rèn Luyện → [3] Ngọn Lửa Tái Sinh.", "Chạm đúng theo số thứ tự 1 → 2 → 3; sai thứ tự chỉ đặt lại Giai đoạn C."),
            ("d", "Controlled Inferno", "Lò rèn đang quá nhiệt! Điều chỉnh 3 Van Áp Suất để giữ đồng hồ Nhiệt Lượng nằm gọn trong vùng an toàn (40–60) suốt 12 giây.", "Dùng Van Xả (-12) khi nhiệt cao >60, Van Bơm (+10) khi nhiệt thấp <40, và Van Ổn Định đưa về 50.", "Giữ điểm nhiệt trong khoảng 40..60 liên tục 12 giây; không cần tấn công ai cả!"),
            ("e", "The Final Ember", "Hộ tống Ngọn Lửa Mong Manh vượt qua 3 Trạm Chắn Gió Tro tới Bếp Lò Đích. Khi nghe cảnh báo gió tro, hãy NGỒI (Sneak) che lửa hoặc đóng Cửa Chắn Gió!", "Mỗi khi gió tro nổi lên (cảnh báo đỏ), giữ phím Shift (Sneak) hoặc chạm Cửa Chắn Gió gần nhất.", "Chạm lần lượt 3 Trạm Chắn Gió và giữ Shift khi có cơn gió tro để lửa không tắt!"),
        ),
    ),
    ElemSpec(
        2, "water", "WATER", "Thủy", "#6EE7F8",
        "nymara", "Nymara", "Người Giữ Thủy Triều Sống — Linh Thể Thủy",
        "tideborn_warden", "Tideborn Warden", "Moonwell Sanctuary", "Moonwell", "The Drowned Confluence",
        "The Trial of Adaptation (Thử Thách Thích Nghi)", "spirit_soul_tide", "Spirit Soul: Tide", "tm.sr_nymara_done",
        "Dưới sự dẫn dắt của các Cổ Quy (Ancient Turtles), những cộng đồng ven sông và ven biển đầu tiên học cách sống hòa hợp với mưa, dòng chảy và thủy triều trước Cuộc Rời Đi Lớn. Ta — Nymara — không phải Cổ Quy, mà là Linh Thể lưu giữ dòng ký ức trong trẻo ấy.",
        "Nước không cần chiến thắng bằng cách chống lại mọi thứ. Khi gặp đá lớn, nước chọn chảy vòng quanh và tìm lối đi mới. Hãy tới gặp Tideborn Warden tại The Drowned Confluence để lắng nghe dòng chảy và chứng minh sự kiên nhẫn của ngươi.",
        "Ngươi đã biết lắng nghe nhịp điệu mặt hồ thay vì vùng vẫy ngược dòng. Hãy đón nhận Spirit Soul: Tide và mang tới Điện Tâm Linh (Heart of Spirits).",
        "minecraft:bubble_pop", "minecraft:block.amethyst_block.chime",
        (
            ("a", "Changing Currents", "Quan sát hướng bọt khí và hạt nước trôi qua 3 Cửa Cống; mở 3 cửa cống thuận theo chiều dòng chảy (Thượng Nguồn → Hợp Lưu → Hạ Nguồn).", "Mở theo đúng chiều nước chảy: Cổng #1 Thượng Nguồn → Cổng #2 Hợp Lưu → Cổng #3 Hạ Nguồn.", "Đừng bơi ngược dòng — chạm lần lượt Cửa Cống #1, #2 rồi #3 theo thứ tự."),
            ("b", "The Four Reflections", "Xoay 4 Gương Nước quanh hồ sao cho cả 4 tia sáng mặt trăng cùng hội tụ về tâm hồ (mỗi gương xoay tới mức [Hội Tụ]).", "Mỗi lần chạm một Gương Nước sẽ xoay 90°; nghe tiếng chuông pha lê nghĩa là gương đó đã khớp!", "Xoay lần lượt Gương Bắc, Đông, Nam, Tây cho tới khi cả 4 đều hiện [✦ Đã Hội Tụ]."),
            ("c", "The Sinking Archive", "Thu thập 3 Lăng Kính Ký Ức trong kho lưu trữ ngập nước (tự động cấp Thở Dưới Nước gần túi khí) và đặt lên Bệ Khô.", "Chạm các Túi Khí Sáng nếu cần hồi hơi thở, sau đó thu đủ 3 Lăng Kính rồi chạm Bệ Lưu Trữ.", "Không bao giờ bị chết đuối oan — lấy 3 Lăng Kính Ký Ức và mang về Bệ Lưu Trữ trung tâm."),
            ("d", "The Balanced Flow", "Điều chỉnh 3 Van Hồ Chứa để cân bằng lượng nước vào/ra nằm trong dải ổn định (40–60) suốt 10 giây.", "Nếu mực nước >60 hãy mở Van Xả; nếu <40 hãy mở Van Cấp; dùng Van Điều Tiết để giữ mức 50.", "Giữ đồng hồ dòng chảy ở mức 40..60 liên tục 10 giây."),
            ("e", "Still Water", "Lõi Hồ Trăng luân phiên giữa Sóng Xao Động và Khoảnh Khắc Tĩnh Lặng (tiếng chuông pha lê + vòng ánh sáng trắng). Chỉ chạm Lõi Hồ 3 lần đúng lúc Tĩnh Lặng!", "Đừng vội vàng chạm khi nước đang nổi sóng — chờ tiếng chuông trong trẻo và chữ [✦ MẶT HỒ TĨNH LẶNG].", "Chạm Lõi Hồ Trăng 3 lần vào đúng pha Tĩnh Lặng để hoàn tất thử thách!"),
        ),
    ),
    ElemSpec(
        3, "air", "AIR", "Phong", "#C8FFF2",
        "zephyra", "Zephyra", "Tiếng Nói Bên Kia Chân Trời — Linh Thể Phong",
        "gale_sentinel", "Gale Sentinel", "Skyborne Monastery", "Eye of the Gale", "The Unbound Aerie",
        "The Trial of Freedom (Thử Thách Tự Do)", "spirit_soul_gale", "Spirit Soul: Gale", "tm.sr_zephyra_done",
        "Vào thời khắc nhân loại ngước nhìn vượt khỏi những vùng đất được Cổ Quy (Ancient Turtles) che chở để hướng ra chân trời rộng mở trong Cuộc Rời Đi Lớn, làn gió đầu tiên đã mang theo khát vọng tự do ấy. Ta — Zephyra — gìn giữ hơi thở tự do có trách nhiệm đó.",
        "Tự do không phải là chạy trốn hay liều lĩnh nhảy vào khoảng không mù quáng. Tự do là biết lắng nghe chiều gió, cân nhắc lựa chọn và biết khi nào nên nương theo luồng khí. Hãy gặp Gale Sentinel tại The Unbound Aerie (không cần Elytra!).",
        "Ngươi đã biết lắng nghe tiếng gió và chọn tự do đi kèm tỉnh thức. Hãy đón nhận Spirit Soul: Gale và mang tới Điện Tâm Linh (Heart of Spirits).",
        "minecraft:cloud", "minecraft:block.amethyst_block.chime",
        (
            ("a", "Listen to the Wind", "Lắng nghe tiếng chuông gió & quan sát luồng mây/lá bay để bước qua đúng Cổng Gió Thật trong 3 lượt (sai cổng gió sẽ nhẹ nhàng đẩy lại).", "Cổng Gió Thật luôn tỏa luồng hạt mây sáng và vang tiếng chuông pha lê đều đặn.", "Quan sát tên cổng có dấu hiệu gió thuận và chạm đúng Cổng Gió Thật 3 lần."),
            ("b", "The Unseen Path", "Cầu Gió Ẩn hiện ra theo từng nhịp luồng khí (có lưới cứu hộ tự đẩy lên nếu trượt chân — 0 sát thương rơi). Chạm đủ 4 Trụ Mây sang Đài Quan Sát!", "Bước lần lượt qua 4 Trụ Mây khi luồng gió xanh thổi ngang; rơi xuống sẽ được gió nâng an toàn về điểm dừng.", "Chạm liên tiếp Trụ Mây #1 → #2 → #3 → #4 để tới Đài Quan Sát."),
            ("c", "The Three Horizons", "Xoay 3 Thấu Kính Bầu Trời căn thẳng hàng với 3 địa danh tu viện trên chân trời (Đỉnh Bắc, Tháp Đông, Chuông Nam).", "Chạm từng Thấu Kính cho tới khi vang tiếng chuông cộng hưởng [✦ Đã Căn Chân Trời].", "Căn đủ cả 3 Thấu Kính Bầu Trời cho tới khi đồng thanh ngân vang."),
            ("d", "Choose Your Route", "Cầu phân nhánh trước mắt: chọn [Lối Ngắn Gió Mạnh] (quan sát nhịp gió) hoặc [Lối Dài Êm Ả] (bền bỉ từng bước). Cả hai đều hợp lệ — Gale Sentinel trân trọng lý do chọn lựa của ngươi!", "Không có lựa chọn sai ở đây: chọn 1 trong 2 lối rồi chạm Trạm Đích của lối đó.", "Chạm 1 trong 2 cổng nhánh (Ngắn hoặc Dài) và hoàn tất các điểm dừng trên nhánh đã chọn."),
            ("e", "The Open Sky", "Nương theo luồng khí nâng (không cần Elytra!) tới Đỉnh Mắt Gió — trước cú nhảy cuối, hãy chọn kích hoạt [Dây Neo Gió An Toàn] thay vì nhảy liều lĩnh!", "Đừng vội nhảy vào khoảng không khi chưa buộc Dây Neo Gió! Kích hoạt Dây Neo Gió trước rồi chạm Cột Mắt Gió.", "Bước 1: Chạm [Dây Neo Gió An Toàn]. Bước 2: Chạm [Cột Mắt Gió] để hoàn thành!"),
        ),
    ),
    ElemSpec(
        4, "earth", "EARTH", "Thổ", "#86EFAC",
        "terrava", "Terrava", "Trái Tim Dưới Rễ Cổ — Linh Thể Thổ",
        "rootwarden", "Rootwarden", "Rootbound Citadel", "The Deep Foundation", "The Buried Foundation",
        "The Trial of Endurance (Thử Thách Kiên Định)", "spirit_soul_stone", "Spirit Soul: Stone", "tm.sr_terrava_done",
        "Sau Cuộc Rời Đi Lớn rời khỏi vùng đất của các Cổ Quy (Ancient Turtles), loài người đặt những viên đá nền móng đầu tiên, dựng nên mái ấm và bám rễ vào đất mẹ. Ta — Terrava — lưu giữ ký ức về sự bền bỉ, trách nhiệm và nền móng sống ấy.",
        "Vững chãi không có nghĩa là cố chấp đập phá mọi chướng ngại. Kẻ mạnh thật sự biết nâng đỡ, sửa chữa và để lại nền móng bền vững cho người đi sau. Hãy đến gặp Rootwarden tại The Buried Foundation (không cần đào phá block!).",
        "Ngươi đã chọn nâng đỡ nền móng chung thay vì lợi ích ngắn hạn. Hãy đón nhận Spirit Soul: Stone và mang tới Điện Tâm Linh (Heart of Spirits).",
        "minecraft:happy_villager", "minecraft:block.amethyst_block.chime",
        (
            ("a", "Read the Foundation", "Kiểm tra 4 Cột Trụ Nứt (rung chấn giảm dần từ cột yếu nhất) và gia cố chúng theo đúng thứ tự chịu lực 1 → 2 → 3 → 4.", "Luôn gia cố cột rung mạnh nhất trước: Cột Nứt #1 → #2 → #3 → #4.", "Chạm đúng thứ tự 4 Cột Trụ từ #1 tới #4; chạm sai chỉ đặt lại Giai đoạn A."),
            ("b", "Restore the Roots", "Xoay 6 Nút Mạch Rễ để nối liền dòng năng lượng lục bảo từ lõi cổ thụ ra các trụ biên.", "Mỗi lần chạm một Nút Mạch Rễ sẽ xoay góc kết nối; khi sáng xanh lục bảo là đã thông mạch!", "Chạm từng Nút Mạch Rễ (#1..#6) cho tới khi cả 6 đều hiện [✦ Mạch Thông]."),
            ("c", "Weight of the Stone", "Nâng và đặt 4 Khối Đá Đối Trọng ảo (chạm để mang/đặt — không cần cuốc!) lên 4 Bệ Cân Bằng.", "Chạm [Kho Đá Đối Trọng] để nâng 1 khối đá ảo, rồi chạm vào 1 trong 4 Bệ Cân Bằng chưa có đá.", "Lặp lại 4 lần: lấy đá ảo từ Kho Đối Trọng → đặt lên 4 Bệ Cân Bằng."),
            ("d", "The Living Foundation", "Bảo vệ Lõi Địa Mạch qua 3 đợt địa chấn (cảnh báo rung + bụi đá): chạm Trụ Gia Cố đang phát sáng trước khi cơn chấn động giáng xuống — KHÔNG cần đánh quái!", "Khi có cảnh báo địa chấn, chạy nhanh tới chạm [Trụ Gia Cố Sáng] để giữ vững Lõi Địa Mạch.", "Gia cố thành công 3 đợt địa chấn liên tiếp để hoàn thành Giai đoạn D!"),
            ("e", "What You Leave Behind", "Ngươi chỉ còn đúng 2 Lõi Khóa cho 3 công trình: [Nền Móng Trung Tâm], [Cầu Đá Chung], và [Hầm Kho Báu Lối Tắt]. Hãy chọn điều ngươi muốn để lại cho thành trì!", "Hãy nghĩ đến triết lý của Thổ: nâng đỡ nền móng chung bền vững thay vì lối tắt ích kỷ.", "Đặt cả 2 Lõi Khóa vào [Nền Móng Trung Tâm] và [Cầu Đá Chung] (bỏ qua Hầm Ích Kỷ)!"),
        ),
    ),
)

# Trigger code map for `tm_spirit` trigger:
#   1..4  : legacy Spirit Journal buttons (Status, Recover Soul, Reissue Gems, Reset/Return)
#   10+e*10 + act:
#     Fire (e=1): 20..29 | Water (e=2): 30..39 | Air (e=3): 40..49 | Earth (e=4): 50..59
#     act=0: Open Spirit Meet Dialog
#     act=1: Open Spirit Turtles Lore
#     act=2: Open Spirit Philosophy
#     act=3: Go to Sentinel Trial Zone (sets state>=3, spawns sentinel if missing, teleports gently to Trial Zone)
#     act=4: Start / Resume Trial from Checkpoint (at Sentinel)
#     act=5: Show Contextual Hint (L1/L2)
#     act=6: Reset Current Stage cleanly (keeps checkpoint!)
#     act=7: Return to Spirit Altar from Sentinel Trial Zone
#     act=8: Execute Spirit Recognition Ritual & Grant Spirit Soul (ONLY when state==5/6 & sentinel_confirmed!)
#     act=9: Open Sentinel Hub Dialog


def trig_code(e_idx: int, act: int) -> int:
    return (e_idx + 1) * 10 + act


def build_dialogs_for_elem(s: ElemSpec) -> None:
    el = s.el
    # 1. Spirit First Meet / Main Hub Dialog
    write_json(DP_DLG / f"spirit_{el}_meet.json", {
        "type": "minecraft:multi_action",
        "title": {"text": s.spirit_title, "color": s.color, "bold": True},
        "body": [{
            "type": "minecraft:plain_message",
            "contents": {
                "text": f"Chào người tìm đường đã đặt chân tới {s.spirit_point} ({s.region_name}).\n\nTa là {s.spirit_name} — Linh Thể gìn giữ dòng chảy nguyên tố {s.el_vi}. Ta không chiến đấu và cũng không ban phát sức mạnh một cách mù quáng.\n\nNếu ngươi muốn nhận {s.soul_name}, hãy trò chuyện để hiểu về nguồn cội, rồi bước tới {s.trial_zone} để {s.sentinel_name} dẫn dắt 5 giai đoạn của {s.trial_title}.",
                "color": "white",
            },
        }],
        "columns": 2,
        "actions": [
            {"label": {"text": "🐢 Hỏi về Kỷ Nguyên Cổ Quy", "color": "gold"}, "action": {"type": "minecraft:run_command", "command": f"trigger tm_spirit set {trig_code(s.idx, 1)}"}},
            {"label": {"text": f"✦ Triết Lý Nguyên Tố {s.el_vi}", "color": s.color}, "action": {"type": "minecraft:run_command", "command": f"trigger tm_spirit set {trig_code(s.idx, 2)}"}},
            {"label": {"text": f"◈ Tới Gặp {s.sentinel_name} (Vào Thử Thách)", "color": "green"}, "action": {"type": "minecraft:run_command", "command": f"trigger tm_spirit set {trig_code(s.idx, 3)}"}},
            {"label": {"text": "📜 Đóng Hội Thoại", "color": "gray"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_spirit set 1"}},
        ],
    })

    # 2. Spirit Ancient Turtles Lore
    write_json(DP_DLG / f"spirit_{el}_turtles.json", {
        "type": "minecraft:multi_action",
        "title": {"text": f"🐢 {s.spirit_name} — Ký Ức Cổ Quy", "color": "gold", "bold": True},
        "body": [{"type": "minecraft:plain_message", "contents": {"text": s.turtles_lore, "color": "white"}}],
        "columns": 2,
        "actions": [
            {"label": {"text": f"✦ Nghe Triết Lý {s.el_vi}", "color": s.color}, "action": {"type": "minecraft:run_command", "command": f"trigger tm_spirit set {trig_code(s.idx, 2)}"}},
            {"label": {"text": f"◈ Tới Gặp {s.sentinel_name}", "color": "green"}, "action": {"type": "minecraft:run_command", "command": f"trigger tm_spirit set {trig_code(s.idx, 3)}"}},
        ],
    })

    # 3. Spirit Philosophy
    write_json(DP_DLG / f"spirit_{el}_philosophy.json", {
        "type": "minecraft:multi_action",
        "title": {"text": f"✦ {s.spirit_name} — Triết Lý {s.el_vi}", "color": s.color, "bold": True},
        "body": [{"type": "minecraft:plain_message", "contents": {"text": s.philosophy, "color": "white"}}],
        "columns": 2,
        "actions": [
            {"label": {"text": f"◈ Tới Gặp {s.sentinel_name} (Nhận Thử Thách)", "color": "green"}, "action": {"type": "minecraft:run_command", "command": f"trigger tm_spirit set {trig_code(s.idx, 3)}"}},
            {"label": {"text": "🐢 Hỏi về Cổ Quy", "color": "gold"}, "action": {"type": "minecraft:run_command", "command": f"trigger tm_spirit set {trig_code(s.idx, 1)}"}},
        ],
    })

    # 4. Spirit Return Incomplete (before Sentinel confirmation)
    write_json(DP_DLG / f"spirit_{el}_incomplete.json", {
        "type": "minecraft:multi_action",
        "title": {"text": f"✦ {s.spirit_name} — Thử Thách Chưa Trọn Vẹn", "color": s.color, "bold": True},
        "body": [{
            "type": "minecraft:plain_message",
            "contents": {
                "text": f"Ta cảm nhận bước chân ngươi đã chạm tới {s.trial_zone}, nhưng {s.sentinel_name} chưa gửi ấn chứng hoàn thành cả 5 giai đoạn của {s.trial_title}.\n\nĐừng vội nản lòng — tiến độ Checkpoint của ngươi luôn được giữ lại. Hãy quay lại cùng {s.sentinel_name} và hoàn tất hành trình!",
                "color": "white",
            },
        }],
        "columns": 2,
        "actions": [
            {"label": {"text": f"◈ Quay Lại Gặp {s.sentinel_name}", "color": "green"}, "action": {"type": "minecraft:run_command", "command": f"trigger tm_spirit set {trig_code(s.idx, 3)}"}},
            {"label": {"text": "✦ Nghe Lại Triết Lý", "color": s.color}, "action": {"type": "minecraft:run_command", "command": f"trigger tm_spirit set {trig_code(s.idx, 2)}"}},
        ],
    })

    # 5. Spirit Recognition Ritual Prompt (ONLY when SENTINEL_CONFIRMED == 5!)
    write_json(DP_DLG / f"spirit_{el}_recognize.json", {
        "type": "minecraft:multi_action",
        "title": {"text": f"✨ Nghi Thức Công Nhận — {s.spirit_name}", "color": "gold", "bold": True},
        "body": [{
            "type": "minecraft:plain_message",
            "contents": {
                "text": f"{s.sentinel_name} đã xác nhận ngươi hoàn thành trọn vẹn 5 giai đoạn của {s.trial_title}.\n\n\"{s.blessing_quote}\"\n\nNgươi có sẵn lòng đón nhận {s.soul_name} từ ta và mang nó tới Điện Tâm Linh (Heart of Spirits) để cử hành nghi thức liên kết?",
                "color": "white",
            },
        }],
        "columns": 1,
        "actions": [
            {"label": {"text": f"✨ Tiếp Nhận {s.soul_name} (Cử Hành Nghi Thức Công Nhận)", "color": "gold"}, "action": {"type": "minecraft:run_command", "command": f"trigger tm_spirit set {trig_code(s.idx, 8)}"}},
        ],
    })

    # 6. Spirit Post-Soul Blessing
    write_json(DP_DLG / f"spirit_{el}_blessed.json", {
        "type": "minecraft:multi_action",
        "title": {"text": f"✦ {s.spirit_name} — Chúc Phúc Cổ Xưa", "color": s.color, "bold": True},
        "body": [{
            "type": "minecraft:plain_message",
            "contents": {
                "text": f"Ngươi đã nhận được sự công nhận của ta cùng {s.soul_name}.\n\nHãy mang Linh Hồn ấy về Điện Tâm Linh (Heart of Spirits) và cầm trên tay chính để liên kết tại bệ {s.el_vi}. (Nếu vô tình thất lạc Linh Hồn trước khi liên kết, ngươi có thể khôi phục an toàn tại Nhật Ký Linh Giới.)",
                "color": "white",
            },
        }],
        "columns": 2,
        "actions": [
            {"label": {"text": "💎 Khôi Phục Spirit Soul (nếu mất)", "color": "aqua"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_spirit set 2"}},
            {"label": {"text": "⚡ Bảng Chỉnh Kỹ Năng Nguyên Tố", "color": "gold"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_skill_cfg set 1"}},
        ],
    })

    # 7. Sentinel Hub Dialog (Rules, Start/Resume Checkpoint, Hints, Reset Stage)
    stage_list_txt = "\n".join(f"  {i+1}. {st[1]}" for i, st in enumerate(s.stages))
    write_json(DP_DLG / f"sentinel_{el}_hub.json", {
        "type": "minecraft:multi_action",
        "title": {"text": f"◈ {s.sentinel_name} — {s.trial_title}", "color": s.color, "bold": True},
        "body": [{
            "type": "minecraft:plain_message",
            "contents": {
                "text": f"Ta là {s.sentinel_name}, Hộ Vệ của {s.trial_zone}. Ta không đánh bại ngươi và ngươi cũng không thể tiêu diệt ta — nơi này chỉ kiểm chứng phẩm chất qua 5 giai đoạn công bằng:\n\n{stage_list_txt}\n\n• Không mất đồ, không yêu cầu Elytra hay đào phá block.\n• Lưu Checkpoint tự động sau từng giai đoạn.\n• Ta chỉ xác nhận hoàn thành; chỉ {s.spirit_name} mới có quyền trao {s.soul_name}.",
                "color": "white",
            },
        }],
        "columns": 2,
        "actions": [
            {"label": {"text": "▶ Bắt đầu / Tiếp tục", "color": "green"}, "action": {"type": "minecraft:run_command", "command": f"trigger tm_spirit set {trig_code(s.idx, 4)}"}},
            {"label": {"text": "Gợi ý chặng này", "color": "yellow"}, "action": {"type": "minecraft:run_command", "command": f"trigger tm_spirit set {trig_code(s.idx, 5)}"}},
            {"label": {"text": "Làm lại chặng", "color": "aqua"}, "action": {"type": "minecraft:run_command", "command": f"trigger tm_spirit set {trig_code(s.idx, 6)}"}},
            {"label": {"text": f"↩ Về gặp {s.spirit_name}", "color": "gray"}, "action": {"type": "minecraft:run_command", "command": f"trigger tm_spirit set {trig_code(s.idx, 7)}"}},
        ],
    })

    # 8. Sentinel Confirmed Dialog (State == 5)
    write_json(DP_DLG / f"sentinel_{el}_confirmed.json", {
        "type": "minecraft:multi_action",
        "title": {"text": f"◈ {s.sentinel_name} — Đã Xác Nhận Thử Thách!", "color": "green", "bold": True},
        "body": [{
            "type": "minecraft:plain_message",
            "contents": {
                "text": f"Ngươi đã hoàn thành cả 5/5 giai đoạn của {s.trial_title} một cách trọn vẹn!\n\nTa đã đóng ấn xác nhận (SENTINEL_CONFIRMED) vào hành trình của ngươi. Ta không giữ {s.soul_name} — hãy quay trở về {s.spirit_point} gặp {s.spirit_name} để tiến hành Nghi Thức Công Nhận!",
                "color": "white",
            },
        }],
        "columns": 1,
        "actions": [
            {"label": {"text": f"✦ Về gặp {s.spirit_name}", "color": "gold"}, "action": {"type": "minecraft:run_command", "command": f"trigger tm_spirit set {trig_code(s.idx, 7)}"}},
        ],
    })


def build_element_trial_functions(s: ElemSpec) -> None:
    el = s.el
    base = DP_FN / "spirit_realm" / el

    # ------------------------------------------------------------------
    # Spirit functions: interact, goto_sentinel, return_from_sentinel, ritual
    # ------------------------------------------------------------------
    sp_dir = base / s.spirit_id
    write_fn(sp_dir / "spawn.mcfunction", [
        f"function trip_monogatari:spirit_realm/entities/{s.spirit_id}/spawn",
    ])

    write_fn(sp_dir / "interact.mcfunction", [
        f"# Interact with {s.spirit_name} (ZERO combat/damage — pure dialogue & Recognition Ritual!)",
        f"execute as @e[type=minecraft:marker,tag=tm.se_id.{s.spirit_id},distance=..8] run scoreboard players set @s tm.se_pose 1",
        f"playsound {s.sound_chime} player @s ~ ~ ~ 0.65 1.15",
        # Save Spirit Altar coordinates so player can always return cleanly from Trial Zone!
        "execute store result score @s tm.sp_alt_x run data get entity @s Pos[0] 1",
        "execute store result score @s tm.sp_alt_y run data get entity @s Pos[1] 1",
        "execute store result score @s tm.sp_alt_z run data get entity @s Pos[2] 1",
        f"execute unless score @s tm.elem_{el}_state matches 2.. run scoreboard players set @s tm.elem_{el}_state 2",
        f"execute if score @s tm.elem_{el}_state matches 7.. run return run dialog show @s trip_monogatari:spirit_{el}_blessed",
        f"execute if score @s tm.elem_{el}_state matches 5..6 if entity @s[tag=tm.spirit_sentinel_confirmed.{s.el_upper}] run return run dialog show @s trip_monogatari:spirit_{el}_recognize",
        f"execute if score @s tm.elem_{el}_state matches 3..4 run return run dialog show @s trip_monogatari:spirit_{el}_incomplete",
        f"dialog show @s trip_monogatari:spirit_{el}_meet",
    ])

    # The NBT marker rotates with its court. Both teleports use the west
    # landing pad, duplicated on all four axes in the template.
    court = f"@n[type=minecraft:marker,tag=tm.court.{el},distance=..36]"
    spirit = f"@n[type=minecraft:interaction,tag=tm.spirit_npc.{el},distance=..64]"
    near = f"@n[type=minecraft:interaction,tag=tm.spirit_npc.{el},distance=..6]"
    guard = f"@e[type=minecraft:interaction,tag=tm.sentinel_npc.{el},distance=..0.5]"
    ensure = f"trip_monogatari:spirit_realm/{el}/{s.sentinel_id}/ensure"
    from spirit_courts import MATERIALS
    _, _, _, _, lamp, stone = MATERIALS[el]
    unavailable = 'return run tellraw @s {"text":"Chưa tìm thấy sân hộ vệ. Hãy đến đền mới hoặc chờ khu vực tải xong.","color":"yellow"}'
    unsafe = 'return run tellraw @s {"text":"Bệ đáp bị chắn hoặc hỏng. Bạn vẫn ở vị trí an toàn.","color":"yellow"}'
    clear = [
        f"execute unless block ~ ~-1 ~ minecraft:{stone} run return 0",
        *[f"execute unless block ~{x} ~{y} ~{z} minecraft:air run return 0"
          for x in range(-1, 2) for z in range(-1, 2) for y in range(6)],
        f"execute unless entity {guard} run function trip_monogatari:spirit_realm/entities/{s.sentinel_id}/spawn",
        f"execute if entity {guard} run return 1",
        "return 0",
    ]
    write_fn(base / s.sentinel_id / "ensure.mcfunction", clear)

    def landing(target, dy):
        return [
            f"execute at {target} unless block ~-3 ~{dy-1} ~ minecraft:{lamp} run {unsafe}",
            *[f"execute at {target} unless block ~-3 ~{y} ~ minecraft:air run {unsafe}"
              for y in (dy, dy + 1)],
        ]

    write_fn(sp_dir / "goto_sentinel.mcfunction", [
        f"execute unless entity {near} run {unavailable}",
        f"execute unless entity {court} run {unavailable}",
        *landing(court, 0),
        f"execute at {court} unless function {ensure} run {unsafe}",
        f"execute at {court} run tp @s ~-3 ~ ~ facing ~ ~1 ~",
        f"execute unless score @s tm.elem_{el}_state matches 3.. run scoreboard players set @s tm.elem_{el}_state 3",
        "playsound minecraft:entity.enderman.teleport player @s ~ ~ ~ 0.5 1.3",
        f"dialog show @s trip_monogatari:sentinel_{el}_hub",
    ])

    write_fn(sp_dir / "return_to_spirit.mcfunction", [
        f"execute unless entity {spirit} run {unavailable}",
        *landing(spirit, -1),
        f"execute if score @s tm.sr_trial_id matches {s.idx} run function trip_monogatari:spirit_realm/trials/cleanup_player",
        f"execute at {spirit} run tp @s ~-3 ~-1 ~ facing ~ ~1 ~",
        f"playsound {s.sound_chime} player @s ~ ~ ~ 0.7 1.25",
    ])

    # Recognition Ritual — SOLELY Spirit grants Spirit Soul!
    write_fn(sp_dir / "ritual.mcfunction", [
        f"# Spirit Recognition Ritual — ONLY {s.spirit_name} can grant {s.soul_name} (NEVER Sentinel!)",
        f"execute unless score @s tm.elem_{el}_state matches 5..6 run return run tellraw @s [{{\"text\":\"[{s.spirit_name}] \",\"color\":\"{s.color}\",\"bold\":true}},{{\"text\":\"Ngươi cần hoàn thành 5 giai đoạn cùng {s.sentinel_name} trước khi nhận lễ công nhận.\",\"color\":\"yellow\"}}]",
        f"execute unless entity @s[tag=tm.spirit_sentinel_confirmed.{s.el_upper}] run return 0",
        f"execute if entity @s[tag=tm.spirit_soul_granted.{s.el_upper}] run return run dialog show @s trip_monogatari:spirit_{el}_blessed",
        f"execute store result score #soul tm.misc run loot give @s loot trip_monogatari:item/spirit/{s.soul_loot}",
        'execute unless score #soul tm.misc matches 1 run return run tellraw @s {"text":"Chưa trao được linh hồn. Hãy dọn hành trang và thử lại.","color":"yellow"}',
        f"scoreboard players set @s tm.elem_{el}_state 7",
        f"scoreboard players set @s {s.legacy_done_obj} 1",
        f"tag @s add tm.spirit_trial_done.{s.el_upper}",
        f"tag @s add tm.spirit_soul_granted.{s.el_upper}",
        f"execute as @e[type=minecraft:marker,tag=tm.se_id.{s.spirit_id},distance=..12] run scoreboard players set @s tm.se_pose 2",
        f"particle {s.particle} ~ ~1.8 ~ 1.4 1.2 1.4 0.08 45",
        f"particle minecraft:end_rod ~ ~2.0 ~ 1.0 1.0 1.0 0.05 24",
        "playsound minecraft:block.bell.resonate player @a[distance=..24] ~ ~ ~ 1.0 1.1",
        "playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 0.9 1.05",
        f'title @s title {{"text":"✦ {s.soul_name}","color":"{s.color}","bold":true}}',
        f'title @s subtitle {{"text":"{s.spirit_name} đã công nhận bạn!","color":"white"}}',
        f'tellraw @s [{{"text":"[{s.spirit_name}] ","color":"{s.color}","bold":true}},{{"text":"\\"{s.blessing_quote}\\"","color":"yellow","italic":true}}]',
    ])

    # ------------------------------------------------------------------
    # Sentinel functions: interact, trial_start, hint, reset, confirm, stage_a..e
    # ------------------------------------------------------------------
    sn_dir = base / s.sentinel_id
    write_fn(sn_dir / "spawn.mcfunction", [
        f"function trip_monogatari:spirit_realm/entities/{s.sentinel_id}/spawn",
    ])

    write_fn(sn_dir / "interact.mcfunction", [
        f"# Interact with {s.sentinel_name} (Fair guardian — NEVER grants Spirit Soul!)",
        f"execute as @e[type=minecraft:marker,tag=tm.se_id.{s.sentinel_id},distance=..10] run scoreboard players set @s tm.se_pose 1",
        f"playsound {s.sound_chime} player @s ~ ~ ~ 0.65 0.95",
        f"execute if score @s tm.elem_{el}_state matches 5.. run return run dialog show @s trip_monogatari:sentinel_{el}_confirmed",
        f"dialog show @s trip_monogatari:sentinel_{el}_hub",
    ])

    write_fn(sn_dir / "trial_start.mcfunction", [
        f"# Start or Resume {s.trial_title} from player's saved checkpoint (tm.trial_cp 0..4)",
        f"execute if score @s tm.elem_{el}_state matches 5.. run return run dialog show @s trip_monogatari:sentinel_{el}_confirmed",
        f"execute unless entity {court} run {unavailable}",
        "execute unless score @s tm.pid matches 1.. run function trip_monogatari:survival/assign_pid",
        # Migrate an active pre-upgrade checkpoint only to its own element.
        f"execute if score @s tm.sr_trial_id matches {s.idx} unless score @s tm.cp_{el} matches 0..5 run scoreboard players operation @s tm.cp_{el} = @s tm.trial_cp",
        f"execute unless score @s tm.cp_{el} matches 0..4 run scoreboard players set @s tm.cp_{el} 0",
        f"scoreboard players operation @s tm.trial_cp = @s tm.cp_{el}",
        f"execute unless score @s tm.sr_trial_id matches {s.idx} run scoreboard players set @s tm.trial_fails 0",
        f"scoreboard players set @s tm.elem_{el}_state 4",
        f"scoreboard players set @s tm.sr_trial_id {s.idx}",
        "execute unless score @s tm.trial_cp matches 0..4 run scoreboard players set @s tm.trial_cp 0",
        "execute store result score @s tm.sr_chk_x run data get entity @s Pos[0] 1",
        "execute store result score @s tm.sr_chk_y run data get entity @s Pos[1] 1",
        "execute store result score @s tm.sr_chk_z run data get entity @s Pos[2] 1",
        f"execute if score @s tm.trial_cp matches 0 run return run function trip_monogatari:spirit_realm/{el}/{s.sentinel_id}/stage_a_start",
        f"execute if score @s tm.trial_cp matches 1 run return run function trip_monogatari:spirit_realm/{el}/{s.sentinel_id}/stage_b_start",
        f"execute if score @s tm.trial_cp matches 2 run return run function trip_monogatari:spirit_realm/{el}/{s.sentinel_id}/stage_c_start",
        f"execute if score @s tm.trial_cp matches 3 run return run function trip_monogatari:spirit_realm/{el}/{s.sentinel_id}/stage_d_start",
        f"execute if score @s tm.trial_cp matches 4 run return run function trip_monogatari:spirit_realm/{el}/{s.sentinel_id}/stage_e_start",
    ])

    # Contextual Hint L1 / L2
    hint_lines = [
        f"# Contextual Hint for {s.sentinel_name} (Hint L1 always/at 2 fails, Hint L2 detailed at >=4 fails)",
        f"playsound {s.sound_chime} player @s ~ ~ ~ 0.6 1.35",
    ]
    for st_i, (code, sname, _intro, h1, h2) in enumerate(s.stages, start=1):
        hint_lines.append(
            f'execute if score @s tm.sr_trial_stage matches {st_i} unless score @s tm.trial_fails matches 4.. run tellraw @s [{{"text":"[Gợi Ý L1 — {sname}] ","color":"yellow","bold":true}},{{"text":"{h1}","color":"white"}}]'
        )
        hint_lines.append(
            f'execute if score @s tm.sr_trial_stage matches {st_i} if score @s tm.trial_fails matches 4.. run tellraw @s [{{"text":"[Gợi Ý L2 — {sname}] ","color":"gold","bold":true}},{{"text":"{h2}","color":"white"}}]'
        )
    hint_lines.append(
        f'execute unless score @s tm.sr_trial_stage matches 1..5 run tellraw @s [{{"text":"[{s.sentinel_name}] ","color":"{s.color}","bold":true}},{{"text":"Hãy bấm Bắt Đầu / Tiếp Tục Thử Thách để vào giai đoạn kế tiếp!","color":"white"}}]'
    )
    write_fn(sn_dir / "hint.mcfunction", hint_lines)

    write_fn(sn_dir / "reset.mcfunction", [
        f"# Safe stage-local reset for {s.trial_title} (NEVER wipes saved checkpoint!)",
        "function trip_monogatari:spirit_realm/trials/cleanup_player",
        f'tellraw @s [{{"text":"[{s.sentinel_name}] ","color":"{s.color}","bold":true}},{{"text":"Đã đặt lại giai đoạn hiện tại một cách an toàn — tiến độ Checkpoint vẫn được giữ nguyên!","color":"yellow"}}]',
        f"function trip_monogatari:spirit_realm/{el}/{s.sentinel_id}/trial_start",
    ])

    write_fn(sn_dir / "confirm.mcfunction", [
        f"# Sentinel Confirmation (state=5, SENTINEL_CONFIRMED) — NEVER grants Spirit Soul!",
        "function trip_monogatari:spirit_realm/trials/cleanup_player",
        f"scoreboard players set @s tm.elem_{el}_state 5",
        "scoreboard players set @s tm.trial_cp 5",
        f"scoreboard players set @s tm.cp_{el} 5",
        "scoreboard players set @s tm.sr_trial_id 0",
        "scoreboard players set @s tm.sr_trial_stage 0",
        "scoreboard players set @s tm.trial_fails 0",
        f"tag @s add tm.spirit_sentinel_confirmed.{s.el_upper}",
        f"execute as @e[type=minecraft:marker,tag=tm.se_id.{s.sentinel_id},distance=..24] run scoreboard players set @s tm.se_pose 2",
        f"particle {s.particle} ~ ~1.8 ~ 1.2 1.0 1.2 0.06 36",
        "playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 0.85 1.2",
        f'title @s title {{"text":"Hoàn tất 5/5","color":"green","bold":true}}',
        f'title @s subtitle {{"text":"Về gặp {s.spirit_name} nhận hồn","color":"{s.color}"}}',
        f"dialog show @s trip_monogatari:sentinel_{el}_confirmed",
    ])

    # Helper to summon a player-isolated interactive node with floating text + optional item_display
    def node_summon(dx: int, dy: int, dz: int, stage_num: int, idx_num: int, label: str, col: str, item_id: str | None = None, extra_tag: str = "") -> list[str]:
        et = f',"{extra_tag}"' if extra_tag else ""
        lines = [
            f'summon minecraft:interaction ~{dx} ~{dy} ~{dz} {{Tags:["tm.spirit_interact","tm.spirit_trial_node","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_el_{el}","tm.tr_st_{stage_num}","tm.tr_idx_{idx_num}"{et},"smithed.entity"],width:1.4f,height:1.9f,response:true}}',
            f"scoreboard players operation @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid",
            f"scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.tr_el {s.idx}",
            f"scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.tr_st {stage_num}",
            f"scoreboard players set @e[type=minecraft:interaction,tag=tm.tr_new,distance=..32] tm.sr_node_id {idx_num}",
            f'summon minecraft:text_display ~{dx} ~{dy+1.7} ~{dz} {{Tags:["tm.spirit_trial_vis","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_lbl_{stage_num}_{idx_num}"{et},"smithed.entity"],billboard:"center",background:1073741824,text:{{text:"{label}",color:"{col}",bold:true}}}}',
            f"scoreboard players operation @e[type=minecraft:text_display,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid",
        ]
        if item_id:
            lines.append(
                f'summon minecraft:item_display ~{dx} ~{dy+0.8} ~{dz} {{Tags:["tm.spirit_trial_vis","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.tr_vis_{stage_num}_{idx_num}"{et},"smithed.entity"],item:{{id:"{item_id}",count:1}},item_display:"fixed",billboard:"vertical",brightness:{{sky:15,block:15}},transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.9f,0.9f,0.9f]}}}}'
            )
            lines.append("scoreboard players operation @e[type=minecraft:item_display,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid")
        lines.append("tag @e[tag=tm.tr_new,distance=..32] remove tm.tr_new")
        return lines

    def stage_header(st_num: int) -> list[str]:
        code, sname, intro, _, _ = s.stages[st_num - 1]
        return [
            f"# {s.el_upper} Stage {code.upper()} ({st_num}/5) — {sname}",
            # Rebase once, even when a previous node finished far from the start.
            f"execute unless entity {court} run {unavailable}",
            f"execute positioned ~2 ~ ~3 unless entity @e[type=marker,tag=tm.court.{el},distance=..0.1] at {court} positioned ~-2 ~ ~-3 run return run function trip_monogatari:spirit_realm/{el}/{s.sentinel_id}/stage_{code}_start",
            "function trip_monogatari:spirit_realm/trials/cleanup_player",
            f"scoreboard players set @s tm.sr_trial_id {s.idx}",
            f"scoreboard players set @s tm.sr_trial_stage {st_num}",
            "scoreboard players set @s tm.sr_trial_prog 0",
            "scoreboard players set @s tm.trial_sub 0",
            "scoreboard players set @s tm.trial_phase 0",
            "scoreboard players set @s tm.trial_bal 50",
            "scoreboard players set @s tm.trial_hold 0",
            "scoreboard players set @s tm.trial_carry 0",
            "scoreboard players set @s tm.sr_trial_t 360",
            f'title @s title {{"text":"Giai Đoạn {st_num}/5","color":"{s.color}","bold":true}}',
            f'title @s subtitle {{"text":"{sname}","color":"white"}}',
            f'tellraw @s [{{"text":"[{s.sentinel_name} — {st_num}/5 {sname}] ","color":"{s.color}","bold":true}},{{"text":"{intro}","color":"white"}}]',
            f"playsound {s.sound_chime} player @s ~ ~ ~ 0.7 1.1",
        ]

    def stage_complete(st_num: int, next_fn: str) -> list[str]:
        return [
            f"scoreboard players set @s tm.trial_cp {st_num}",
            f"scoreboard players set @s tm.cp_{el} {st_num}",
            "scoreboard players set @s tm.trial_fails 0",
            "playsound minecraft:entity.player.levelup player @s ~ ~ ~ 0.7 1.35",
            f'tellraw @s [{{"text":"[✦ Checkpoint {st_num}/5 Đã Lưu!] ","color":"green","bold":true}},{{"text":"{s.sentinel_name} ghi nhận tiến bộ của ngươi.","color":"white"}}]',
            f"function trip_monogatari:spirit_realm/{el}/{s.sentinel_id}/{next_fn}",
        ]

    def fail_snippet(msg: str) -> list[str]:
        return [
            "scoreboard players add @s tm.trial_fails 1",
            "playsound minecraft:block.note_block.bass player @s ~ ~ ~ 0.7 0.7",
            f'tellraw @s [{{"text":"[{s.sentinel_name}] ","color":"red","bold":true}},{{"text":"{msg}","color":"yellow"}}]',
            f"execute if score @s tm.trial_fails matches 2 run function trip_monogatari:spirit_realm/{el}/{s.sentinel_id}/hint",
            f"execute if score @s tm.trial_fails matches 4 run function trip_monogatari:spirit_realm/{el}/{s.sentinel_id}/hint",
        ]

    # ==================================================================
    # ELEMENT-SPECIFIC 5 STAGES (A..E) — ALL 20 DISTINCT MECHANICS!
    # ==================================================================
    if el == "fire":
        # FIRE A: Walk Through Ash (3 pulsing thermal vents + 2 safe alcoves + end Hearth)
        a_start = stage_header(1)
        a_start += node_summon(0, 0, 5,  1, 1, "🛡 Hốc Trú Ẩn #1", "#FFD166", "minecraft:deepslate_bricks", "tm.fire_safe")
        a_start += node_summon(0, 0, 10, 1, 2, "🛡 Hốc Trú Ẩn #2", "#FFD166", "minecraft:deepslate_bricks", "tm.fire_safe")
        a_start += node_summon(0, 0, 15, 1, 3, "🔥 Bếp Lò Cuối Hành Lang", "#FF9638", "minecraft:campfire", "tm.fire_goal")
        # 3 thermal vent markers between alcoves
        for vz in (3, 8, 13):
            a_start.append(f'summon minecraft:marker ~ ~ ~{vz} {{Tags:["tm.marker","tm.trial_ent","tm.tr_v3","tm.tr_new","tm.fire_vent","smithed.entity"]}}')
            a_start.append("scoreboard players operation @e[type=minecraft:marker,tag=tm.tr_new,distance=..32] tm.pid = @s tm.pid")
        a_start.append("tag @e[tag=tm.tr_new,distance=..32] remove tm.tr_new")
        write_fn(sn_dir / "stage_a_start.mcfunction", a_start)
        write_fn(sn_dir / "stage_a_tick.mcfunction", [
            "scoreboard players add @s tm.trial_phase 1",
            "execute if score @s tm.trial_phase matches 4.. run scoreboard players set @s tm.trial_phase 0",
            "scoreboard players operation #pid tm.pid = @s tm.pid",
            # Phase 2 = 1.5s warning (reverse ash + crackle); Phase 3 = eruption burst!
            "execute if score @s tm.trial_phase matches 2 at @e[type=minecraft:marker,tag=tm.fire_vent,distance=..26] run particle minecraft:ash ~ ~1.5 ~ 0.6 0.8 0.6 0.02 18",
            "execute if score @s tm.trial_phase matches 2 run playsound minecraft:block.campfire.crackle player @s ~ ~ ~ 0.9 1.4",
            "execute if score @s tm.trial_phase matches 2 run title @s actionbar {\"text\":\"⚠ Lỗ Nhiệt Sắp Phun! Nấp vào Hốc Trú Ẩn!\",\"color\":\"gold\",\"bold\":true}",
            "execute if score @s tm.trial_phase matches 3 at @e[type=minecraft:marker,tag=tm.fire_vent,distance=..26] run particle minecraft:flame ~ ~1.0 ~ 0.8 1.4 0.8 0.06 24",
            "execute if score @s tm.trial_phase matches 3 at @e[type=minecraft:marker,tag=tm.fire_vent,distance=..26] if entity @s[distance=..2.6] if score @n[type=minecraft:marker,tag=tm.fire_vent,distance=..0.01] tm.pid = #pid tm.pid at @s run tp @s ^ ^0.2 ^-2.5",
            "execute if score @s tm.trial_phase matches 3 at @e[type=minecraft:marker,tag=tm.fire_vent,distance=..26] if entity @s[distance=..2.6] run playsound minecraft:entity.blaze.shoot player @s ~ ~ ~ 0.5 0.9",
        ])
        write_fn(sn_dir / "stage_a_click.mcfunction", [
            "execute if score #nid tm.sr_node_id matches 1..2 run playsound minecraft:block.stone.place player @s ~ ~ ~ 0.7 1.3",
            "execute if score #nid tm.sr_node_id matches 1..2 run title @s actionbar {\"text\":\"🛡 Đang trú ẩn an toàn — chờ đợt phun qua!\",\"color\":\"green\"}",
            "execute if score #nid tm.sr_node_id matches 3 run function trip_monogatari:spirit_realm/fire/ignis_warden/stage_a_done",
        ])
        write_fn(sn_dir / "stage_a_done.mcfunction", stage_complete(1, "stage_b_start"))

        # FIRE B: The Fading Flame (3 genuine Ember Cores vs 2 unstable decoys)
        b_start = stage_header(2)
        b_start += node_summon(5, 0, 3,  2, 1, "✦ Lõi Than Vàng Dịu #1", "#FFD45A", "minecraft:blaze_powder", "tm.fire_real")
        b_start += node_summon(-5, 0, 3, 2, 2, "✦ Lõi Than Vàng Dịu #2", "#FFD45A", "minecraft:blaze_powder", "tm.fire_real")
        b_start += node_summon(0, 0, 7,  2, 3, "✦ Lõi Than Vàng Dịu #3", "#FFD45A", "minecraft:blaze_powder", "tm.fire_real")
        b_start += node_summon(4, 0, -4, 2, 4, "✧ Lõi Bất Ổn", "#EF4444", "minecraft:fire_charge", "tm.fire_decoy")
        b_start += node_summon(-4, 0, -4, 2, 5, "✧ Lõi Bất Ổn", "#EF4444", "minecraft:fire_charge", "tm.fire_decoy")
        write_fn(sn_dir / "stage_b_start.mcfunction", b_start)
        write_fn(sn_dir / "stage_b_tick.mcfunction", [
            "execute at @e[type=minecraft:interaction,tag=tm.fire_real,distance=..22] run particle minecraft:flame ~ ~1.0 ~ 0.25 0.3 0.25 0.01 5",
            "execute at @e[type=minecraft:interaction,tag=tm.fire_decoy,distance=..22] run particle minecraft:large_smoke ~ ~1.0 ~ 0.35 0.35 0.35 0.03 5",
        ])
        write_fn(sn_dir / "stage_b_click.mcfunction", [
            # Decoy clicked (4 or 5)
            *["execute if score #nid tm.sr_node_id matches 4..5 run " + ln for ln in fail_snippet("Đó là lõi lửa bất ổn! Quan sát ánh lửa vàng dịu thay vì khói đen hỗn loạn.")],
            "execute if score #nid tm.sr_node_id matches 4..5 run return 0",
            # Genuine core clicked (1..3)
            "scoreboard players add @s tm.sr_trial_prog 1",
            "playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.9 1.3",
            "particle minecraft:flame ~ ~1.2 ~ 0.4 0.5 0.4 0.04 16",
            'tellraw @s [{"text":"[✦ Lõi Thật] ","color":"gold","bold":true},{"text":"Đã đặt lên bệ! (","color":"white"},{"score":{"name":"@s","objective":"tm.sr_trial_prog"},"color":"green"},{"text":"/3)","color":"white"}]',
            "execute if score @s tm.sr_trial_prog matches 3.. run function trip_monogatari:spirit_realm/fire/ignis_warden/stage_b_done",
        ])
        write_fn(sn_dir / "stage_b_done.mcfunction", stage_complete(2, "stage_c_start"))

        # FIRE C: The Three Hearths (Warmth -> Forge -> Renewal order)
        c_start = stage_header(3)
        c_start += node_summon(-5, 0, 4, 3, 1, "🔥 [1] Bếp Ấm Áp (Warmth)", "#FFD45A", "minecraft:lantern")
        c_start += node_summon(0, 0, 6,  3, 2, "🔥 [2] Lò Rèn Luyện (Forge)", "#FF9638", "minecraft:blast_furnace")
        c_start += node_summon(5, 0, 4,  3, 3, "🔥 [3] Ngọn Lửa Tái Sinh (Renewal)", "#F87171", "minecraft:soul_campfire")
        write_fn(sn_dir / "stage_c_start.mcfunction", c_start)
        write_fn(sn_dir / "stage_c_tick.mcfunction", [
            "execute at @e[type=minecraft:interaction,tag=tm.tr_st_3,distance=..22] run particle minecraft:small_flame ~ ~1.1 ~ 0.25 0.25 0.25 0.01 4",
        ])
        write_fn(sn_dir / "stage_c_click.mcfunction", [
            "scoreboard players operation #expect tm.misc = @s tm.sr_trial_prog",
            "scoreboard players add #expect tm.misc 1",
            "execute if score #nid tm.sr_node_id = #expect tm.misc run scoreboard players add @s tm.sr_trial_prog 1",
            "execute if score #nid tm.sr_node_id = #expect tm.misc run playsound minecraft:item.flintandsteel.use player @s ~ ~ ~ 0.9 1.2",
            'execute if score #nid tm.sr_node_id = #expect tm.misc run tellraw @s [{"text":"[🔥 Ba Lò Hỏa] ","color":"gold","bold":true},{"text":"Đã thắp đúng thứ tự (","color":"white"},{"score":{"name":"@s","objective":"tm.sr_trial_prog"},"color":"green"},{"text":"/3)!","color":"white"}]',
            "execute unless score #nid tm.sr_node_id = #expect tm.misc run scoreboard players set @s tm.sr_trial_prog 0",
            *["execute unless score #nid tm.sr_node_id = #expect tm.misc run " + ln for ln in fail_snippet("Sai thứ tự phù điêu (Ấm Áp → Rèn Luyện → Tái Sinh)! Đã đặt lại 3 lò hỏa.")],
            "execute if score @s tm.sr_trial_prog matches 3.. run function trip_monogatari:spirit_realm/fire/ignis_warden/stage_c_done",
        ])
        write_fn(sn_dir / "stage_c_done.mcfunction", stage_complete(3, "stage_d_start"))

        # FIRE D: Controlled Inferno (3 Pressure Valves — hold balance 40..60 for 12 seconds!)
        d_start = stage_header(4)
        d_start.append("scoreboard players set @s tm.trial_bal 72")
        d_start += node_summon(-5, 0, 4, 4, 1, "⚙ Van Xả Áp (-12 Nhiệt)", "#60A5FA", "minecraft:lever")
        d_start += node_summon(0, 0, 6,  4, 2, "⚙ Van Ổn Định (→50 Nhiệt)", "#FACC15", "minecraft:copper_bulb")
        d_start += node_summon(5, 0, 4,  4, 3, "⚙ Van Bơm Nhiệt (+10 Nhiệt)", "#F87171", "minecraft:lever")
        write_fn(sn_dir / "stage_d_start.mcfunction", d_start)
        write_fn(sn_dir / "stage_d_tick.mcfunction", [
            # Natural furnace heat drift (+4 every odd tick, -3 every even tick -> player keeps it in 40..60!)
            "scoreboard players add @s tm.trial_phase 1",
            "execute if score @s tm.trial_phase matches 3.. run scoreboard players set @s tm.trial_phase 0",
            "execute if score @s tm.trial_phase matches 0..1 run scoreboard players add @s tm.trial_bal 5",
            "execute if score @s tm.trial_phase matches 2 run scoreboard players remove @s tm.trial_bal 3",
            "execute if score @s tm.trial_bal matches 40..60 run scoreboard players add @s tm.trial_hold 1",
            "execute unless score @s tm.trial_bal matches 40..60 run scoreboard players set @s tm.trial_hold 0",
            'title @s actionbar [{"text":"🔥 Áp Suất Lò: ","color":"gold","bold":true},{"score":{"name":"@s","objective":"tm.trial_bal"},"color":"yellow"},{"text":"/100 (An Toàn 40-60) | Ổn Định: ","color":"gray"},{"score":{"name":"@s","objective":"tm.trial_hold"},"color":"green","bold":true},{"text":"/12s","color":"green"}]',
            # Overload safety vent
            "execute if score @s tm.trial_bal matches 95.. run scoreboard players set @s tm.trial_bal 70",
            *["execute if score @s tm.trial_bal matches 95.. run " + ln for ln in fail_snippet("Lò quá tải đã tự xả an toàn! Dùng Van Xả (-12) để giữ nhiệt trong 40–60.")],
            "execute if score @s tm.trial_bal matches ..5 run scoreboard players set @s tm.trial_bal 35",
            "execute if score @s tm.trial_hold matches 12.. run function trip_monogatari:spirit_realm/fire/ignis_warden/stage_d_done",
        ])
        write_fn(sn_dir / "stage_d_click.mcfunction", [
            "execute if score #nid tm.sr_node_id matches 1 run scoreboard players remove @s tm.trial_bal 12",
            "execute if score #nid tm.sr_node_id matches 2 run scoreboard players set @s tm.trial_bal 50",
            "execute if score #nid tm.sr_node_id matches 3 run scoreboard players add @s tm.trial_bal 10",
            "playsound minecraft:block.lever.click player @s ~ ~ ~ 0.9 1.1",
            "particle minecraft:smoke ~ ~1.2 ~ 0.4 0.4 0.4 0.03 8",
        ])
        write_fn(sn_dir / "stage_d_done.mcfunction", stage_complete(4, "stage_e_start"))

        # FIRE E: The Final Ember (Escort fragile flame across 3 Wind Shutters to Final Hearth)
        e_start = stage_header(5)
        e_start.append("scoreboard players set @s tm.trial_carry 1")
        e_start += node_summon(0, 0, 5,  5, 1, "🛡 Trạm Chắn Gió #1", "#FFD45A", "minecraft:iron_trapdoor")
        e_start += node_summon(0, 0, 10, 5, 2, "🛡 Trạm Chắn Gió #2", "#FFD45A", "minecraft:iron_trapdoor")
        e_start += node_summon(0, 0, 15, 5, 3, "🔥 Bếp Lò Vĩnh Cửu (Đích)", "#FF9638", "minecraft:campfire")
        write_fn(sn_dir / "stage_e_start.mcfunction", e_start)
        write_fn(sn_dir / "stage_e_tick.mcfunction", [
            "scoreboard players add @s tm.trial_phase 1",
            "execute if score @s tm.trial_phase matches 6.. run scoreboard players set @s tm.trial_phase 0",
            # Gentle hovering fragile ember particle in front of player
            "execute anchored eyes positioned ^ ^-0.3 ^1.3 run particle minecraft:small_flame ~ ~ ~ 0.08 0.1 0.08 0.005 4",
            # Phase 3-4: Wind warning; Phase 5: Ash Gust! Player MUST sneak to shield fragile flame!
            "execute if score @s tm.trial_phase matches 3..4 run playsound minecraft:entity.breeze.idle_air player @s ~ ~ ~ 0.7 1.2",
            'execute if score @s tm.trial_phase matches 3..4 run title @s actionbar {"text":"💨 GIÓ TRO SẮP THỔI! GIỮ PHÍM SHIFT (SNEAK) CHE NGỌN LỬA!","color":"red","bold":true}',
            "execute if score @s tm.trial_phase matches 5 run particle minecraft:ash ~ ~1.4 ~ 1.6 0.8 1.6 0.05 24",
            "execute if score @s tm.trial_phase matches 5 unless predicate trip_monogatari:ability/is_sneaking run scoreboard players set @s tm.sr_trial_prog 0",
            *["execute if score @s tm.trial_phase matches 5 unless predicate trip_monogatari:ability/is_sneaking run " + ln for ln in fail_snippet("Cơn gió tro đã dập tắt Ngọn Lửa Mong Manh! Hãy giữ Shift khi gió nổi lên.")],
            'execute if score @s tm.trial_phase matches 5 if predicate trip_monogatari:ability/is_sneaking run title @s actionbar {"text":"✦ Bạn đã che chắn Ngọn Lửa an toàn qua cơn gió!","color":"green"}',
        ])
        write_fn(sn_dir / "stage_e_click.mcfunction", [
            "scoreboard players operation #expect tm.misc = @s tm.sr_trial_prog",
            "scoreboard players add #expect tm.misc 1",
            "execute if score #nid tm.sr_node_id = #expect tm.misc run scoreboard players add @s tm.sr_trial_prog 1",
            "execute if score #nid tm.sr_node_id = #expect tm.misc run playsound minecraft:block.bell.use player @s ~ ~ ~ 0.8 1.25",
            'execute if score #nid tm.sr_node_id = #expect tm.misc run tellraw @s [{"text":"[🔥 Ngọn Lửa Cuối] ","color":"gold","bold":true},{"text":"Đã hộ tống qua trạm (","color":"white"},{"score":{"name":"@s","objective":"tm.sr_trial_prog"},"color":"green"},{"text":"/3)!","color":"white"}]',
            "execute if score @s tm.sr_trial_prog matches 3.. run function trip_monogatari:spirit_realm/fire/ignis_warden/confirm",
        ])

    elif el == "water":
        # WATER A: Changing Currents (3 sluice gates in current-aligned order 1->2->3)
        a_start = stage_header(1)
        a_start += node_summon(-5, 0, 4, 1, 1, "🌊 [1] Cửa Cống Thượng Nguồn", "#6EE7F8", "minecraft:prismarine_shard")
        a_start += node_summon(0, 0, 8,  1, 2, "🌊 [2] Cửa Cống Hợp Lưu", "#38BDF8", "minecraft:prismarine_crystals")
        a_start += node_summon(5, 0, 4,  1, 3, "🌊 [3] Cửa Cống Hạ Nguồn", "#0EA5E9", "minecraft:heart_of_the_sea")
        write_fn(sn_dir / "stage_a_start.mcfunction", a_start)
        write_fn(sn_dir / "stage_a_tick.mcfunction", [
            "execute at @e[type=minecraft:interaction,tag=tm.tr_st_1,distance=..22] run particle minecraft:bubble_pop ~ ~1.0 ~ 0.35 0.4 0.35 0.02 6",
        ])
        write_fn(sn_dir / "stage_a_click.mcfunction", [
            "scoreboard players operation #expect tm.misc = @s tm.sr_trial_prog",
            "scoreboard players add #expect tm.misc 1",
            "execute if score #nid tm.sr_node_id = #expect tm.misc run scoreboard players add @s tm.sr_trial_prog 1",
            "execute if score #nid tm.sr_node_id = #expect tm.misc run playsound minecraft:entity.dolphin.splash player @s ~ ~ ~ 0.8 1.2",
            'execute if score #nid tm.sr_node_id = #expect tm.misc run tellraw @s [{"text":"[🌊 Dòng Chảy] ","color":"aqua","bold":true},{"text":"Cửa cống thuận dòng đã mở (","color":"white"},{"score":{"name":"@s","objective":"tm.sr_trial_prog"},"color":"green"},{"text":"/3)!","color":"white"}]',
            "execute unless score #nid tm.sr_node_id = #expect tm.misc run scoreboard players set @s tm.sr_trial_prog 0",
            *["execute unless score #nid tm.sr_node_id = #expect tm.misc run " + ln for ln in fail_snippet("Ngược chiều dòng chảy! Hãy mở thuận theo Thượng Nguồn (1) → Hợp Lưu (2) → Hạ Nguồn (3).")],
            "execute if score @s tm.sr_trial_prog matches 3.. run function trip_monogatari:spirit_realm/water/tideborn_warden/stage_a_done",
        ])
        write_fn(sn_dir / "stage_a_done.mcfunction", stage_complete(1, "stage_b_start"))

        # WATER B: The Four Reflections (Rotate 4 water mirrors to converge light!)
        b_start = stage_header(2)
        b_start += node_summon(0, 0, 5,  2, 1, "🪞 Gương Bắc (Chạm để xoay)", "#93C5FD", "minecraft:amethyst_shard")
        b_start += node_summon(5, 0, 0,  2, 2, "🪞 Gương Đông (Chạm để xoay)", "#93C5FD", "minecraft:amethyst_shard")
        b_start += node_summon(0, 0, -5, 2, 3, "🪞 Gương Nam (Chạm để xoay)", "#93C5FD", "minecraft:amethyst_shard")
        b_start += node_summon(-5, 0, 0, 2, 4, "🪞 Gương Tây (Chạm để xoay)", "#93C5FD", "minecraft:amethyst_shard")
        b_start.extend([
            "scoreboard players set @s tm.tr_w_m1 0",
            "scoreboard players set @s tm.tr_w_m2 0",
            "scoreboard players set @s tm.tr_w_m3 0",
            "scoreboard players set @s tm.tr_w_m4 0",
        ])
        write_fn(sn_dir / "stage_b_start.mcfunction", b_start)
        write_fn(sn_dir / "stage_b_tick.mcfunction", [
            "execute at @e[type=minecraft:interaction,tag=tm.tr_st_2,distance=..22] run particle minecraft:end_rod ~ ~1.2 ~ 0.25 0.3 0.25 0.01 3",
        ])
        write_fn(sn_dir / "stage_b_click.mcfunction", [
            # Each mirror needs 2 clicks (or toggles aligned=1) to lock onto Moonwell center!
            "execute if score #nid tm.sr_node_id matches 1 run scoreboard players add @s tm.tr_w_m1 1",
            "execute if score #nid tm.sr_node_id matches 2 run scoreboard players add @s tm.tr_w_m2 1",
            "execute if score #nid tm.sr_node_id matches 3 run scoreboard players add @s tm.tr_w_m3 1",
            "execute if score #nid tm.sr_node_id matches 4 run scoreboard players add @s tm.tr_w_m4 1",
            "playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.8 1.25",
            "scoreboard players set @s tm.sr_trial_prog 0",
            "execute if score @s tm.tr_w_m1 matches 2.. run scoreboard players add @s tm.sr_trial_prog 1",
            "execute if score @s tm.tr_w_m2 matches 2.. run scoreboard players add @s tm.sr_trial_prog 1",
            "execute if score @s tm.tr_w_m3 matches 2.. run scoreboard players add @s tm.sr_trial_prog 1",
            "execute if score @s tm.tr_w_m4 matches 2.. run scoreboard players add @s tm.sr_trial_prog 1",
            'title @s actionbar [{"text":"🪞 Bốn Mặt Gương Trăng Hội Tụ: ","color":"aqua","bold":true},{"score":{"name":"@s","objective":"tm.sr_trial_prog"},"color":"green"},{"text":"/4 Gương Khớp","color":"white"}]',
            "execute if score @s tm.sr_trial_prog matches 4.. run function trip_monogatari:spirit_realm/water/tideborn_warden/stage_b_done",
        ])
        write_fn(sn_dir / "stage_b_done.mcfunction", stage_complete(2, "stage_c_start"))

        # WATER C: The Sinking Archive (Air pockets + collect 3 memory prisms + place on pedestal)
        c_start = stage_header(3)
        c_start.append("effect give @s minecraft:water_breathing 45 0 true")
        c_start += node_summon(5, 0, 4,  3, 1, "💎 Lăng Kính Ký Ức #1", "#6EE7F8", "minecraft:sea_lantern", "tm.water_prism")
        c_start += node_summon(-5, 0, 4, 3, 2, "💎 Lăng Kính Ký Ức #2", "#6EE7F8", "minecraft:sea_lantern", "tm.water_prism")
        c_start += node_summon(0, 0, 8,  3, 3, "💎 Lăng Kính Ký Ức #3", "#6EE7F8", "minecraft:sea_lantern", "tm.water_prism")
        c_start += node_summon(0, 0, 2,  3, 4, "🫧 Túi Khí Hồi Hơi & Bệ Lưu Trữ", "#A5F3FC", "minecraft:conduit")
        write_fn(sn_dir / "stage_c_start.mcfunction", c_start)
        write_fn(sn_dir / "stage_c_tick.mcfunction", [
            "effect give @s minecraft:water_breathing 15 0 true",
            "execute at @e[type=minecraft:interaction,tag=tm.water_prism,distance=..24] run particle minecraft:glow ~ ~1.0 ~ 0.3 0.3 0.3 0.02 5",
        ])
        write_fn(sn_dir / "stage_c_click.mcfunction", [
            "execute if score #nid tm.sr_node_id matches 1..3 run scoreboard players add @s tm.trial_carry 1",
            "execute if score #nid tm.sr_node_id matches 1..3 run playsound minecraft:block.conduit.activate player @s ~ ~ ~ 0.7 1.3",
            'execute if score #nid tm.sr_node_id matches 1..3 run tellraw @s [{"text":"[💎 Kho Chìm] ","color":"aqua","bold":true},{"text":"Đã thu thập Lăng Kính (","color":"white"},{"score":{"name":"@s","objective":"tm.trial_carry"},"color":"green"},{"text":"/3) — hãy mang về Bệ Lưu Trữ!","color":"white"}]',
            "execute if score #nid tm.sr_node_id matches 4 run effect give @s minecraft:water_breathing 45 0 true",
            "execute if score #nid tm.sr_node_id matches 4 if score @s tm.trial_carry matches 3.. run return run function trip_monogatari:spirit_realm/water/tideborn_warden/stage_c_done",
            'execute if score #nid tm.sr_node_id matches 4 unless score @s tm.trial_carry matches 3.. run tellraw @s [{"text":"[🫧 Bệ Lưu Trữ] ","color":"aqua"},{"text":"Cần thu đủ 3 Lăng Kính Ký Ức trước khi đặt lên bệ!","color":"yellow"}]',
        ])
        write_fn(sn_dir / "stage_c_done.mcfunction", stage_complete(3, "stage_d_start"))

        # WATER D: The Balanced Flow (3 Reservoir Valves — hold balance 40..60 for 10s)
        d_start = stage_header(4)
        d_start.append("scoreboard players set @s tm.trial_bal 28")
        d_start += node_summon(-5, 0, 4, 4, 1, "💧 Van Cấp Nước (+12)", "#38BDF8", "minecraft:water_bucket")
        d_start += node_summon(0, 0, 6,  4, 2, "⚖ Van Điều Tiết (→50)", "#6EE7F8", "minecraft:heart_of_the_sea")
        d_start += node_summon(5, 0, 4,  4, 3, "🌊 Van Xả Đập (-10)", "#818CF8", "minecraft:bucket")
        write_fn(sn_dir / "stage_d_start.mcfunction", d_start)
        write_fn(sn_dir / "stage_d_tick.mcfunction", [
            "scoreboard players add @s tm.trial_phase 1",
            "execute if score @s tm.trial_phase matches 3.. run scoreboard players set @s tm.trial_phase 0",
            "execute if score @s tm.trial_phase matches 0..1 run scoreboard players remove @s tm.trial_bal 4",
            "execute if score @s tm.trial_phase matches 2 run scoreboard players add @s tm.trial_bal 3",
            "execute if score @s tm.trial_bal matches 40..60 run scoreboard players add @s tm.trial_hold 1",
            "execute unless score @s tm.trial_bal matches 40..60 run scoreboard players set @s tm.trial_hold 0",
            'title @s actionbar [{"text":"🌊 Mực Hồ Chứa: ","color":"aqua","bold":true},{"score":{"name":"@s","objective":"tm.trial_bal"},"color":"white"},{"text":"/100 (An Toàn 40-60) | Cân Bằng: ","color":"gray"},{"score":{"name":"@s","objective":"tm.trial_hold"},"color":"green","bold":true},{"text":"/10s","color":"green"}]',
            "execute if score @s tm.trial_bal matches ..5 run scoreboard players set @s tm.trial_bal 30",
            "execute if score @s tm.trial_bal matches 95.. run scoreboard players set @s tm.trial_bal 70",
            "execute if score @s tm.trial_hold matches 10.. run function trip_monogatari:spirit_realm/water/tideborn_warden/stage_d_done",
        ])
        write_fn(sn_dir / "stage_d_click.mcfunction", [
            "execute if score #nid tm.sr_node_id matches 1 run scoreboard players add @s tm.trial_bal 12",
            "execute if score #nid tm.sr_node_id matches 2 run scoreboard players set @s tm.trial_bal 50",
            "execute if score #nid tm.sr_node_id matches 3 run scoreboard players remove @s tm.trial_bal 10",
            "playsound minecraft:item.bucket.fill player @s ~ ~ ~ 0.8 1.1",
        ])
        write_fn(sn_dir / "stage_d_done.mcfunction", stage_complete(4, "stage_e_start"))

        # WATER E: Still Water (Interact with Moonwell Core 3 times ONLY during Calm Window!)
        e_start = stage_header(5)
        e_start += node_summon(0, 0, 5, 5, 1, "✦ Lõi Hồ Trăng (Chạm Khi Tĩnh Lặng)", "#D5FFFF", "minecraft:heart_of_the_sea", "tm.water_core")
        write_fn(sn_dir / "stage_e_start.mcfunction", e_start)
        write_fn(sn_dir / "stage_e_tick.mcfunction", [
            "scoreboard players add @s tm.trial_phase 1",
            "execute if score @s tm.trial_phase matches 6.. run scoreboard players set @s tm.trial_phase 0",
            # Phase 0..3 = Turbulent ripples; Phase 4..5 = Glassy Calm Window!
            "execute if score @s tm.trial_phase matches 0..3 at @e[type=minecraft:interaction,tag=tm.water_core,distance=..20] run particle minecraft:splash ~ ~1.2 ~ 0.9 0.4 0.9 0.08 18",
            'execute if score @s tm.trial_phase matches 0..3 run title @s actionbar {"text":"🌊 Sóng Đang Xao Động — Hãy Chờ Đợi...","color":"blue"}',
            "execute if score @s tm.trial_phase matches 4..5 at @e[type=minecraft:interaction,tag=tm.water_core,distance=..20] run particle minecraft:end_rod ~ ~1.4 ~ 0.6 0.3 0.6 0.01 8",
            "execute if score @s tm.trial_phase matches 4 run playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.9 1.4",
            'execute if score @s tm.trial_phase matches 4..5 run title @s actionbar {"text":"✦ MẶT HỒ TĨNH LẶNG — CHẠM LÕI HỒ NGAY!","color":"aqua","bold":true}',
        ])
        write_fn(sn_dir / "stage_e_click.mcfunction", [
            "scoreboard players operation #window tm.misc = @s tm.trial_phase",
            "execute if score #window tm.misc matches 4..5 run scoreboard players add @s tm.sr_trial_prog 1",
            "execute if score #window tm.misc matches 4..5 run playsound minecraft:block.beacon.power_select player @s ~ ~ ~ 0.8 1.35",
            'execute if score #window tm.misc matches 4..5 run tellraw @s [{"text":"[✦ Mặt Hồ Tĩnh Lặng] ","color":"aqua","bold":true},{"text":"Cộng hưởng hoàn hảo (","color":"white"},{"score":{"name":"@s","objective":"tm.sr_trial_prog"},"color":"green"},{"text":"/3)!","color":"white"}]',
            "execute if score #window tm.misc matches 4..5 run scoreboard players set @s tm.trial_phase 0",
            "execute unless score #window tm.misc matches 4..5 run scoreboard players set @s tm.sr_trial_prog 0",
            *["execute unless score #window tm.misc matches 4..5 run " + ln for ln in fail_snippet("Bạn chạm quá vội khi mặt hồ đang xao động! Hãy lắng nghe tiếng chuông tĩnh lặng.")],
            "execute if score @s tm.sr_trial_prog matches 3.. run function trip_monogatari:spirit_realm/water/tideborn_warden/confirm",
        ])

    elif el == "air":
        # AIR A: Listen to the Wind (3 rounds of 3 archways; true arch rotates 1->3->2 with chime+cloud cue!)
        a_start = stage_header(1)
        a_start += node_summon(-5, 0, 5, 1, 1, "🌬 Cổng Gió Trái", "#C8FFF2", "minecraft:white_banner")
        a_start += node_summon(0, 0, 6,  1, 2, "🌬 Cổng Gió Giữa", "#C8FFF2", "minecraft:white_banner")
        a_start += node_summon(5, 0, 5,  1, 3, "🌬 Cổng Gió Phải", "#C8FFF2", "minecraft:white_banner")
        a_start.append("scoreboard players set @s tm.trial_sub 1")
        write_fn(sn_dir / "stage_a_start.mcfunction", a_start)
        write_fn(sn_dir / "stage_a_tick.mcfunction", [
            # Highlight the currently true archway with cloud stream + chime!
            "execute if score @s tm.trial_sub matches 1 at @e[type=minecraft:interaction,tag=tm.tr_st_1,tag=tm.tr_idx_1,distance=..22] run particle minecraft:cloud ~ ~1.5 ~ 0.35 0.5 0.35 0.03 10",
            "execute if score @s tm.trial_sub matches 2 at @e[type=minecraft:interaction,tag=tm.tr_st_1,tag=tm.tr_idx_2,distance=..22] run particle minecraft:cloud ~ ~1.5 ~ 0.35 0.5 0.35 0.03 10",
            "execute if score @s tm.trial_sub matches 3 at @e[type=minecraft:interaction,tag=tm.tr_st_1,tag=tm.tr_idx_3,distance=..22] run particle minecraft:cloud ~ ~1.5 ~ 0.35 0.5 0.35 0.03 10",
            "playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.45 1.4",
        ])
        write_fn(sn_dir / "stage_a_click.mcfunction", [
            "scoreboard players operation #arch tm.misc = @s tm.trial_sub",
            "execute if score #nid tm.sr_node_id = #arch tm.misc run scoreboard players add @s tm.sr_trial_prog 1",
            "execute if score #nid tm.sr_node_id = #arch tm.misc run playsound minecraft:entity.breeze.wind_burst player @s ~ ~ ~ 0.6 1.3",
            # Rotate next true arch: 1->3->2
            "execute if score #nid tm.sr_node_id = #arch tm.misc if score @s tm.sr_trial_prog matches 1 run scoreboard players set @s tm.trial_sub 3",
            "execute if score #nid tm.sr_node_id = #arch tm.misc if score @s tm.sr_trial_prog matches 2 run scoreboard players set @s tm.trial_sub 2",
            'execute if score #nid tm.sr_node_id = #arch tm.misc run tellraw @s [{"text":"[🌬 Lắng Nghe Gió] ","color":"aqua","bold":true},{"text":"Bạn đã đọc đúng hướng gió (","color":"white"},{"score":{"name":"@s","objective":"tm.sr_trial_prog"},"color":"green"},{"text":"/3)!","color":"white"}]',
            *["execute unless score #nid tm.sr_node_id = #arch tm.misc run " + ln for ln in fail_snippet("Luồng gió không thổi qua cổng này — hãy quan sát cổng có dải mây trắng đang bay!")],
            "execute if score @s tm.sr_trial_prog matches 3.. run function trip_monogatari:spirit_realm/air/gale_sentinel/stage_a_done",
        ])
        write_fn(sn_dir / "stage_a_done.mcfunction", stage_complete(1, "stage_b_start"))

        # AIR B: The Unseen Path (4 timed wind stepping pillars + automatic updraft rescue, ZERO fall death!)
        b_start = stage_header(2)
        b_start += node_summon(0, 1, 4,  2, 1, "☁ Trụ Mây #1", "#E0F2FE", "minecraft:wind_charge")
        b_start += node_summon(3, 2, 8,  2, 2, "☁ Trụ Mây #2", "#E0F2FE", "minecraft:wind_charge")
        b_start += node_summon(-2, 3, 12, 2, 3, "☁ Trụ Mây #3", "#E0F2FE", "minecraft:wind_charge")
        b_start += node_summon(0, 4, 16, 2, 4, "✦ Đài Quan Sát Trên Mây", "#A5F3FC", "minecraft:breeze_rod")
        write_fn(sn_dir / "stage_b_start.mcfunction", b_start)
        write_fn(sn_dir / "stage_b_tick.mcfunction", [
            "effect give @s minecraft:slow_falling 5 0 true",
            "execute at @e[type=minecraft:interaction,tag=tm.tr_st_2,distance=..28] run particle minecraft:cloud ~ ~0.4 ~ 0.6 0.15 0.6 0.01 5",
        ])
        write_fn(sn_dir / "stage_b_click.mcfunction", [
            "scoreboard players operation #expect tm.misc = @s tm.sr_trial_prog",
            "scoreboard players add #expect tm.misc 1",
            "execute if score #nid tm.sr_node_id = #expect tm.misc run scoreboard players add @s tm.sr_trial_prog 1",
            "execute if score #nid tm.sr_node_id = #expect tm.misc run effect give @s minecraft:levitation 1 2 true",
            "execute if score #nid tm.sr_node_id = #expect tm.misc run playsound minecraft:entity.breeze.jump player @s ~ ~ ~ 0.8 1.25",
            'execute if score #nid tm.sr_node_id = #expect tm.misc run tellraw @s [{"text":"[☁ Con Đường Vô Hình] ","color":"aqua","bold":true},{"text":"Luồng khí nâng bước! (","color":"white"},{"score":{"name":"@s","objective":"tm.sr_trial_prog"},"color":"green"},{"text":"/4)","color":"white"}]',
            "execute if score @s tm.sr_trial_prog matches 4.. run function trip_monogatari:spirit_realm/air/gale_sentinel/stage_b_done",
        ])
        write_fn(sn_dir / "stage_b_done.mcfunction", stage_complete(2, "stage_c_start"))

        # AIR C: The Three Horizons (Rotate 3 sky-lenses to align with landmarks)
        c_start = stage_header(3)
        c_start += node_summon(0, 0, 5,  3, 1, "🔭 Thấu Kính Đỉnh Bắc", "#C8FFF2", "minecraft:spyglass")
        c_start += node_summon(5, 0, 2,  3, 2, "🔭 Thấu Kính Tháp Đông", "#C8FFF2", "minecraft:spyglass")
        c_start += node_summon(-5, 0, 2, 3, 3, "🔭 Thấu Kính Chuông Nam", "#C8FFF2", "minecraft:spyglass")
        c_start.extend([
            "scoreboard players set @s tm.tr_a_l1 0",
            "scoreboard players set @s tm.tr_a_l2 0",
            "scoreboard players set @s tm.tr_a_l3 0",
        ])
        write_fn(sn_dir / "stage_c_start.mcfunction", c_start)
        write_fn(sn_dir / "stage_c_tick.mcfunction", [
            "execute at @e[type=minecraft:interaction,tag=tm.tr_st_3,distance=..22] run particle minecraft:end_rod ~ ~1.3 ~ 0.2 0.3 0.2 0.01 3",
        ])
        write_fn(sn_dir / "stage_c_click.mcfunction", [
            "execute if score #nid tm.sr_node_id matches 1 run scoreboard players add @s tm.tr_a_l1 1",
            "execute if score #nid tm.sr_node_id matches 2 run scoreboard players add @s tm.tr_a_l2 1",
            "execute if score #nid tm.sr_node_id matches 3 run scoreboard players add @s tm.tr_a_l3 1",
            "playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.8 1.3",
            "scoreboard players set @s tm.sr_trial_prog 0",
            "execute if score @s tm.tr_a_l1 matches 2.. run scoreboard players add @s tm.sr_trial_prog 1",
            "execute if score @s tm.tr_a_l2 matches 2.. run scoreboard players add @s tm.sr_trial_prog 1",
            "execute if score @s tm.tr_a_l3 matches 2.. run scoreboard players add @s tm.sr_trial_prog 1",
            'title @s actionbar [{"text":"🔭 Ba Chân Trời Cộng Hưởng: ","color":"aqua","bold":true},{"score":{"name":"@s","objective":"tm.sr_trial_prog"},"color":"green"},{"text":"/3","color":"white"}]',
            "execute if score @s tm.sr_trial_prog matches 3.. run function trip_monogatari:spirit_realm/air/gale_sentinel/stage_c_done",
        ])
        write_fn(sn_dir / "stage_c_done.mcfunction", stage_complete(3, "stage_d_start"))

        # AIR D: Choose Your Route (Short Windy vs Long Calm — BOTH valid, distinct Gale Sentinel reflection!)
        d_start = stage_header(4)
        d_start += node_summon(-5, 0, 5, 4, 1, "⚡ Lối Ngắn Gió Mạnh (Kỹ Thuật)", "#FACC15", "minecraft:feather")
        d_start += node_summon(5, 0, 5,  4, 2, "🕊 Lối Dài Êm Ả (Điềm Tĩnh)", "#6EE7F8", "minecraft:phantom_membrane")
        write_fn(sn_dir / "stage_d_start.mcfunction", d_start)
        write_fn(sn_dir / "stage_d_tick.mcfunction", [
            "execute at @e[type=minecraft:interaction,tag=tm.tr_st_4,distance=..22] run particle minecraft:white_ash ~ ~1.2 ~ 0.5 0.4 0.5 0.02 6",
        ])
        write_fn(sn_dir / "stage_d_click.mcfunction", [
            'execute if score #nid tm.sr_node_id matches 1 run tellraw @s [{"text":"[Gale Sentinel] ","color":"#A5F3FC","bold":true},{"text":"Ngươi chọn Lối Ngắn Gió Mạnh — dứt khoát và nhạy bén với từng nhịp gió. Tốt lắm!","color":"white"}]',
            'execute if score #nid tm.sr_node_id matches 2 run tellraw @s [{"text":"[Gale Sentinel] ","color":"#A5F3FC","bold":true},{"text":"Ngươi chọn Lối Dài Êm Ả — tự do không phải lúc nào cũng là vội vã. Sự điềm tĩnh ấy rất đáng quý!","color":"white"}]',
            "playsound minecraft:entity.breeze.wind_burst player @s ~ ~ ~ 0.6 1.25",
            "function trip_monogatari:spirit_realm/air/gale_sentinel/stage_d_done",
        ])
        write_fn(sn_dir / "stage_d_done.mcfunction", stage_complete(4, "stage_e_start"))

        # AIR E: The Open Sky (Activate Wind-Anchor Tether before touching Eye Platform — zero Elytra!)
        e_start = stage_header(5)
        e_start += node_summon(-4, 0, 4, 5, 1, "🪢 Kích Hoạt Dây Neo Gió An Toàn", "#6EE7F8", "minecraft:lead")
        e_start += node_summon(0, 1, 9,  5, 2, "✦ Cột Mắt Gió (Bước Nhảy Cuối)", "#C8FFF2", "minecraft:breeze_rod")
        write_fn(sn_dir / "stage_e_start.mcfunction", e_start)
        write_fn(sn_dir / "stage_e_tick.mcfunction", [
            "effect give @s minecraft:slow_falling 5 0 true",
            "execute at @e[type=minecraft:interaction,tag=tm.tr_st_5,distance=..22] run particle minecraft:cloud ~ ~1.3 ~ 0.5 0.5 0.5 0.02 6",
        ])
        write_fn(sn_dir / "stage_e_click.mcfunction", [
            "execute if score #nid tm.sr_node_id matches 1 run scoreboard players set @s tm.trial_carry 1",
            "execute if score #nid tm.sr_node_id matches 1 run playsound minecraft:block.chain.place player @s ~ ~ ~ 0.9 1.3",
            'execute if score #nid tm.sr_node_id matches 1 run tellraw @s [{"text":"[🪢 Dây Neo Gió] ","color":"aqua","bold":true},{"text":"Đã khóa dây neo an toàn! Giờ hãy tiến tới chạm Cột Mắt Gió.","color":"green"}]',
            "execute if score #nid tm.sr_node_id matches 2 if score @s tm.trial_carry matches 1 run return run function trip_monogatari:spirit_realm/air/gale_sentinel/confirm",
            *["execute if score #nid tm.sr_node_id matches 2 unless score @s tm.trial_carry matches 1 run " + ln for ln in fail_snippet("Gió nâng đã đỡ ngươi khỏi cú nhảy liều lĩnh! Tự do đi cùng tỉnh thức — hãy kích hoạt [Dây Neo Gió An Toàn] trước!")],
        ])

    elif el == "earth":
        # EARTH A: Read the Foundation (4 cracked pillars sealed in load-bearing order 1->2->3->4)
        a_start = stage_header(1)
        a_start += node_summon(5, 0, 4,  1, 1, "🪨 [1] Trụ Nứt Đông Nam (Rung Mạnh)", "#86EFAC", "minecraft:cracked_stone_bricks")
        a_start += node_summon(-5, 0, 4, 1, 2, "🪨 [2] Trụ Nứt Tây Bắc", "#A3E635", "minecraft:mossy_stone_bricks")
        a_start += node_summon(5, 0, -4, 1, 3, "🪨 [3] Trụ Nứt Đông Bắc", "#BEF264", "minecraft:chiseled_stone_bricks")
        a_start += node_summon(-5, 0, -4, 1, 4, "🪨 [4] Trụ Nứt Tây Nam", "#D9F99D", "minecraft:polished_deepslate")
        write_fn(sn_dir / "stage_a_start.mcfunction", a_start)
        write_fn(sn_dir / "stage_a_tick.mcfunction", [
            "execute at @e[type=minecraft:interaction,tag=tm.tr_st_1,distance=..22] run particle minecraft:happy_villager ~ ~1.1 ~ 0.35 0.4 0.35 0.02 4",
        ])
        write_fn(sn_dir / "stage_a_click.mcfunction", [
            "scoreboard players operation #expect tm.misc = @s tm.sr_trial_prog",
            "scoreboard players add #expect tm.misc 1",
            "execute if score #nid tm.sr_node_id = #expect tm.misc run scoreboard players add @s tm.sr_trial_prog 1",
            "execute if score #nid tm.sr_node_id = #expect tm.misc run playsound minecraft:block.deepslate.place player @s ~ ~ ~ 0.9 1.0",
            'execute if score #nid tm.sr_node_id = #expect tm.misc run tellraw @s [{"text":"[🪨 Nền Móng] ","color":"green","bold":true},{"text":"Trụ chịu lực đã ổn định (","color":"white"},{"score":{"name":"@s","objective":"tm.sr_trial_prog"},"color":"green"},{"text":"/4)!","color":"white"}]',
            "execute unless score #nid tm.sr_node_id = #expect tm.misc run scoreboard players set @s tm.sr_trial_prog 0",
            *["execute unless score #nid tm.sr_node_id = #expect tm.misc run " + ln for ln in fail_snippet("Trụ phía sau bị xê dịch! Hãy gia cố đúng thứ tự chịu lực #1 → #2 → #3 → #4.")],
            "execute if score @s tm.sr_trial_prog matches 4.. run function trip_monogatari:spirit_realm/earth/rootwarden/stage_a_done",
        ])
        write_fn(sn_dir / "stage_a_done.mcfunction", stage_complete(1, "stage_b_start"))

        # EARTH B: Restore the Roots (Align 6 root-conduit nodes!)
        b_start = stage_header(2)
        coords = [(-6, 3), (-2, 5), (2, 5), (6, 3), (-3, -3), (3, -3)]
        for i, (rx, rz) in enumerate(coords, start=1):
            b_start += node_summon(rx, 0, rz, 2, i, f"🌿 Mạch Rễ #{i}", "#86EFAC", "minecraft:moss_block", f"tm.earth_root_{i}")
            b_start.append(f"scoreboard players set @s tm.tr_e_r{i} 0")
        write_fn(sn_dir / "stage_b_start.mcfunction", b_start)
        write_fn(sn_dir / "stage_b_tick.mcfunction", [
            "execute at @e[type=minecraft:interaction,tag=tm.tr_st_2,distance=..22] run particle minecraft:spore_blossom_air ~ ~1.0 ~ 0.35 0.35 0.35 0.02 4",
        ])
        b_click = [
            *[f"execute if score #nid tm.sr_node_id matches {i} run scoreboard players set @s tm.tr_e_r{i} 1" for i in range(1, 7)],
            "playsound minecraft:block.moss.place player @s ~ ~ ~ 0.9 1.2",
            "particle minecraft:happy_villager ~ ~1.2 ~ 0.5 0.5 0.5 0.04 12",
            "scoreboard players set @s tm.sr_trial_prog 0",
            *[f"execute if score @s tm.tr_e_r{i} matches 1.. run scoreboard players add @s tm.sr_trial_prog 1" for i in range(1, 7)],
            'title @s actionbar [{"text":"🌿 Mạch Rễ Lục Bảo Kết Nối: ","color":"green","bold":true},{"score":{"name":"@s","objective":"tm.sr_trial_prog"},"color":"yellow"},{"text":"/6 Nút","color":"white"}]',
            "execute if score @s tm.sr_trial_prog matches 6.. run function trip_monogatari:spirit_realm/earth/rootwarden/stage_b_done",
        ]
        write_fn(sn_dir / "stage_b_click.mcfunction", b_click)
        write_fn(sn_dir / "stage_b_done.mcfunction", stage_complete(2, "stage_c_start"))

        # EARTH C: Weight of the Stone (Pick up virtual counterweight stone & place on 4 plinths — ZERO mining!)
        c_start = stage_header(3)
        c_start += node_summon(0, 0, 2,  3, 5, "🪨 Kho Đá Đối Trọng (Chạm để Nâng)", "#E6C36B", "minecraft:lodestone")
        c_start += node_summon(-5, 0, 5, 3, 1, "⚖ Bệ Cân Bằng #1", "#A3E635", "minecraft:polished_deepslate", "tm.earth_plinth")
        c_start += node_summon(5, 0, 5,  3, 2, "⚖ Bệ Cân Bằng #2", "#A3E635", "minecraft:polished_deepslate", "tm.earth_plinth")
        c_start += node_summon(-5, 0, -4, 3, 3, "⚖ Bệ Cân Bằng #3", "#A3E635", "minecraft:polished_deepslate", "tm.earth_plinth")
        c_start += node_summon(5, 0, -4,  3, 4, "⚖ Bệ Cân Bằng #4", "#A3E635", "minecraft:polished_deepslate", "tm.earth_plinth")
        write_fn(sn_dir / "stage_c_start.mcfunction", c_start)
        write_fn(sn_dir / "stage_c_tick.mcfunction", [
            "execute if score @s tm.trial_carry matches 1 anchored eyes positioned ^ ^-0.3 ^1.3 run particle minecraft:happy_villager ~ ~ ~ 0.1 0.1 0.1 0.01 3",
        ])
        write_fn(sn_dir / "stage_c_click.mcfunction", [
            "execute if score #nid tm.sr_node_id matches 5 run scoreboard players set @s tm.trial_carry 1",
            "execute if score #nid tm.sr_node_id matches 5 run playsound minecraft:block.deepslate.break player @s ~ ~ ~ 0.8 0.85",
            'execute if score #nid tm.sr_node_id matches 5 run title @s actionbar {"text":"🪨 Đang mang Khối Đá Đối Trọng — hãy đặt lên Bệ Cân Bằng!","color":"gold","bold":true}',
            "execute if score #nid tm.sr_node_id matches 5 run return 0",
            # Placing on plinth 1..4
            "execute unless score @s tm.trial_carry matches 1 run return run tellraw @s [{\"text\":\"[⚖ Bệ Cân Bằng] \",\"color\":\"yellow\"},{\"text\":\"Hãy chạm vào [Kho Đá Đối Trọng] để nâng 1 khối đá ảo trước!\",\"color\":\"white\"}]",
            "scoreboard players set @s tm.trial_carry 0",
            "scoreboard players add @s tm.sr_trial_prog 1",
            "playsound minecraft:block.anvil.place player @s ~ ~ ~ 0.6 0.8",
            'tellraw @s [{"text":"[⚖ Sức Nặng Của Đá] ","color":"green","bold":true},{"text":"Đã cân bằng bệ đá (","color":"white"},{"score":{"name":"@s","objective":"tm.sr_trial_prog"},"color":"green"},{"text":"/4)!","color":"white"}]',
            "execute if score @s tm.sr_trial_prog matches 4.. run function trip_monogatari:spirit_realm/earth/rootwarden/stage_c_done",
        ])
        write_fn(sn_dir / "stage_c_done.mcfunction", stage_complete(3, "stage_d_start"))

        # EARTH D: The Living Foundation (Brace against 3 telegraphed seismic pulses — non-combat!)
        d_start = stage_header(4)
        d_start.append("scoreboard players set @s tm.trial_bal 3")
        d_start.append("scoreboard players set @s tm.trial_sub 1")
        d_start += node_summon(-5, 0, 5, 4, 1, "🏛 Trụ Gia Cố Tây", "#86EFAC", "minecraft:chiseled_deepslate")
        d_start += node_summon(5, 0, 5,  4, 2, "🏛 Trụ Gia Cố Đông", "#86EFAC", "minecraft:chiseled_deepslate")
        write_fn(sn_dir / "stage_d_start.mcfunction", d_start)
        write_fn(sn_dir / "stage_d_tick.mcfunction", [
            "scoreboard players add @s tm.trial_phase 1",
            "execute if score @s tm.trial_phase matches 6.. run scoreboard players set @s tm.trial_phase 0",
            # Highlight active brace pillar (1 or 2)
            "execute if score @s tm.trial_sub matches 1 at @e[type=minecraft:interaction,tag=tm.tr_st_4,tag=tm.tr_idx_1,distance=..22] run particle minecraft:end_rod ~ ~1.5 ~ 0.4 0.6 0.4 0.02 10",
            "execute if score @s tm.trial_sub matches 2 at @e[type=minecraft:interaction,tag=tm.tr_st_4,tag=tm.tr_idx_2,distance=..22] run particle minecraft:end_rod ~ ~1.5 ~ 0.4 0.6 0.4 0.02 10",
            "execute if score @s tm.trial_phase matches 4 run playsound minecraft:entity.ravager.step player @s ~ ~ ~ 0.8 0.7",
            'execute if score @s tm.trial_phase matches 4 run title @s actionbar {"text":"⚠ ĐỊA CHẤN SẮP ĐẾN! CHẠM TRỤ GIA CỐ PHÁT SÁNG NGAY!","color":"gold","bold":true}',
            # Seismic pulse hits on phase 5 if player hasn't braced yet
            "execute if score @s tm.trial_phase matches 5 if score @s tm.trial_carry matches 0 run scoreboard players remove @s tm.trial_bal 1",
            "execute if score @s tm.trial_phase matches 5 if score @s tm.trial_carry matches 0 run playsound minecraft:entity.generic.explode player @s ~ ~ ~ 0.4 0.6",
            "execute if score @s tm.trial_phase matches 5 if score @s tm.trial_carry matches 1 run scoreboard players add @s tm.sr_trial_prog 1",
            "execute if score @s tm.trial_phase matches 5 if score @s tm.trial_carry matches 1 run scoreboard players set @s tm.trial_carry 0",
            "scoreboard players operation #root tm.misc = @s tm.trial_sub",
            "execute if score @s tm.trial_phase matches 5 if score #root tm.misc matches 1 run scoreboard players set @s tm.trial_sub 2",
            "execute if score @s tm.trial_phase matches 5 if score #root tm.misc matches 2 run scoreboard players set @s tm.trial_sub 1",
            "execute if score @s tm.trial_bal matches ..0 run scoreboard players set @s tm.sr_trial_prog 0",
            "execute if score @s tm.trial_bal matches ..0 run scoreboard players set @s tm.trial_bal 3",
            "execute if score @s tm.sr_trial_prog matches 3.. run function trip_monogatari:spirit_realm/earth/rootwarden/stage_d_done",
        ])
        write_fn(sn_dir / "stage_d_click.mcfunction", [
            "execute if score #nid tm.sr_node_id = @s tm.trial_sub run scoreboard players set @s tm.trial_carry 1",
            "execute if score #nid tm.sr_node_id = @s tm.trial_sub run playsound minecraft:block.beacon.activate player @s ~ ~ ~ 0.7 1.3",
            'execute if score #nid tm.sr_node_id = @s tm.trial_sub run title @s actionbar {"text":"✦ Trụ Gia Cố Đã Khóa — Vững Vàng Qua Đợt Địa Chấn!","color":"green","bold":true}',
        ])
        write_fn(sn_dir / "stage_d_done.mcfunction", stage_complete(4, "stage_e_start"))

        # EARTH E: What You Leave Behind (2 Keystone Charges across 3 nodes: Shared Foundation + Shared Bridge vs Selfish Vault!)
        e_start = stage_header(5)
        e_start.append("scoreboard players set @s tm.tr_e_k1 0")
        e_start.append("scoreboard players set @s tm.tr_e_k2 0")
        e_start += node_summon(-5, 0, 5, 5, 1, "🏛 Gia Cố Nền Móng Trung Tâm (Chung)", "#86EFAC", "minecraft:emerald_block")
        e_start += node_summon(5, 0, 5,  5, 2, "🌉 Gia Cố Cầu Đá Cộng Đồng (Chung)", "#A3E635", "minecraft:mossy_stone_bricks")
        e_start += node_summon(0, 0, 8,  5, 3, "💰 Hầm Kho Báu Lối Tắt (Cá Nhân)", "#FACC15", "minecraft:gold_block")
        write_fn(sn_dir / "stage_e_start.mcfunction", e_start)
        write_fn(sn_dir / "stage_e_tick.mcfunction", [
            "execute at @e[type=minecraft:interaction,tag=tm.tr_st_5,distance=..22] run particle minecraft:happy_villager ~ ~1.2 ~ 0.35 0.4 0.35 0.02 4",
        ])
        write_fn(sn_dir / "stage_e_click.mcfunction", [
            # Selfish shortcut chosen -> calm philosophical lesson & fair retry!
            "execute if score #nid tm.sr_node_id matches 3 run scoreboard players set @s tm.tr_e_k1 0",
            "execute if score #nid tm.sr_node_id matches 3 run scoreboard players set @s tm.tr_e_k2 0",
            *["execute if score #nid tm.sr_node_id matches 3 run " + ln for ln in fail_snippet("Rootwarden lặng lẽ lắc đầu: 'Khi nền móng chung sụp đổ, kho báu riêng cũng chôn vùi theo. Hãy đặt 2 Lõi Khóa cho Nền Móng và Cầu Đá Chung.'")],
            "execute if score #nid tm.sr_node_id matches 3 run return 0",
            "execute if score #nid tm.sr_node_id matches 1 run scoreboard players set @s tm.tr_e_k1 1",
            "execute if score #nid tm.sr_node_id matches 2 run scoreboard players set @s tm.tr_e_k2 1",
            "playsound minecraft:block.beacon.power_select player @s ~ ~ ~ 0.8 1.25",
            "scoreboard players set @s tm.sr_trial_prog 0",
            "execute if score @s tm.tr_e_k1 matches 1.. run scoreboard players add @s tm.sr_trial_prog 1",
            "execute if score @s tm.tr_e_k2 matches 1.. run scoreboard players add @s tm.sr_trial_prog 1",
            'tellraw @s [{"text":"[✦ Điều Ngươi Để Lại] ","color":"green","bold":true},{"text":"Đã gia cố công trình chung (","color":"white"},{"score":{"name":"@s","objective":"tm.sr_trial_prog"},"color":"green"},{"text":"/2 Lõi Khóa)!","color":"white"}]',
            "execute if score @s tm.sr_trial_prog matches 2.. run function trip_monogatari:spirit_realm/earth/rootwarden/confirm",
        ])


def wire_master_spirit_realm() -> None:
    sr = DP_FN / "spirit_realm"
    # 1. spirit_realm/init.mcfunction (add all V3 state/checkpoint/puzzle scoreboards + entities/init!)
    write_fn(sr / "init.mcfunction", [
        "# Wave D1 + Four Elements V3.0 — Spirit Realm, 4x5 Trials & Entities Scoreboards",
        "scoreboard objectives add tm_spirit trigger",
        "scoreboard objectives add tm.sr_frags dummy",
        "scoreboard objectives add tm.sr_f1 dummy",
        "scoreboard objectives add tm.sr_f2 dummy",
        "scoreboard objectives add tm.sr_f3 dummy",
        "scoreboard objectives add tm.sr_gate_open dummy",
        "scoreboard objectives add tm.sr_trial_id dummy",
        "scoreboard objectives add tm.sr_trial_stage dummy",
        "scoreboard objectives add tm.sr_trial_prog dummy",
        "scoreboard objectives add tm.sr_trial_t dummy",
        "scoreboard objectives add tm.sr_trial_cd dummy",
        "scoreboard objectives add tm.sr_ritual_t dummy",
        "scoreboard objectives add tm.sr_ritual_el dummy",
        "scoreboard objectives add tm.sr_cinder_done dummy",
        "scoreboard objectives add tm.sr_nymara_done dummy",
        "scoreboard objectives add tm.sr_zephyra_done dummy",
        "scoreboard objectives add tm.sr_terrava_done dummy",
        "scoreboard objectives add tm.sr_soul_elem dummy",
        "scoreboard objectives add tm.sr_ret_x dummy",
        "scoreboard objectives add tm.sr_ret_y dummy",
        "scoreboard objectives add tm.sr_ret_z dummy",
        "scoreboard objectives add tm.sr_chk_x dummy",
        "scoreboard objectives add tm.sr_chk_y dummy",
        "scoreboard objectives add tm.sr_chk_z dummy",
        "scoreboard objectives add tm.sp_alt_x dummy",
        "scoreboard objectives add tm.sp_alt_y dummy",
        "scoreboard objectives add tm.sp_alt_z dummy",
        "scoreboard objectives add tm.sr_node_id dummy",
        "scoreboard objectives add tm.tr_el dummy",
        "scoreboard objectives add tm.tr_st dummy",
        # V3.0 Per-element state machine (0..7) + checkpoint (0..5) + hints + puzzle vars
        "scoreboard objectives add tm.elem_fire_state dummy",
        "scoreboard objectives add tm.elem_water_state dummy",
        "scoreboard objectives add tm.elem_air_state dummy",
        "scoreboard objectives add tm.elem_earth_state dummy",
        "scoreboard objectives add tm.trial_cp dummy",
        *[f"scoreboard objectives add tm.cp_{spec.el} dummy" for spec in ELEMS],
        "scoreboard objectives add tm.trial_fails dummy",
        "scoreboard objectives add tm.trial_sub dummy",
        "scoreboard objectives add tm.trial_phase dummy",
        "scoreboard objectives add tm.trial_bal dummy",
        "scoreboard objectives add tm.trial_hold dummy",
        "scoreboard objectives add tm.trial_carry dummy",
        "scoreboard objectives add tm.tr_w_m1 dummy",
        "scoreboard objectives add tm.tr_w_m2 dummy",
        "scoreboard objectives add tm.tr_w_m3 dummy",
        "scoreboard objectives add tm.tr_w_m4 dummy",
        "scoreboard objectives add tm.tr_a_l1 dummy",
        "scoreboard objectives add tm.tr_a_l2 dummy",
        "scoreboard objectives add tm.tr_a_l3 dummy",
        "scoreboard objectives add tm.tr_e_r1 dummy",
        "scoreboard objectives add tm.tr_e_r2 dummy",
        "scoreboard objectives add tm.tr_e_r3 dummy",
        "scoreboard objectives add tm.tr_e_r4 dummy",
        "scoreboard objectives add tm.tr_e_r5 dummy",
        "scoreboard objectives add tm.tr_e_r6 dummy",
        "scoreboard objectives add tm.tr_e_k1 dummy",
        "scoreboard objectives add tm.tr_e_k2 dummy",
        "scoreboard players enable @a tm_spirit",
        "function trip_monogatari:spirit_realm/entities/init",
        "function trip_monogatari:ability/init",
        "function trip_monogatari:celestial/init",
    ])

    # 2. spirit_realm/tick_1s.mcfunction (wire entities/tick_1s + V3 5-stage trial tick!)
    write_fn(sr / "tick_1s.mcfunction", [
        "# Four Elements V3.0 — Spirit Realm 1-second loop (Zero idle TPS when no players nearby)",
        "scoreboard players enable @a tm_spirit",
        "execute as @a[scores={tm_spirit=1..}] at @s run function trip_monogatari:spirit_realm/trigger_menu",
        # Initialize newly generated structure anchors when a player is nearby
        *[f"execute as @e[type=marker,tag=tm.court.{s.el}] at @s if entity @p[distance=..18] unless entity @e[type=interaction,tag=tm.sentinel_npc.{s.el},distance=..0.5] run function trip_monogatari:spirit_realm/{s.el}/{s.sentinel_id}/ensure" for s in ELEMS],
        "execute as @e[type=minecraft:marker,tag=tm.sp_needs_init] at @s if entity @p[distance=..48] run function trip_monogatari:spirit_realm/init_anchor",
        # Proximity-gated 8 Heroic Spirit & Sentinel Rig Animations + Aura Particles
        "function trip_monogatari:spirit_realm/entities/tick_1s",
        # Portal ambient VFX
        "execute at @e[type=minecraft:interaction,tag=tm.spirit_gate_interact] if entity @p[distance=..24] run particle minecraft:portal ~ ~1.4 ~ 0.6 0.9 0.6 0.08 14",
        "execute at @e[type=minecraft:interaction,tag=tm.spirit_return_interact] if entity @p[distance=..24] run particle minecraft:end_rod ~ ~1.0 ~ 0.5 0.6 0.5 0.02 10",
        # Tick active V3 elemental trials & Heart of Spirits rituals
        "execute as @a[scores={tm.sr_trial_id=1..4}] at @s run function trip_monogatari:spirit_realm/trials/tick_player_1s",
        "execute as @a[scores={tm.sr_ritual_t=1..}] at @s run function trip_monogatari:spirit_realm/ritual/tick_1s",
        # Tick Celestial Events
        "function trip_monogatari:celestial/tick_1s",
    ])

    # 3. on_interact_dispatch.mcfunction (route Spirit NPCs, Sentinel NPCs, Trial Nodes, Gate, Cartographer, Pedestals)
    write_fn(sr / "on_interact_dispatch.mcfunction", [
        "advancement revoke @s only trip_monogatari:event/spirit_interact_npc",
        "execute if entity @e[type=minecraft:interaction,tag=tm.spirit_gate_interact,distance=..5.5] run return run function trip_monogatari:spirit_realm/gate/on_interact_gate",
        "execute if entity @e[type=minecraft:interaction,tag=tm.spirit_return_interact,distance=..5.5] run return run function trip_monogatari:spirit_realm/gate/return_overworld",
        "execute if entity @e[type=minecraft:interaction,tag=tm.spirit_cartographer_interact,distance=..5.5] run return run function trip_monogatari:spirit_realm/cartographer/on_interact",
        "execute if entity @e[type=minecraft:interaction,tag=tm.spirit_pedestal,distance=..5.5] run return run function trip_monogatari:spirit_realm/ritual/on_interact_pedestal",
        "execute if entity @e[type=minecraft:interaction,tag=tm.spirit_trial_node,distance=..5.5] run return run function trip_monogatari:spirit_realm/trials/on_interact_node",
        "execute if entity @e[type=minecraft:interaction,tag=tm.sentinel_npc,distance=..5.5] run return run function trip_monogatari:spirit_realm/spirits/on_interact_sentinel",
        "execute if entity @e[type=minecraft:interaction,tag=tm.spirit_npc,distance=..5.5] run return run function trip_monogatari:spirit_realm/spirits/on_interact_spirit",
    ])

    write_fn(sr / "spirits" / "on_interact_spirit.mcfunction", [
        "execute if entity @e[type=minecraft:interaction,tag=tm.spirit_npc.fire,distance=..5.5] run return run function trip_monogatari:spirit_realm/fire/eternal_flame/interact",
        "execute if entity @e[type=minecraft:interaction,tag=tm.spirit_npc.water,distance=..5.5] run return run function trip_monogatari:spirit_realm/water/nymara/interact",
        "execute if entity @e[type=minecraft:interaction,tag=tm.spirit_npc.air,distance=..5.5] run return run function trip_monogatari:spirit_realm/air/zephyra/interact",
        "execute if entity @e[type=minecraft:interaction,tag=tm.spirit_npc.earth,distance=..5.5] run return run function trip_monogatari:spirit_realm/earth/terrava/interact",
    ])

    write_fn(sr / "spirits" / "on_interact_sentinel.mcfunction", [
        "execute if entity @e[type=minecraft:interaction,tag=tm.sentinel_npc.fire,distance=..5.5] run return run function trip_monogatari:spirit_realm/fire/ignis_warden/interact",
        "execute if entity @e[type=minecraft:interaction,tag=tm.sentinel_npc.water,distance=..5.5] run return run function trip_monogatari:spirit_realm/water/tideborn_warden/interact",
        "execute if entity @e[type=minecraft:interaction,tag=tm.sentinel_npc.air,distance=..5.5] run return run function trip_monogatari:spirit_realm/air/gale_sentinel/interact",
        "execute if entity @e[type=minecraft:interaction,tag=tm.sentinel_npc.earth,distance=..5.5] run return run function trip_monogatari:spirit_realm/earth/rootwarden/interact",
    ])

    # 4. Multiplayer-isolated trial cleanup + node click router + 1s trial ticker
    write_fn(sr / "trials" / "cleanup_player.mcfunction", [
        "# Multiplayer-isolated cleanup: ONLY removes trial markers/displays belonging to THIS player's tm.pid!",
        "scoreboard players operation #cl_pid tm.pid = @s tm.pid",
        "execute as @e[type=minecraft:interaction,tag=tm.trial_ent,distance=..64] if score @s tm.pid = #cl_pid tm.pid run kill @s",
        "execute as @e[type=minecraft:text_display,tag=tm.trial_ent,distance=..64] if score @s tm.pid = #cl_pid tm.pid run kill @s",
        "execute as @e[type=minecraft:item_display,tag=tm.trial_ent,distance=..64] if score @s tm.pid = #cl_pid tm.pid run kill @s",
        "execute as @e[type=minecraft:block_display,tag=tm.trial_ent,distance=..64] if score @s tm.pid = #cl_pid tm.pid run kill @s",
        "execute as @e[type=minecraft:marker,tag=tm.trial_ent,distance=..64] if score @s tm.pid = #cl_pid tm.pid run kill @s",
    ])

    write_fn(sr / "trials" / "read_click.mcfunction", [
        # Interaction entities remember their last right-clicking player.
        "execute unless data entity @s interaction run return 0",
        "scoreboard players set @s tm.misc 0",
        "execute store success score @s tm.misc on target if entity @s[tag=tm.tr_clicker]",
        "execute unless score @s tm.misc matches 1 run return 0",
        "data remove entity @s interaction",
        "scoreboard players operation #nid tm.sr_node_id = @s tm.sr_node_id",
        "execute if entity @s[tag=tm.earth_plinth] if score @a[tag=tm.tr_clicker,limit=1] tm.trial_carry matches 1 run kill @s",
        *[f"execute if entity @s[tag=tm.{tag}] run kill @s" for tag in ("fire_real", "fire_decoy", "water_prism")],
    ])
    write_fn(sr / "trials" / "on_interact_node.mcfunction", [
        "# Route trial node clicks strictly to the player's active element & stage (1..5)",
        "scoreboard players set #nid tm.sr_node_id 0",
        "execute unless score @s tm.sr_trial_id matches 1..4 run return 0",
        "scoreboard players operation #owner tm.pid = @s tm.pid",
        "tag @s add tm.tr_clicker",
        "execute as @e[type=minecraft:interaction,tag=tm.tr_v3,distance=..6] if score @s tm.pid = #owner tm.pid if score @s tm.tr_el = @a[tag=tm.tr_clicker,limit=1] tm.sr_trial_id if score @s tm.tr_st = @a[tag=tm.tr_clicker,limit=1] tm.sr_trial_stage run function trip_monogatari:spirit_realm/trials/read_click",
        "tag @s remove tm.tr_clicker",
        "execute if score #nid tm.sr_node_id matches 0 run return 0",
        # Route per element (1..4) and stage (1..5)
        *[
            f"execute if score @s tm.sr_trial_id matches {s.idx} if score @s tm.sr_trial_stage matches {st_i} run return run function trip_monogatari:spirit_realm/{s.el}/{s.sentinel_id}/stage_{code}_click"
            for s in ELEMS
            for st_i, code in enumerate(("a", "b", "c", "d", "e"), start=1)
        ],
    ])

    write_fn(sr / "trials" / "tick_player_1s.mcfunction", [
        "# 1-second active trial timer & stage-specific mechanism heartbeat",
        "scoreboard players remove @s tm.sr_trial_t 1",
        "execute if score @s tm.sr_trial_t matches ..0 run return run function trip_monogatari:spirit_realm/trials/reset_current",
        *[
            f"execute if score @s tm.sr_trial_id matches {s.idx} if score @s tm.sr_trial_stage matches {st_i} run return run function trip_monogatari:spirit_realm/{s.el}/{s.sentinel_id}/stage_{code}_tick"
            for s in ELEMS
            for st_i, code in enumerate(("a", "b", "c", "d", "e"), start=1)
        ],
    ])

    write_fn(sr / "trials" / "reset_current.mcfunction", [
        "# Anti-softlock safe trial stage reset (preserves saved checkpoint tm.trial_cp!)",
        "function trip_monogatari:spirit_realm/trials/cleanup_player",
        *[f"execute if score @s tm.sr_trial_id matches {s.idx} run return run function trip_monogatari:spirit_realm/{s.el}/{s.sentinel_id}/reset" for s in ELEMS],
        "scoreboard players set @s tm.sr_trial_id 0",
        "scoreboard players set @s tm.sr_trial_stage 0",
    ])

    # Keep legacy reward calls on the same one-time recognition path.
    for s in ELEMS:
        write_fn(sr / "trials" / f"reward_{s.el}.mcfunction", [
            f"# Redirected to Spirit-only Recognition Ritual ({s.spirit_name})",
            f"execute unless entity @s[tag=tm.spirit_sentinel_confirmed.{s.el_upper}] run return 0",
            f"function trip_monogatari:spirit_realm/{s.el}/{s.spirit_id}/ritual",
        ])

    # 5. Master trigger_menu.mcfunction (handles both Spirit Journal 1..4 & all 4x10 dialog actions!)
    trig_lines = [
        "scoreboard players operation #act tm.misc = @s tm_spirit",
        "scoreboard players set @s tm_spirit 0",
        "scoreboard players enable @s tm_spirit",
        # 1: Status readout
        'execute if score #act tm.misc matches 1 run tellraw @s [{"text":"━━━ Tiến Độ Linh Giới (Tứ Nguyên Tố V3) ━━━\\n","color":"aqua","bold":true},{"text":"• Mảnh Linh Giới: ","color":"gray"},{"score":{"name":"@s","objective":"tm.sr_frags"},"color":"gold","bold":true},{"text":"/3  |  Checkpoint hiện tại: ","color":"gray"},{"score":{"name":"@s","objective":"tm.trial_cp"},"color":"green","bold":true},{"text":"/5\\n• Hỏa (Eternal Flame): ","color":"gray"},{"score":{"name":"@s","objective":"tm.elem_fire_state"},"color":"#FF9638"},{"text":"/7  |  Thủy (Nymara): ","color":"gray"},{"score":{"name":"@s","objective":"tm.elem_water_state"},"color":"#6EE7F8"},{"text":"/7\\n• Phong (Zephyra): ","color":"gray"},{"score":{"name":"@s","objective":"tm.elem_air_state"},"color":"#C8FFF2"},{"text":"/7  |  Thổ (Terrava): ","color":"gray"},{"score":{"name":"@s","objective":"tm.elem_earth_state"},"color":"#86EFAC"},{"text":"/7","color":"gray"}]',
        # 2: Safe Spirit Soul Recovery
        'execute if score #act tm.misc matches 2 if score @s tm.elem_id matches 1..4 run tellraw @s [{"text":"[Spirit Realm] ","color":"aqua","bold":true},{"text":"Bạn đã liên kết Nguyên Tố rồi — không cần khôi phục Spirit Soul.","color":"yellow"}]',
        "execute if score #act tm.misc matches 2 unless score @s tm.elem_id matches 1..4 run function trip_monogatari:spirit_realm/ritual/recover_soul",
        # 3: Open HUD controls
        "execute if score #act tm.misc matches 3 run function trip_monogatari:spirit_realm/ritual/reissue_bending_gems",
        # 4: Safe trial reset or return Overworld
        "execute if score #act tm.misc matches 4 if score @s tm.sr_trial_id matches 1..4 run return run function trip_monogatari:spirit_realm/trials/reset_current",
        "execute if score #act tm.misc matches 4 run function trip_monogatari:spirit_realm/gate/return_overworld",
    ]

    for s in ELEMS:
        el = s.el
        trig_lines.extend([
            f"execute if score #act tm.misc matches {trig_code(s.idx, 0)} run dialog show @s trip_monogatari:spirit_{el}_meet",
            f"execute if score #act tm.misc matches {trig_code(s.idx, 1)} run dialog show @s trip_monogatari:spirit_{el}_turtles",
            f"execute if score #act tm.misc matches {trig_code(s.idx, 2)} run dialog show @s trip_monogatari:spirit_{el}_philosophy",
            f"execute if score #act tm.misc matches {trig_code(s.idx, 3)} run function trip_monogatari:spirit_realm/{el}/{s.spirit_id}/goto_sentinel",
            f"execute if score #act tm.misc matches {trig_code(s.idx, 4)} run function trip_monogatari:spirit_realm/{el}/{s.sentinel_id}/trial_start",
            f"execute if score #act tm.misc matches {trig_code(s.idx, 5)} run function trip_monogatari:spirit_realm/{el}/{s.sentinel_id}/hint",
            f"execute if score #act tm.misc matches {trig_code(s.idx, 6)} run function trip_monogatari:spirit_realm/{el}/{s.sentinel_id}/reset",
            f"execute if score #act tm.misc matches {trig_code(s.idx, 7)} run function trip_monogatari:spirit_realm/{el}/{s.spirit_id}/return_to_spirit",
            f"execute if score #act tm.misc matches {trig_code(s.idx, 8)} run function trip_monogatari:spirit_realm/{el}/{s.spirit_id}/ritual",
            f"execute if score #act tm.misc matches {trig_code(s.idx, 9)} run dialog show @s trip_monogatari:sentinel_{el}_hub",
        ])

    write_fn(sr / "trigger_menu.mcfunction", trig_lines)

    # 6. Update dialog/spirit_journal.json with V3.0 canon names (Eternal Flame + 4 Sentinels + Skill Config button!)
    write_json(DP_DLG / "spirit_journal.json", {
        "type": "minecraft:multi_action",
        "title": {"text": "✦ Nhật Ký Linh Giới — Tứ Nguyên Tố V3", "color": "aqua", "bold": True},
        "body": [{
            "type": "minecraft:plain_message",
            "contents": {
                "text": "Thuở sơ khai, các Cổ Quy (Ancient Turtles) đã trao khả năng kết nối nguyên tố cho nhân loại. Ngày nay, 4 dòng nguyên tố cổ xưa được gìn giữ trong Spirit Realm bởi 4 Linh Thể và 4 Hộ Vệ Thử Thách:\n\n• Hỏa (Eternal Flame & Ignis Warden — Verdant Ember Sanctum): Tìm vòng tro bay giữa rừng cháy & miệng núi lửa cổ.\n• Thủy (Nymara & Tideborn Warden — Moonwell Sanctuary): Lắng nghe chuông nước, tìm dòng chảy phát sáng xanh lam & hồ trăng cổ.\n• Phong (Zephyra & Gale Sentinel — Skyborne Monastery): Quan sát hướng lá bay, vòng bụi gió & tu viện đảo bay (không cần Elytra).\n• Thổ (Terrava & Rootwarden — Rootbound Citadel): Cảm nhận mặt đất rung nhẹ, rễ cổ thụ xuyên đá & tinh thể lục bảo.\n\nVòng hành trình: Gặp Linh Thể → Qua 5 giai đoạn Thử Thách của Hộ Vệ → Trở về Linh Thể làm Lễ Công Nhận nhận Spirit Soul → Liên kết tại Điện Tâm Linh.",
                "color": "gray",
            },
        }],
        "columns": 2,
        "actions": [
            {"label": {"text": "📜 Xem Tiến Độ & Checkpoint", "color": "gold"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_spirit set 1"}},
            {"label": {"text": "⚙ Bảng Chỉnh Kỹ Năng & HUD", "color": "yellow"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_skill_cfg set 1"}},
            {"label": {"text": "💎 Khôi Phục Spirit Soul Bị Mất", "color": "aqua"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_spirit set 2"}},
            {"label": {"text": "🌀 Đặt Lại Giai Đoạn / Về Overworld", "color": "red"}, "action": {"type": "minecraft:run_command", "command": "trigger tm_spirit set 4"}},
        ],
    })


def main() -> None:
    for s in ELEMS:
        build_dialogs_for_elem(s)
        build_element_trial_functions(s)
    wire_master_spirit_realm()
    print("[DONE] Built 32 branching MC 26.3 dialogs + 4x5=20 Trial Stages + Recognition Rituals (100% Datapack).")


if __name__ == "__main__":
    main()
