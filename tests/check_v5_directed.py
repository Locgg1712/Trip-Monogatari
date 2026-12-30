"""Validate each V5-only body clip against the packaged commands and props."""

import json
from zipfile import ZipFile

import numpy as np

from check_art_models import ROOT, check_motion
from v5_ai import ALL_V5_MOVES
from v5_cast_art import RETIRE, compile_cast
from v5_cast_rigs import AUTHORS, cast_rig
from v5_forsaken import ECHO, ECHO_RADIUS, BELL, BELL_RADIUS, BURIAL, BURIAL_RADIUS
from v5_darkness import MOVE, SHELTERS, SAFE_RADIUS, WAVES

OUT = ROOT / "out/boss_v5_dev"


def check_darkness(prop, read):
    cast = read(MOVE.key + "/cast")
    assert cast.count("/hit_apply ") == len(WAVES)
    gap = read(MOVE.key + "/mark_gap")
    dots = [e["origin"] for e in prop.model["elements"] if e["name"].startswith("refuge_") and e["to"][1] > 0.8]
    assert len(dots) == len(SHELTERS)
    for (tick, radius), name in zip(WAVES, ("veil", "spires", "rift")):
        assert (
            f"matches {tick} as @a[gamemode=survival,tag=!tm.v5.in_gap.forsaken,distance=..{radius:.1f}]"
            in cast
        )
        assert (
            cast.count(f"matches {tick} run function trip_monogatari:dp_boss/v5/forsaken/{MOVE.key}/mark_gap")
            == 1
        )
        pose = {b: m for b, _, m in prop.pose(tick)}
        edges = [e["origin"] for e in prop.model["elements"] if e["name"].startswith(name + "_")]
        outer = max(np.linalg.norm(np.array(p)[[0, 2]]) for p in edges)
        np.testing.assert_allclose(outer * pose[name][0, 0] / 16, radius)
        for point, d in zip(dots, SHELTERS):
            z = pose["refuge"][2, 3] - point[2] * pose["refuge"][2, 2] / 16
            assert (
                z == d and f"positioned ^ ^ ^{d} run tag @a[gamemode=survival,distance=..{SAFE_RADIUS}]" in gap
            )
            outlines = [
                e
                for e in prop.model["elements"]
                if e["name"].startswith("refuge_")
                and e["to"][1] < 0.8
                and (e["origin"][2] - point[2]) ** 2 + e["origin"][0] ** 2 < 4 * SAFE_RADIUS**2
            ]
            assert len(outlines) == 8
            for edge in outlines:
                apothem = np.linalg.norm((np.array(edge["origin"]) - point)[[0, 2]]) * pose["refuge"][0, 0] / 16
                np.testing.assert_allclose(apothem, SAFE_RADIUS * np.cos(np.pi / 8))


