"""Boss V5 adaptive weighted AI engine and Datapack emitter (Luxtructosaurus pilot)."""

from __future__ import annotations

from dataclasses import dataclass, field
import json
import math
from pathlib import Path
import random
from typing import Callable

ROOT = Path(__file__).resolve().parents[1]
SKILLS_JSON = ROOT / "boss_studio/v5/skills.json"

DODGE_STYLE_IDS = {
    "corridor": 1,
    "circle_drop": 2,
    "sector_wave": 3,
    "cone_side": 4,
    "rear_sweep": 5,
    "lane_pocket": 6,
    "lane_shift": 7,
    "node_radial": 8,
}


@dataclass(frozen=True)
class V5Move:
    id: str
    slot: int
    key: str
    title: str
    unlock: str
    is_ultimate: bool
    is_cc: bool
    dodge_style: str
    min_reach: float
    max_reach: float
    cooldown_t: int
    contact_t: int
    recovery_t: int
    total_t: int
    damage_cap: int
    aoe: bool
    is_new: bool
    requires_ceiling: float = 0.0
    requires_lateral: float = 0.0
    requires_solid_floor: bool = False
    requires_safe_sector: bool = False

    @property
    def style_id(self) -> int:
        return DODGE_STYLE_IDS[self.dodge_style]


# Exact per-ID tuning aligned with boss_studio/v5/skills.json and boss_studio/v5/DEV.md.
_LUX_TUNING: dict[str, dict[str, object]] = {
    "LuxVolcanicEruption": dict(
        slot=1, dodge_style="corridor", min_reach=0.0, max_reach=14.0,
        recovery_t=30, total_t=98, aoe=True, is_cc=False,
        requires_solid_floor=True,
    ),
    "LuxMeteorStomp": dict(
        slot=2, dodge_style="circle_drop", min_reach=4.0, max_reach=14.0,
        recovery_t=32, total_t=78, aoe=True, is_cc=False,
        requires_ceiling=10.2,
    ),
    "LuxExtinctionCataclysm": dict(
        slot=3, dodge_style="sector_wave", min_reach=0.0, max_reach=16.0,
        recovery_t=60, total_t=136, aoe=True, is_cc=True,
        requires_safe_sector=True,
    ),
    "LuxBasaltJaw": dict(
        slot=4, dodge_style="cone_side", min_reach=0.0, max_reach=5.0,
        recovery_t=18, total_t=46, aoe=False, is_cc=False,
    ),
    "LuxTailKiln": dict(
        slot=5, dodge_style="rear_sweep", min_reach=0.0, max_reach=9.0,
        recovery_t=20, total_t=62, aoe=False, is_cc=False,
        requires_solid_floor=True,
    ),
    "LuxAshLung": dict(
        slot=6, dodge_style="lane_pocket", min_reach=6.0, max_reach=14.0,
        recovery_t=24, total_t=64, aoe=True, is_cc=False,
    ),
    "LuxObsidianRain": dict(
        slot=7, dodge_style="lane_shift", min_reach=0.0, max_reach=14.0,
        recovery_t=30, total_t=66, aoe=True, is_cc=False,
        requires_lateral=8.0,
    ),
    "LuxHeartFracture": dict(
        slot=8, dodge_style="node_radial", min_reach=0.0, max_reach=14.0,
        recovery_t=30, total_t=80, aoe=True, is_cc=False,
        requires_safe_sector=True,
    ),
}


