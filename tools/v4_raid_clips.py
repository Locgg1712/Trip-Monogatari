"""Raid and dungeon choreography. Each key time is relative to cast start."""


def raid(c):
    a, p, s = c.add, c.pair, c.shift
    match c.name:
        case "MegaLeapSlam":
            s("leg_R", 8, 1, 18, 0, 24, 2, 30, 2.5)
            s("leg_L", 8, 0.6, 12, 0, 18, 2, 24, 0, 34, 0.6)
            a("torso", 12, 18, 18, -18, 22, -10, 24, 26, 30, 12)
            s("torso", 12, -3, 18, 1, 24, -3.5, 28, -1)
            a("arm_R", 12, (58, 6, 15), 18, (123, -8, 17), 22, 129, 24, 25, 28, 18)
            a("forearm_R", 12, 26, 18, 43, 24, -22, 30, -6)
            a("arm_L", 12, 41, 18, (61, 4, -39), 24, 12)
            a("leg_R", 12, 24, 18, 53, 24, 12, 30, 4)
            a("leg_L", 12, 16, 18, -19, 24, 22)
            a("knee_R", 12, -35, 18, -64, 24, -23)
            for i, b in enumerate(("cape_upper", "cape_middle", "cape_lower")):
                a(b, 12, -6, 18, -32 + i * 6, 24, 9, 30, -8, delay=i * 2)
        case "MegaIronCharge":
            s("leg_R", 12, 2, 16, 0, 20, 2, 24, 0, 30, 0.6)
            s("leg_L", 6, 0.6, 12, 0, 16, 2, 20, 0, 24, 2)
            a("torso", 10, (15, 25, 4), 16, (23, 30, 4), 22, (8, 5, 0), 26, (13, 11, 0))
            a("h_head", 12, (-12, -20, 0), 20, (-18, -29, 0), 24, -6)
            a("arm_R", 10, (-18, 25, 8), 20, (-13, 12, 10), 24, 33)
            a("arm_L", 12, (59, 15, -11), 22, (46, 18, -7))
            a("forearm_L", 12, 43, 18, 26, 24, 52)
            a("leg_R", 12, -14, 16, 24, 20, -13, 24, 17)
            a("leg_L", 12, 23, 16, -20, 20, 26, 24, -10)
            a("cape_upper", 12, -9, 18, -48, 24, -24, 28, 7)
        case "MegaQuakeCombo":
            a("torso", 20, -15, 26, -8, 28, 21, 34, (1, -31, 4), 38, (7, 34, -6), 44, -14, 48, 29, 56, 11)
            a("arm_R", 22, 129, 28, 25, 34, (84, -47, 16), 38, (68, 61, -9), 44, 143, 48, 14, 54, 29)
            a("forearm_R", 24, 22, 28, -24, 34, 14, 40, 2, 44, 28, 48, -26, 54, 4)
            a("arm_L", 24, 61, 28, 17, 38, -12, 44, 108, 48, 38)
            a("h_head", 24, -11, 30, 9, 38, (0, -16, 0), 44, -14, 50, 12)
            s("torso", 24, 1, 28, -3, 40, 0, 44, 2, 48, -4, 54, -1)
            a("cape_middle", 18, -23, 30, 5, 38, (-24, 0, 13), 46, -26, 52, 9)
        case "RedstoneSlam":
            a("torso_engine", 10, (-13, -17, 0), 14, (-14, -19, 0), 16, (21, 16, 2), 22, 11)
            a("arm_R_hammer", 10, 118, 14, 132, 16, 18, 22, 11, 26, 32)
            a("hammer_fist", 12, 25, 16, -14, 24, 8)
            a("arm_L_claw", 12, 35, 18, -16, 24, 4)
            a("back_generator_wheel", 10, 28, 16, 80, 24, 132, axis="z")
            a("jaw_stone", 14, 7, 18, 28, 24, 12)
        case "RedstoneMineField":
            a("torso_engine", 10, (7, 18, 0), 16, (24, -12, 0), 30, 19, 38, 7)
            a("arm_L_claw", 12, (80, 28, -8), 16, 18, 24, 12, 34, 36)
            a("mechanical_claw", 14, 26, 18, -20, 22, 8, 26, -16, 30, 8, 34, -14)
            a("arm_R_hammer", 10, -15, 22, 28, 30, 8)
            a("h_head_golem", 12, 16, 24, -23, 34, 21, axis="y")
            a("floating_redstone_blocks", 16, 61, 26, 102, 36, 142, axis="y")
        case "RedstoneOverload":
            a("reactor_core", 12, 15, 22, 58, 28, 146, 40, 86, axis="z")
            a("back_generator_wheel", 18, -46, 26, -136, 32, -175, 44, -92, axis="z")
            a("torso_engine", 14, 14, 26, 21, 28, -17, 34, -7, 42, 6)
            a("jaw_stone", 24, 6, 28, 32, 40, 14)
            a("arm_L_claw", 24, (78, 22, -8), 30, (45, 4, -68), 42, 20)
            a("arm_R_hammer", 24, (64, -25, 12), 30, (34, -6, 52), 44, 11)
            s("torso_engine", 22, -2, 28, 1, 34, -1)
        case _:
            return False
    return True