def check_forsaken(move, prop, read):
    """Compare impact points in the exported geometry to the packaged damage guards."""

    def at(t, bone):
        return next(m for b, _, m in prop.pose(t) if b == bone)

    def check_marks(t, bone, points, radius):
        # Each center is preceded by four boundary marks. Blockbench uses -X/-Z.
        transform = at(t, bone)
        centers = [e["origin"] for e in prop.model["elements"] if e["name"].startswith(bone + "_")]
        assert len(centers) == 5 * len(points)
        for i, point in enumerate(points):
            local = np.array(centers[i * 5 : i * 5 + 5]) * [-1, 1, -1] / 16
            world = local @ transform[:3, :3].T + transform[:3, 3]
            np.testing.assert_allclose(world[-1, [0, 2]], point, atol=1e-5)
            np.testing.assert_allclose(np.linalg.norm(world[:4, [0, 2]] - point, axis=1), radius, atol=1e-4)

    cast = read(move.key + "/cast")
    if move.id == "ForsakenEcho":
        assert cast.count("/hit_apply ") == 4
        for (t, points), marks, shaft in zip(ECHO, ("blue", "gold"), ("outward", "ricochet")):
            check_marks(t, marks, points, ECHO_RADIUS)
            m = at(t, shaft)
            for side, (x, z) in zip((-0.5, 0.5), points):
                np.testing.assert_allclose(m[:3, 3] + side * m[:3, 2], (x, 1, z), atol=1e-5)
                assert (
                    f"matches {t} positioned ^{x} ^1 ^{z} as @a[gamemode=survival,distance=..{ECHO_RADIUS}]"
                    in cast
                )
            np.testing.assert_allclose(at(t, "shuttle")[:3, 3], (points[1][0], 1, points[1][1]))
    elif move.id == "ForsakenBell":
        x, z = BELL
        begin = read(move.key + "/begin")
        for bone, mark, offset in (("bronze", "live", x), ("husk", "decoy", -x)):
            np.testing.assert_allclose(at(26, bone)[[0, 2], 3], (offset, z))
            assert (
                f"positioned ^{offset} ^ ^{z} summon minecraft:marker run function trip_monogatari:dp_boss/v5/forsaken/forsakenbell/bind_{mark}"
                in begin
            )
            assert f"tag @s add tm.v5.bell_{mark}" in read(move.key + "/bind_" + mark)
        assert "matches 26 as @e[type=marker,tag=tm.v5.bell_live," in cast
        assert "bell_decoy" not in cast and cast.count("ring_boom") == 1
        assert f"as @a[gamemode=survival,distance=..{BELL_RADIUS}]" in read(move.key + "/ring_boom")
        np.testing.assert_allclose(at(26, "rim")[:3, 3], (x, 0, z))
        np.testing.assert_allclose(at(26, "rim")[[0, 2], [0, 2]], 2 * BELL_RADIUS)
        np.testing.assert_allclose(at(24, "husk"), at(28, "husk"))
        assert at(24, "bronze")[0, 1] * at(28, "bronze")[0, 1] < 0
        assert at(26, "pendulum")[0, 1] * at(32, "pendulum")[0, 1] < 0
    elif move.id == "ForsakenBurial":
        assert cast.count("/hit_apply ") == 4
        check_marks(24, "seams", [(x, z) for t, x, z in BURIAL], BURIAL_RADIUS)
        for (t, x, z), bone in zip(BURIAL, ("fault", "ribs", "knuckles", "wrist")):
            np.testing.assert_allclose(at(t, bone)[:3, 3], (x, 0, z))
            assert at(t, bone)[1, 1] > 2 * at(t - 2, bone)[1, 1]
            assert (
                f"matches {t} positioned ^{x:.1f} ^1 ^{z:.1f} as @a[gamemode=survival,distance=..{BURIAL_RADIUS}]"
                in cast
            )
        assert at(46, "hand")[1, 1] > 2 and at(52, "hand")[1, 1] < 1


