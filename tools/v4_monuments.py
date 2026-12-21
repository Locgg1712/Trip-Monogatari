"""Landmarks beyond the combat discs. Coordinates relative to the floor centre."""

from math import hypot


def shogun(b):
    # Raised black tiled eaves with gold end caps, double vermilion lintel.
    for x in range(-13, 14):
        a = abs(x)
        for z in range(19, 23):
            b[x, 0, z] = "polished_basalt" if a in (3, 10) else "cherry_planks"
            if a <= 2:
                b[x, 0, z] = "dark_oak_planks"
        if a <= 10:
            b[x, 9, 20] = "red_terracotta"
        for z in range(19, 22):
            y = 12 + (a >= 9) + (a >= 12)
            b[x, y-1, z] = "red_concrete" if a < 13 else "gold_block"
            b[x, y, z] = "polished_blackstone_bricks"
            if z == 20:
                b[x, y+1, z] = "deepslate_tiles"
    for y in range(9, 12):
        for x in (-1, 0, 1):
            b[x,y,21] = "ochre_froglight" if x == 0 and y == 10 else "gold_block" if y != 10 else "black_concrete"
    for sign in (-1,1):
        for u in (6,7):
            for z in (20,21):
                for y in range(1,12):
                    b[u*sign,y,z] = "polished_blackstone" if y <= 2 else "gold_block" if y in (3,10) else "red_concrete"
        for x in (4,9):
            b[sign*x,8,20] = "dark_oak_log"
            b[sign*x,7,20] = "ochre_froglight"
            b[sign*x,6,20] = "red_terracotta"
        # Offset plaster screens and a pair of wind-shaped flowering trees.
        for i in range(11):
            z = (4 if sign == 1 else -14) + i
            for y in range(1,6):
                b[sign*20,y,z] = "dark_oak_log" if i%5==0 else "calcite" if y in (2,3) else "dark_oak_planks"
            for x in range(19,22):
                b[sign*x,5+(x==20),z] = "deepslate_tiles"
        for i in range(9):
            b[sign*(15-min(i//3,2)),i+1,-16] = "cherry_log"
            if i in (3,6):
                b[sign*(16-i//3),i+1,-16] = "cherry_log"
        for dx,dz,h,r in [(0,0,10,4),(4,1,8,3),(-3,-2,9,3)]:
            for x in range(-r,r+1):
                for z in range(-r,r+1):
                    for y in (-1,0,1):
                        if x*x+z*z+6*y*y <= r*r+1:
                            b[sign*(13+dx+x),h+y,-16+dz+z]="cherry_leaves"
        for x in range(6,17):
            for z in range(-21,-15):
                if hypot(x,z)>18 and x+abs(z)<=38:
                    b[x*sign,0,z]="smooth_quartz" if (x+z)%3 else "diorite"
                    b[x*sign,1,z]="air"
                    b[x*sign,2,z]="air"
        for x,z,h in [(8,-19,2),(9,-19,1),(12,-20,3),(13,-19,1)]:
            for y in range(1,h+1):
                b[x*sign,y,z]="andesite"
    return b


def colosseum():
    """Global coordinates after the two halves have been widened."""
    b = {}
    # Open the axial vault. Preserve the torch bays at z=19 and 27.
    for x in range(10):
        for u in range(-3,4):
            z = 23+u
            b[x,1,z] = "smooth_sandstone" if abs(u)<3 else "polished_blackstone"
            for y in range(2,14-abs(u)//2):
                b[x,y,z] = "air"
    for u in range(-12,13):
        z=23+u
        a=abs(u)
        crown = 14 if a<=2 else 13 if a==3 else 12 if a==4 else 10-abs(a-8)
        for x in (1,2,3):
            for y in range(2,19):
                if a in (5,6,10,11,12):
                    tile = "quartz_pillar" if y not in (2,3,12,15,16,18) else "chiseled_sandstone"
                elif y < crown:
                    if a>6 and x>1:
                        b[x,y,z]="air"
                    continue
                else:
                    tile = "smooth_sandstone" if y>crown else "gold_block" if a in (0,8) else "quartz_bricks"
                b[x,y,z]=tile
            for y in range(19,21+(a<=6)+(a<=3)):
                b[x,y,z]="cut_sandstone" if y!=20 else "polished_blackstone"
        if a in (5,6,10,11):
            for y in range(1,17):
                b[0,y,z]="red_concrete" if 6<=y<=14 else "gold_block" if y in (5,15) else "sandstone"
        if a<=3:
            for y in range(15,21):
                b[0,y,z]="gold_block" if abs(y-17)+a==2 else "red_terracotta"
            b[0,17,23]="glowstone"
    # A fallen section rises one block per tread to an eastern lookout.
    for x in range(41,51):
        for z in range(20,27):
            h=1+min(7,x-41)
            if abs(z-23)==3:
                h+=(x+z)%3
            for y in range(1,24):
                b[x,y,z]="air" if y>h else ("cracked_stone_bricks" if (x+z+y)%7==0 else "sandstone")
    # Side gallery runs under the broken stand, opening south of the ramp.
    for x in range(39,51):
        for z in range(29,32):
            b[x,1,z]="cut_sandstone"
            for y in range(2,7):
                b[x,y,z]="air"
            b[x,7,z]="glowstone" if z==30 and x%4==0 else "sandstone"
    for x in (40,44,48):
        for z in (28,32):
            for y in range(1,8):
                b[x,y,z]="quartz_pillar"
    return b


def farseer(b):
    # Recessed circular lens behind an almond-shaped iris. A clear underpass
    # runs through the instrument at the north edge of the battlefield.
    light = "pearlescent_froglight"
    for (x,y,z) in list(b):
        if y in (1,2) and hypot(x,z)>18:
            edge=max(abs(x),abs(z))==22 or abs(x)+abs(z)==38
            b[x,y,z]="end_stone_bricks" if edge and min(abs(x),abs(z))>2 else "air"
    for s in (-1,1):
        for x in range(3,16):
            for z in (-22,-21,-20,-19):
                h=min(4,1+(x-3)//2,(16-x))
                for y in range(1,h+1):
                    b[x*s,y,z]="purpur_block" if y==h else "end_stone_bricks"
        for x in (5,6,7):
            for y in range(1,11):
                b[s*x,y,-20]="obsidian" if x!=6 else "purpur_pillar"
        # Graduated meridian stones mark the two side exits.
        for i,z in enumerate((-13,-9,-5,5,9,13)):
            h=4+(5-i if s==1 else i)
            x=s*20
            for y in range(1,h):
                b[x,y,z]="purpur_pillar" if y%4 else "obsidian"
            b[x,h,z]=light
            b[x,h+1,z]="amethyst_block"
    for x in range(-11,12):
        for dy in range(-8,9):
            d=hypot(x,dy)
            y=13+dy
            if 6.6<=d<=8:
                b[x,y,-21]="purpur_block"
                b[x,y,-20]="gold_block" if x*dy==0 else "obsidian"
            if d<6.6:
                b[x,y,-21]="purple_stained_glass"
            if abs(dy)==round(4*(1-(x/11)**2)):
                b[x,y,-19]=light
            if d<=3.4:
                b[x,y,-20]="amethyst_block" if d>2.5 else light
                if abs(x)<=1 and abs(dy)<=2:
                    b[x,y,-19]="black_concrete"
    b[0,14,-19]="sea_lantern"
    return b
