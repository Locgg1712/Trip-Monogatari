"""Local X/Z geometry shared by cues and hit tests. Delays use server ticks."""

from dataclasses import dataclass
from math import cos, sin, radians, ceil, dist


@dataclass(frozen=True)
class Point:
    x: float
    z: float
    radius: float
    delay: int = 0


def line(a, b, r=0.94, t=0):
    size = max(1, ceil(dist(a, b) / (r * 1.35)))
    return [Point(*(round(u + (v - u) * i / size, 3) for u, v in zip(a, b)), r, t) for i in range(size + 1)]


def polar(d, angle):
    return round(d * sin(radians(angle)), 3), round(d * cos(radians(angle)), 3)


def arc(d, start, end, r=1, t=0, center=(0, 0)):
    steps = max(1, ceil(radians(end - start) * d / (r * 1.35)))
    return [
        Point(round(x + center[0], 3), round(z + center[1], 3), r, t)
        for x, z in (
            polar(d, start + (end - start) * i / steps) for i in range(steps + int(end - start < 360))
        )
    ]


def burst(center, radius, t=0):
    return [Point(*center, radius, t)]


def pattern(name, reach, ultimate):
    # The first move is available at full health. P2 selects the longer pattern.
    d = reach
    u = ultimate
    match name:
        case "mimic":
            return (
                line((0, 1), (0, 4), 0.95) + burst((0, 4), 2.1) + (line((-3, 4), (3, 4), 1, 6) if u else [])
            )
        case "royal_guard":
            return line((0, 1), (0, 5), 1.3) + (arc(2.4, -125, 125, 1.1, 6, (0, 4)) if u else [])
        case "witch_kaidaia":
            pts = [polar(d - 0.9, 72 * i) for i in range(5)]
            return sum((line(pts[i], pts[(i + 2) % 5], 0.9, 2 * i if u else 0) for i in range(5)), [])
        case "witch_malificaia":
            return sum(
                (
                    line((-3, z - 2), (3, z + 2), 0.95, t) + line((-3, z + 2), (3, z - 2), 0.95, t)
                    for z, t in ([(4, 0), (2, 6)] if u else [(4, 0)])
                ),
                [],
            )
        case "witch_sylvanaia":
            return arc(5, 0, 360, 1.1) + (arc(2, 0, 360, 1.1, 8) if u else [])
        case "fair_challenger":
            return sum((arc(r, -65, 30, 0.98) for r in (1.2, 2.5, 3.8, 5.1, 6.3)), []) + (
                arc(5, 35, 80, 1, 8) if u else []
            )
        case "farseer":
            return sum(
                (
                    line((0, 1), polar(d - 1, a), 0.9, t)
                    for a, t in ([(0, 0), (-40, 6), (40, 6)] if u else [(0, 0)])
                ),
                [],
            )
        case "magnetron":
            return sum(
                (
                    line((x, 1), (x, 7), 1, 2 * i)
                    for i, x in enumerate((-4, 4, -2, 2, 0) if u else (0, -2, 2))
                ),
                [],
            )
        case "mega_knight":
            return (
                burst((0, 4), 2.3)
                + arc(3.5, 0, 360, 1, 6, (0, 4))
                + (arc(5, 65, 295, 1, 10, (0, 4)) if u else [])
            )
        case "redstone_golem":
            return sum((line(polar(2, a), polar(d - 1, a), 1) for a in range(0, 360, 45 if u else 90)), [])
        case "the_immortal":
            return arc(7, 20, 340, 1.25) + (arc(4, 200, 520, 1.1, 8) if u else [])
        case "grimgar_bugbear":
            return (
                line((0, 1), (0, 6), 1.05)
                + sum((line((0, 3), (s * 4, 5), 1, 6) for s in (-1, 1)), [])
                + (line((-5, 1), (5, 1), 1, 10) if u else [])
            )
        case "morbex_feared":
            return arc(6, -105, 105, 1.25) + (arc(3, -90, 90, 1.15, 6) if u else [])
        case "blighted_marrow":
            return sum((burst(polar(6, a), 2.2) for a in range(0, 360, 60 if u else 90)), [])
        case "blazing_devil":
            return sum((line((0, 1), polar(d - 1, a), 1) for a in (-30, 0, 30)), []) + (
                arc(7, -50, 50, 1, 6) if u else []
            )
        case "forsaken":
            return sum((arc(i, -50, 50, 1, i - 2) for i in range(2, 13 if u else 10, 2)), [])
        case "warped_mosco":
            return (
                line((0, 1), (0, 7), 1.25)
                + burst((0, 7), 2.35, 4)
                + (line((-4, 7), (4, 7), 1.2, 10) if u else [])
            )
        case "hullbreaker":
            return sum((arc(r, -30, 30, 1.5, 12 - r) for r in range(12 if u else 8, 1, -2)), [])
        case "tremorzilla":
            angles = range(-54, 55, 18) if u else (-18, 0, 18)
            return sum((line(polar(2, a), polar(d - 1.2, a), 1.15, 2 * i) for i, a in enumerate(angles)), [])
        case "void_worm":
            return (
                burst((0, 8), 2, 0)
                + line((0, 8), (0, 0), 1.35, 4)
                + (burst((-5, 3), 2, 8) + line((-5, 3), (3, 3), 1.35, 12) if u else [])
            )
        case "luxtructosaurus":
            return sum((arc(r, 32, 328, 1.3, 12 - r) for r in range(12 if u else 8, 3, -2)), []) + line(
                (0, 1), (0, 4), 1, 10
            )
        case _:
            raise KeyError(name)