def check_mosco(move, prop, read, rig):
    from v5_mosco import LANDING, PRESSURE, SPRAY, SPRAY_RADIUS, DASH, DASH_RADIUS, needle_tip, head_center

    def transforms(t):
        return {b: m for b, _, m in prop.pose(t)}

    def body(t):
        raw = dict(rig.pose(move.id, t / move.total_t))["v4_0"]
        return np.array(json.loads(raw.replace("f", ""))).reshape(4, 4)[:3, 3]

    cast = read(move.key + "/cast")
    close = np.testing.assert_allclose
    for t in range(0, move.total_t, 2):
        line = read(f"pose/{move.key}/{t}").splitlines()[0]
        assert "tag=tm.hitbox_head" in line and "tm.boss_uid = #v5" in line
        coords = [float(v[1:]) for v in line.split()[2:5]]
        close(np.array(coords) + [0, 1.1, 0], head_center(rig, move, t), atol=1e-5)
    assert "head_reset" in read("begin_common") and "head_reset" in read("release")
    if move.id == "MoscoPounceSlam":
        assert cast.count("/hit_apply ") == 2 and body(18)[1] > 6
        for t, inside, outside in PRESSURE:
            assert (
                f"matches {t} positioned ^ ^0.5 ^{LANDING} as @a[gamemode=survival,distance={inside}..{outside}]"
                in cast
            )
            close(body(t)[[0, 2]], (0, LANDING))
            for bone, radius in [("haven", inside), ("perimeter", outside)]:
                m = transforms(t)[bone]
                close(m[:3, 3], (0, 0, LANDING))
                close(m[[0, 2], [0, 2]], 2 * radius)
    elif move.id == "MoscoHemolymphSpray":
        assert cast.count("/hit_apply ") == 4
        for i, (t, x, z) in enumerate(SPRAY):
            assert (
                f"matches {t} positioned ^{x:.2f} ^1 ^{z:.2f} as @a[gamemode=survival,distance=..{SPRAY_RADIUS}]"
                in cast
            )
            pose = transforms(t)
            jet = pose["jet"]
            close(jet[:3, 3] - jet[:3, 2] / 2, needle_tip(rig, move, t), atol=1e-5)
            close(jet[:3, 3] + jet[:3, 2] / 2, (x, 1, z), atol=1e-5)
            close(pose["bolus"][:3, 3], (x, 1, z))
            close(pose[f"fan{i}"][:3, 3], (x, 0, z))
            close(pose[f"fan{i}"][0, 0], 2 * SPRAY_RADIUS)
    elif move.id == "MoscoBloodFrenzy":
        assert cast.count("/hit_apply ") == 2 and cast.count("/recover") == 2
        assert body(38)[2] < 3
        for i, (t, x, z) in enumerate(DASH):
            assert (
                f"matches {t} positioned ^{x} ^1 ^{z} as @a[gamemode=survival,distance=..{DASH_RADIUS}]" in cast
            )
            close(body(t)[[0, 2]], (x, z))
            pose = transforms(t)
            close(pose[f"fang{i}"][:3, 3], (x, 0, z))
            close(pose[f"fang{i}"][0, 0], 2 * DASH_RADIUS)
            close(pose[f"razor{i}"][[0, 2], 3], (x, z))
    elif move.id == "MoscoLarva":
        from v5_mosco import PODS, POD_RADIUS

        assert cast.count("/hit_apply ") == 3
        assert cast.count("minecraft:slowness 1 1 true") == 3
        for j, (t, x, z) in enumerate(PODS):
            assert (
                f"matches {t} positioned ^{x} ^1 ^{z} as @a[gamemode=survival,distance=..{POD_RADIUS}]" in cast
            )
            pose = transforms(t)
            egg = pose[f"egg{j}"]
            close(egg[:3, 3], (x, 0.65, z))
            assert transforms(t - 6)[f"egg{j}"][1, 3] > 2.5
            assert transforms(t + 2)[f"egg{j}"][1, 1] < 0.4
            silk = pose[f"silk{j}"]
            close(silk[:3, 3], (x, 0, z))
            close(silk[[0, 2], [0, 2]], 2 * POD_RADIUS)
    elif move.id == "MoscoRotor":
        from v5_mosco import ROTOR_TIMES, ROTOR_INNER, ROTOR_OUTER

        assert cast.count("/hit_apply ") == 6
        for t in ROTOR_TIMES:
            assert f"matches {t} as @a[gamemode=survival,distance={ROTOR_INNER}..{ROTOR_OUTER}]" in cast
            pose = transforms(t)
            for b, r in (("calm", ROTOR_INNER), ("shear", ROTOR_OUTER)):
                close(pose[b][[0, 2], [0, 2]], 2 * r)
            # Both blade pivots turn with the thorax even across the yaw wrap.
            raw = dict(rig.pose(move.id, t / move.total_t))["v4_0"]
            base = np.array(json.loads(raw.replace("f", ""))).reshape(4, 4)
            for b in ("port", "starboard"):
                close(pose[b][:3, 2] / ROTOR_OUTER, base[:3, 2] / np.linalg.norm(base[:3, 2]), atol=1e-5)
    elif move.id == "MoscoSiphon":
        from v5_mosco import STING, STING_RADIUS, SIPS

        pose = transforms(28)
        lance = pose["lance"]
        close(lance[:3, 3] - lance[:3, 2] / 2, needle_tip(rig, move, 28), atol=1e-5)
        close(lance[:3, 3] + lance[:3, 2] / 2, (0, 1, STING[-1]), atol=1e-5)
        for b in ("barb_l", "barb_r"):
            close(pose[b][:3, 3], (0, 1, STING[-1]))
        for z in STING:
            assert f"matches 28 positioned ^ ^1 ^{z} as @a[gamemode=survival,distance=..{STING_RADIUS}]" in cast
        for t in SIPS:
            assert transforms(t - 4)["return"][2, 3] > transforms(t - 2)["return"][2, 3]
        assert "tm.v5.draining" in read("moscosiphon/break")
        assert "moscosiphon.valve," in read("moscosiphon/break")
        assert "moscosiphon.return," in read("moscosiphon/break")
        assert "end_link" in read("release") and "end_link" in read("rest")
        assert "uid int 1" in read("active") and "turn int 1" in read("active")