def load_lux_moves(skills_path: Path = SKILLS_JSON) -> tuple[V5Move, ...]:
    raw = json.loads(skills_path.read_text(encoding="utf-8"))
    entries = [row for row in raw if row.get("boss") == "luxtructosaurus"]
    if len(entries) != 8:
        raise ValueError(f"Expected 8 Lux V5 entries in {skills_path}, got {len(entries)}")
    moves: list[V5Move] = []
    for row in entries:
        mid = row["id"]
        tune = _LUX_TUNING[mid]
        unlock = str(row["unlock"])
        moves.append(
            V5Move(
                id=mid,
                slot=int(tune["slot"]),
                key=mid.lower(),
                title=str(row["title"]),
                unlock=unlock,
                is_ultimate=(unlock == "U"),
                is_cc=bool(tune["is_cc"]),
                dodge_style=str(tune["dodge_style"]),
                min_reach=float(tune["min_reach"]),
                max_reach=float(tune["max_reach"]),
                cooldown_t=int(row["cooldown_s"]) * 20,
                contact_t=int(row["contact_tick"]),
                recovery_t=int(tune["recovery_t"]),
                total_t=int(tune["total_t"]),
                damage_cap=int(row["damage_cap_hp"]),
                aoe=bool(tune["aoe"]),
                is_new=bool(row.get("new", False)),
                requires_ceiling=float(tune.get("requires_ceiling", 0.0)),
                requires_lateral=float(tune.get("requires_lateral", 0.0)),
                requires_solid_floor=bool(tune.get("requires_solid_floor", False)),
                requires_safe_sector=bool(tune.get("requires_safe_sector", False)),
            )
        )
    moves.sort(key=lambda m: m.slot)
    return tuple(moves)


LUX_MOVES: tuple[V5Move, ...] = load_lux_moves()
LUX_BY_SLOT: dict[int, V5Move] = {m.slot: m for m in LUX_MOVES}
LUX_BY_ID: dict[str, V5Move] = {m.id: m for m in LUX_MOVES}


@dataclass
class V5Target:
    uid: int
    distance: float
    in_arena: bool = True
    alive: bool = True
    survival: bool = True
    has_los: bool = True
    behind_boss: bool = False
    air_lock_t: int = 0
    x: float = 0.0
    z: float = 0.0


@dataclass
class V5Env:
    ceiling_clear: float = 16.0
    lateral_space: float = 12.0
    solid_floor: bool = True
    has_escape_route: bool = True
    has_safe_sector: bool = True
    shelter_count: int = 0
    corridors_ok: bool = True
    caster_alive: bool = True
    body_clearance_ok: bool = True
    chest_exposed: bool = False


@dataclass
class V5State:
    uid: int = 1
    turn: int = 0
    hp_pct: float = 100.0
    p1: bool = True
    p2: bool = False
    pu: bool = False
    p3: bool = False
    cooldowns: dict[int, int] = field(default_factory=lambda: {i: 0 for i in range(1, 9)})
    prev1: int = 0
    prev2: int = 0
    prev3: int = 0
    prev_style: int = 0
    prev_was_u: bool = False
    prev_was_cc: bool = False
    last_target: int = 0
    wait_count: int = 0

    def latch_phases(self) -> None:
        self.p1 = True
        if self.hp_pct < 65.0:
            self.p2 = True
        if self.hp_pct < 45.0:
            self.pu = True
        if self.hp_pct < 35.0:
            self.p3 = True

    def phase_unlocked(self, move: V5Move) -> bool:
        if move.unlock == "1":
            return self.p1
        if move.unlock == "2":
            return self.p2
        if move.unlock == "U":
            return self.pu
        if move.unlock == "3":
            return self.p3
        return False

    def advance_time(self, ticks: int) -> None:
        for slot in self.cooldowns:
            self.cooldowns[slot] = max(0, self.cooldowns[slot] - ticks)

    def commit_move(self, move: V5Move, target_uid: int) -> None:
        self.turn += 1
        self.prev3 = self.prev2
        self.prev2 = self.prev1
        self.prev1 = move.slot
        self.prev_style = move.style_id
        self.prev_was_u = move.is_ultimate
        self.prev_was_cc = move.is_cc
        self.last_target = target_uid
        self.wait_count = 0
        self.cooldowns[move.slot] = move.cooldown_t


@dataclass
class V5Decision:
    uid: int
    turn: int
    target_uid: int | None
    chosen: V5Move | None
    action: str  # "cast" | "wait_reposition" | "reposition"
    candidates: list[int]
    weights: list[int]
    roll: int
    rejections: dict[str, list[str]]
    dual_meteor: bool = False


def _targets_spread_enough(targets: list[V5Target], min_sep: float = 9.0) -> bool:
    if len(targets) < 2:
        return False
    for i, a in enumerate(targets):
        for b in targets[i + 1 :]:
            if math.hypot(a.x - b.x, a.z - b.z) >= min_sep:
                return True
    return False


