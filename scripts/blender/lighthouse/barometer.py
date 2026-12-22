"""Le baromètre de marine (le boîtier, fixe) : un disque de chêne sombre à bord mouluré, cerclé d'un cordage de chanvre à quatre
surliures, une lunette de laiton épaisse à huit vis, le cache-pivot de laiton au centre, l'anneau et le piton pour l'accrocher. Le
cadran peint, le verre et l'aiguille restent dans Barometer.tsx. Origine : le centre du cadran, au ras du mur (face +z)."""
from _lib import *
reset()
lathe('boitier', [(0.0001, -0.03), (0.37, -0.03), (0.4, -0.015), (0.405, 0.005), (0.39, 0.022), (0.35, 0.028), (0.0001, 0.028)], (0, 0, 0), OAK_D, rot=(PI2, 0, 0), seg=48, kind='wood')
torus('corde', 0.41, 0.022, (0, 0, -0.002), ROPE, rot=(PI2, 0, 0), seg=48, minor=8, kind='knit')
for k in range(4):
    a = k / 4 * TAU + PI / 4
    torus('surliure', 0.026, 0.01, (math.cos(a) * 0.41, math.sin(a) * 0.41, -0.002), RED, rot=eul(PI2, 0, a + PI2), seg=12, minor=5, kind='fabric')
torus('lunette', 0.33, 0.045, (0, 0, 0.03), BRASS, rot=(PI2, 0, 0), seg=48, minor=12, kind='metal')
torus('jonc', 0.36, 0.01, (0, 0, 0.03), BRASS_D, rot=(PI2, 0, 0), seg=48, minor=6, kind='metal')
for k in range(8):
    a = k / 8 * TAU + PI / 8
    ell('vis', (0.014, 0.014, 0.01), (math.cos(a) * 0.33, math.sin(a) * 0.33, 0.075), BRASS_D, seg=8, kind='metal')
ell('pivot', (0.03, 0.03, 0.006), (0, 0, 0.054), BRASS, seg=12, kind='metal')
torus('anneau', 0.05, 0.011, (0, 0.47, 0.005), BRASS_D, seg=16, minor=6, kind='metal')
ell('piton', (0.022, 0.022, 0.02), (0, 0.515, -0.01), BRASS, seg=8, kind='metal')
save('barometer', bake=256, normal=0.4, pattern=0.25, bake_ao=0.4)