def check_mimic(move, prop, read, rig):
    from v5_mimic import BITE, COINS, JAW_RADIUS, LAND, LASH, LASH_RADIUS, ROW, tongue_tip, matrix

    close = np.testing.assert_allclose
    cast = read(move.key + "/cast")
    pose = {b: m for b, _, m in prop.pose(move.contact_t)}
    assert "end_link" in read("release") and "end_link" in read("rest")
    assert "uid int 1" in read("active") and "turn int 1" in read("active")
    if move.id == "MimicTongueLash":
        assert "distance=2.0..7.0" not in cast and "tp @s" not in cast
        assert "v4_clear" in read(move.key + "/trace")
        pull = read(move.key + "/pull")
        assert pull.count("unless block") == 48 and "if block ^ ^-0.1 ^1.5" in pull
        for i, z in enumerate(LASH):
            assert f"matches 16 positioned ^ ^1 ^{z} as @a[gamemode=survival,distance=..{LASH_RADIUS}]" in cast
            pool = pose[f"pool{i}"]
            close(pool[:3, 3], (0, 0, z))
            close(pool[[0, 2], [0, 2]], 2 * LASH_RADIUS)
        for t in range(12, 28, 2):
            frame = {b: m for b, _, m in prop.pose(t)}
            muscle = frame["muscle"]
            close(muscle[:3, 3] - muscle[:3, 2] / 2, tongue_tip(rig, move, t), atol=1e-5)
            for hook in ("hook_l", "hook_r"):
                close(muscle[:3, 3] + muscle[:3, 2] / 2, frame[hook][:3, 3], atol=1e-5)
        close(pose["hook_l"][:3, 3], (0, 1, LASH[-1]))
    elif move.id == "MimicLeapingChomp":
        assert f"matches 24 positioned ^ ^0.9 ^{LAND} as @a[gamemode=survival,distance=..{JAW_RADIUS}]" in cast
        assert "matches 26 if score @s v5.hits matches 0 run scoreboard players set @s v5.rec_t 24" in cast
        for t in range(0, move.total_t, 2):
            x, y, z = matrix(rig, move, t, "v4_9")[:3, 3]
            cmd = read(f"pose/{move.key}/{t}")
            assert (
                f"positioned ^{x:.5f} ^{max(y-.75,0):.5f} ^{z:.5f}" in cmd
                and "tm.hitbox_body,tag=tm.bid.mimic" in cmd
            )
            # Feet are siblings of the shell. A trunk-only vault leaves them behind.
            for leg in ("v4_11", "v4_13", "v4_15", "v4_16"):
                close(
                    matrix(rig, move, t, leg)[2, 3],
                    z + (0.4375 if leg in ("v4_11", "v4_13") else -0.4375),
                    atol=1e-5,
                )
        assert "body_reset" in read("release") and "body_reset" in read("begin_common")
        close(matrix(rig, move, 24, "v4_9")[:3, 3], (0, 0.75, LAND))
        close(pose["latch"][:3, 3], (0, 0, LAND))
        close(pose["latch"][[0, 2], [0, 2]], 2 * JAW_RADIUS)
    elif move.id == "MimicCoinTrap":
        begin = read(move.key + "/begin")
        assert begin.count("summon minecraft:marker") == 2 and "at @s positioned" not in begin
        assert f"distance=..{BITE}" in read(move.key + "/bite")
        assert "matches 22 as @e[type=marker,tag=tm.v5.coin_live" in cast
        assert "matches 26 as @e[type=marker,tag=tm.v5.coin_live" in cast
        for b, x in zip(("mint1", "mint3"), COINS):
            assert f"positioned ^{x} ^ ^{ROW} summon minecraft:marker" in begin
            close(pose[b][[0, 2], 3], (x, ROW))
            for i in (0, 2, 4):
                assert np.linalg.norm(pose[f"mint{i}"][[0, 2], 3] - (x, ROW)) > BITE
        assert "tag=tm.v5.wmark.mimic" in read("begin_common")


