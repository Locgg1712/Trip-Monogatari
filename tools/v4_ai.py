"""Compile encounter decisions. A mode is local to one carrier, never a global timer."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Move:
    id: str
    cooldown: int  # ticks
    reach: int
    damage: int
    warning: int = 16

    @property
    def key(self):
        return self.id.lower()

    @property
    def ultimate(self):
        return self.warning == 28


# Order is the tie breaker. Prefer the shorter reach up close. Summoning and
# Shogun have their own entry points and aren't random rotation candidates.
ROSTER = {
    "mimic": (
        Move("MimicTongueLash", 110, 6, 12),
        Move("MimicLeapingChomp", 170, 5, 15),
    ),
    "royal_guard": (
        Move("GuardSpearThrust", 130, 5, 13),
        Move("GuardPhalanxWall", 220, 5, 10),
    ),
    "witch_kaidaia": (
        Move("WitchSummonSisters", 0, 3, 0, 0),
        Move("WitchHexPotion", 130, 12, 13),
        Move("WitchCovenRitual", 220, 10, 15),
    ),
    "fair_challenger": (
        Move("ChallengerRoyalCleave", 130, 5, 14),
        Move("ChallengerJudgmentThrust", 200, 6, 17),
    ),
    "farseer": (
        Move("FarseerPsychicBeam", 140, 14, 16),
        Move("FarseerMindShatter", 220, 9, 15),
    ),
    "magnetron": (
        Move("MagnetronMagneticPull", 150, 10, 14),
        Move("MagnetronPolarityBeam", 220, 12, 18),
    ),
    "mega_knight": (
        Move("MegaLeapSlam", 170, 6, 18),
        Move("MegaIronCharge", 240, 5, 16),
        Move("MegaQuakeCombo", 480, 10, 24, 28),
    ),
    "redstone_golem": (
        Move("RedstoneSlam", 160, 6, 16),
        Move("RedstoneMineField", 260, 9, 18),
        Move("RedstoneOverload", 520, 12, 26, 28),
    ),
    "master_samurai": (
        Move("ShogunIaidoDash", 150, 6, 20),
        Move("ShogunParryCounter", 220, 5, 18),
        Move("ShogunCrimsonStorm", 480, 11, 28, 28),
    ),
    "the_immortal": (
        Move("ImmortalBurrowAmbush", 170, 6, 15),
        Move("ImmortalSoulBite", 230, 5, 17),
        Move("ImmortalUndyingSurge", 460, 10, 22, 28),
    ),
    "grimgar_bugbear": (
        Move("GrimgarEarthquakeSmash", 150, 7, 18),
        Move("GrimgarFrenzyCleave", 200, 6, 16),
        Move("GrimgarWarlordRampage", 440, 10, 24, 28),
    ),
    "morbex_feared": (
        Move("MorbexDreadBarrage", 150, 14, 18),
        Move("MorbexVoidRitual", 230, 9, 20),
        Move("MorbexSoulHarvest", 460, 13, 26, 28),
    ),
    "blighted_marrow": (
        Move("MarrowPlagueNova", 160, 8, 17),
        Move("MarrowBlightCleave", 210, 6, 18),
        Move("MarrowPestilenceStorm", 460, 12, 25, 28),
    ),
    "blazing_devil": (
        Move("DevilHellfireTrident", 150, 12, 19),
        Move("DevilInfernoDive", 220, 8, 20),
        Move("DevilBrimstoneNova", 460, 13, 27, 28),
    ),
    "forsaken": (
        Move("ForsakenSonicScreech", 160, 15, 24),
        Move("ForsakenShadowPounce", 210, 8, 22),
        Move("ForsakenAbyssalDarkness", 480, 14, 30, 28),
    ),
    "warped_mosco": (
        Move("MoscoPounceSlam", 150, 7, 20),
        Move("MoscoHemolymphSpray", 220, 12, 18),
        Move("MoscoBloodFrenzy", 460, 11, 28, 28),
    ),
    "hullbreaker": (
        Move("HullbreakerAbyssalLunge", 160, 12, 22),
        Move("HullbreakerMaelstrom", 220, 10, 20),
        Move("HullbreakerDepthCrush", 500, 14, 30, 28),
    ),
    "tremorzilla": (
        Move("TremorAtomicBreath", 180, 18, 28),
        Move("TremorTailQuake", 240, 10, 24),
        Move("TremorNuclearMeltdown", 540, 15, 36, 28),
    ),
    "void_worm": (
        Move("VoidWormBeam", 170, 16, 26),
        Move("VoidWormCoilCrush", 230, 9, 24),
        Move("VoidWormRiftCollapse", 500, 15, 34, 28),
    ),
    "luxtructosaurus": (
        Move("LuxVolcanicEruption", 170, 12, 28),
        Move("LuxMeteorStomp", 240, 10, 26),
        Move("LuxExtinctionCataclysm", 540, 16, 38, 28),
    ),
}

SUMMON, POTION, RITUAL = ROSTER["witch_kaidaia"]
SHOGUN = dict(zip(("dash", "guard", "storm"), ROSTER["master_samurai"], strict=True))
# Keep Kaidaia's existing star as a support cast, outside the 55.
ROTATIONS = {k: v for k, v in ROSTER.items() if k != "master_samurai"}
ROTATIONS.update(
    witch_kaidaia=(Move("CovenStar", 210, 10, 12),),
    witch_malificaia=(POTION,),
    witch_sylvanaia=(RITUAL,),
)

# Mode 3 is recovery. A and B can both be cast before phase 2.
TIMERS = {1: "first", 2: "ult", 4: "second"}


def slots(name):
    return dict(zip((1, 4, 2), ROTATIONS[name]))


def priority(name):
    moves = slots(name)
    regular = sorted((i for i in moves if i != 2), key=lambda i: moves[i].reach)
    # First try a different move. A single ready regular can repeat, never an ult.
    if 2 in moves:
        yield 2, True
    for avoid_last in (True, False):
        for mode in regular:
            yield mode, avoid_last


def target_search(base, targets):
    # Commands are synchronous. Only a previously chosen player can be
    # deferred, and only until all other nearby candidates have been tried.
    return [
        "tag @s add tm.v4.choosing",
        f"execute as {targets} facing entity @s feet rotated ~ 0 run {base}candidate",
        f"execute if score @s v4.mode matches 0 as @a[tag=tm.v4.again,distance=..24] facing entity @s feet rotated ~ 0 run {base}candidate",
        "tag @a[tag=tm.v4.again,distance=..24] remove tm.v4.again",
        "tag @s remove tm.v4.choosing",
    ]


def candidate(base, reach, clear, uid):
    # The same objective stores a stable player number on players and the
    # last successful target on each carrier. No per-player per-boss tags.
    owner = "@n[tag=tm.v4.choosing,distance=..1]"
    yield f"execute unless score {owner} v4.mode matches 0 run return 0"
    yield "execute unless score @s v4.last matches 1.. run scoreboard players add #next v4.last 1"
    yield "execute unless score @s v4.last matches 1.. run scoreboard players operation @s v4.last = #next v4.last"
    yield f"execute unless entity @s[tag=tm.v4.again] if score @s v4.last = {owner} v4.last run return run tag @s add tm.v4.again"
    for i in range(1, 2 * reach):
        yield f"execute unless entity @s[distance=..{i/2}] unless block ^ ^1 ^{i/2} {clear} run return 0"
    yield "tag @s add tm.v4.target"
    yield f"execute as {owner} {uid} run {base}choose"
    yield f"execute unless score {owner} v4.mode matches 0 run scoreboard players operation {owner} v4.last = @s v4.last"
    yield "tag @s remove tm.v4.target"


def decisions(name, base):
    from v4_cast import FLIGHT

    moves = slots(name)
    for mode, avoid_last in priority(name):
        move = moves[mode]
        conditions = [f"if score @s v4.{TIMERS[mode]} matches ..0"]
        if move.id in FLIGHT:
            conditions.append("unless entity @s[tag=tm.v4.grounded]")
        if move.ultimate:
            conditions.append("if score @s tm.boss_pct matches ..44")
        if avoid_last:
            conditions.append(f"unless score @s v4.prev matches {mode}")
        conditions.append(f"if entity @a[tag=tm.v4.target,distance=..{move.reach}]")
        yield f"execute {' '.join(conditions)} run return run {base}{move.key}/begin"
