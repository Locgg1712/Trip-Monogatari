#!/usr/bin/env python3
"""
Convert user-provided `arena.schem` (Sponge v3 Schematic, 51x23x37 Colosseum) into
a seamless 2-piece Minecraft 26.3 Jigsaw Worldgen Structure (`tremorzilla_arena_west.nbt`
+ `tremorzilla_arena_east.nbt`), preserving all blockstates, banners, signs, and
item frames, embedding the central `tm.sa_tremorzilla` Summon Altar, updating worldgen
JSONs, and rendering a high-resolution 3D isometric preview for Wiki & README.
"""
from __future__ import annotations

import gzip
import json
import math
import struct
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(r"c:\Users\Admin\Downloads\Trip Monogatari")
SCHEM_PATH = ROOT / "arena.schem"
DP = ROOT / "datapack" / "trip_monogatari"
NS = "trip_monogatari"
STRUCT_DIR = DP / f"data/{NS}/structure"
WIKI_IMG = ROOT / "wiki/assets/media/tremorzilla_arena.png"
ARTIFACT_IMG = Path(r"C:\Users\Admin\.gemini\antigravity\brain\00015c38-979f-4260-ad66-ad903c299ca5\preview_tremorzilla_arena_3d.png")

TAG_END = 0
TAG_BYTE = 1
TAG_SHORT = 2
TAG_INT = 3
TAG_LONG = 4
TAG_FLOAT = 5
TAG_DOUBLE = 6
TAG_BYTE_ARRAY = 7
TAG_STRING = 8
TAG_LIST = 9
TAG_COMPOUND = 10
TAG_INT_ARRAY = 11
TAG_LONG_ARRAY = 12


# ---------------------------------------------------------------------------
# Typed NBT Reader & Writer (preserves exact tag types for BlockEntities!)
# ---------------------------------------------------------------------------
def read_typed_nbt(data: bytes) -> tuple[str, tuple[int, Any]]:
    pos = 0

    def ru(fmt: str):
        nonlocal pos
        sz = struct.calcsize(fmt)
        val = struct.unpack_from(fmt, data, pos)[0]
        pos += sz
        return val

    def rstr() -> str:
        nonlocal pos
        ln = ru(">H")
        s = data[pos : pos + ln].decode("utf-8", errors="replace")
        pos += ln
        return s

    def rtag(tt: int) -> tuple[int, Any]:
        nonlocal pos
        if tt == TAG_BYTE:
            return (tt, ru(">b"))
        if tt == TAG_SHORT:
            return (tt, ru(">h"))
        if tt == TAG_INT:
            return (tt, ru(">i"))
        if tt == TAG_LONG:
            return (tt, ru(">q"))
        if tt == TAG_FLOAT:
            return (tt, ru(">f"))
        if tt == TAG_DOUBLE:
            return (tt, ru(">d"))
        if tt == TAG_BYTE_ARRAY:
            ln = ru(">i")
            b = data[pos : pos + ln]
            pos += ln
            return (tt, b)
        if tt == TAG_STRING:
            return (tt, rstr())
        if tt == TAG_LIST:
            et = ru(">b")
            ln = ru(">i")
            return (tt, (et, [rtag(et)[1] for _ in range(ln)]))
        if tt == TAG_COMPOUND:
            d: dict[str, tuple[int, Any]] = {}
            while True:
                t = ru(">b")
                if t == TAG_END:
                    break
                k = rstr()
                d[k] = rtag(t)
            return (tt, d)
        if tt == TAG_INT_ARRAY:
            ln = ru(">i")
            arr = list(struct.unpack_from(f">{ln}i", data, pos))
            pos += 4 * ln
            return (tt, arr)
        if tt == TAG_LONG_ARRAY:
            ln = ru(">i")
            arr = list(struct.unpack_from(f">{ln}q", data, pos))
            pos += 8 * ln
            return (tt, arr)
        raise ValueError(f"Unsupported NBT tag type: {tt}")

    root_type = ru(">b")
    root_name = rstr()
    return root_name, rtag(root_type)


def _wstr(s: str) -> bytes:
    b = s.encode("utf-8")
    return struct.pack(">H", len(b)) + b