def check_guard(move, prop, read, rig):
    from v5_guard import THRUST, FRONT, HEIGHT, RADIUS, ROWS, STANDARD, STEPS, WEDGE, point

    close = np.testing.assert_allclose
    cast = read(move.key + "/cast")

    def at(t):
        return {b: m for b, _, m in prop.pose(t)}

    def contact(t, name, samples, damage):
        path = f"{move.key}/{name}"
        assert f"matches {t} run function trip_monogatari:dp_boss/v5/royal_guard/{path}" in cast
        body = read(path)
        assert body.count("/hit_apply ") == 1 and f"dmg set value {damage}" in body
        assert body.count(" add tm.v5.guard_contact") == len(samples)
        assert body.count(" remove tm.v5.guard_contact") == 2
        for x, z in samples:
            assert f"positioned ^{x} ^{HEIGHT} ^{z} run tag @a[gamemode=survival,distance=..{RADIUS}]" in body
        return body

    assert "end_link" in read("release") and "end_link" in read("rest")
    assert "uid int 1" in read("active") and "turn int 1" in read("active")
    if move.id == "GuardSpearThrust":
        contact(16, "strike", THRUST, 8)
        for t in range(10, 26, 2):
            pose = at(t)
            for b in ("collar", "plume_l", "plume_r"):
                close(pose[b][:3, 3], point(rig, move, t), atol=1e-5)
        close(at(16)["collar"][:3, 3], (0, 1, 5.21), atol=0.02)
        close(at(16)["lane"][:3, 3], (0, 0, 3.25))
        for z in np.arange(1.5, 5.01, 0.05):
            assert min(np.hypot(z - pz, HEIGHT) for _, pz in THRUST) <= RADIUS
    elif move.id == "GuardPhalanxWall":
        push = read(move.key + "/push")
        assert push.count("unless block") == 48 and "if block ^ ^-0.1 ^1.0" in push
        assert "tp @s ^ ^ ^1.0" in push
        for t, z in STEPS:
            body = contact(t, f"front_{t}", [(x, z) for x in FRONT], 6)
            assert "positioned as @s run function" in body and "at @s" not in body
            pose = at(t)
            for b in ("crown", "locks", "rampart_l", "rampart_r"):
                close(pose[b][2, 3], z)
                close(pose[b][0, 2], 0, atol=1e-6)
            close(pose["rampart_l"][0, 3], -pose["rampart_r"][0, 3])
            for x in np.arange(-2.5, 2.501, 0.05):
                assert min(np.hypot(x - px, HEIGHT) for px in FRONT) <= RADIUS
    elif move.id == "GuardBannerPin":
        contact(24, "return_wave", WEDGE, 8)
        assert max(z for _, z in WEDGE) + RADIUS < STANDARD
        for z, w in ROWS:
            assert max(x for x, d in WEDGE if d == z) == w
        begin = read(move.key + "/begin")
        assert (
            f"positioned ^ ^ ^{STANDARD} summon minecraft:marker" in begin and "at @s positioned" not in begin
        )
        assert "matches 48 as @e[type=marker,tag=tm.v5.banner" in cast
        assert "tag=tm.v5.wmark.royal_guard" in read("begin_common")
        close(at(12)["pole"][:3, 3], point(rig, move, 12))
        close(at(20)["pole"][:3, 3], (0, 0, STANDARD))
        for t in range(16, 42, 2):
            silk = at(t)["silk"]
            close(silk[:3, 3] - silk[:3, 0] * 6.12 / 16, at(t)["swallow"][:3, 3], atol=1e-5)
        pins = [
            e
            for e in prop.model["elements"]
            if e["name"].startswith("salvo_") and e["to"][0] - e["from"][0] > 1
        ]
        mat = at(24)["salvo"]
        expected = [(x, z) for z, w in ROWS for x in ((-w, w) if w else (0,))]
        assert len(pins) == len(expected)
        for e, xz in zip(pins, expected):
            x, _, z = e["origin"]
            close((mat[0, 3] - mat[0, 0] * x / 16, mat[2, 3] - mat[2, 2] * z / 16), xz)


