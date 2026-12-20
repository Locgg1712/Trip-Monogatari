"""Local Blockbench rest-pose proofs. Requires Pillow and numpy."""
import base64, io, json, re
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

OUT=Path("boss_studio")
OUT.mkdir(exist_ok=True)

def decode(t):
    return Image.open(io.BytesIO(base64.b64decode(t["source"].split(",")[-1]))).convert("RGBA")

def rotate(points, angles):
    for i,a in enumerate(np.radians(angles)):
        j,k=(i+1)%3,(i+2)%3
        c,s=np.cos(a),np.sin(a)
        points[:,[j,k]]=points[:,[j,k]]@np.array([[c,s],[-s,c]])
    return points

def render(m,tex,size=320,yaw=-25,framing=None):
    polys=[]
    for e in m["elements"]:
        if "faces" not in e or not e.get("visibility",True): continue
        lo,hi=np.array(e["from"]),np.array(e["to"])
        pts=np.array([np.where([i&1,i&2,i&4],hi,lo) for i in range(8)],float)
        o=e.get("origin",[0]*3)
        pts=rotate(pts-o,e.get("rotation",[0]*3))+o
        if "pose_matrix" in e:
            matrix=e["pose_matrix"]
            pts=pts@matrix[:3,:3].T+matrix[:3,3]
        pts=rotate(rotate(pts,[0,yaw,0]),[10,0,0])
        pts[:,1]*=-1
        for face,ids in zip(("north","east","south","west","up","down"),((2,3,0),(3,7,1),(7,6,5),(6,2,4),(6,7,2),(0,1,4))):
            f=e["faces"].get(face)
            if not f or f.get("texture") is None: continue
            a,b,c=pts[list(ids)]
            n=np.cross(b-a,c-a)
            if n[2]<1e-6: continue
            shade=.64+.42*max(0,n@np.array([.42,.55,.72])/np.linalg.norm(n))
            polys.append((np.array([a,b,c,b+c-a]),f["uv"],shade))
    allp=np.vstack([p for p,u,s in polys])
    if framing is not None:
        allp=framing
    center=(allp.max(0)+allp.min(0))/2
    scale=size*.92/np.ptp(allp,axis=0)[:2].max()
    canvas=np.full((size,size,3),[21,26,39],np.uint8)
    z=np.full((size,size),np.inf)
    tex=np.array(tex)
    for p,uv,shade in polys:
        p=(p-center)*scale+size/2
        x,y=p[:,:2].min(0).astype(int)
        X,Y=np.ceil(p[:,:2].max(0)).astype(int)
        j,i=np.mgrid[y:Y,x:X]
        a,b,c=p[:3]
        u,v=np.linalg.inv(np.stack([b-a,c-a],1)[:2])@np.array([i.ravel()+.5-a[0],j.ravel()+.5-a[1]])
        d=a[2]+u*(b-a)[2]+v*(c-a)[2]
        mask=(u>=0)&(v>=0)&(u<1)&(v<1)&(d<z[j,i].ravel())
        r,t,l,h=uv
        col=tex[(t+v[mask]*(h-t)).astype(int)%len(tex),(r+u[mask]*(l-r)).astype(int)%tex.shape[1]]
        ok=col[:,3]>90
        idx=j.ravel()[mask][ok],i.ravel()[mask][ok]
        canvas[idx]=np.minimum(255,col[ok,:3]*shade)
        z[idx]=d[mask][ok]
    return Image.fromarray(canvas)

