"""Shogun V3. Retain the skeleton and combat clips, rebuild the armour atlas."""
from pathlib import Path
import json,io,base64,uuid
from PIL import Image
from math import sin,pi

root=Path(__file__).resolve().parents[1]
out=root/'boss_studio'/'shogun_v3'
out.mkdir(parents=True,exist_ok=True)
m=json.loads((root/'models/bosses/master_samurai.bbmodel').read_bytes())
E=m['elements']
G={g['name']:g for g in m['groups']}
def shift(p,x,z):
    p[0]+=x
    p[2]+=z
for side,x,z in [('right',1.5,-2),('left',-1.5,2)]:
    for key in ('leg','shin','boot'):
        shift(G[key+'_'+side]['origin'],x,z)
    for e in E[51:61]:
        if e['name'].endswith(side):
            for key in ('from','to','origin'): shift(e[key],x,z)

def reshape(i,lo,hi,angle=0):
    e=E[i]
    e.update({'from':lo,'to':hi,'rotation':[0,0,angle],
              'origin':[(a+b)/2 for a,b in zip(lo,hi)]})
def reparent(i,target):
    def visit(nodes):
        for g in nodes:
            if isinstance(g,dict):
                ch=g['children']
                if E[i]['uuid'] in ch: ch.remove(E[i]['uuid'])
                if g['uuid']==G[target]['uuid']: ch.append(E[i]['uuid'])
                visit(ch)
    visit(m['outliner'])
# Use the ring's four decorative tabs for a raised mask and a windblown scarf.
for i,name,group in [(78,'menpo_jaw','face_mask'),(79,'menpo_nose','face_mask'),
                     (80,'scarf_knot','torso'),(81,'scarf_tail','torso')]:
    E[i]['name']=name
    reparent(i,group)
reshape(78,[-3.5,52,-7.5],[3.5,56,-6])
reshape(79,[-1,55,-8],[1,57,-6])
reshape(80,[-7,49,-7],[7,52,6])
reshape(81,[-21,52,4],[-5,55,6],-15)
reshape(5,[-7,59,-8.75],[7,61,-4])
reshape(9,[-2,61,-9],[2,65,-7],45)
for sign,start in [(1,10),(-1,13)]:
    for j,(x,y,w,h,r) in enumerate([(4.5,62,7,2,22.5),(8.3,65,2,6,-22.5),(9.5,69.5,1,5,0)]):
        reshape(start+j,[sign*x-w/2,y-h/2,-8.5],[sign*x+w/2,y+h/2,-6.5],sign*r)
for i in range(24,32):
    e=E[i]
    e['rotation'][2]=22.5 if i%2 else -22.5
    e['from'][2]=-6
    if i%2==0: e['to'][0]+=1
    else: e['from'][0]-=1
for i in [46,47]:
    E[i]['from'][1]=15
    E[i]['from'][2]=-8.5
    E[i]['to'][2]=-6
    E[i]['rotation'][0]=0
for i in (43,44):
    shift(E[i]['from'],0,-2)
    shift(E[i]['to'],0,-2)
    shift(E[i]['origin'],0,-2)
for e in E[64:70]: e['rotation']=[-18,-51,0]
E[68]['from'][1]=25.5
E[69]['from'][1]=26.5
E[69]['from'][2]=-35.5
# The upper and lower sacrificial blades reach farther than the middle pair.
for e in E[84::3]:
    if e['rotation'][2]:
        if e['from'][0]>0: e['to'][0]+=3
        else: e['from'][0]-=3
    e['from'][1]-=.5
    e['to'][1]+=.5
palette=dict(zip('0123456789abcdefghi',[
'101021','1c2036','303653','525a78','753645','57142c','952037','cb3040',
'f75b47','743e2b','ae6330','e59842','ffd479','fff2bb','ff243d','ff9c71',
'eee3cb','afb3c4','ffffff']))
atlas=Image.new('RGBA',(256,256))
light=Image.new('RGBA',atlas.size)
tiles=[]
for idx,e in enumerate(E):
    dx,dy,dz=[max(1,round(b-a)) for a,b in zip(e['from'],e['to'])]
    for side,f in e['faces'].items():
        w,h=(dx,dz) if side in ('up','down') else (dz,dy) if side in ('east','west') else (dx,dy)
        tiles.append((h,w,idx,side))
