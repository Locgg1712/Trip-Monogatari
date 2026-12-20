"""Idle gaze curves in degrees, shared by Blockbench and the display rig."""
import math

# First glance, return glance, chin tilt, head cant, first glance timing.
GAZE = {
    "master_samurai": (7,-3,3,1,.32),
    "royal_guard": (-15,11,1,1,.22),
    "mega_knight": (9,-6,4,2,.30),
    "fair_challenger": (13,-8,-2,6,.18),
    "farseer": (-11,8,-4,4,.34),
    "magnetron": (9,-9,1,0,.19),
    "redstone_golem": (-8,6,3,0,.28),
    "mimic": (18,-14,0,2,.15),
    "witch_kaidaia": (-16,9,3,7,.18),
    "witch_malificaia": (12,-5,-3,-4,.31),
    "witch_sylvanaia": (-8,12,4,-5,.36),
    "the_immortal": (6,-8,-3,1,.36),
    "grimgar_bugbear": (-10,8,4,3,.22),
    "morbex_feared": (11,-8,2,6,.27),
    "blighted_marrow": (-7,6,3,-4,.16),
    "blazing_devil": (10,-7,3,2,.21),
    "forsaken": (-9,6,5,4,.32),
    "warped_mosco": (-12,8,2,-5,.15),
    "hullbreaker": (5,-4,0,1,.32),
    "tremorzilla": (-7,4,2,1,.34),
    "void_worm": (6,-5,0,2,.23),
    "luxtructosaurus": (6,-4,2,-1,.28),
}

def pose(name, t):
    first, second, chin, cant, at = GAZE[name]
    knots = [(0,0), (at,first), (at+.11,first*.96), (.71,second), (.79,second*.94), (1,0)]
    for (a,u),(b,v) in zip(knots,knots[1:]):
        if t <= b:
            f = (t-a)/(b-a)
            yaw = u+(v-u)*f*f*(3-2*f)
            break
    pitch = chin + 1.5*math.sin(2*math.pi*t)
    return pitch, yaw, cant*yaw/first

def quaternion(angles):
    x,y,z = map(lambda v: math.radians(v)/2, angles)
    a,b,c = map(math.cos,(x,y,z))
    i,j,k = map(math.sin,(x,y,z))
    return [i*b*c-a*j*k, a*j*c+i*b*k, a*b*k-i*j*c, a*b*c+i*j*k]

def write_gaze(write_fn):
    commands = []
    for name in GAZE:
        commands.append(f"execute if entity @s[tag=tm.bid.{name}] run return run function trip_monogatari:dp_boss/gaze/{name}")
        steps = 20 + round(40*(GAZE[name][-1]-.15))
        # Displays own their clocks. The core uses the same objective on a different entity.
        lines = ["scoreboard players add @s tm.boss_anim 1",
                 f"execute if score @s tm.boss_anim matches {steps}.. run scoreboard players set @s tm.boss_anim 0"]
        for frame in range(steps):
            q = quaternion(pose(name,frame/steps))
            value = ",".join(f"{v:.6f}f" for v in q)
            lines.append(f"execute if score @s tm.boss_anim matches {frame} run data modify entity @s transformation.left_rotation set value [{value}]")
        write_fn("gaze/"+name,lines)
    write_fn("gaze/idle",commands)

def build_models():
    """Use the V1 texture variants. Replace only the idle head rotation track."""
    import json, re, uuid
    from pathlib import Path
    root = Path(__file__).resolve().parents[1]/"boss_studio"
    dest = root/"gaze"
    dest.mkdir(exist_ok=True)
    for name in GAZE:
        source = root/"models"/(name+".bbmodel")
        m = json.loads(source.read_bytes())
        idle = next(a for a in m["animations"] if a["name"]=="idle")
        bone = next(g for g in idle["animators"].values()
                    if re.search("head|helmet|eye_central",g["name"]))
        keep = [k for k in bone["keyframes"] if k["channel"]!="rotation"]
        frames = round(idle["length"]*5)
        for i in range(frames+1):
            xyz = pose(name,i/frames)
            keep.append(dict(channel="rotation",time=round(idle["length"]*i/frames,5),
                interpolation="linear",color=-1,
                uuid=str(uuid.uuid5(uuid.NAMESPACE_URL,f"trip/{name}/idle/gaze/{i}")),
                data_points=[{k:str(round(v,4)) for k,v in zip("xyz",xyz)}]))
        bone["keyframes"] = sorted(keep,key=lambda k:k["time"])
        (dest/source.name).write_text(json.dumps(m,ensure_ascii=False),encoding="utf8")

if __name__=="__main__":
    build_models()
