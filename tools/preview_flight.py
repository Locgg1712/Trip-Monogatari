"""Preview the paired pack's four-tick keyframes with interpolated display rotation."""

import re
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from preview_spirits import ENTITIES, ENT_FN_OUT, OUT_DIR, TEX_OUT, load, project, render
from spirit_flight import FRAMES, rotate


def poses(name, stance=0):
    models, rest = load(name)
    keys = [{} for _ in range(FRAMES)]
    for line in (ENT_FN_OUT / name / f"drift_{stance}.mcfunction").read_text().splitlines():
        idx, role, rotation, offset = re.search(
            r"matches (\d+) .*tm.se_role\.(\w+),.*left_rotation:\[([^\]]+)\],translation:\[([^\]]+)\]", line
        ).groups()
        if role == "halo":
            role = "lit_halo"
        keys[int(idx)][role] = tuple(np.fromstring(k.replace("f", ""), sep=",") for k in (rotation, offset))
    for i, current in enumerate(keys):
        for step in (0, 0.5):
            pose = rest.copy()
            for role, (q, t) in current.items():
                q1, t1 = keys[(i + 1) % FRAMES][role]
                rot = (1 - step) * q + step * q1
                rot /= np.linalg.norm(rot)
                m = rest[role].copy()
                m[:3, :3] = np.column_stack([rotate(rot, v) for v in m[:3, :3].T])
                m[:3, 3] = t * (1 - step) + t1 * step
                pose[role] = m
            yield models, pose


def build():
    size = 296
    frames = [Image.new("RGB", (4 * size, 2 * (size + 28)), "#151a27") for _ in range(2 * FRAMES)]
    for i, meta in enumerate(ENTITIES):
        name = meta.entity_id
        yaw = -24 if i % 2 == 0 else 24
        views = [project(models, pose, yaw) for models, pose in poses(name)]
        camera = np.vstack([v for _, v in views])
        texture = Image.open(TEX_OUT / f"{name}.png").convert("RGBA")
        x, y = i // 2 * size, i % 2 * (size + 28)
        for frame, (model, _) in zip(frames, views):
            frame.paste(render(model, texture, size, yaw, camera), (x, y))
            ImageDraw.Draw(frame).text(
                (x + size // 2, y + size + 6),
                name.replace("_", " ").title(),
                font=ImageFont.load_default(size=17),
                fill=meta.title_color,
                anchor="mm",
            )
    folder = OUT_DIR / "spirits"
    folder.mkdir(parents=True, exist_ok=True)
    frames[0].save(
        folder / "flight.gif", save_all=True, append_images=frames[1:], duration=100, loop=0, disposal=1
    )
    frames[5].save(folder / "lift.png")
    frames[18].save(folder / "fold.png")


if __name__ == "__main__":
    build()
