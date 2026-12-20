"""Render an offline comparison reel of the 55 exported skeleton clips."""

import json
from pathlib import Path
import re
import subprocess
import sys
from zipfile import ZipFile

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from boss_studio import render
from preview_boss_v4 import project
from v4_rig import BossRig
from v4_ai import ROSTER, SUMMON, POTION, RITUAL
import shogun_motion

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out/boss_v4"
SOURCE = (ROOT / "specs/TRIP_MONOGATARI_CHI_TIET_CHIEU_THUC_BOSS.md").read_text()
TITLES = {k: v for v, k in re.findall(r"^### \d+\.\d+\. (.*?) \(\x60(\w+)\x60\)", SOURCE, re.M)}
NAMES = re.findall(r"^## \d+\. (.*?) — ", SOURCE, re.M)
BG = "#151a27"
INK = "#f1f1e9"
GOLD = "#f0bf75"
MUTED = "#a4b2c8"


def font(size):
    return ImageFont.truetype("DejaVuSans-Bold.ttf", size)


def sprites(boss, move):
    boss = {POTION: "witch_malificaia", RITUAL: "witch_sylvanaia"}.get(move, boss)
    yaw = -58 if boss in ("tremorzilla", "hullbreaker", "void_worm", "luxtructosaurus") else -32
    shogun = boss == "master_samurai"
    rig = shogun_motion.Rig() if shogun else BossRig(boss)
    if shogun:
        texture = Image.open(shogun_motion.SOURCE / "muramasa.png").convert("RGBA")
        with ZipFile(OUT / "boss_v4_unified.zip") as pack:
            models = {
                n: json.loads(pack.read(f"assets/trip_monogatari/models/boss/master_samurai/v4_{n}.json"))
                for n in rig.parts
            }
    else:
        texture, models = rig.texture, rig.models
    duration = round(20 * rig.clips[move.id][0])
    poses = []
    for t in range(0, duration + 1, 2):
        parts = rig.pose(move.id, t, duration) if shogun else rig.pose(move.id, t / duration)
        matrices = {
            n: np.fromstring(s.strip("[]").replace("f", ""), sep=",").reshape(4, 4) for n, s in parts
        }
        poses.append(project(models, matrices, yaw))
    camera = np.vstack([bounds for _, bounds in poses])
    return [render(m, texture, 386, yaw, camera) for m, _ in poses]


def scene(i):
    boss, moves = list(ROSTER.items())[i - 1]
    path = OUT / f"reel_{i:02}.mp4"
    rendered = [sprites(boss, m) for m in moves]
    count = max(map(len, rendered)) + 5
    cmd = [
        "ffmpeg",
        "-loglevel",
        "error",
        "-y",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "rgb24",
        "-s",
        "1280x720",
        "-r",
        "10",
        "-i",
        "-",
        "-c:v",
        "libx264",
        "-threads",
        "2",
        "-crf",
        "16",
        "-pix_fmt",
        "yuv420p",
        str(path),
    ]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as enc:
        for k in range(count):
            frame = Image.new("RGB", (1280, 720), BG)
            draw = ImageDraw.Draw(frame)
            draw.text((44, 31), "TRIP  MONOGATARI     /     BOSS  V4", font=font(17), fill=GOLD)
            draw.text((44, 64), NAMES[i - 1], font=font(38), fill=INK)
            draw.text((1230, 50), f"{i:02}  /  20", font=font(23), fill=MUTED, anchor="rm")
            draw.line((44, 126, 1236, 126), fill="#354259", width=2)
            for j, (m, imgs) in enumerate(zip(moves, rendered)):
                x = 640 + int((j - (len(moves) - 1) / 2) * 410)
                idx = min(len(imgs) - 1, max(k - 2, 0))
                frame.paste(imgs[idx], (x - 193, 145))
                draw.text((x, 558), TITLES[m.id], font=font(21), anchor="mm", fill=INK)
                draw.text((x, 593), m.id, font=font(15), anchor="mm", fill=MUTED)
                draw.line((x - 150, 629, x + 150, 629), fill="#37445b", width=4)
                draw.line((x - 150, 629, x - 150 + 300 * idx / (len(imgs) - 1), 629), fill=GOLD, width=4)
            draw.text(
                (640, 681),
                "Xem trước chuyển động xương  •  Chưa gồm di chuyển trong đấu trường và hiệu ứng của datapack",
                font=font(16),
                fill=MUTED,
                anchor="mm",
            )
            if k == 10:
                frame.save(path.with_suffix(".png"))
            enc.stdin.write(frame.tobytes())
    if enc.returncode:
        raise RuntimeError(path)
    print(path.name, flush=True)


def join():
    """Add one seekable chapter for each encounter."""
    manifest = OUT / "scenes.txt"
    chapters = OUT / "chapters.txt"
    source = []
    metadata = [";FFMETADATA1"]
    start = 0
    for i, name in enumerate(NAMES, 1):
        path = OUT / f"reel_{i:02}.mp4"
        seconds = subprocess.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-show_entries",
                "format=duration",
                "-of",
                "default=nw=1:nk=1",
                str(path),
            ],
            text=True,
        )
        end = start + round(float(seconds) * 1000)
        source.append(f"file '{path.name}'")
        metadata.extend(("[CHAPTER]", "TIMEBASE=1/1000", f"START={start}", f"END={end}", f"title={name}"))
        start = end
    manifest.write_text("\n".join(source) + "\n")
    chapters.write_text("\n".join(metadata) + "\n")
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-loglevel",
            "error",
            "-f",
            "concat",
            "-i",
            str(manifest),
            "-i",
            str(chapters),
            "-map",
            "0:v",
            "-map_chapters",
            "1",
            "-c",
            "copy",
            "-movflags",
            "+faststart",
            str(OUT / "Trip-55-Animations.mp4"),
        ],
        check=True,
    )


if __name__ == "__main__":
    if sys.argv[1:] != ["--join"]:
        for i in (map(int, sys.argv[1:]) if sys.argv[1:] else range(1, 21)):
            scene(i)
    if not sys.argv[1:] or sys.argv[1:] == ["--join"]:
        join()
