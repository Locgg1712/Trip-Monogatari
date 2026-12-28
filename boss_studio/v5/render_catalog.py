"""Check the proposal against V4, then render both handoff lists from the same IDs."""
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
from v4_ai import ROSTER


def render():
    rows = json.loads((HERE / "skills.json").read_text(encoding="utf8"))
    assert len(rows) == len({r["id"] for r in rows}) == 100
    assert {r["boss"] for r in rows} == set(ROSTER)
    assert sum(r["new"] for r in rows) == 45
    assert sum(r["unlock"] == "U" for r in rows) == 14
    gates = {"0": "Mở màn", "1": "P1", "2": "P2", "3": "P3", "U": "Dưới 45%"}
    book = ["# 100 chiêu · Bản giao dev", "",
            "Đọc [quy tắc chọn chiêu và ba kịch bản Lux](DEV.md) trước khi triển khai. Các mốc và lượng máu đều là đề xuất V5. Mỗi mục ghi tick tiếp xúc sớm nhất, hồi riêng và trần HP mỗi người mỗi lượt. Mốc t0 là lúc bắt đầu báo đòn, 20t tương đương một giây. Cổng mở tích lũy. P2 dưới 65%, P3 dưới 35%. Thứ tự dưới đây chỉ để tra cứu.", ""]
    art = ["# Danh sách đạo cụ và chuyển động", "", "Mỗi ID ứng với một đoạn hoạt ảnh. Xem [quy cách dựng](MODEL.md) và [kịch bản](CHIEU.md). Tick ghi mốc tiếp xúc đầu tiên. Mở màn dùng chuyển động triệu hồi.", ""]
    num = 0
    for i, (boss, moves) in enumerate(ROSTER.items(), 1):
        group = [r for r in rows if r["boss"] == boss]
        assert len(group) == (3 if i <= 2 else 4 if i <= 6 else 5 if i <= 14 else 6 if i <= 19 else 8)
        assert {r["id"] for r in group if not r["new"]} == {m.id for m in moves}
        header = f'## {i:02} · {group[0]["encounter"]} ({len(group)})'
        book.extend([header, ""])
        art.extend([header, "", "| ID | Đạo cụ cần dựng | Chuyển động chính | Chạm |", "|---|---|---|---:|"])
        for r in group:
            num += 1
            t, cd, hp = r["contact_tick"], r["cooldown_s"], r["damage_cap_hp"]
            assert t % 2 == 0 and all(r[k] for k in ("prefer", "action", "counter", "art"))
            if r["unlock"] == "0":
                assert r["id"] == "WitchSummonSisters" and (t, cd, hp) == (0, 0, 0)
            else:
                assert t >= (28 if r["unlock"] == "U" else 16) and cd > 0 and 0 < hp < 20
            label = "Mới" if r["new"] else "Dựng lại"
            book.extend([f'### {num:03} · {r["title"]} · `{r["id"]}`', "",
                         f'**{label} · {gates[r["unlock"]]} · t{t} · CD {cd}s · ≤{hp} HP**', "",
                         f'- **Ưu tiên** — {r["prefer"]}.', f'- **Diễn biến** — {r["action"]}.',
                         f'- **Đối phó** — {r["counter"]}.', ""])
            art.append(f'| `{r["id"]}` | {r["art"]} | {r["action"]} | {t} |')
        art.append("")
    for path, lines in (("CHIEU.md", book), ("DAO_CU.md", art)):
        (HERE / path).write_text("\n".join(lines), encoding="utf8")
    print(f"{num} skills, {len(ROSTER)} encounters, 55 returning, 45 new")


if __name__ == "__main__":
    render()
