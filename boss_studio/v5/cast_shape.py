"""Editor helpers. World coordinates are Minecraft local left, up and forward."""

from build_world_props import Prop

TINY = (0.002,) * 3


def point(left, up, forward):
    return (-16 * left, 16 * up, -16 * forward)


class Shape(Prop):
    def path(self, bone, *samples):
        self.track(bone, "position", [(t, point(*pos)) for t, pos in samples])

    def size(self, bone, *samples):
        self.track(
            bone,
            "scale",
            [(t, (scale,) * 3 if isinstance(scale, (int, float)) else scale) for t, scale in samples],
        )

    def turn(self, bone, *samples):
        self.track(bone, "rotation", samples)

    def slant(self, bone, xyz, size, tone, rotation):
        self.box(bone, xyz, size, tone)
        self.parts[-1]["rotation"] = list(rotation)