def pixel(i,side,x,y,w,h):
    d=min(x,w-1-x)
    edge=min(d,y,h-1-y)
    front=side=='north'
    n=E[i]['name']
    if i==1 and front:
        return ['11111','00000','0eife','00efe','21100','65565','50000','10000'][y][d]
    if i==78 and front:
        return ['7665667','0d000d0','560a065','1556551'][y][x]
    if i==79: return '87' [y%2]
    if i==80 or i==81: return '876'[y%3] if d else '5'
    if i==9: return 'c' if not edge else 'e'
    if 10<=i<=15: return ('d' if y==0 else 'b' if d==0 else 'c')
    if i==5: return '1' if y==0 else 'b'
    if i in (2,3,6,7,8):
        if y==h-1:return 'a'
        if d==1:return '7' if y%2 else '6'
        return '2' if y==0 else '1'
    if i==18 and front:
        return ['abbbbbba','b100000a','a1100bcc','9100bc66','9100c6ee','9100bc66','a1100bcc','b100000a','9aaaaaaa'][y][d]
    if i in (16,17,18,46,47,48,49,50):
        if y==h-1:return 'a'
        if d==0:return '1'
        if d==1:return 'c' if y%4==1 else '6'
        return '3201'[y%4]
    if 24<=i<=31:
        if y==0:return 'b' if i<26 else '8'
        if y==h-1:return '0'
        return 'c' if d==1 else '6'
    if i in (41,42,43,44,45):
        if i==42:return 'b' if not edge else '7'
        return 'b' if y==h-1 else '756'[(x+y)%3]
    if 51<=i<=54:
        if d==0:return '2'
        if d==1:return 'a' if y%3 else 'c'
        return '120'[y%3]
    if i in (55,56,36,37,38,39,57,58):
        if y==0:return 'b'
        if d==1 and y==1:return 'c'
        return '2130'[y%4]
    if 61<=i<=63:
        if d<2:return 'a' if d else '5'
        if side=='south' and i==62:
            r=(x-11.5)**2+(y-6.5)**2
            if 22<r<36:return 'c'
            if r<12:return '8'
        if i==63 and h-y<=1+d%3:return '1'
        return '565667'[(d+i)%6]
    if 70<=i<78:return 'c' if x==0 else '9'
    if n.endswith('_blade') or i in (68,69):
        if i>=82:
            tip_right=(E[i]['from'][0]>0) == (side=='south')
            dist=w-1-x if tip_right else x
            if side in ('north','south'):
                if y==0 and dist<4 or y==2 and dist<2:return None
                if dist<3:return 'i'
                if dist>w-4:return 'b'
            if side in ('up','down') and d<2:return None
            if side in ('east','west') and y!=1:return None
            return '5ef'[min(2,y)]
        return '1eidh'[min(3,y)] if h>1 else 'd'
    if 'hilt' in n:return '5' if (x+y)%2 else '1'
    if i in (4,22,23,64,66,67) or n.endswith('_guard'):return 'c' if not edge else '9'
    return '2' if y==0 else '0' if not edge else '1'
u=v=row=0
for h,w,i,s in sorted(tiles,reverse=True):
    if u+w>256:u=0;v+=row+1;row=0
    assert v+h<=256
    E[i]['faces'][s]['uv']=[u,v,u+w,v+h]
    for y in range(h):
        for x in range(w):
            k=pixel(i,s,x,y,w,h)
            if k is None:continue
            color='#'+palette[k]
            atlas.putpixel((u+x,v+y),tuple(bytes.fromhex(color[1:]))+(255,))
            if k in 'efi':light.putpixel((u+x,v+y),atlas.getpixel((u+x,v+y)))
    row=max(row,h)
    u+=w+1
for t,im,name in zip(m['textures'],[atlas,light],['muramasa.png','muramasa_e.png']):
    im.save(out/name)
    t.update(name=name,source='data:image/png;base64,'+base64.b64encode((out/name).read_bytes()).decode())