def _wpayload(tt: int, val: Any) -> bytes:
    if tt == TAG_BYTE:
        return struct.pack(">b", int(val))
    if tt == TAG_SHORT:
        return struct.pack(">h", int(val))
    if tt == TAG_INT:
        return struct.pack(">i", int(val))
    if tt == TAG_LONG:
        return struct.pack(">q", int(val))
    if tt == TAG_FLOAT:
        return struct.pack(">f", float(val))
    if tt == TAG_DOUBLE:
        return struct.pack(">d", float(val))
    if tt == TAG_BYTE_ARRAY:
        b = bytes(val)
        return struct.pack(">i", len(b)) + b
    if tt == TAG_STRING:
        return _wstr(str(val))
    if tt == TAG_LIST:
        et, items = val
        out = bytearray(struct.pack(">bi", et, len(items)))
        for it in items:
            out.extend(_wpayload(et, it))
        return bytes(out)
    if tt == TAG_COMPOUND:
        out = bytearray()
        for k, (ctt, cval) in val.items():
            out.append(ctt)
            out.extend(_wstr(k))
            out.extend(_wpayload(ctt, cval))
        out.append(TAG_END)
        return bytes(out)
    if tt == TAG_INT_ARRAY:
        return struct.pack(f">i{len(val)}i", len(val), *val)
    if tt == TAG_LONG_ARRAY:
        return struct.pack(f">i{len(val)}q", len(val), *val)
    raise ValueError(f"Unsupported write NBT tag: {tt}")