# Shadow lacquer, signature inlay, textile or armour bearing the crest.
ART = {
    "blazing_devil": ("31122c","ff9732","pauldron", "flame"),
    "blighted_marrow": ("352745","c388ff","pelvis_rag", "bone"),
    "fair_challenger": ("261744","ffb652","coat_tail|mantle", "gem"),
    "farseer": ("15183d","dbb4ff","banner|cloak", "eye"),
    "forsaken": ("26203f","d691ff","tabard", "bone"),
    "grimgar_bugbear": ("291831","caa0ff","loincloth", "fang"),
    "hullbreaker": ("072339","56f4eb","torso", "gill"),
    "luxtructosaurus": ("311729","ff8225","torso", "flame"),
    "magnetron": ("10233c","78cfff","pauldron|reactor_box", "bolt"),
    "master_samurai": ("101c39","ffcc71","cape_mid|pectoral", "sun"),
    "mega_knight": ("201935","ffc45b","cape_mid|pauldron", "crown"),
    "mimic": ("341928","ffc469","base_wall", "eye"),
    "morbex_feared": ("172831","c4ff44","tabard", "bone"),
    "redstone_golem": ("22223b","ff593d","hammer_head|back_plate", "bolt"),
    "royal_guard": ("0c2446","ffe09c","cape_mid|shield", "crown"),
    "the_immortal": ("251634","bc92ff","robe_", "eye"),
    "tremorzilla": ("0b233d","47dfff","carapace|chest_core", "gill"),
    "void_worm": ("201139","b978ff","segment_.*core|forehead_plate", "gem"),
    "warped_mosco": ("102635","63ebde","seg.*plate|carapace", "fang"),
    "witch_kaidaia": ("241638","ffaf52","skirt|cloak", "eye"),
    "witch_malificaia": ("390e2c","ffbd95","skirt|cloak", "heart"),
    "witch_sylvanaia": ("1e1a33","c49cff","skirt|cloak", "bone"),
}
# Seven rows of seven pixels, from top to bottom.
GLYPH = dict(flame=[8,12,22,55,107,54,28],bone=[62,65,107,65,54,42,42],
    gem=[8,20,42,85,42,20,8],eye=[8,0,62,73,62,0,8],fang=[65,99,54,20,20,8,8],
    gill=[0,34,17,17,34,68,0],bolt=[12,24,48,126,12,24,48],
    sun=[8,42,28,119,28,42,8],crown=[8,73,107,93,65,62,0],heart=[0,54,73,65,34,20,8])