def _situational_match(
    move: V5Move,
    target: V5Target,
    live_targets: list[V5Target],
    env: V5Env,
    state: V5State,
) -> bool:
    match move.id:
        case "LuxVolcanicEruption":
            return env.solid_floor and env.corridors_ok and (env.shelter_count == 0 or target.distance <= 12.0)
        case "LuxMeteorStomp":
            return _targets_spread_enough(live_targets, 9.0) and env.ceiling_clear >= 10.2
        case "LuxExtinctionCataclysm":
            return env.shelter_count >= 1 and state.pu and env.ceiling_clear >= 6.0
        case "LuxBasaltJaw":
            return (not target.behind_boss) and target.distance <= 5.0
        case "LuxTailKiln":
            return target.behind_boss and target.distance <= 9.0
        case "LuxAshLung":
            return 6.0 <= target.distance <= 14.0
        case "LuxObsidianRain":
            return env.lateral_space >= 8.0 and (env.shelter_count >= 1 or state.p3)
        case "LuxHeartFracture":
            return state.p3 and (env.chest_exposed or env.has_safe_sector)
    return False


def choose_lux_move(
    state: V5State,
    targets: list[V5Target],
    env: V5Env,
    rng: random.Random,
    *,
    moves: tuple[V5Move, ...] = LUX_MOVES,
) -> V5Decision:
    """Reference V5 selector following boss_studio/v5/DEV.md exactly."""
    state.latch_phases()
    rejections: dict[str, list[str]] = {}

    if not env.caster_alive:
        return V5Decision(state.uid, state.turn + 1, None, None, "reposition", [], [], 0, {"ALL": ["caster_dead"]})

    # Consider at most 4 live Survival targets inside arena; prefer a different target than last turn.
    eligible = [t for t in targets if t.alive and t.survival and t.in_arena]
    eligible.sort(key=lambda t: t.distance)
    eligible = eligible[:4]
    if not eligible:
        return V5Decision(state.uid, state.turn + 1, None, None, "reposition", [], [], 0, {"ALL": ["no_target"]})

    preferred = [t for t in eligible if t.uid != state.last_target]
    target = preferred[0] if preferred else eligible[0]

    # Hard filters per DEV.md.
    valid: list[V5Move] = []
    for m in moves:
        reasons: list[str] = []
        if not state.phase_unlocked(m):
            reasons.append(f"phase_{m.unlock}_locked")
        if state.cooldowns.get(m.slot, 0) > 0:
            reasons.append("on_cooldown")
        if not (m.min_reach <= target.distance <= m.max_reach):
            reasons.append("out_of_range")
        if not target.has_los:
            reasons.append("no_los")
        if not env.body_clearance_ok:
            reasons.append("no_body_clearance")
        if not env.has_escape_route:
            reasons.append("no_escape_route")
        if m.requires_ceiling > 0 and env.ceiling_clear < m.requires_ceiling:
            reasons.append("ceiling_too_low")
        if m.requires_lateral > 0 and env.lateral_space < m.requires_lateral:
            reasons.append("lateral_too_narrow")
        if m.requires_solid_floor and (not env.solid_floor or not env.corridors_ok):
            reasons.append("floor_or_corridor_invalid")
        if m.requires_safe_sector and not env.has_safe_sector:
            reasons.append("no_safe_sector")
        if m.is_ultimate and state.prev_was_u:
            reasons.append("consecutive_ultimate")
        if m.is_cc and state.prev_was_cc:
            reasons.append("consecutive_cc")
        if m.is_cc and target.air_lock_t > 0:
            reasons.append("target_air_locked")
        if reasons:
            rejections[m.id] = reasons
        else:
            valid.append(m)

    if not valid:
        state.wait_count += 1
        return V5Decision(state.uid, state.turn + 1, target.uid, None, "reposition", [], [], 0, rejections)

    non_prev = [m for m in valid if m.slot != state.prev1]
    if non_prev:
        if any(m.slot == state.prev1 for m in valid):
            rejections[LUX_BY_SLOT[state.prev1].id] = ["avoid_immediate_repeat"]
        pool = non_prev
    else:
        only = valid[0]
        if state.wait_count < 2:
            state.wait_count += 1
            rejections[only.id] = ["only_prev_move_wait_12t"]
            return V5Decision(state.uid, state.turn + 1, target.uid, None, "wait_reposition", [], [], 0, rejections)
        if only.is_ultimate:
            rejections[only.id] = ["never_repeat_ultimate"]
            return V5Decision(state.uid, state.turn + 1, target.uid, None, "reposition", [], [], 0, rejections)
        pool = [only]

    weights: list[int] = []
    recent = {state.prev1, state.prev2, state.prev3} - {0}
    for m in pool:
        w = 10
        if _situational_match(m, target, eligible, env, state):
            w += 10
        if m.slot not in recent:
            w += 5
        if m.style_id == state.prev_style:
            w -= 6
        if m.slot == state.prev2:
            w = w // 2
        weights.append(max(1, w))

    total = sum(weights)
    roll = rng.randint(1, total)
    acc = 0
    chosen = pool[-1]
    for m, w in zip(pool, weights):
        acc += w
        if roll <= acc:
            chosen = m
            break

    dual = (
        chosen.id == "LuxMeteorStomp"
        and state.p3
        and _targets_spread_enough(eligible, 9.0)
        and env.ceiling_clear >= 10.2
    )
    state.commit_move(chosen, target.uid)
    return V5Decision(
        uid=state.uid,
        turn=state.turn,
        target_uid=target.uid,
        chosen=chosen,
        action="cast",
        candidates=[m.slot for m in pool],
        weights=weights,
        roll=roll,
        rejections=rejections,
        dual_meteor=dual,
    )


