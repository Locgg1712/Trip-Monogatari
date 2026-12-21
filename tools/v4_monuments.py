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