def write_nbt_gz(path: Path, root_compound: dict[str, tuple[int, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = bytes([TAG_COMPOUND]) + _wstr("") + _wpayload(TAG_COMPOUND, root_compound)
    with gzip.open(path, "wb") as f:
        f.write(raw)


def parse_blockstate(state_str: str) -> tuple[str, dict[str, str]]:
    if "[" not in state_str:
        return state_str, {}
    name, rest = state_str.split("[", 1)
    props: dict[str, str] = {}
    for pair in rest.rstrip("]").split(","):
        if "=" in pair:
            k, v = pair.split("=", 1)
            props[k.strip()] = v.strip()
    return name, props


def decode_varints(data: bytes) -> list[int]:
    ids: list[int] = []
    i = 0
    n = len(data)
    while i < n:
        val = 0
        shift = 0
        while True:
            b = data[i]
            i += 1
            val |= (b & 0x7F) << shift
            if not (b & 0x80):
                break
            shift += 7
        ids.append(val)
    return ids


def clean_block_entity_data(be_compound: dict[str, tuple[int, Any]]) -> dict[str, tuple[int, Any]]:
    """Strip schematic coordinates & keep clean vanilla block entity NBT."""
    data_comp = be_compound.get("Data", (TAG_COMPOUND, {}))[1]
    out: dict[str, tuple[int, Any]] = {}
    for k, v in data_comp.items():
        if k in ("x", "y", "z"):
            continue
        out[k] = v
    if "id" not in out and "Id" in be_compound:
        out["id"] = be_compound["Id"]
    return out


def clean_item_frame_nbt(en_compound: dict[str, tuple[int, Any]]) -> dict[str, tuple[int, Any]] | None:
    """Keep clean vanilla item_frame entity tags (strip Bukkit/Paper/UUID/world-coords)."""
    eid = en_compound.get("Id", (TAG_STRING, ""))[1]
    if eid != "minecraft:item_frame":
        return None
    data_comp = en_compound.get("Data", (TAG_COMPOUND, {}))[1]
    keep_keys = ("Item", "ItemRotation", "ItemDropChance", "Facing", "Invisible", "Fixed", "Rotation")
    out: dict[str, tuple[int, Any]] = {"id": (TAG_STRING, "minecraft:item_frame")}
    for k in keep_keys:
        if k in data_comp:
            out[k] = data_comp[k]
    return out


def make_jigsaw_nbt(name: str, target: str, pool: str, final_state: str) -> dict[str, tuple[int, Any]]:
    return {
        "id": (TAG_STRING, "minecraft:jigsaw"),
        "name": (TAG_STRING, name),
        "target": (TAG_STRING, target),
        "pool": (TAG_STRING, pool),
        "final_state": (TAG_STRING, final_state),
        "joint": (TAG_STRING, "aligned"),
        "selection_priority": (TAG_INT, 0),
        "placement_priority": (TAG_INT, 0),
    }


def build_structure_piece(
    piece_w: int,
    piece_h: int,
    piece_l: int,
    x_offset: int,
    z_offset: int,
    y_max_src: int,
    voxels: dict[tuple[int, int, int], str],
    footprint: set[tuple[int, int]],
    be_map: dict[tuple[int, int, int], dict[str, tuple[int, Any]]],
    entities_list: list[tuple[tuple[float, float, float], dict[str, tuple[int, Any]]]],
    data_version: int,
    is_west: bool,
) -> tuple[dict[str, tuple[int, Any]], int]:
    palette_list: list[tuple[str, dict[str, str]]] = []
    palette_idx: dict[tuple[str, tuple[tuple[str, str], ...]], int] = {}

    def get_state(name: str, props: dict[str, str] | None = None) -> int:
        props = props or {}
        key = (name, tuple(sorted(props.items())))
        if key not in palette_idx:
            palette_idx[key] = len(palette_list)
            palette_list.append((name, props))
        return palette_idx[key]

    blocks_nbt: list[dict[str, tuple[int, Any]]] = []
    air_set = {"minecraft:air", "minecraft:cave_air", "minecraft:void_air"}

    # Center in original schematic coords: (25, 0, 23)
    # In trimmed + shifted coords (y_out = y_src + 1):
    #   z_local = z_src - z_offset  (23 - 5 = 18)
    #   x_local = x_src - x_offset  (west: 25 - 0 = 25; east: 26 - 26 = 0)
    join_z_local = 23 - z_offset  # 18
    jigsaw_local_x = (25 - x_offset) if is_west else (26 - x_offset)

    # 1. Foundation layer y_local = 0 (under structure footprint) + Jigsaw joint
    for lz in range(piece_l):
        sz = lz + z_offset
        for lx in range(piece_w):
            sx = lx + x_offset
            if (sx, sz) not in footprint:
                continue
            if lx == jigsaw_local_x and lz == join_z_local:
                orient = "east_up" if is_west else "west_up"
                st = get_state("minecraft:jigsaw", {"orientation": orient})
                jnbt = make_jigsaw_nbt(
                    name=f"{NS}:arena_join",
                    target=f"{NS}:arena_join",
                    pool=f"{NS}:tremorzilla_arena_east" if is_west else "minecraft:empty",
                    final_state="minecraft:sandstone",
                )
                blocks_nbt.append({
                    "pos": (TAG_LIST, (TAG_INT, [lx, 0, lz])),
                    "state": (TAG_INT, st),
                    "nbt": (TAG_COMPOUND, jnbt),
                })
            else:
                # Use sandstone under floor, stone under walls
                top_b = voxels.get((sx, 0, sz), "minecraft:stone").split("[")[0]
                f_block = "minecraft:sandstone" if ("sand" in top_b) else "minecraft:stone"
                st = get_state(f_block)
                blocks_nbt.append({
                    "pos": (TAG_LIST, (TAG_INT, [lx, 0, lz])),
                    "state": (TAG_INT, st),
                })

    # 2. Structure layers y_src = 0..y_max_src -> y_local = 1..piece_h-1
    for sy in range(y_max_src + 1):
        ly = sy + 1
        for lz in range(piece_l):
            sz = lz + z_offset
            for lx in range(piece_w):
                sx = lx + x_offset
                if (sx, sz) not in footprint:
                    continue
                st_str = voxels.get((sx, sy, sz), "minecraft:air")
                bname, props = parse_blockstate(st_str)

                # Center Pedestal at original (25, 0, 23) -> crying_obsidian inside the 3x3 sandstone stairs!
                if is_west and sx == 25 and sy == 0 and sz == 23:
                    bname, props = "minecraft:crying_obsidian", {}

                # Preserve interior air so terrain doesn't clip inside the arena bowl
                if bname in air_set:
                    st = get_state("minecraft:air")
                    blocks_nbt.append({
                        "pos": (TAG_LIST, (TAG_INT, [lx, ly, lz])),
                        "state": (TAG_INT, st),
                    })
                    continue

                st = get_state(bname, props)
                entry: dict[str, tuple[int, Any]] = {
                    "pos": (TAG_LIST, (TAG_INT, [lx, ly, lz])),
                    "state": (TAG_INT, st),
                }
                if (sx, sy, sz) in be_map:
                    entry["nbt"] = (TAG_COMPOUND, be_map[(sx, sy, sz)])
                blocks_nbt.append(entry)

    # 3. Entities (item frames inside this half + baked Tremorzilla altar marker in west half)
    out_entities: list[dict[str, tuple[int, Any]]] = []
    for (ex, ey, ez), enbt in entities_list:
        lx_f = ex - x_offset
        ly_f = ey + 1.0
        lz_f = ez - z_offset
        if 0.0 <= lx_f < piece_w and 0.0 <= lz_f < piece_l:
            out_entities.append({
                "blockPos": (TAG_LIST, (TAG_INT, [int(math.floor(lx_f)), int(math.floor(ly_f)), int(math.floor(lz_f))])),
                "pos": (TAG_LIST, (TAG_DOUBLE, [lx_f, ly_f, lz_f])),
                "nbt": (TAG_COMPOUND, enbt),
            })

    if is_west:
        # Baked Tremorzilla Summon Altar Marker directly above the central crying_obsidian block!
        mx, my, mz = 25 - x_offset, 2, 23 - z_offset
        out_entities.append({
            "blockPos": (TAG_LIST, (TAG_INT, [mx, my, mz])),
            "pos": (TAG_LIST, (TAG_DOUBLE, [mx + 0.5, float(my), mz + 0.5])),
            "nbt": (
                TAG_COMPOUND,
                {
                    "id": (TAG_STRING, "minecraft:marker"),
                    "Tags": (
                        TAG_LIST,
                        (
                            TAG_STRING,
                            [
                                "tm.marker",
                                "tm.summon_altar",
                                "tm.sa_tremorzilla",
                                "tm.sa_needs_visual",
                                "smithed.entity",
                            ],
                        ),
                    ),
                },
            ),
        })

    palette_nbt: list[dict[str, tuple[int, Any]]] = []
    for bname, props in palette_list:
        item: dict[str, tuple[int, Any]] = {"Name": (TAG_STRING, bname)}
        if props:
            item["Properties"] = (TAG_COMPOUND, {k: (TAG_STRING, v) for k, v in props.items()})
        palette_nbt.append(item)

    root: dict[str, tuple[int, Any]] = {
        "DataVersion": (TAG_INT, data_version),
        "size": (TAG_LIST, (TAG_INT, [piece_w, piece_h, piece_l])),
        "palette": (TAG_LIST, (TAG_COMPOUND, palette_nbt)),
        "blocks": (TAG_LIST, (TAG_COMPOUND, blocks_nbt)),
        "entities": (TAG_LIST, (TAG_COMPOUND, out_entities)),
    }
    return root, len(blocks_nbt)


def render_isometric_preview(
    W: int,
    H_trim: int,
    L_trim: int,
    z_offset: int,
    voxels: dict[tuple[int, int, int], str],
    footprint: set[tuple[int, int]],
) -> None:
    """High-craft isometric voxel render of the real 51x23x37 Colosseum Arena."""
    COLOR_MAP = {
        "sand": (219, 207, 163),
        "sandstone": (216, 203, 155),
        "red_sandstone": (181, 97, 31),
        "smooth_stone": (158, 158, 158),
        "stone_brick": (122, 122, 122),
        "cracked_stone": (110, 110, 110),
        "cobblestone": (118, 118, 118),
        "andesite": (136, 136, 136),
        "diorite": (196, 196, 198),
        "stone": (125, 125, 125),
        "blackstone": (46, 42, 48),
        "basalt": (76, 75, 82),
        "spruce": (114, 84, 48),
        "dark_oak": (66, 43, 20),
        "resin_brick": (201, 90, 26),
        "banner": (175, 42, 42),
        "lantern": (255, 198, 86),
        "torch": (255, 205, 92),
        "campfire": (255, 130, 36),
        "crying_obsidian": (126, 48, 224),
        "grass_block": (106, 152, 74),
        "sign": (146, 114, 72),
    }

    def block_color(bname: str) -> tuple[int, int, int]:
        s = bname.replace("minecraft:", "")
        for key, col in COLOR_MAP.items():
            if key in s:
                return col
        return (140, 136, 130)

    def scale_col(c: tuple[int, int, int], f: float) -> tuple[int, int, int]:
        return (max(0, min(255, int(c[0] * f))), max(0, min(255, int(c[1] * f))), max(0, min(255, int(c[2] * f))))

    IW, IH = 1280, 760
    img = Image.new("RGBA", (IW, IH), (16, 18, 26, 255))
    draw = ImageDraw.Draw(img, "RGBA")

    # Warm dusk desert sky gradient
    for y in range(IH):
        t = y / IH
        r = int(20 + 26 * (1 - t))
        g = int(18 + 22 * (1 - t))
        b = int(32 + 28 * (1 - t))
        draw.line([(0, y), (IW, y)], fill=(r, g, b, 255))

    # Isometric projection parameters (elevated 3/4 bird's-eye so arena floor & center altar are fully visible!)
    sx_step = 10.2
    sy_step = 7.4
    sh_step = 6.6
    ox = IW * 0.50
    oy = IH * 0.60

    def iso(x: float, y: float, z: float) -> tuple[float, float]:
        px = ox + (x - z) * sx_step
        py = oy + (x + z) * sy_step - y * sh_step
        return px, py

    air_set = {"minecraft:air", "minecraft:cave_air", "minecraft:void_air"}

    # Collect visible blocks sorted back-to-front by (x + z, y)
    draw_list: list[tuple[int, int, int, str]] = []
    for y in range(H_trim):
        for lz in range(L_trim):
            sz = lz + z_offset
            for x in range(W):
                if (x, sz) not in footprint:
                    continue
                bname = voxels.get((x, y, sz), "minecraft:air").split("[")[0]
                if x == 25 and y == 0 and sz == 23:
                    bname = "minecraft:crying_obsidian"
                if bname in air_set:
                    continue
                # Occlusion cull if surrounded on visible (+x, +z, +y) sides
                if (
                    voxels.get((x + 1, y, sz), "minecraft:air").split("[")[0] not in air_set
                    and voxels.get((x, y, sz + 1), "minecraft:air").split("[")[0] not in air_set
                    and voxels.get((x, y + 1, sz), "minecraft:air").split("[")[0] not in air_set
                    and "slab" not in voxels.get((x + 1, y, sz), "")
                    and "stairs" not in voxels.get((x + 1, y, sz), "")
                ):
                    continue
                draw_list.append((x, y, lz, bname))

    draw_list.sort(key=lambda t: (t[0] + t[2], t[1]))

    cx_off = W / 2.0
    cz_off = L_trim / 2.0
    for x, y, lz, bname in draw_list:
        base = block_color(bname)
        is_slab = "slab" in bname or "trapdoor" in bname or "button" in bname
        bh = 0.5 if is_slab else 1.0
        rx, rz = x - cx_off, lz - cz_off

        # Height subtle shading
        hf = 0.88 + 0.18 * (y / max(1, H_trim))
        c_top = scale_col(base, 1.08 * hf)
        c_left = scale_col(base, 0.82 * hf)
        c_right = scale_col(base, 0.64 * hf)

        p000 = iso(rx, y, rz)
        p100 = iso(rx + 1, y, rz)
        p101 = iso(rx + 1, y, rz + 1)
        p001 = iso(rx, y, rz + 1)
        p010 = iso(rx, y + bh, rz)
        p110 = iso(rx + 1, y + bh, rz)
        p111 = iso(rx + 1, y + bh, rz + 1)
        p011 = iso(rx, y + bh, rz + 1)

        draw.polygon([p010, p110, p111, p011], fill=c_top + (255,))
        draw.polygon([p011, p111, p101, p001], fill=c_left + (255,))
        draw.polygon([p110, p100, p101, p111], fill=c_right + (255,))

    # Glowing Emerald-Nuclear Beacon on center pedestal (25, 1, 18)
    acx, acy = iso(25 - cx_off + 0.5, 2.2, (23 - z_offset) - cz_off + 0.5)
    glow = Image.new("RGBA", (IW, IH), (0, 0, 0, 0))
    gdraw = ImageDraw.Draw(glow, "RGBA")
    gdraw.ellipse([acx - 42, acy - 26, acx + 42, acy + 26], fill=(74, 222, 128, 125))
    gdraw.rectangle([acx - 5, acy - 120, acx + 5, acy], fill=(74, 222, 128, 95))
    glow = glow.filter(ImageFilter.GaussianBlur(10))
    img = Image.alpha_composite(img, glow)
    draw = ImageDraw.Draw(img, "RGBA")
    # Crisp glowing emerald crystal diamond
    draw.polygon([(acx, acy - 14), (acx + 9, acy - 3), (acx, acy + 8), (acx - 9, acy - 3)], fill=(134, 239, 172, 255), outline=(240, 253, 244, 255))

    # Clean Title Banner (no tofu boxes)
    try:
        f_title = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 28)
        f_sub = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 17)
    except Exception:
        f_title = ImageFont.load_default()
        f_sub = ImageFont.load_default()

    draw.rounded_rectangle([24, 18, 920, 98], radius=12, fill=(14, 16, 24, 220), outline=(74, 222, 128, 175), width=2)
    draw.text((42, 27), "ĐẤU TRƯỜNG TREMORZILLA — ĐẤU TRƯỜNG LA MÃ CỔ ĐẠI", fill=(248, 250, 252, 255), font=f_title)
    draw.text(
        (42, 64),
        "Chuyển đổi từ arena.schem (51×23×37 • Jigsaw 2 mảnh West+East) • Bệ Triệu Hồi ngay tâm sàn đấu",
        fill=(134, 239, 172, 255),
        font=f_sub,
    )

    WIKI_IMG.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(WIKI_IMG, "PNG", optimize=True)
    ARTIFACT_IMG.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(ARTIFACT_IMG, "PNG", optimize=True)
    print(f"[OK] Rendered 3D Colosseum preview -> {WIKI_IMG} & {ARTIFACT_IMG}")


def main() -> int:
    if not SCHEM_PATH.exists():
        raise FileNotFoundError(f"Missing {SCHEM_PATH}")

    raw = SCHEM_PATH.read_bytes()
    if raw[:2] == b"\x1f\x8b":
        raw = gzip.decompress(raw)
    _, (_, root) = read_typed_nbt(raw)
    sc = root["Schematic"][1]

    W = sc["Width"][1]
    H = sc["Height"][1]
    L = sc["Length"][1]
    data_version = sc["DataVersion"][1]
    blk = sc["Blocks"][1]
    pal_inv = {v[1]: k for k, v in blk["Palette"][1].items()}
    ids = decode_varints(blk["Data"][1])

    voxels: dict[tuple[int, int, int], str] = {}
    air_set = {"minecraft:air", "minecraft:cave_air", "minecraft:void_air"}
    y_max_src = 0
    for idx, pid in enumerate(ids):
        st = pal_inv[pid]
        if st.split("[")[0] in air_set:
            continue
        y = idx // (W * L)
        rem = idx % (W * L)
        z = rem // W
        x = rem % W
        voxels[(x, y, z)] = st
        if y > y_max_src:
            y_max_src = y

    # Trim Z to 5..41 (37 blocks) and omit pure flat exterior grass_block columns
    z_min, z_max = 5, 41
    L_trim = z_max - z_min + 1  # 37
    H_trim = y_max_src + 1      # 23
    piece_h = H_trim + 1        # 24 (+1 foundation layer at y=0)

    footprint: set[tuple[int, int]] = set()
    for z in range(z_min, z_max + 1):
        for x in range(W):
            b0 = voxels.get((x, 0, z), "minecraft:air").split("[")[0]
            has_above = any((x, y, z) in voxels for y in range(1, H_trim))
            if has_above:
                footprint.add((x, z))
            elif b0 not in air_set and b0 != "minecraft:grass_block":
                footprint.add((x, z))

    # Map BlockEntities (Banners & Signs)
    be_map: dict[tuple[int, int, int], dict[str, tuple[int, Any]]] = {}
    for be in blk.get("BlockEntities", (TAG_LIST, (TAG_COMPOUND, [])))[1][1]:
        pos_arr = be["Pos"][1]
        bx, by, bz = int(pos_arr[0]), int(pos_arr[1]), int(pos_arr[2])
        be_map[(bx, by, bz)] = clean_block_entity_data(be)

    # Map Entities (Item Frames)
    entities_list: list[tuple[tuple[float, float, float], dict[str, tuple[int, Any]]]] = []
    for en in sc.get("Entities", (TAG_LIST, (TAG_COMPOUND, [])))[1][1]:
        cleaned = clean_item_frame_nbt(en)
        if cleaned is None:
            continue
        epos = en["Pos"][1][1]
        entities_list.append(((float(epos[0]), float(epos[1]), float(epos[2])), cleaned))

    # Build West (X=0..25 -> 26x24x37) & East (X=26..50 -> 25x24x37) Jigsaw Pieces
    west_nbt, west_cnt = build_structure_piece(
        piece_w=26, piece_h=piece_h, piece_l=L_trim,
        x_offset=0, z_offset=z_min, y_max_src=y_max_src,
        voxels=voxels, footprint=footprint, be_map=be_map, entities_list=entities_list,
        data_version=data_version, is_west=True,
    )
    east_nbt, east_cnt = build_structure_piece(
        piece_w=W - 26, piece_h=piece_h, piece_l=L_trim,
        x_offset=26, z_offset=z_min, y_max_src=y_max_src,
        voxels=voxels, footprint=footprint, be_map=be_map, entities_list=entities_list,
        data_version=data_version, is_west=False,
    )

    # Remove legacy single-piece arena NBT
    old_nbt = STRUCT_DIR / "tremorzilla_arena.nbt"
    if old_nbt.exists():
        old_nbt.unlink()

    west_path = STRUCT_DIR / "tremorzilla_arena_west.nbt"
    east_path = STRUCT_DIR / "tremorzilla_arena_east.nbt"
    write_nbt_gz(west_path, west_nbt)
    write_nbt_gz(east_path, east_nbt)

    # Verify read-back of both pieces
    for p in (west_path, east_path):
        _, (_, rd) = read_typed_nbt(gzip.decompress(p.read_bytes()))
        sz = rd["size"][1][1]
        nb = len(rd["blocks"][1][1])
        npal = len(rd["palette"][1][1])
        nent = len(rd["entities"][1][1])
        print(f"[VERIFIED] {p.name}: size={sz}, palette={npal}, blocks={nb}, entities={nent}, bytes={p.stat().st_size:,}")

    # Update Worldgen JSONs (size=2, max_distance_from_center=64, beard_box, start_height=-2)
    def wjson(path: Path, obj: object) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    wjson(
        DP / f"data/{NS}/worldgen/structure/tremorzilla_arena.json",
        {
            "type": "minecraft:jigsaw",
            "biomes": f"#{NS}:has_structure/tremorzilla_arena",
            "spawn_overrides": {},
            "start_pool": f"{NS}:tremorzilla_arena",
            "size": 2,
            "step": "surface_structures",
            "terrain_adaptation": "beard_box",
            "start_height": {"absolute": -2},
            "project_start_to_heightmap": "WORLD_SURFACE_WG",
            "max_distance_from_center": 64,
            "use_expansion_hack": False,
        },
    )
    wjson(
        DP / f"data/{NS}/worldgen/template_pool/tremorzilla_arena.json",
        {
            "name": f"{NS}:tremorzilla_arena",
            "fallback": "minecraft:empty",
            "elements": [
                {
                    "weight": 1,
                    "element": {
                        "location": f"{NS}:tremorzilla_arena_west",
                        "processors": "minecraft:empty",
                        "projection": "rigid",
                        "element_type": "minecraft:single_pool_element",
                    },
                }
            ],
        },
    )
    wjson(
        DP / f"data/{NS}/worldgen/template_pool/tremorzilla_arena_east.json",
        {
            "name": f"{NS}:tremorzilla_arena_east",
            "fallback": "minecraft:empty",
            "elements": [
                {
                    "weight": 1,
                    "element": {
                        "location": f"{NS}:tremorzilla_arena_east",
                        "processors": "minecraft:empty",
                        "projection": "rigid",
                        "element_type": "minecraft:single_pool_element",
                    },
                }
            ],
        },
    )
    print(f"[OK] Updated worldgen Jigsaw pools (2 pieces: West 26x24x37 + East 25x24x37 = 51x24x37, footprint={len(footprint)} cols)")

    # Render 3D isometric preview
    render_isometric_preview(W, H_trim, L_trim, z_min, voxels, footprint)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