def paint(m,name):
    shadow,accent,pattern,symbol=ART[name]
    rgb=lambda h:np.array(list(bytes.fromhex(h)),float)
    src=np.array(decode(m["textures"][0]))
    glow=np.array(decode(m["textures"][1]))[:,:,3]>0
    base=src[:,:,:3].astype(float)
    value=base.max(2,keepdims=True)/255
    color=base*(.76+.32*value)+rgb(shadow)*(.62*(1-value)**2)
    gold=(base[:,:,0]>145)&(base[:,:,1]>85)&(base[:,:,2]<base[:,:,1]*.65)
    color[gold]=color[gold]*[.94,.83,.88]+[5,2,9]
    seen=set()
    for e in m["elements"]:
        n=e["name"].lower()
        for side,f in e.get("faces",{}).items():
            if f.get("texture") not in (0,"0"): continue
            x,y,u,v=map(round,f["uv"])
            x,u=sorted((x,u)); y,v=sorted((y,v))
            if (x,y,u,v) in seen: continue
            seen.add((x,y,u,v))
            a=color[y:v,x:u]
            h,w=a.shape[:2]
            if min(h,w)<3: continue
            j,i=np.mgrid[:h,:w]
            edge=np.minimum(i,w-1-i)
            if name in ("blighted_marrow","forsaken","morbex_feared","the_immortal"):
                ivory=(a.min(2)>76)&(a.max(2)-a.min(2)<72)
                a[ivory]*=[.93,.91,1.04]
                if re.search("rib_|spine|dorsal|carapace",n):
                    a[-1]=a[-1]*.54+rgb(accent)*.43
            if name in ("tremorzilla","void_worm","hullbreaker","warped_mosco","luxtructosaurus"):
                if re.search("dorsal|spike|ridge|fin|lat_.*plate|shoulder|scale|tail_seg|seg.*plate",n):
                    a[:1]=a[:1]*.44+rgb(accent)*.67
                    a[1:2]=a[1:2]*.72+rgb(accent)*.22
                    a[-1]*=.68
            if name.startswith("witch_") and re.search("hat|brim|sleeve|cuff",n):
                a[-1]=a[-1]*.58+rgb(accent)*.42
            if name=="mimic" and re.search("wall|lid|wood",n):
                a*=[1.17,.95,.85]
            if re.search("plate|armor|chest|pauldron|shell|helmet|guard|gauntlet|carapace|chassis|kabuto|boot|vambrace",n):
                steel=a.max(2)<140
                if name=="master_samurai" and re.search("pauldron|vambrace|kabuto|pectoral",n):
                    a[steel]=a[steel]*.53+[83,2,11]
                a[0]=a[0]*1.09+[14,12,13]
                a[-1]*=.68
                a[(edge==0)&(j>0)]*=.84
                if w>=8 and h>=6:
                    a[(edge==1)&((j==1)|(j==h-2))]=rgb(accent)*.76
            if re.search("cape|skirt|tabard|banner|cloak|robe|loincloth|rag_|coat_tail",n):
                a*=np.where((edge%5==1)[:,:,None],.77,1.)
                if w>=9: a[edge==1]=a[edge==1]*.53+rgb(accent)*.4
            if not re.search(pattern,n) or min(w,h)<9 or side in ("up","down"): continue
            if symbol!="gill" and side not in ("north","south") and "hammer" not in n: continue
            scale=max(1,min(w-2,h-2)//7)
            for row,bits in enumerate(GLYPH[symbol]):
                for col in range(7):
                    if bits & (64>>col):
                        r=(h-scale*7)//2+row*scale
                        c=(w-scale*7)//2+col*scale
                        patch=a[r:r+scale,c:c+scale]
                        patch[:]=patch*.25+rgb(accent)*(.79-row*.045)
    mask=(~glow)&(src[:,:,3]>0)
    reserved=len(np.unique(base[glow],axis=0))
    pixels=Image.fromarray(np.clip(color[mask],0,255).astype("uint8")[None,:,:])
    palette=pixels.quantize(colors=max(12,38-reserved),method=Image.Quantize.MAXCOVERAGE)
    src[mask,:3]=np.asarray(palette.convert("RGB"))[0]
    return Image.fromarray(src)

def build():
    folder=OUT/"models"
    folder.mkdir(exist_ok=True)
    for page in range(3):
        names=list(ART)[page*8:page*8+8]
        sheet=Image.new("RGB",(1280,350*((len(names)+1)//2)),(14,17,27))
        draw=ImageDraw.Draw(sheet)
        for i,name in enumerate(names):
            m=json.loads((Path("models/bosses")/(name+".bbmodel")).read_bytes())
            old=decode(m["textures"][0])
            new=paint(m,name)
            buf=io.BytesIO()
            new.save(buf,"PNG")
            t=m["textures"][0]
            original=t["source"]
            t["source"]="data:image/png;base64,"+base64.b64encode(buf.getvalue()).decode()
            path=folder/(name+".bbmodel")
            path.write_text(json.dumps(m,ensure_ascii=False),encoding="utf8")
            check=json.loads(path.read_bytes())
            assert np.array_equal(decode(check["textures"][0]),new)
            check["textures"][0]["source"]=original
            assert check==json.loads((Path("models/bosses")/(name+".bbmodel")).read_bytes())
            assert np.array_equal(np.array(old)[:,:,3],np.array(new)[:,:,3]) and old.tobytes()!=new.tobytes()
            x,y=i%2*640,i//2*350
            draw.text((x+12,y+6),name.replace("_"," ").title()+"   /   Original",fill="#b5bdd1",font_size=16)
            draw.text((x+332,y+6),"Remaster",fill="#ffd18b",font_size=16)
            sheet.paste(render(m,old),(x,y+28))
            sheet.paste(render(m,new),(x+320,y+28))
        sheet.save(OUT/f"compare_{page+1}.png")

if __name__=="__main__":
    build()
