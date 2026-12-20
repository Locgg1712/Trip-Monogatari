"""Software-render exported item parts with the baked V4 signature tracks."""

from PIL import Image, ImageDraw, ImageFont
import numpy as np
from boss_studio import rotate, render
from remaster_v3 import DESIGNS, STUDIO
from v4_rig import BossRig

SIZE = 196
FLIP = np.diag([-1.0, 1.0, -1.0])


def posed(rig, fraction, yaw):
    matrices = {}
    for part, pose in rig.pose("v4_signature", fraction):
        m = np.fromstring(pose.strip("[]").replace("f", ""), sep=",").reshape(4, 4)
        matrices[part] = m
    return project(rig.models, matrices, yaw)


def project(models, matrices, yaw):
    """Map exported Java item models and display transforms back into studio coordinates."""
    cubes = []
    bounds = []
    for part, matrix in matrices.items():
        m = matrix.copy()
        m[:3, :3] = FLIP @ m[:3, :3] @ FLIP
        m[:3, 3] = FLIP @ m[:3, 3] * 16
        for raw in models[part]["elements"]:
            rotation = raw.get("rotation", {})
            origin = np.array(rotation.get("origin", [8] * 3)) - 8
            angles = [rotation["angle"] if rotation.get("axis") == axis else 0 for axis in "xyz"]
            lo, hi = (np.array(raw[k]) - 8 for k in ("from", "to"))
            pts = np.array([np.where([i & 1, i & 2, i & 4], hi, lo) for i in range(8)], float)
            pts = rotate(pts - origin, angles) + origin
            view = rotate(rotate(pts @ m[:3, :3].T + m[:3, 3], [0, yaw, 0]), [10, 0, 0])
            view[:, 1] *= -1
            bounds.append(view)
            faces = {
                side: dict(texture=0, uv=np.array(face["uv"]) * 16) for side, face in raw["faces"].items()
            }
            cubes.append(
                {"from": lo, "to": hi, "faces": faces, "rotation": angles, "origin": origin, "pose_matrix": m}
            )
    return {"elements": cubes}, np.vstack(bounds)


def build():
    title = ImageFont.load_default(size=15)
    frames = [Image.new("RGB", (SIZE * 7, (SIZE + 28) * 3), "#151a27") for i in range(20)]
    for i, name in enumerate(DESIGNS):
        rig = BossRig(name)
        yaw = -45 if name in ("hullbreaker", "void_worm") else -24
        poses = [posed(rig, t / len(frames), yaw) for t in range(len(frames))]
        camera = np.vstack([coords for _, coords in poses])
        x, y = i % 7 * SIZE, i // 7 * (SIZE + 28)
        for frame, (model, _) in zip(frames, poses):
            frame.paste(render(model, rig.texture, SIZE, yaw, camera), (x, y))
            ImageDraw.Draw(frame).text(
                (x + SIZE // 2, y + SIZE + 6),
                name.replace("_", " ").title(),
                font=title,
                anchor="mm",
                fill="#f0cb87",
            )
    path = STUDIO.parent / "out/boss_v4"
    path.mkdir(parents=True, exist_ok=True)
    frames[0].save(
        path / "signature.gif",
        save_all=True,
        append_images=frames[1:],
        loop=0,
        duration=[420] + [80] * 9 + [220] + [80] * 9,
        disposal=1,
    )
    frames[10].save(path / "contact.png")


if __name__ == "__main__":
    build()