def dungeon(c):
    a, p, s = c.add, c.pair, c.shift
    match c.name:
        case "ImmortalBurrowAmbush":
            s("immortal_torso", 10, -2, 16, -44, 22, -48, 26, 6, 30, -3)
            a("h_immortal_head", 12, 25, 22, 18, 26, -23, 30, 7)
            a("arm_L", 14, 18, 22, 33, 26, (112, 23, -22), 30, 74)
            a("arm_R", 12, -14, 22, 24, 26, (97, -14, 23), 32, 55)
            a("robe_back", 12, -17, 24, -42, 30, 9)
            a("royal_halo", 18, -52, 28, 78, axis="z")
        case "ImmortalSoulBite":
            a("immortal_torso", 12, -13, 16, 17, 20, 25, 24, 9)
            a("h_immortal_head", 12, -18, 16, -7, 20, 14, 24, -6)
            a("jaw", 8, 9, 14, 42, 18, 48, 20, -2, 24, 11)
            p("arm_L", "arm_R", 10, (47, 11, -46), 18, (78, 23, -15), 22, (32, 10, -6))
            a("lantern_front", 16, 19, 22, -21, 28, 8)
        case "ImmortalUndyingSurge":
            s("immortal_torso", 16, 4, 26, 8, 30, -2, 36, 2)
            a("royal_halo", 12, 22, 24, 89, 30, 147, 36, 98, axis="z")
            a("soul_core", 16, -35, 26, -122, 32, -67, axis="y")
            p("arm_L", "arm_R", 16, (45, 14, -39), 24, (117, 0, -19), 30, (61, 0, -69), 38, 28)
            a("jaw", 22, 11, 28, 36, 36, 24)
            p("robe_side_L", "robe_side_R", 22, -7, 32, 26, 40, -6)
        case "GrimgarEarthquakeSmash":
            s("torso_abyssal", 10, 2.7, 12, 2.7, 16, 1.2, 28, 1)
            a("torso_abyssal", 12, (-16, -19, 0), 16, (27, 14, 4), 24, 16)
            a("arm_R_titan", 10, (108, -8, 15), 14, 137, 16, 16, 22, 9, 28, 26)
            a("forearm_R", 12, 24, 16, 3, 20, 9, 26, 14)
            a("arm_L_colossal", 10, 58, 18, -24, 24, 16)
            a("chain_waist_R", 14, 14, 20, -22, 28, 8)
        case "GrimgarFrenzyCleave":
            s("torso_abyssal", 10, 2.7, 14, 1.4, 16, 2.7, 20, 2.6, 22, 1, 24, 2.7, 28, 2.5)
            a("torso_abyssal", 12, (-6, -36, 10), 16, (13, 32, -6), 20, (0, 39, -7), 24, (10, -33, 6))
            a("arm_R_titan", 12, (92, -33, 25), 16, (42, 37, 2), 22, 12, 26, 38)
            a("arm_L_colossal", 12, 22, 18, (85, 40, -18), 24, (31, -41, -8))
            a("h_head_skull", 10, 19, 16, -26, 24, 21, axis="y")
            a("chain_waist_R", 14, -12, 20, 24, 28, -18, axis="z")
        case "GrimgarWarlordRampage":
            s("leg_R", 20, 2, 24, 2, 28, 0.6, 34, 2.8, 38, 0.2, 44, 1.9)
            s("leg_L", 10, 1.2, 24, 0, 26, 1, 32, 1, 34, 0, 38, 2.8, 42, 1.1)
            a("upper_chest", 20, -16, 28, 18, 34, 10, 40, -9, 44, 24, 50, 7)
            a("h_head_skull", 18, -22, 28, 14, 36, -12, 46, 9)
            a("arm_L_colossal", 24, 83, 28, 12, 34, 62, 38, -16, 44, 42)
            a("arm_R_titan", 22, 45, 28, 8, 34, -12, 40, 131, 44, 9)
            a("leg_L", 24, 31, 28, 2, 34, 23, 38, -17, 42, 19)
            a("leg_R", 24, -9, 30, 8, 34, -19, 38, 22, 44, -8)
            p("portal_arc_L", "portal_arc_R", 20, 15, 28, -11, 40, 24, 46, -8)
        case "MorbexDreadBarrage":
            a("arm_L_claw", 12, (85, 24, -19), 16, (78, 0, -13), 20, (68, -23, -9), 28, 48)
            a("mutated_claw_hand", 12, 32, 16, -18, 18, 11, 20, -16, 26, 8)
            a("torso_plague", 12, (-8, 23, 0), 20, (11, -18, 0), 26, 6)
            p("back_tentacles_L", "back_tentacles_R", 12, 24, 18, -9, 24, 13, 32, -5)
            a("bone_halo_floating", 12, 48, 24, -66, axis="z")
        case "MorbexVoidRitual":
            s("torso_plague", 14, 3, 22, -2, 28, 2)
            a("bone_halo_floating", 10, -32, 20, -132, 28, -82, axis="z")
            a("arm_R_scythe", 14, 127, 22, 48, 30, 56)
            a("arm_L_claw", 12, 105, 20, 119, 22, 46, 28, 18)
            a("lanterns_chains", 14, -16, 24, 19, 32, -7)
            a("h_head_skull", 18, -15, 22, 17, 30, 6)
        case "MorbexSoulHarvest":
            a("torso_plague", 22, (-10, -40, 7), 26, (0, -23, 5), 30, (9, 42, -8), 36, (5, 27, -3))
            a("arm_R_scythe", 22, (91, -46, 22), 28, (68, 12, 6), 32, (59, 66, -7), 40, 31)
            a("ri_plague_scythe", 20, 21, 28, -16, 34, -45, axis="z")
            a("arm_L_claw", 20, 55, 32, -28, 40, 29)
            a("lanterns_chains", 24, 18, 34, -26, 42, 11, axis="z")
            a("bone_halo_floating", 22, 35, 38, 126, axis="z")
        case "MarrowPlagueNova":
            # The hind legs and tail inherit torso pitch. Keep the pelvis
            # level and put the recoil into the neck and the raised tail.
            a("torso_colossus", 12, 2, 16, -2, 24, 1)
            a("neck", 12, 29, 16, -34, 22, -11)
            a("jaw_lower", 14, 8, 16, 38, 24, 25)
            p("back_appendages_L", "back_appendages_R", 12, -34, 16, 23, 24, 10)
            for i, b in enumerate(("tail_1", "tail_2", "tail_blade")):
                a(b, 10, 6, 16, -16, 24, 5, delay=2 * i)
        case "MarrowBlightCleave":
            a("torso_colossus", 12, (0, 29, -2), 16, (0, -22, 2), 22, (0, -16, 1))
            a("arm_front_L", 12, (84, 31, -9), 16, (38, -46, 3), 24, 19)
            a("forearm_front_L", 12, 32, 16, -8, 24, 16)
            a("arm_front_R", 12, -3, 18, 27, 24, 8)
            for i, b in enumerate(("tail_1", "tail_2", "tail_blade")):
                a(b, 12, -21, 20, 27, 26, -9, axis="y", delay=2 * i)
        case "MarrowPestilenceStorm":
            a("neck", 20, -17, 28, 12, 34, -19, 36, 14, 42, -18, 44, 16)
            a("jaw_lower", 24, 11, 28, 35, 32, 15, 36, 38, 40, 17, 44, 41)
            p("back_appendages_L", "back_appendages_R", 22, -32, 28, 14, 34, -26, 36, 19, 42, -25, 44, 27)
            a("tail_1", 20, (13, -16, 0), 28, (9, 20, 0), 36, (12, -19, 0), 44, (-8, 24, 0))
            a("tail_2", 22, 16, 30, -14, 38, 14, 46, -16, axis="y")
            a("tail_blade", 24, -14, 32, 26, 40, -18, 48, 26)
        case "DevilHellfireTrident":
            a("body", 12, (-14, -27, 5), 16, (18, 19, -5), 22, 11)
            a("arm_right", 12, (141, -22, 15), 16, (76, 11, 3), 20, 35)
            a("forearm_right", 12, 32, 16, 2, 24, 14)
            a("hand_right", 14, -19, 18, 29, 24, -7)
            a("arm_left", 12, 54, 18, -29, 24, 5)
            a("neck", 12, 17, 18, -14, axis="y")
        case "DevilInfernoDive":
            for leg in ("leg_left", "leg_right"):
                s(leg, 12, 0, 16, 2.6, 20, 1, 22, 2.5, 26, 0, 32, 1)
            a("body", 12, 14, 18, -17, 22, 8, 26, 32, 30, 14)
            p("arm_left", "arm_right", 12, (24, 0, -32), 20, (106, 0, -32), 26, 15, 32, 47)
            p("leg_left", "leg_right", 12, 18, 20, -24, 26, 25, 32, 5, axis="x")
            p("shin_left", "shin_right", 12, -27, 20, -33, 26, -41, 32, -13, axis="x")
            a("jaw_lower", 18, 11, 26, 36, 32, 19)
        case "DevilBrimstoneNova":
            a("body", 20, 12, 26, 18, 28, -14, 36, -6)
            a("neck", 22, 16, 28, -19, 34, 8)
            a("chest_core", 18, 32, 28, 124, 38, 77, axis="z")
            p(
                "arm_left",
                "arm_right",
                12,
                (41, 0, -34),
                24,
                (102, 23, -8),
                28,
                (63, 0, -76),
                36,
                (34, 0, -30),
            )
            a("jaw_lower", 24, 8, 28, 41, 36, 16)
        case "ForsakenSonicScreech":
            a("torso", 12, -12, 16, 19, 26, 11)
            a("h_head", 10, (-12, 9, 7), 14, -18, 16, 9, 24, 4)
            a("jaw", 12, 8, 16, 44, 20, 39, 24, 46, 28, 30)
            p("wing_left_in", "wing_right_in", 12, (0, -18, 18), 18, (0, 17, -23), 26, (0, 11, -12))
            p("wing_left_out", "wing_right_out", 14, 21, 22, -19, 30, 7, axis="y")
        case "ForsakenShadowPounce":
            a("torso", 12, (24, -8, 6), 16, -11, 20, 13, 22, 28, 28, 9)
            a("arm_right", 12, (-19, -12, 18), 20, (105, 15, 23), 26, (27, -41, 4))
            a("arm_left", 12, 66, 18, 98, 24, 39)
            a("jaw", 16, 13, 22, 39, 26, 5)
            p("wing_left_in", "wing_right_in", 12, -26, 18, 34, 22, -31, 26, 7, axis="y")
            p("wing_left_out", "wing_right_out", 14, -18, 20, 27, 24, -19, 30, 4, axis="y")
        case "ForsakenAbyssalDarkness":
            a("void_core", 20, 46, 28, 133, 40, 74, axis="y")
            a("void_effects", 24, -62, 36, -146, axis="z")
            a("h_head", 24, (24, 8, -7), 28, -23, 40, -8)
            p("arm_left", "arm_right", 22, (69, 18, -6), 30, (80, -9, -55), 42, 34)
            p(
                "wing_left_in",
                "wing_right_in",
                20,
                (0, -38, 17),
                26,
                (0, -42, 22),
                30,
                (0, 32, -26),
                42,
                (0, 14, -11),
            )
            p("wing_left_out", "wing_right_out", 24, -34, 28, -24, 34, 26, 44, -9, axis="y")
        case _:
            return False
    return True


