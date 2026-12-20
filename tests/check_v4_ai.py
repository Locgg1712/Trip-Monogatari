"""Audit against the player-facing design and exercise generated decision order."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from v4_ai import ROSTER, ROTATIONS, slots, priority, decisions, TIMERS


def test_roster():
    source = (ROOT / "specs/TRIP_MONOGATARI_CHI_TIET_CHIEU_THUC_BOSS.md").read_text()
    rows = re.findall(r"^### (\d+)\.\d+\. [^\n]+\(\x60(\w+)\x60\)\n(.*?)\*\*", source, re.M | re.S)
    moves = [(index, m) for index, group in enumerate(ROSTER.values(), 1) for m in group]
    assert len(rows) == len({m.id for _, m in moves}) == 55
    for (group, name, table), (idx, m) in zip(rows, moves, strict=True):
        assert (int(group), name) == (idx, m.id)
        if not m.cooldown:
            assert name == "WitchSummonSisters" and not m.damage
            continue
        cd, reach, dmg, warn = map(
            float, re.findall(r"^\| (?:Chu kỳ|Phạm vi|Sát thương|Telegraph) \| ([\d.]+)", table, re.M)
        )
        assert (cd * 20, reach, dmg, warn * 20) == (m.cooldown, m.reach, m.damage, m.warning), name


def test_choices():
    for name in ROTATIONS:
        menu = slots(name)
        rules = list(decisions(name, ""))
        for (mode, avoid), line in zip(priority(name), rules, strict=True):
            assert f"v4.{TIMERS[mode]} matches ..0" in line
            assert ("..44" in line) == (mode == 2) == menu[mode].ultimate
            assert ("v4.prev" in line) == avoid
            assert f"distance=..{menu[mode].reach}]" in line
            assert line.endswith(menu[mode].key + "/begin")
        for hp in (100, 45, 44, 1):
            for d in range(1, 20):
                for prev in (0, *menu):
                    for mask in range(8):
                        available = {
                            i
                            for j, (i, m) in enumerate(menu.items())
                            if d <= m.reach and not mask & 1 << j and (i != 2 or hp < 45)
                        }
                        choice = next(
                            (
                                i
                                for i, avoid in priority(name)
                                if i in available and (not avoid or i != prev)
                            ),
                            None,
                        )
                        if available - {prev}:
                            assert choice in available - {prev}
                        if 2 in available and prev != 2:
                            assert choice == 2
                        if not available or available == {2} and prev == 2:
                            assert choice is None
                        elif available == {prev}:
                            assert choice == prev


if __name__ == "__main__":
    test_roster()
    test_choices()
    print("OK: 55 design entries, 21 arena rotations, phase, range, cooldown and repeat cases")
