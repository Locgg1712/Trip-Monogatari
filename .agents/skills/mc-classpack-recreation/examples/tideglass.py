"""Original calibration item. Run from a skill folder with python examples/tideglass.py OUT."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from bbgen import Atlas, Model

# Four pixels per unit on large faces. A different UV strategy is appropriate for vanilla mobs.
PALETTE={
    "brass": ("321c36","78394a","b86639","f5af4e","ffe19a","fffbcc"),
    "ink":   ("0a0b23","13142d","1d2044","30366a","56639b","b9d5e8"),
    "aqua":  ("071b37","0c3954","0c6879","169599","46d8c3","caffee"),
    "glass": ("0a2450","0c6083","00acaf","20e9ce","81fff0","effff8"),
    "edge":  ("19335b","22618d","3896b1","6ad9ce","a4f3dd","ebfff3"),
}
def build(folder):
    m=Model("tideglass",256,256)
    atlas=Atlas(256,256)
    root=m.group("root",pivot=(8,-4,8))
    x=y=row=0
    def tile(w,h,mat,style):
        nonlocal x,y,row
        if x+w>256:
            x=0
            y+=row+1
            row=0
        if y+h>256:
            raise ValueError("UV overflow")
        colors=[tuple(bytes.fromhex(v))+(255,) for v in PALETTE[mat]]
        for j in range(h):
            for i in range(w):
                d=min(i,w-i-1)
                tone=3 if i<w*.5 else 2
                if style=="blade":
                    tone=4 if i<w/2 else 3
                    if d==0: tone=5
                    elif d==1: tone=4
                    elif d>=3: tone=2 if i<w/2 else 1
                    if (j+i//2)%43 in (4,5,6,10): tone=min(5,tone+1)
                elif style=="grip":
                    tone=1 if (j+i//2)%7<2 else 3 if (j+i//2)%7==2 else 2
                    if i==1: tone+=1
                elif style=="rune":
                    tone=4 if d>=1 and ((j+i)%23 in (2,3) or j%33<4) else 2
                    if d==0: tone=1
                elif style=="gem":
                    tone=5 if i+j < w*.65 else 4 if i<j else 3
                    if d==0 or j in (0,h-1): tone=1
                else:
                    if min(i,j)==0: tone=5
                    elif min(i,j)==1: tone=4
                    elif d==0 or j==h-1: tone=1
                    elif i+j<w*.75: tone=4
                atlas.img.putpixel((x+i,y+j), colors[tone])
        uv=[x,y,x+w,y+h]
        x+=w+1
        row=max(row,h)
        return uv

    def part(name,cx,cy,w,h,d,mat,angle=0,style="",z=0,lum=0):
        a=[8+cx-w/2,cy-h/2,8+z-d/2]
        b=[8+cx+w/2,cy+h/2,8+z+d/2]
        W,H,D=[max(1,round(4*v)) for v in (w,h,d)]
        front=tile(W,H,mat,style)
        side=tile(D,H,mat,"")
        cap=tile(W,D,mat,"")
        uv=dict(north=front,south=front,east=side,west=side,up=cap,down=cap)
        m.cube(root,name,a,b,uv,rotation=(0,0,angle))
        if lum:
            m.elements[-1]["light_emission"]=lum

    part("cutting_edge",0,15,4.25,25.5,.5,"edge",style="blade")
    part("tip",0,27.70,3,3,.45,"edge",45)
    part("blade",0,14.75,3,25.5,.75,"aqua",style="blade")
    part("crest",0,27.48,2,2,.7,"aqua",45)
    part("fuller",0,14,1.5,25,1,"ink")
    part("inlay",0,14,.75,24,1.25,"glass",style="rune",lum=9)
    part("tip_jewel",0,26.35,1,1,1.5,"brass",45)
    for i,y0 in enumerate((7.5, 13.5, 20.5)):
        part("diamond_"+str(i),0,y0,1.75,1.75,1.35,"ink",45)
        part("gem_"+str(i),0,y0,1.25,1.25,1.50,"glass",45,"gem",lum=10)
    part("grip",0,-4.75,1.75,8.5,1.75,"ink",style="grip")
    for i in range(3):
        part("band_"+str(i),0,-7.75+2.75*i,2,.5,2,"brass")
    part("heel",0,-9.15,2.5,1.5,2.5,"brass")
    part("pommel",0,-10.4,2.25,2.25,2.25,"ink",45)
    part("pommel_inlay",0,-10.4,1.25,1.25,2.5,"glass",45,"gem",lum=9)
    part("collar",0,-.75,2.75,1.5,2.75,"brass")
    part("bridge",0,.6,8,1.5,2,"ink")
    for sign,suffix in ((-1,"_l"),(1,"_r")):
        part("guard"+suffix,sign*4.2,1.6,5,1.5,1.875,"brass",sign*22.5)
        part("prong"+suffix,sign*6.6,3.55,1,3.5,1.375,"brass",-sign*22.5)
        part("fin"+suffix,sign*4.7,3,1,3,1,"aqua",-sign*22.5)
        part("spur"+suffix,sign*3.25,-.05,3,.75,1.5,"brass",-sign*22.5)
        part("socket"+suffix,sign*1.85,3.5,1.25,5.5,1.75,"brass",-sign*22.5)
        part("hook"+suffix,sign*2.75,6.8,.75,3.25,1,"aqua")
        part("stud"+suffix,sign*4.4,1.7,1.25,1.25,2.25,"ink",45)
        part("pearl"+suffix,sign*4.4,1.7,.75,.75,2.5,"glass",45,"gem",lum=10)
    part("setting",0,1.35,4,4,3,"brass",45)
    part("recess",0,1.35,3,3,3.25,"ink",45)
    part("heart",0,1.35,2,2,3.5,"glass",45,"gem",lum=13)
    import json
    import math
    folder.mkdir(exist_ok=True,parents=True)
    model=m.to_dict(atlas)
    # A smaller first-person pose for a tall blade. Tune with in-game views before use.
    model["display"]={}
    for hand,sign in (("right",1),("left",-1)):
        yaw,roll=math.radians(-64*sign),math.radians(26*sign)
        sy=.425
        distance=sy*(8+4.75)
        model["display"]["firstperson_"+hand+"hand"]={
            "rotation":[0,-64*sign,26*sign],
            "translation":[round(-distance*math.sin(roll)*math.cos(yaw)-1.25*sign,4),
                           round(distance*math.cos(roll),4),round(distance*math.sin(roll)*math.sin(yaw),4)],
            "scale":[sy]*3}
    (folder/"tideglass.bbmodel").write_text(json.dumps(model,indent=1),encoding="utf-8")
    atlas.save(folder/"tideglass.png")

if __name__=="__main__":
    build(Path(sys.argv[1]))
