"""Render a full orbit from the generated Java items and the datapack spawn transforms."""

import json
import re

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from boss_studio import render
from build_four_elements_entities import ENTITIES, ENT_FN_OUT, MODEL_OUT, TEX_OUT, OUT_DIR
from preview_boss_v4 import project

SIZE = 288
ANGLES = range(0, 360, 10)


def load(name):
    models, matrices = {}, {}
    for command in (ENT_FN_OUT / name / "parts.mcfunction").read_text().splitlines():
        part = command.split(f"entity/spirits/{name}/")[1].split('"')[0]
        models[part] = json.loads((MODEL_OUT / name / f"{part}.json").read_text())
        shift, scale = re.findall(r"(?:translation|scale):\[([^\]]+)\]", command)
        matrix = np.eye(4)
        matrix[:3, :3] = np.diag(np.fromstring(scale.replace("f", ""), sep=","))
        matrix[:3, 3] = np.fromstring(shift.replace("f", ""), sep=",")
        matrices[part] = matrix
    return models, matrices


def details(folder):
    """Inspect the actual lateral surfaces in isolation at 0, 50 and 90 degrees."""
    size = 200
    canvas = Image.new("RGB", (6 * size, 6 * (size + 28)), "#151a27")
    draw = ImageDraw.Draw(canvas)

    def detail(meta, role, origin):
        models, matrices = load(meta.entity_id)
        texture = Image.open(TEX_OUT / f"{meta.entity_id}.png").convert("RGBA")
        pieces = {role: matrices[role]}
        if role == "wing_r":
            pieces["tip_r"] = matrices["tip_r"]
        poses = [(a, *project(models, pieces, a)) for a in [0, -50, -90]]
        scale = max(np.ptp(v, axis=0)[:2].max() for _, _, v in poses)
        for j, (a, model, coords) in enumerate(poses):
            center = (coords.max(0) + coords.min(0)) / 2
            box = np.array([center - scale / 2, center + scale / 2])
            canvas.paste(render(model, texture, size, a, box), (origin[0] + j * size, origin[1]))
        name = (
            meta.entity_id.replace("_", " ").title() + "   /   " + ("Halo" if role == "lit_halo" else "Wing")
        )
        draw.text(
            (origin[0] + 1.5 * size, origin[1] + size + 5),
            name,
            font=ImageFont.load_default(size=16),
            anchor="mm",
            fill=meta.title_color,
        )

    wings = [m for m in ENTITIES if (MODEL_OUT / m.entity_id / "tip_r.json").is_file()]
    for i, m in enumerate(wings):
        detail(m, "wing_r", (i % 2 * size * 3, i // 2 * (size + 28)))
    for i, m in enumerate(ENTITIES):
        detail(m, "lit_halo", (i % 2 * size * 3, (2 + i // 2) * (size + 28)))
    canvas.save(folder / "details.png")


def build():
    title = ImageFont.load_default(size=17)
    frames = [Image.new("RGB", (4 * SIZE, 2 * (SIZE + 32)), "#151a27") for _ in ANGLES]
    for i, meta in enumerate(ENTITIES):
        name = meta.entity_id
        models, matrices = load(name)
        texture = Image.open(TEX_OUT / f"{name}.png").convert("RGBA")
        # Frame a complete orbit, so edge-on views never grow to fill the viewport.
        views = [project(models, matrices, -angle) for angle in ANGLES]
        camera = np.vstack([coords for _, coords in views])
        x, y = (i // 2) * SIZE, (i % 2) * (SIZE + 32)
        for angle, frame, (model, _) in zip(ANGLES, frames, views):
            frame.paste(render(model, texture, SIZE, -angle, camera), (x, y))
            ImageDraw.Draw(frame).text(
                (x + SIZE // 2, y + SIZE + 6),
                name.replace("_", " ").title(),
                font=title,
                anchor="mm",
                fill=meta.title_color,
            )
    folder = OUT_DIR / "spirits"
    folder.mkdir(parents=True, exist_ok=True)
    frames[0].save(
        folder / "spirits-360.gif",
        save_all=True,
        append_images=frames[1:],
        duration=[480 if a % 90 == 0 else 100 for a in ANGLES],
        loop=0,
        disposal=1,
    )
    sheet = Image.new("RGB", (4 * SIZE, 8 * (SIZE + 32)))
    for i, angle in enumerate((0, 50, 90, 180)):
        sheet.paste(frames[ANGLES.index(angle)], (0, i * 2 * (SIZE + 32)))
    sheet.save(folder / "spirits-views.png")
    details(folder)


if __name__ == "__main__":
    build()
