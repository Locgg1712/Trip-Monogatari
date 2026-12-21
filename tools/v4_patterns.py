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


# Local landing distances, chosen once before wind-up. A stationary player
# anywhere in the target band must be within the marked landing disk.
AIMED = {
    "MimicLeapingChomp",
    "MegaLeapSlam",
    "ImmortalBurrowAmbush",
    "DevilInfernoDive",
    "ForsakenShadowPounce",
    "MoscoPounceSlam",
    "WitchHexPotion",
    "WitchCovenRitual",
    "MorbexVoidRitual",
    "LuxMeteorStomp",
}


def aims(move):
    if move.id not in AIMED:
        return (move.reach,)
    return tuple(range(1, move.reach + 1, 2))


def fan(reach, left, right, delay=0):
    return sum((arc(r, left, right, 1.14, delay) for r in range(1, reach + 1, 2)), [])


def pulse(radii, gap=0, delay=0, step=4):
    # Leave a rear exit when the attack covers most of the arena.
    return sum((arc(d, -180 + gap, 180 - gap, 1.17, delay + i * step) for i, d in enumerate(radii)), [])


def travel(a, b, width, delay=0):
    return [Point(p.x, p.z, p.radius, delay + 2 * (i // 2)) for i, p in enumerate(line(a, b, width))]


def spots(radius, count, width, delay=0, step=2):
    return [Point(*polar(radius, 360 * i / count), width, delay + i * step) for i in range(count)]


def pattern(move, z):
    d = move.reach
    target = (0, z)
    match move.id:
        case "MimicTongueLash":
            return travel((0, 1), (0, 5.6), 0.86) + arc(4.8, -46, 46, 1.1, 6)
        case "MimicLeapingChomp":
            return burst(target, 1.85, 8)
        case "GuardSpearThrust":
            return line((0, 0.8), (0, 4.8), 0.74)
        case "GuardPhalanxWall":
            return sum((line((-1.6, i), (1.6, i), 1.06, 2 * (i - 1)) for i in range(1, 5)), [])
        case "CovenStar":
            pts = [polar(9, 72 * i) for i in range(5)]
            return sum((line(pts[i], pts[(i + 2) % 5], 0.9, 2 * i) for i in range(5)), [])
        case "WitchHexPotion":
            return burst(target, 1.6, 10) + burst(target, 2.3, 18) + burst(target, 2.55, 28)
        case "WitchCovenRitual":
            return arc(3, 0, 360, 1.05, 0, target) + burst(target, 2.1, 8)
        case "ChallengerRoyalCleave":
            return fan(5, -65, 38)
        case "ChallengerJudgmentThrust":
            return travel((0, 1), (0, 5.8), 0.82)
        case "FarseerPsychicBeam":
            return line((0, 0.8), (0, 13.6), 0.84)
        case "FarseerMindShatter":
            return pulse([1, 3, 5, 7, 8], step=2)
        case "MagnetronMagneticPull":
            return pulse([9, 7, 5, 3, 1], 35, step=2)
        case "MagnetronPolarityBeam":
            return (
                line((-1.6, 1), (0, 7), 0.85)
                + line((1.6, 1), (0, 7), 0.85)
                + line((0, 6), (0, 12), 1.12, 4)
            )
        case "MegaLeapSlam":
            return burst(target, 2, 8) + arc(3, 0, 360, 1, 14, target)
        case "MegaIronCharge":
            return travel((0, 1), (0, 5), 1.25) + burst((0, 4), 1.55, 6)
        case "MegaQuakeCombo":
            return pulse([2, 4]) + fan(7, -90, 90, 10) + pulse([6, 8, 9], 32, 20)
        case "RedstoneSlam":
            return sum((travel((0, 2), polar(5, a), 0.96) for a in range(0, 360, 90)), [])
        case "RedstoneMineField":
            return spots(4, 4, 1.6, 6, 4) + spots(8, 6, 1.5, 10, 2)
        case "RedstoneOverload":
            return pulse([3, 5, 7, 9, 11], 30) + sum(
                (line(polar(1, a), polar(10, a), 0.82, 12) for a in (-45, 45)), []
            )
        case "ImmortalBurrowAmbush":
            return burst(target, 2.25, 10)
        case "ImmortalSoulBite":
            return fan(3, -36, 36) + burst((0, 4), 1.3, 4)
        case "ImmortalUndyingSurge":
            return pulse([3, 5, 7, 9], 25, step=2)
        case "GrimgarEarthquakeSmash":
            return travel((0, 1), (0, 7), 1.05) + sum(
                (travel((0, 3), (s * 4, 5), 1, 6) for s in (-1, 1)), []
            )
        case "GrimgarFrenzyCleave":
            return fan(6, -85, 8) + fan(6, -8, 85, 8)
        case "GrimgarWarlordRampage":
            return arc(2, 0, 360, 1.2) + travel((0, 1), (0, 6), 1.4, 6) + arc(3, -75, 75, 1.2, 16, (0, 6))
        case "MorbexDreadBarrage":
            return sum((travel((0, 1), polar(13, a), 0.84, abs(a) // 6) for a in (-24, -12, 0, 12, 24)), [])
        case "MorbexVoidRitual":
            return burst(target, 2.4, 6) + arc(3.5, -130, 130, 1, 12, target)
        case "MorbexSoulHarvest":
            return (
                arc(4, -105, 105, 1.4)
                + arc(6, -100, 100, 1.25, 4)
                + arc(9, -85, 85, 1.15, 8)
                + arc(12, -65, 65, 1, 12)
            )
        case "MarrowPlagueNova":
            return pulse([1, 3, 5, 7], step=2)
        case "MarrowBlightCleave":
            return fan(6, -72, 24) + line((-3, 2), (3, 4), 0.96, 8)
        case "MarrowPestilenceStorm":
            return spots(4, 4, 1.8, 0, 0) + spots(7, 6, 1.9, 8, 0) + spots(10, 8, 1.9, 16, 0)
        case "DevilHellfireTrident":
            # Keep the thrown trident and its swept hit region on the same clock.
            return sum((line((0, 2.4 * i), (0, 2.4 * (i + 1)), 0.86, 2 * (i + 1)) for i in range(5)), [])
        case "DevilInfernoDive":
            return burst(target, 2.45, 10) + arc(3.4, -110, 110, 1, 16, target)
        case "DevilBrimstoneNova":
            return pulse([4, 6, 8, 10, 12], 28, step=2)
        case "ForsakenSonicScreech":
            return sum((arc(i, -46, 46, 1.14, i - 2) for i in range(2, 15, 2)), [])
        case "ForsakenShadowPounce":
            return burst(target, 1.9, 6) + line((-2, z), (2, z), 1, 10)
        case "ForsakenAbyssalDarkness":
            return spots(6, 6, 2, 0, 0) + pulse([13, 11, 9, 7, 5], 36, 6, 2)
        case "MoscoPounceSlam":
            return burst(target, 2.3, 8) + arc(3.2, -150, 150, 1.1, 12, target)
        case "MoscoHemolymphSpray":
            return sum(
                (travel((0, 1), polar(11, a), 0.98, i * 2) for i, a in enumerate((0, -14, 14, -28, 28))), []
            )
        case "MoscoBloodFrenzy":
            return pulse([1, 3, 5, 7, 9, 10], 42, step=2)
        case "HullbreakerAbyssalLunge":
            # Two blocks per step of the carrier, then the pressure impact.
            return sum((line((0, 1 + 2 * i), (0, 2 + 2 * i), 1.28, 2 * i) for i in range(5)), []) + burst(
                (0, 10), 2, 10
            )
        case "HullbreakerMaelstrom":
            return sum(
                (
                    arc(r, a, a + 255, 1.22, i * 4)
                    for i, (r, a) in enumerate([(9, -135), (7, -30), (5, 75), (3, 180)])
                ),
                [],
            ) + burst((0, 0), 2.5, 16)
        case "HullbreakerDepthCrush":
            return burst((0, 0), 3.2) + pulse([13, 11, 9, 7], 25, 6, 4)
        case "TremorAtomicBreath":
            return sum(
                (line(polar(1, a), polar(17.3, a), 1.14, i * 4) for i, a in enumerate((-14, 0, 14))), []
            )
        case "TremorTailQuake":
            return sum((arc(r, -130, 65, 1.2, (r - 2) * 2) for r in (2, 4, 6, 8, 9)), [])
        case "TremorNuclearMeltdown":
            return pulse([8.4, 10.5, 12.5, 14], step=2)
        case "VoidWormBeam":
            return line((0, 1), (0, 15.6), 1.05)
        case "VoidWormCoilCrush":
            from v4_world_clips import coil

            return [
                Point(round(x, 3), round(z, 3), 1.06, delay)
                for delay in (0, 6, 12)
                for x, z, _ in coil(move.warning + delay)
            ]
        case "VoidWormRiftCollapse":
            return pulse([14, 12, 10, 8, 6], 38, step=4) + burst((0, 0), 3.25, 22)
        case "LuxVolcanicEruption":
            return spots(5, 5, 1.72) + spots(10, 8, 1.78, 8)
        case "LuxMeteorStomp":
            return burst(target, 2.5, 12) + arc(3.8, -115, 115, 1.1, 18, target)
        case "LuxExtinctionCataclysm":
            return (
                spots(12, 8, 2, 0, 0)
                + pulse([15, 13, 11, 9, 7, 5], 36, 6, 4)
                + line((0, 1), (0, 6), 1.22, 30)
            )
        case _:
            raise KeyError(move.id)