idle=next(a for a in m['animations'] if a['name']=='idle')
for name,poses in {
 'head':[(4,-5,-2),(3,-5,-1),(1,5,0),(2,6,0),(4,-5,-2)],
 'torso':[(3,7,1),(2,7,1),(1,6,0),(2,6,0),(3,7,1)],
 'arm_right':[(5,-5,8),(3,-5,8),(4,-6,9),(6,-6,8),(5,-5,8)],
 'forearm_right':[(7,0,0),(10,0,0),(9,0,0),(7,0,0),(7,0,0)],
 'arm_left':[(-6,2,-9),(-7,2,-10),(-5,2,-9),(-5,2,-9),(-6,2,-9)]
}.items():
    bone=idle['animators'].setdefault(G[name]['uuid'],dict(name=name,type='bone',keyframes=[]))
    bone['keyframes']=[k for k in bone['keyframes'] if k['channel']!='rotation']
    for j,p in enumerate(poses):
        bone['keyframes'].append(dict(channel='rotation',time=round(j*.8,2),color=-1,
          uuid=str(uuid.uuid5(uuid.NAMESPACE_URL,'shogun/v3/'+name+str(j))),
          data_points=[dict(zip('xyz',map(str,p)))],interpolation='linear'))
def storm(clip):
    # The halo is a fixed backplate. Only the six independent sword pivots move.
    tracks=clip['animators']
    tracks.clear()
    zero=(0,0,0)
    def track(name,points,channel='rotation'):
        bone=tracks.setdefault(G[name]['uuid'],dict(name=name,type='bone',keyframes=[]))
        for t,xyz in points:
            uid=uuid.uuid5(uuid.NAMESPACE_URL,f"shogun/{clip['name']}/{name}/{channel}/{t}")
            bone['keyframes'].append(dict(channel=channel,time=round(t,3),color=-1,
                uuid=str(uid),data_points=[dict(zip('xyz',map(str,xyz)))],interpolation='linear'))
    times=[0,.45,1.12,1.32,1.48,1.76,2.04,2.4]
    def body(name,*poses):
        assert len(poses)==len(times)-2
        track(name,zip(times,[zero,*poses,zero]))
    body('torso',(5,12,0),(8,19,2),(6,21,2),(-6,-18,-3),(-5,-21,-2),(1,-9,0))
    body('head',(-3,-9,0),(-4,-16,0),(-4,-17,0),(4,13,1),(4,15,0),(0,7,0))
    body('arm_right',(12,-12,10),(26,-28,24),(30,-32,28),(59,22,10),(48,31,6),(22,14,5))
    body('arm_left',(18,6,-10),(32,20,-20),(35,22,-24),(10,-8,-38),(6,-9,-28),(4,-3,-10))
    for j,name in enumerate(('cape','cape_mid','cape_lower')):
        track(name,[(0,(-3-j,0,0)),(.65,(-12,0,0)),(1.32,(-16,0,0)),
                    (1.5+.08*j,(-38+7*j,0,0)),(2.02,(-17,0,0)),(2.4,(-3-j,0,0))])
    for i in range(6):
        row=i%3
        sign=1 if i<3 else -1
        name=f'sword_{i+1:02}'
        fire=1.4+row*.13
        def offset(x,y,z):return (sign*x,y,z)
        ready=offset(14,6-row*4,-10)
        aim=(90*(row-1),sign*(55 if row!=1 else 90),0)
        track(name,[(0,zero),(.3+row*.09,offset(9,4-row*3,2)),
                    (.95+row*.09,ready),(fire-.08,offset(14,6-row*4,-6)),
                    (fire,ready),(fire+.17,offset(14,4-row*3,-48)),
                    (fire+.29,offset(10,1-row*2,-68)),
                    (fire+.45,offset(21,7-row*6,-30)),
                    (fire+.58,offset(12,4-row*4,0)),(2.4,zero)],'position')
        track(name,[(0,zero),(.3+row*.09,zero),(.95+row*.09,aim),
                    (fire+.29,aim),(fire+.45,(45*(row-1),sign*36,0)),
                    (fire+.58,zero),(2.4,zero)])

for clip in m['animations']:
    if clip['name'] in ('blade_storm','skill_2'):
        storm(clip)
m['name']='Shogun - Muramasa V3.1'
(out/'shogun_muramasa_v3_1.bbmodel').write_text(json.dumps(m,ensure_ascii=False),encoding='utf8')
