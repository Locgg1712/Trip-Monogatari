"""Author the Blockbench clips in server ticks. The pack and editor share keys."""

from uuid import NAMESPACE_URL, uuid5

from v4_ai import ROTATIONS, SUMMON
from v4_patterns import aims, pattern
from v4_raid_clips import raid, dungeon
from v4_world_clips import world, attach_crystals
from v4_weight import SHIFTS


def uuid(label):
    return str(uuid5(NAMESPACE_URL, "trip-monogatari/skills/" + label))


def last_wave(move):
    return move.warning + max(p.delay for p in pattern(move, aims(move)[0]))


class Clip:
    """Sparse poses with eased, monotone in-betweens baked at the display cadence."""

    def __init__(self, model, name, length):
        self.name = name
        self.length = length
        self.groups = {}
        for g in model["groups"]:
            self.groups.setdefault(g["name"], []).append(g["uuid"])
        # Mosco has a leg and wing with the same name on each side.
        # Resolve the wing by its parent, and keep the actual track UUID.
        if name.startswith("Mosco"):

            def find_wings(node):
                if node["uuid"] in self.groups["wings"]:
                    children = {x["uuid"] for x in node["children"] if isinstance(x, dict)}
                    for side in ("front_left", "front_right"):
                        self.groups[side] = list(children.intersection(self.groups[side]))
                    return
                for child in node["children"]:
                    if isinstance(child, dict):
                        find_wings(child)

            find_wings(model["outliner"][0])
        self.channels = {}

    def add(self, bone, *keys, axis="x", delay=0, channel="rotation"):
        assert len(self.groups.get(bone, [])) == 1, (self.name, bone)
        assert (bone, channel) not in self.channels and len(keys) % 2 == 0, (self.name, bone)
        curve = [(0, (0, 0, 0))]
        for t, value in zip(keys[::2], keys[1::2]):
            if not isinstance(value, tuple):
                value = tuple(value if a == axis else 0 for a in "xyz")
            assert curve[-1][0] < t + delay < self.length, (self.name, bone, t + delay, self.length)
            curve.append((t + delay, value))
        self.channels[bone, channel] = curve + [(self.length, (0, 0, 0))]

    def pair(self, left, right, *keys, axis="z", delay=0):
        self.add(left, *keys, axis=axis, delay=delay)
        mirrored = []
        for t, v in zip(keys[::2], keys[1::2]):
            mirrored.extend((t, (v[0], -v[1], -v[2]) if isinstance(v, tuple) else v if axis == "x" else -v))
        self.add(right, *mirrored, axis=axis, delay=delay)

    def shift(self, bone, *keys):
        self.add(bone, *keys, channel="position", axis="y")

    def export(self):
        animators = {}
        for (bone, channel), curve in self.channels.items():
            key = self.groups[bone][0]
            frames = animators.setdefault(key, dict(name=bone, type="bone", keyframes=[]))["keyframes"]
            # Keep the authored extrema exactly. Blend over long holds, with
            # quick two-tick contacts left linear and no Euler overshoot.
            for (lo, start), (hi, end) in zip(curve, curve[1:]):
                for tick in range(lo, hi, 2):
                    u = (tick - lo) / (hi - lo)
                    f = u * u * (3 - 2 * u)
                    self.key(frames, bone, channel, tick, [a + (b - a) * f for a, b in zip(start, end)])
            self.key(frames, bone, channel, self.length, (0, 0, 0))
        return dict(
            name=self.name,
            uuid=uuid(self.name),
            loop="once",
            override=False,
            length=self.length / 20,
            snapping=20,
            animators=animators,
        )

    def key(self, frames, bone, channel, tick, values):
        frames.append(
            dict(
                channel=channel,
                time=tick / 20,
                uuid=uuid(f"{self.name}/{bone}/{channel}/{tick}"),
                interpolation="linear",
                color=-1,
                data_points=[dict(zip("xyz", (str(round(v, 4)) for v in values)))],
            )
        )


