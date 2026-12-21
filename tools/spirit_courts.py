"""Guardian courts joined to the four spirit shrines before jigsaw rotation."""

import math

# Foundation, paving, inlay, edging, light, columns.
MATERIALS = {
    "fire": ("blackstone", "polished_blackstone_bricks", "red_nether_bricks", "polished_basalt", "shroomlight", "polished_blackstone"),
    "water": ("dark_prismarine", "prismarine_bricks", "prismarine", "smooth_quartz", "sea_lantern", "dark_prismarine"),
    "air": ("calcite", "smooth_quartz", "light_blue_stained_glass", "quartz_pillar", "sea_lantern", "quartz_bricks"),
    "earth": ("deepslate_bricks", "mossy_stone_bricks", "polished_deepslate", "oak_log", "shroomlight", "chiseled_deepslate"),
}


def attach(sb, element):
    base, floor, line, edge, light, stone = MATERIALS[element]
    # Preserve the shrine and its marker as one unit. The wind island has
    # five extra layers below it, offset by lowering its jigsaw start height.
    lift = {"air": 5, "fire": 1}.get(element, 0)
    sb.w, sb.h, sb.d = 57, 13 + lift, 39
    sb.blocks = {(x, y + lift, z + 10): v for (x, y, z), v in sb.blocks.items()}
    for entity in sb.entities:
        for key in ("pos", "blockPos"):
            pos = entity[key][1][1]
            pos[1] += lift
            pos[2] += 10

    def put(x, y, z, block, props=None):
        sb.set(x, y + lift, z, "minecraft:" + block, props)

    def column(x, z, low, high, block):
        sb.fill(x, low + lift, z, x, high + lift, z, "minecraft:" + block)

    # Fixed axes in trial functions require clearance even after a 90° turn.
    for dx in range(-19, 20):
        for dz in range(-19, 20):
            x, z = 37 + dx, 19 + dz
            r = math.hypot(dx, dz)
            if r > 19.4:
                continue
            column(x, z, 2, 12, "air")
            column(x, z, -int(5 * (1-r/20)) if element == "air" else -lift, 0, base)
            tile = floor
            if int(r) in (4, 11, 17) or abs(dx) == abs(dz):
                tile = line
            if int(r) in (4, 11) and min(abs(dx), abs(dz)) == 0:
                tile = light
            if 14 <= r < 17 and min(abs(dx), abs(dz)) > 2:
                if element == "water":
                    tile = "water"
                elif element == "fire":
                    # A glass-covered lava channel, fully enclosed below the rim.
                    put(x, 0, z, "lava" if 15 <= r < 16 and min(abs(dx), abs(dz)) > 3 else base)
                    tile = "orange_stained_glass"
                elif element == "earth":
                    tile = "moss_block"
            put(x, 1, z, tile)
            if r > 18.1:
                put(x, 2, z, edge)
                if (x + z) % 6 == 0:
                    put(x, 3, z, light)
            if element == "air" and 16 < r < 18 and (x*7 + z*3) % 17 == 0:
                column(x, z, -3, 0, "packed_ice")

    # Eight alternating buttresses outside the playable circle.
    for i in range(8):
        a = math.pi / 8 + i * math.pi / 4
        x, z = round(17 * math.cos(a)), round(17 * math.sin(a))
        sx, sz = (1 if x > 0 else -1), (1 if z > 0 else -1)
        x, z = 37 + x, 19 + z
        height = 7 + (i % 2) * 2
        column(x, z, 1, height, edge)
        put(x, height + 1, z, light)
        if element == "water":
            # Cascade faces inward into the reflecting pool.
            for u, v in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                column(x-sx+u, z-sz+v, 2, height-1, "light_blue_stained_glass")
            put(x-sx, height-1, z-sz, "water")
            put(x-sx, height, z-sz, stone)
        elif element == "earth":
            for step in range(1, 4):
                column(x-step*sx, z, 2, 5-step, "oak_log")
                column(x, z-step*sz, 2, 5-step, "oak_log")
            for u in range(-2, 3):
                for v in range(-2, 3):
                    if u*u + v*v <= 5:
                        put(x+u, height+2, z+v, "azalea_leaves", {"persistent":"true"})
            put(x-sx, 5, z-sz, "emerald_block")
        else:
            for k in (-1, 1):
                column(x+k, z, 2, height-3, stone)
                put(x+k, height-2, z, light)
            put(x, height+2, z, "soul_fire" if element == "fire" else "light_blue_stained_glass")
            if element == "fire":
                put(x, height+1, z, "soul_soil")

    # Solid causeway, open at both ends. Clear the old Moonwell pillar.
    for x in range(12, 24):
        for z in range(17, 22):
            column(x, z, 2, 10, "air")
            put(x, 0, z, base)
            put(x, 1, z, line if z == 19 else floor)
            if z in (17, 21) and 15 <= x <= 21:
                put(x, 2, z, light if x % 3 == 0 else edge)
    if element == "air":
        for x in range(1,18):
            for z in range(11,28):
                r = math.hypot(x-9,z-19)
                if r < 8:
                    column(x,z,-max(1,5-int(r/2)),0,base)

    # Four symmetric return pads and arrivals, independent of rotation.
    for dx, dz in ((1,0),(-1,0),(0,1),(0,-1)):
        for cx in (9,37):
            x,z = cx+3*dx,19+3*dz
            put(x,1,z,light)
            column(x,z,2,5,"air")
    put(37,1,19,stone)
    sb.add_marker(37, 2+lift, 19, ["tm.marker", "tm.court."+element, "smithed.entity"])