def shogun(model, lanes, fires, steps):
    from v4_clips import Clip
    from v4_ai import SHOGUN

    c = Clip(model, SHOGUN["dash"].id, 24)
    a = c.add
    a("torso", 10, (9, -34, 4), 14, (13, -41, 6), 16, (18, 27, -4), 20, (10, 34, -3))
    a("arm_right", 12, (14, -31, 17), 14, (15, -35, 15), 16, (60, 42, -8), 20, (48, 56, -6))
    a("forearm_right", 12, 31, 16, 4, 20, 7)
    a("holy_blade", 12, (-29, -21, 54), 14, (-35, -26, 47), 16, (-74, 24, 33), 20, (-59, 42, 41))
    a("arm_left", 12, 39, 18, -17)
    a("leg_right", 12, 23, 18, -24)
    a("leg_left", 12, -18, 18, 27)
    c.shift("leg_left", 8, 0.9, 12, 0.9, 16, 0)
    c.shift("leg_right", 14, 0, 18, 1, 22, 0.8)
    a("cape", 12, -9, 18, -48, 22, -28)
    a("cape_lower", 14, 9, 20, -21)
    model["animations"].append(c.export())

    c = Clip(model, SHOGUN["guard"].id, 40)
    a = c.add
    a("torso", 10, (4, 17, 0), 16, (9, 26, 0), 36, (9, 24, 0), 39, (8, 22, 0))
    a("arm_right", 12, (36, -14, 19), 16, (54, -22, 36), 38, (51, -20, 36))
    a("forearm_right", 16, (38, -26, 10), 38, (41, -25, 10))
    a("holy_blade", 10, (-31, 8, 28), 16, (-25, 12, 48), 38, (-26, 12, 46))
    a("arm_left", 16, (55, 20, -22), 38, (51, 20, -22))
    a("head", 16, (4, -20, 0), 38, (6, -18, 0))
    a("cape_mid", 12, -14, 20, 6, 28, -4)
    model["animations"].append(c.export())

    c = Clip(model, SHOGUN["storm"].id, 62)
    a = c.add
    c.pair("arm_left", "arm_right", 12, (45, 0, -38), 22, (88, 17, -58), 28, (78, 9, -11), 34, 65, 40, 34, 46, (20, 32, -18), 49, (66, -46, 9), 56, (51, -62, 8))
    a("holy_blade", 22, -84, 28, -102, 38, -40, 46, (-32, -41, 45), 49, (-89, 38, 9), 57, (-62, 51, 22))
    a("torso", 20, -11, 28, 9, 32, 6, 36, 11, 42, 4, 46, (13,-38,7), 49, (21,34,-6), 57, (11,40,-4))
    a("head", 22, 16, 28, -9, 38, -4)
    a("cape", 14, -13, 26, -27, 36, -9, 42, 5, 49, -48, 57, -39)
    a("cape_lower", 18, 8, 30, -19, 40, 9, 51, -32, 59, -16)
    a("leg_left", 44, -17, 49, 25, 58, 16)
    c.shift("leg_left", 28, 0.8, 44, 0.8, 48, 0)
    c.shift("leg_right", 44, 0, 48, 0.8, 58, 0.8)
    a("leg_right", 44, 21, 49, -26, 58, -15)
    origins = {b["name"]: b["origin"] for b in model["groups"]}
    for i, (lane, fire) in enumerate(zip(lanes, fires)):
        bone = f"sword_{i+1:02}"
        sign = 1 if i < 3 else -1
        x, y, z = origins[bone]

        # Swords are independent children of a stationary halo. Convert the
        # exact gameplay flight to local Blockbench units, one tick per block.
        def pos(distance):
            return (-16 * lane - x, 17.6 - y, -16 * distance - z)

        flight = [value for j in range(steps) for value in (fire + j, pos(j + 1))]
        c.shift(bone, 10, (sign * 8, 6, 0), 20, pos(0), fire - 1, pos(0), *flight, 44, pos(steps), 48, (0,0,0))
        a(bone, 10, (0, sign * 30, sign * 18), 20, (0, sign * 90, 0), 44, (0, sign * 90, 0), 48, (0,0,0))
    model["animations"].append(c.export())