def check_coven(move, prop, read, rig):
    from v5_coven import SISTERS, CANDLES, REFLECTIONS, FOCUS, REFUGE, FIRE, SPLASH, GLASS, cork

    cast = read(move.key + "/cast")
    close = np.testing.assert_allclose

    def at(t):
        return {b: m for b, _, m in prop.pose(t)}

    def check_radius(name, radius, start, contact):
        for t in range(start, contact + 1, 2):
            mat = at(t)[name]
            close(np.diag(mat)[[0, 2]] / 2, np.sqrt(radius**2 - 1))
            close(mat[2, 3], FOCUS)

    if move.id == "WitchSummonSisters":
        assert "/hit_apply " not in cast
        for i, (t, x, z, sister) in enumerate(SISTERS):
            assert (
                f"matches {t} unless entity @e[type=minecraft:witch,tag=tm.bid.{sister},distance=..32] positioned ^{x} ^ ^{z}"
                in cast
            )
            gate = read(move.key + "/" + sister)
            assert gate.count(":v4_floor") == 4 and gate.count(":v4_clear") == 12
            assert f"/spawn/{sister}" in gate
            close(at(t)[f"gate{i}"][[0, 2], 3], (x, z))
            assert np.linalg.norm(at(t)[f"sigil{i}"][:3, 0]) < 0.01
    elif move.id == "WitchHexPotion":
        close(at(14)["vial"][:3, 3], cork(rig, move, 14), atol=1e-4)
        assert at(18)["vial"][1, 3] > at(14)["vial"][1, 3]
        close(at(26)["vial"][:3, 3], (0, 1, FOCUS))
        check_radius("rune", SPLASH, 8, 26)
        assert cast.count(f"matches 26 positioned ^ ^1 ^{FOCUS}") == 2
        assert f"distance=..{SPLASH}] minecraft:poison 2 0 true" in cast
    elif move.id == "WitchCovenRitual":
        check_radius("refuge", REFUGE, 4, 24)
        check_radius("pyre", FIRE, 4, 24)
        for i, (t, x, z) in enumerate(CANDLES):
            close(at(t)[f"wick{i}"][:3, 3], (x, 0, FOCUS + z))
            assert f"matches {t} run playsound minecraft:item.flintandsteel.use" in cast
        assert f"matches 24 positioned ^ ^1 ^{FOCUS} as @a[gamemode=survival,distance={REFUGE}..{FIRE}]" in cast
    else:
        assert cast.count("/hit_apply ") == 2
        for i, (t, x) in enumerate(REFLECTIONS):
            check_radius(f"mark{i}", GLASS, t - 20, t)
            for name in (f"mark{i}", "shears", f"glass{i}"):
                close(at(t)[name][0, 3], x, atol=1e-6)
            assert (
                f"matches {t} positioned ^{x} ^1 ^{FOCUS} as @a[gamemode=survival,distance=..{GLASS}]" in cast
            )
        assert "/forget with storage" in read("end_link")