V5_OBJECTIVES = (
    "v5.mode",
    "v5.time",
    "v5.turn",
    "v5.wait",
    "v5.recheck",
    "v5.manual",
    "v5.debug",
    "v5.prev1",
    "v5.prev2",
    "v5.prev3",
    "v5.prev_style",
    "v5.prev_u",
    "v5.prev_cc",
    "v5.last_tgt",
    "v5.rng",
    "v5.total",
    "v5.acc",
    "v5.pick",
    "v5.shelters",
    "v5.ceil",
    "v5.dist",
    "v5.hits",
    "v5.air_lock",
    "v5.shelter_ttl",
    "v5.shelter_hold",
    "v5.lock_hp",
    *[f"v5.cd{i}" for i in range(1, 9)],
    *[f"v5.w{i}" for i in range(1, 9)],
)


def emit_lux_ai(
    fn: Callable[..., None],
    call_prefix: str,
    uid_guard: str,
    open_tag: str,
    *,
    moves: tuple[V5Move, ...] = LUX_MOVES,
) -> None:
    """Emit Datapack MC 26.3 functions implementing the V5 adaptive weighted selector for Lux."""
    base = call_prefix + "ai/"

    fn(
        "ai/init_obj",
        *[f"scoreboard objectives add {obj} dummy" for obj in V5_OBJECTIVES],
    )

    fn(
        "ai/init_boss",
        "scoreboard players set @s v5.mode 0",
        "scoreboard players set @s v5.time 0",
        "scoreboard players set @s v5.turn 0",
        "scoreboard players set @s v5.wait 100",
        "scoreboard players set @s v5.recheck 0",
        "scoreboard players set @s v5.manual 0",
        "scoreboard players set @s v5.debug 0",
        "scoreboard players set @s v5.prev1 0",
        "scoreboard players set @s v5.prev2 0",
        "scoreboard players set @s v5.prev3 0",
        "scoreboard players set @s v5.prev_style 0",
        "scoreboard players set @s v5.prev_u 0",
        "scoreboard players set @s v5.prev_cc 0",
        "scoreboard players set @s v5.last_tgt 0",
        "scoreboard players set @s v5.shelters 0",
        "scoreboard players set @s v5.hits 0",
        "tag @s add tm.v5.p1",
        *[f"scoreboard players set @s v5.cd{i} 0" for i in range(1, 9)],
        "scoreboard players set @s v5.cd3 200",
    )

    fn(
        "ai/tick_timers",
        *[
            f"execute if score @s v5.cd{i} matches 1.. run scoreboard players remove @s v5.cd{i} 2"
            for i in range(1, 9)
        ],
        "execute if score @s v5.wait matches 1.. run scoreboard players remove @s v5.wait 2",
        "execute if score @s tm.boss_pct matches ..64 run tag @s add tm.v5.p2",
        "execute if score @s tm.boss_pct matches ..44 run tag @s add tm.v5.pu",
        "execute if score @s tm.boss_pct matches ..34 run tag @s add tm.v5.p3",
    )

    # Measure ceiling clearance above locked point P (up to 16 blocks).
    fn(
        "ai/measure_ceiling",
        "scoreboard players set #ceil v5.ceil 0",
        *[
            f"execute if score #ceil v5.ceil matches {h - 1} if block ~ ~{h} ~ {open_tag} run scoreboard players set #ceil v5.ceil {h}"
            for h in range(1, 17)
        ],
        "scoreboard players operation @s v5.ceil = #ceil v5.ceil",
    )

    # Weight evaluator macro-free using explicit scoreboards per slot.
    fn(
        "ai/eval_start",
        "tag @s remove tm.v5.has_alt",
        "tag @s remove tm.v5.behind",
        "tag @s remove tm.v5.spread",
        "tag @s remove tm.v5.has_shelter",
        "tag @s remove tm.v5.solid_ok",
        "tag @s remove tm.v5.lat_ok",
        "scoreboard players set @s v5.total 0",
        *[f"scoreboard players set @s v5.w{i} 0" for i in range(1, 9)],
        "execute if score @s v5.shelters matches 1.. run tag @s add tm.v5.has_shelter",
        "execute unless block ~ ~-0.2 ~ minecraft:air unless block ~3 ~-0.2 ~ minecraft:air unless block ~-3 ~-0.2 ~ minecraft:air run tag @s add tm.v5.solid_ok",
        f"execute if block ~4 ~1 ~ {open_tag} if block ~-4 ~1 ~ {open_tag} run tag @s add tm.v5.lat_ok",
        f"execute positioned ^ ^1 ^-4 if entity @a[tag=tm.v5.target,distance=..6] run tag @s add tm.v5.behind",
        "execute as @a[tag=tm.v5.target,distance=..20] at @s if entity @a[gamemode=survival,distance=9..28] run tag @n[type=iron_golem,tag=tm.v5.choosing,distance=..24] add tm.v5.spread",
    )

    # Compute distance band against locked target (0..16 blocks).
    dist_lines = [
        "scoreboard players set @s v5.dist 17",
        *[
            f"execute if entity @a[tag=tm.v5.target,distance=..{d}] run scoreboard players set @s v5.dist {d}"
            for d in range(16, -1, -1)
        ],
    ]
    fn("ai/measure_dist", *dist_lines)

    # Hard filters & weights per move.
    for m in moves:
        s = m.slot
        conds: list[str] = [f"if score @s v5.cd{s} matches ..0"]
        if m.unlock == "2":
            conds.append("if entity @s[tag=tm.v5.p2]")
        elif m.unlock == "U":
            conds.append("if entity @s[tag=tm.v5.pu]")
        elif m.unlock == "3":
            conds.append("if entity @s[tag=tm.v5.p3]")
        conds.append(f"if score @s v5.dist matches {int(m.min_reach)}..{int(m.max_reach)}")
        if m.requires_ceiling > 0:
            conds.append(f"if score @s v5.ceil matches {math.ceil(m.requires_ceiling)}..")
        if m.requires_lateral > 0:
            conds.append("if entity @s[tag=tm.v5.lat_ok]")
        if m.requires_solid_floor:
            conds.append("if entity @s[tag=tm.v5.solid_ok]")
        if m.is_ultimate:
            conds.append("unless score @s v5.prev_u matches 1")
        if m.is_cc:
            conds.append("unless score @s v5.prev_cc matches 1")
            conds.append("unless entity @a[tag=tm.v5.target,scores={v5.air_lock=1..}]")

        sit_line = {
            "LuxVolcanicEruption": "execute if entity @s[tag=tm.v5.solid_ok] run scoreboard players add @s v5.w1 10",
            "LuxMeteorStomp": "execute if entity @s[tag=tm.v5.spread] run scoreboard players add @s v5.w2 10",
            "LuxExtinctionCataclysm": "execute if entity @s[tag=tm.v5.has_shelter] run scoreboard players add @s v5.w3 10",
            "LuxBasaltJaw": "execute unless entity @s[tag=tm.v5.behind] if score @s v5.dist matches ..5 run scoreboard players add @s v5.w4 10",
            "LuxTailKiln": "execute if entity @s[tag=tm.v5.behind] if score @s v5.dist matches ..9 run scoreboard players add @s v5.w5 10",
            "LuxAshLung": "execute if score @s v5.dist matches 6..14 run scoreboard players add @s v5.w6 10",
            "LuxObsidianRain": "execute if entity @s[tag=tm.v5.lat_ok] run scoreboard players add @s v5.w7 10",
            "LuxHeartFracture": "execute if entity @s[tag=tm.v5.p3] run scoreboard players add @s v5.w8 10",
        }[m.id]

        fn(
            f"ai/weight_{s}",
            f"scoreboard players set @s v5.w{s} 10",
            sit_line,
            f"execute unless score @s v5.prev1 matches {s} unless score @s v5.prev2 matches {s} unless score @s v5.prev3 matches {s} run scoreboard players add @s v5.w{s} 5",
            f"execute if score @s v5.prev_style matches {m.style_id} run scoreboard players remove @s v5.w{s} 6",
            f"execute if score @s v5.prev2 matches {s} run scoreboard players operation @s v5.w{s} /= #two v5.rng",
            f"execute if score @s v5.w{s} matches ..0 run scoreboard players set @s v5.w{s} 1",
            f"execute unless score @s v5.prev1 matches {s} run tag @s add tm.v5.has_alt",
        )
        fn(
            f"ai/check_{s}",
            f"execute {' '.join(conds)} run {base}weight_{s}",
        )

    # Zero out prev1 if any alternative exists; otherwise defer 12t twice before permitting repeat (never U).
    drop_prev_lines = [
        f"execute if entity @s[tag=tm.v5.has_alt] if score @s v5.prev1 matches {i} run scoreboard players set @s v5.w{i} 0"
        for i in range(1, 9)
    ]
    fn(
        "ai/filter_repeat",
        *drop_prev_lines,
        *[f"scoreboard players operation @s v5.total += @s v5.w{i}" for i in range(1, 9)],
        "execute unless entity @s[tag=tm.v5.has_alt] if score @s v5.total matches 1.. if score @s v5.recheck matches ..1 run scoreboard players add @s v5.recheck 1",
        "execute unless entity @s[tag=tm.v5.has_alt] if score @s v5.total matches 1.. if score @s v5.recheck matches ..2 run scoreboard players set @s v5.wait 12",
        "execute unless entity @s[tag=tm.v5.has_alt] if score @s v5.total matches 1.. if score @s v5.recheck matches ..1 run scoreboard players set @s v5.total 0",
        "execute unless entity @s[tag=tm.v5.has_alt] if score @s v5.prev1 matches 3 run scoreboard players set @s v5.total 0",
    )

    fn(
        "ai/pick_macro",
        "$execute store result score #roll v5.rng run random value 1..$(total)",
        "scoreboard players operation @s v5.rng = #roll v5.rng",
        "scoreboard players set @s v5.acc 0",
        "scoreboard players set @s v5.pick 0",
        *[
            line
            for i in range(1, 9)
            for line in (
                f"execute if score @s v5.pick matches 0 if score @s v5.w{i} matches 1.. run scoreboard players operation @s v5.acc += @s v5.w{i}",
                f"execute if score @s v5.pick matches 0 if score @s v5.w{i} matches 1.. if score @s v5.acc >= @s v5.rng run scoreboard players set @s v5.pick {i}",
            )
        ],
        "execute if score @s v5.debug matches 1 run " + base + "log_debug",
        *[
            f"execute if score @s v5.pick matches {m.slot} run {call_prefix}{m.key}/begin"
            for m in moves
        ],
    )

    fn(
        "ai/log_debug",
        "execute store result storage trip_monogatari:v5_log uid int 1 run scoreboard players get @s tm.boss_uid",
        "execute store result storage trip_monogatari:v5_log turn int 1 run scoreboard players get @s v5.turn",
        "execute store result storage trip_monogatari:v5_log total int 1 run scoreboard players get @s v5.total",
        "execute store result storage trip_monogatari:v5_log roll int 1 run scoreboard players get @s v5.rng",
        "execute store result storage trip_monogatari:v5_log pick int 1 run scoreboard players get @s v5.pick",
        "execute store result storage trip_monogatari:v5_log ceil int 1 run scoreboard players get @s v5.ceil",
        "execute store result storage trip_monogatari:v5_log shelters int 1 run scoreboard players get @s v5.shelters",
        'tellraw @a[distance=..40] ["",{"text":"[V5 Lux AI] ","color":"gold"},{"text":"turn=","color":"gray"},{"score":{"name":"@s","objective":"v5.turn"}},{"text":" pick=","color":"gray"},{"score":{"name":"@s","objective":"v5.pick"}},{"text":" roll=","color":"gray"},{"score":{"name":"@s","objective":"v5.rng"}},{"text":"/","color":"dark_gray"},{"score":{"name":"@s","objective":"v5.total"}},{"text":" ceil=","color":"gray"},{"score":{"name":"@s","objective":"v5.ceil"}},{"text":" sh=","color":"gray"},{"score":{"name":"@s","objective":"v5.shelters"}}]',
    )

    fn(
        "ai/select",
        "scoreboard players set #two v5.rng 2",
        "scoreboard players set @s v5.shelters 0",
        f"execute as @e[type=marker,tag=tm.v5.shelter,distance=..32] {uid_guard} run scoreboard players add @n[type=iron_golem,tag=tm.v5.choosing,distance=..32] v5.shelters 1",
        base + "eval_start",
        base + "measure_dist",
        "execute at @a[tag=tm.v5.target,limit=1] run " + base + "measure_ceiling",
        *[base + f"check_{i}" for i in range(1, 9)],
        base + "filter_repeat",
        "execute if score @s v5.total matches ..0 run scoreboard players set @s v5.wait 12",
        "execute if score @s v5.total matches ..0 run return 0",
        "scoreboard players set @s v5.recheck 0",
        "execute store result storage trip_monogatari:v5_ai total int 1 run scoreboard players get @s v5.total",
        base + "pick_macro with storage trip_monogatari:v5_ai",
    )

    # Target selection (up to 4 live Survival targets; prefer target != last_tgt).
    fn(
        "ai/candidate",
        "execute unless score @n[type=iron_golem,tag=tm.v5.choosing,distance=..24] v5.mode matches 0 run return 0",
        "execute unless score @s v4.last matches 1.. run scoreboard players add #next v4.last 1",
        "execute unless score @s v4.last matches 1.. run scoreboard players operation @s v4.last = #next v4.last",
        "execute unless entity @s[tag=tm.v5.again] if score @s v4.last = @n[type=iron_golem,tag=tm.v5.choosing,distance=..24] v5.last_tgt run return run tag @s add tm.v5.again",
        "tag @s add tm.v5.target",
        f"execute as @n[type=iron_golem,tag=tm.v5.choosing,distance=..24] {uid_guard} run {base}select",
        "execute unless score @n[type=iron_golem,tag=tm.v5.choosing,distance=..24] v5.mode matches 0 run scoreboard players operation @n[type=iron_golem,tag=tm.v5.choosing,distance=..24] v5.last_tgt = @s v4.last",
        "tag @s remove tm.v5.target",
    )

    fn(
        "ai/choose",
        "execute if score @s v5.manual matches 1 run return 0",
        "tag @s add tm.v5.choosing",
        f"execute as @a[gamemode=survival,distance=..16,sort=nearest,limit=4] facing entity @s feet rotated ~ 0 run {base}candidate",
        f"execute if score @s v5.mode matches 0 as @a[tag=tm.v5.again,gamemode=survival,distance=..16,sort=nearest,limit=4] facing entity @s feet rotated ~ 0 run {base}candidate",
        "tag @a[tag=tm.v5.again,distance=..24] remove tm.v5.again",
        "tag @s remove tm.v5.choosing",
    )
