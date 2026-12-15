# Shared Primitive: tm:vfx/shared/burst/impact (layered core flash + radial burst, 46 particles)
$particle minecraft:dust{color:[1.0,1.0,1.0],scale:2.2} ~ ~$(y) ~ 0.55 0.55 0.55 0.06 12 force @a[distance=..64]
$particle minecraft:dust{color:$(rgb),scale:2.0} ~ ~$(y) ~ 1.35 0.65 1.35 0.1 18 force @a[distance=..64]
$particle $(accent) ~ ~$(y) ~ 1.45 0.75 1.45 0.14 14 force @a[distance=..64]
$particle minecraft:explosion ~ ~$(y) ~ 0.5 0.35 0.5 0.04 2 force @a[distance=..64]