def check_challenger(move, prop, read, rig):
    from v5_challenger import REACH, DASH, LENGTH, LANE, HALF, PAN, WAVES, GATE, palm

    close = np.testing.assert_allclose
    cast = read(move.key + "/cast")

    def at(t):
        return {b: m for b, _, m in prop.pose(t)}

    def plane(key, limit):
        assert f"distance=..{4096+limit+.002:.4f}]" in read(move.key + "/" + key)

    if move.id != "ChallengerDuel":
        assert (
            f"matches {move.contact_t} run function trip_monogatari:dp_boss/v5/fair_challenger/{move.key}/strike"
            in cast
        )
        strike = read(move.key + "/strike")
    if move.id == "ChallengerRoyalCleave":
        for t in (4, 6, 8, 14, 16, 18):
            close(at(t)["circlet"][:3, 3], palm(rig, move, t), atol=1e-5)
        assert at(10)["circlet"][1, 3] > 5
        close(at(18)["border"][0, 0] / 2, REACH)
        assert f"distance=..{REACH}]" in strike
        plane("contact", 0)
    elif move.id == "ChallengerJudgmentThrust":
        plane("slice", LANE)
        close(at(20)["lane"][0, 0] / 2, LANE)
        close(at(20)["lane"][2, 3] * 2, LENGTH)
        close(at(18)["chip_l"][:3, 3], at(18)["chip_r"][:3, 3])
        assert at(20)["chip_l"][0, 3] < 0 < at(20)["chip_r"][0, 3]
        assert strike.count("/slice") == 2 * LENGTH
        assert strike.count("/block\n") == 4 * LENGTH
        assert f"tp @s ^ ^ ^{DASH}.0" in read(move.key + "/dash")
        raw = dict(rig.pose(move.id, 20 / move.total_t))["v4_7"]
        m = np.array(json.loads(raw.replace("f", ""))).reshape(4, 4)
        # Staff in front of the hand, along the lane after the dash.
        tip = m[:3, 3] + m[:3, 1] * 1.2 + [0, 0, DASH]
        close(tip, [0, 2.45, LENGTH], atol=0.31)
    elif move.id == "ChallengerScale":
        plane("contact", HALF)
        assert f"positioned ^{PAN[0]} ^ ^{PAN[1]}" in strike
        for t in (14, 18, 22, 28):
            for b, s in (("empty", 1), ("loaded", -1)):
                beam = at(t)["yoke"]
                end = beam[:3, 3] + s * beam[:3, 0] * 0.75
                close(end, at(t)[b][:3, 3] + [0, 2.59, 0], atol=1e-5)
        close(at(22)["loaded"][[0, 2], 3], PAN)
        close(at(22)["red"][0, 0], 2 * HALF)
        assert at(18)["loaded"][1, 3] > at(18)["empty"][1, 3]
        assert at(22)["loaded"][1, 3] < 0.04 < 3 < at(22)["empty"][1, 3]
    else:
        plane("mark_gap", GATE)
        for t, lo, hi in WAVES:
            assert f"distance={lo}..{hi}]" in cast
            assert f"matches {t} run tag @a[tag=tm.v5.in_gap.fair_challenger" in cast
            pose = at(t)
            for b, r in (("outer", hi), ("inner", lo), ("ropes", (lo + hi) / 2)):
                close(pose[b][0, 0], 2 * r)
            for b, s in (("ivory_l", -1), ("ivory_r", 1)):
                close(pose[b][0, 3], GATE * s)
                close(np.linalg.norm(pose[b][:3, 3]), (lo + hi) / 2)
        assert "rotated ~180 0 positioned as @s" in read(move.key + "/contact")
        assert "tm.v5.hit.$(uid).$(turn)" in read(move.key + "/contact")


def check_all():
    checked = set()
    with ZipFile(OUT / "zzzz_trip_monogatari_26_3.zip") as dp:
        for boss, moves in ALL_V5_MOVES.items():
            names = AUTHORS.keys() & {m.id for m in moves}
            if not names:
                continue

            def read(key):
                return dp.read(f"data/trip_monogatari/function/dp_boss/v5/{boss}/{key}.mcfunction").decode()

            rig = cast_rig(boss)
            model = json.loads((OUT / f"models/{boss}_v5.bbmodel").read_bytes())
            assert sorted(check_motion(model, names)) == sorted(names)
            for move in moves:
                if move.id not in names:
                    continue
                (clip,) = [c for c in model["animations"] if c["name"] == move.id]
                assert clip["loop"] == "once" and clip["length"] * 20 == move.total_t

                def pose(f):
                    return np.array([json.loads(raw.replace("f", "")) for _, raw in rig.pose(move.id, f)])

                np.testing.assert_allclose(pose(0), pose(1), atol=1e-5)
                assert not np.allclose(pose(0), pose((move.contact_t or 18) / move.total_t))
                assert "v5.time matches" in read("pose/" + move.key)
                prop = compile_cast(boss, move)
                for bone, tick in RETIRE.get(move.id, {}).items():
                    assert bone in prop.models
                    lines = read(f"hook/{move.key}/{tick}").splitlines()
                    assert any(f"{move.key}.{bone}," in line and "kill @s" in line for line in lines)
                if move.id == MOVE.id:
                    check_darkness(prop, read)
                elif boss == "forsaken":
                    check_forsaken(move, prop, read)
                elif boss == "warped_mosco":
                    check_mosco(move, prop, read, rig)
                elif boss == "mimic":
                    check_mimic(move, prop, read, rig)
                elif boss == "royal_guard":
                    check_guard(move, prop, read, rig)
                elif boss == "witch_kaidaia":
                    check_coven(move, prop, read, rig)
                elif boss == "fair_challenger":
                    check_challenger(move, prop, read, rig)
                checked.add(move.id)
    assert checked == AUTHORS.keys()
    print(f"OK: {len(checked)} directed clips, poses, contacts, retirements and hit zones")


if __name__ == "__main__":
    check_all()