def mini(c):
    a, p, s = c.add, c.pair, c.shift
    match c.name:
        case "MimicTongueLash":
            a("mimic_base", 10, (-7, -14, 3), 16, (8, 12, -4), 22, (4, -15, 0))
            a("lid_upper", 8, -17, 14, -43, 22, -37, 26, 4)
            for i in range(3):
                a(
                    f"tongue_{i+1}",
                    8,
                    (22, 8, 0),
                    14,
                    (-24, -18, 0),
                    18,
                    (-8, 24, 0),
                    22,
                    (12, -15, 0),
                    delay=2 * i,
                )
            p("tentacle_side_l", "tentacle_side_r", 10, 17, 18, -24, 26, 9)
        case "MimicLeapingChomp":
            for leg in ("leg_front_l", "leg_front_r", "leg_back_l", "leg_back_r"):
                s(leg, 8, 0.4, 30, 0.4)
            s("mimic_base", 12, -1.5, 16, 5, 18, 7, 22, 2, 24, -2.5, 28, 2)
            a("mimic_base", 12, 8, 18, -18, 24, 14, 28, -4)
            a("lid_upper", 12, 3, 18, -28, 22, -52, 24, 6, 28, -6)
            p("leg_front_l", "leg_front_r", 12, -24, 18, 32, 22, 15, 24, -31, axis="x")
            p("leg_back_l", "leg_back_r", 10, 19, 16, -34, 22, 16, 26, -11, axis="x")
            p("tentacle_front_l", "tentacle_front_r", 14, 8, 22, -26, 26, 13)
        case "GuardSpearThrust":
            a("body_torso", 10, (-4, -12, 0), 14, (-2, -9, 0), 16, (9, 23, 0), 20, (8, 21, 0))
            a("arm_R", 10, (9, 10, 9), 14, (14, 8, 8), 16, (36, 5, 3), 20, (34, 5, 0))
            a("forearm_R", 12, 42, 16, 5, 22, 18)
            a(
                "ri_executioner_sword",
                10,
                (-119, 0, -16),
                14,
                (-138, 0, -29),
                16,
                (-165, 0, 15),
                20,
                (-171, 0, 14),
                24,
                -102,
            )
            a("arm_L", 10, (48, -18, -12), 16, (36, -12, -20))
            a("h_helmet", 12, 10, 16, -21, axis="y")
            a("cape_mid", 14, -5, 20, -21, 24, 6)
        case "GuardPhalanxWall":
            s("leg_R", 14, 1.4, 18, 0, 22, 1.4, 26, 0)
            s("leg_L", 14, 0, 18, 1.5, 22, 0, 26, 0.9)
            a("arm_L", 8, (61, -18, -10), 14, (69, -8, -4), 22, (83, 6, -3), 26, 55)
            a("li_royal_shield", 8, 55, 12, 83, 24, 88, axis="y")
            a("body_torso", 12, (14, -21, 0), 18, (21, 8, 0), 24, (8, 15, 0))
            a("arm_R", 12, (18, 8, 10), 22, (-19, 3, 12))
            a("leg_L", 14, 22, 18, -16, 22, 19, 26, -5)
            a("leg_R", 14, -12, 18, 21, 22, -11, 26, 7)
            for i, b in enumerate(("cape_root", "cape_mid", "cape_lower")):
                a(b, 10, 4, 16, -22 + i * 4, 22, -14, 26, 7, delay=i * 2)
        case "WitchSummonSisters":
            a("torso", 8, (-9, -23, 0), 18, (6, 19, 0), 28, (-3, 0, 0))
            a("arm_r", 8, (124, -8, 21), 16, (145, 12, 6), 22, (67, 23, 9))
            a("forearm_r", 10, 18, 18, -12, 24, 28)
            a("arm_l", 10, (52, -30, -45), 20, (73, 25, -30))
            a("hat", 12, -11, 22, 9, axis="z")
            a("cloak_back", 14, -19, 24, 8)
        case "CovenStar":
            a("torso", 10, -14, 16, 16, 24, 5, axis="y")
            a("arm_r", 12, 108, 16, 71, 24, 52)
            a("arm_l", 12, 43, 22, 75)
            a("hat", 14, 9, 24, -8, axis="z")
        case "WitchHexPotion":
            a("torso", 10, (-8, 32, 5), 16, (15, -27, -6), 22, (10, -18, -3), 34, 0)
            a("arm_r", 10, (146, 22, 29), 14, (131, 12, 16), 16, (76, -9, 5), 20, (34, -28, -6), 30, 12)
            a("forearm_r", 10, 33, 14, 26, 16, 4, 24, 14)
            a("arm_l", 10, 46, 20, -12, 32, 23)
            for i in range(2):
                side = "upper" if i == 0 else "lower"
                p("ribbon_l_" + side, "ribbon_r_" + side, 10, 14, 18, -26, 26, 15, 34, -7, delay=2 * i)
        case "WitchCovenRitual":
            p("arm_l", "arm_r", 8, (32, -8, -52), 14, (114, 18, -22), 16, (68, 11, -6), 24, (84, -14, -44))
            p("forearm_l", "forearm_r", 10, 20, 16, 7, 26, 28, axis="x")
            a("h_head", 12, -19, 16, 14, 24, -8)
            a("cloak_upper", 12, -16, 20, -32, 26, -8)
            a("cloak_lower", 16, -14, 24, -27, 30, 6)
        case "ChallengerRoyalCleave":
            a("torso_harlequin", 10, (-6, -37, 9), 14, (0, -29, 7), 16, (10, 34, -8), 20, (5, 45, -4))
            a("arm_R_scepter", 12, (93, -36, 17), 16, (68, 46, 2), 20, (36, 52, -6))
            a("forearm_R", 12, 24, 16, -4, 22, 11)
            a("floating_cards_group", 10, -38, 20, 89, 26, 25, axis="y")
            p("tail_L", "tail_R", 12, 12, 20, -19, 26, 5)
        case "ChallengerJudgmentThrust":
            a("torso_harlequin", 12, (-9, 18, -5), 16, (11, 21, 2), 22, (10, 20, 0))
            a("arm_R_scepter", 12, 15, 16, 43, 22, 39)
            a("forearm_R", 12, 47, 16, 4, 22, 11)
            a("ri_dueling_scepter", 12, (-134, 0, 11), 16, (-169, 0, 12), 22, (-170, 0, 11))
            a("arm_L_challenge", 12, 57, 18, -31, 24, -8)
            p("hat_prong_L", "hat_prong_R", 14, 9, 20, -22, 24, 10)
            a("floating_card_ring", 12, 32, 20, -65, axis="z")
        case "FarseerPsychicBeam":
            a("floating_eyes_orbit", 10, 36, 14, 0, 18, -5, axis="y")
            a("staff_crystal_gyro", 12, 80, 16, 138, 22, 55, axis="z")
            a("shoulder_r", 10, (32, -15, 7), 16, (57, 9, 0))
            a("h_head", 12, -12, 16, 8, 20, -4)
            a("celestial_ring_inner", 12, 55, 16, 96, axis="z")
            a("celestial_ring_outer", 12, -38, 16, -61, axis="z")
        case "FarseerMindShatter":
            s("torso_farseer", 12, 4, 16, 0, 22, 1)
            p("shoulder_l", "shoulder_r", 12, -13, 16, -52, 24, -40)
            p("spellbook_l", "spellbook_r", 12, 21, 20, -28)
            a("floating_eyes_orbit", 12, -60, 24, 86, axis="y")
            a("floating_mini_galaxy", 10, 46, 20, -106, axis="y")
            a("robe_hem_void", 14, 8, 20, -21, 28, 6)
        case "MagnetronMagneticPull":
            p("arm_L_north", "arm_R_south", 8, (52, 0, -48), 16, (83, 27, -7), 24, (42, 19, -12))
            p("forearm_L", "forearm_R", 10, 7, 18, 43, 24, 27, axis="x")
            a("magnetic_ring_outer", 12, -48, 24, -158, axis="z")
            a("magnetic_ring_inner", 10, 63, 22, 146, axis="z")
            a("orbiting_debris_group", 14, -79, 24, 44, axis="y")
        case "MagnetronPolarityBeam":
            a("arm_L_north", 12, (48, 18, -9), 16, (89, 4, -16), 22, 68)
            a("arm_R_south", 10, (104, -22, 12), 18, (75, -5, 5), 22, 48)
            p("magnetic_claw_red", "magnetic_claw_blue", 12, 37, 20, -52)
            a("magnetron_torso", 12, 12, 16, -9, 22, 4, axis="y")
            a("magnetic_core_unstable", 10, -44, 20, 112, axis="x")
        case _:
            return False
    return True


def attach(model, name):
    if name == "void_worm":
        attach_crystals(model)
    moves = list(ROTATIONS[name])
    if name == "witch_kaidaia":
        moves.append(SUMMON)
    for move in moves:
        length = 36 if move == SUMMON else last_wave(move) + 14
        c = Clip(model, move.id, length)
        if not (mini(c) or raid(c) or dungeon(c)):
            world(c, model)
        if move.id in SHIFTS:
            c.shift(*SHIFTS[move.id])
        model["animations"].append(c.export())
    return model
