"""Multi-angle review and Blockbench signature clips of the four revised bosses."""

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from preview_boss_v4 import BossRig, posed, render, STUDIO

NAMES = ("blighted_marrow", "forsaken", "mega_knight", "royal_guard")
SIZE = 320
DEST = STUDIO.parent / "out/boss_v4"


def build():
    DEST.mkdir(exist_ok=True, parents=True)
    frames = [Image.new("RGB", (2 * SIZE, 2 * (SIZE + 28)), "#151a27") for _ in range(32)]
    sheet = Image.new("RGB", (4 * SIZE, 4 * (SIZE + 28)), "#151a27")
    font = ImageFont.load_default(size=17)
    for i, n in enumerate(NAMES):
        rig = BossRig(n)
        yaw = (-52, -35, -42, -30)[i]
        views = [posed(rig, t / 32, yaw) for t in range(32)]
        bounds = np.vstack([v for _, v in views])
        title = n.replace("_", " ").title()
        x, y = SIZE * (i % 2), (SIZE + 28) * (i // 2)
        for frame, (model, _) in zip(frames, views):
            frame.paste(render(model, rig.texture, SIZE, yaw, bounds), (x, y))
            ImageDraw.Draw(frame).text(
                (x + SIZE // 2, y + SIZE + 6), title, anchor="mm", font=font, fill="#f3cf91"
            )
        for j, angle in enumerate((0, -48, -90, 145)):
            model, _ = posed(rig, 0, angle)
            sheet.paste(render(model, rig.texture, SIZE, angle), (j * SIZE, i * (SIZE + 28)))
            ImageDraw.Draw(sheet).text(
                ((j + 0.5) * SIZE, i * (SIZE + 28) + SIZE + 6),
                title + "   /   " + str(abs(angle)) + "°",
                anchor="mm",
                font=font,
                fill="#f3cf91",
            )
    sheet.save(DEST / "quartet.png")
    frames[0].save(
        DEST / "quartet.gif",
        save_all=True,
        append_images=frames[1:],
        loop=0,
        duration=[450] + [50] * 15 + [230] + [50] * 15,
        disposal=1,
    )


if __name__ == "__main__":
    build()
