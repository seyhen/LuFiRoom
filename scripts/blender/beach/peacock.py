"""Le fauteuil « paon » de la plage : pied en sablier tressé, assise de lin creusée, bandeau d'accoudoirs, grand éventail de rotin cerclé
et perlé (rayons de cane), coussin rayé corail. Origine : le centre du pied, face à +z, dossier côté -z."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

RAT, CANE, CANE_L, LINEN, CREAM, CORAL = 0xd6ae78, 0xd9b27c, 0xf0cf9c, 0xf7f1e6, 0xf6efe4, 0xf08a76
reset()
BASE = [(0.0001, 0), (0.34, 0), (0.37, 0.02), (0.34, 0.05), (0.24, 0.1), (0.17, 0.18), (0.15, 0.26), (0.19, 0.34), (0.3, 0.42), (0.38, 0.5), (0.39, 0.55), (0.0001, 0.55)]
lathe('pied', BASE, (0, 0, 0), RAT, seg=36, kind='wood_v')
for y, R in ((0.06, 0.35), (0.26, 0.155), (0.46, 0.35)):
    torus('cordon', R, 0.014, (0, y + 0.005, 0), CANE_L, seg=36, minor=6, kind='wood_v')
cyl('plateau', 0.42, 0.05, (0, 0.575, 0), CANE, seg=36, bevel=0.016, kind='wood_v')
# assise : un coussin rond de lin, creusé au milieu, son passepoil
pillow('assise', (0.74, 0.14, 0.74), (0, 0.675, 0.02), LINEN, p=2.5, seg=40, dimple=0.03)
torus('pp', 0.34, 0.01, (0, 0.69, 0.02), CREAM, seg=36, minor=6, kind='fabric')
# les accoudoirs : un bandeau qui enveloppe l'arrière de l'assise (demi-anneau épaissi), cordon de cane dessus
sector('accoudoir', 0.415, 0.46, 0.2, PI2, PI2 * 3, (0, 0.7, 0), RAT, r=0.014, seg=3, n=28, kind='wood_v')
tube('cordon_acc', [(0.4375 * math.sin(a), 0.805, 0.4375 * math.cos(a)) for a in [(PI2 + k * PI / 16) for k in range(17)]], 0.03, CANE, seg=8, steps=2, kind='wood_v')
# l'éventail : un disque épais coupé en bas, cerclé, avec ses rayons de cane et ses perles
CUT, R = 0.28, 0.6
fan = []
for i in range(41):
    a = -CUT + (i / 40) * (PI + CUT * 2)
    fan.append((R * math.cos(a), R * math.sin(a)))
tilt = (-0.12, 0, 0)
def on_fan(x, y, z=0.0):
    # point du plan de l'éventail (centre en (0, 0.78, -0.45), incliné de -0.12 autour de x)
    c, s = math.cos(-0.12), math.sin(-0.12)
    return (x, 0.78 + y * c - z * s, -0.45 + y * s + z * c)
extrude('eventail', fan, 0.03, (0, 0.78, -0.45), RAT, r=0.012, seg=3, rot=tilt, kind='wood_v')
rim = [on_fan(R * math.cos(-CUT + k * (PI + 2 * CUT) / 40), R * math.sin(-CUT + k * (PI + 2 * CUT) / 40), 0.0) for k in range(41)]
tube('cerclage', rim, 0.034, CANE_L, seg=10, steps=2, kind='wood_v')
for i in range(21):
    a = -CUT + (i / 20) * (PI + CUT * 2)
    p = on_fan((R + 0.01) * math.cos(a), (R + 0.01) * math.sin(a), 0.0)
    ell('perle', (0.03, 0.03, 0.03), p, CANE_L, seg=10, kind='wood_v')
# rayons : du centre vers le bord, deux faces
for a in (0.35, 0.8, 1.25, 1.7, 2.15, 2.6, 3.05):
    for zz in (0.019, -0.019):
        p0 = on_fan(0.0, 0.0, zz)
        p1 = on_fan(R * 0.93 * math.cos(a), R * 0.93 * math.sin(a), zz)
        bar('rayon', p0, p1, 0.011, CANE, seg=6, kind='wood_v')
for rr in (0.2, 0.4):
    pts = [on_fan(rr * math.cos(-CUT + k * (PI + 2 * CUT) / 24), rr * math.sin(-CUT + k * (PI + 2 * CUT) / 24), 0.021) for k in range(25)]
    tube('arc_rayon', pts, 0.008, CANE_L, seg=6, steps=2, kind='wood_v')
# le coussin de dos rayé corail et crème, calé contre l'éventail
pillow('dos', (0.38, 0.3, 0.14), (0.04, 0.89, -0.2), CREAM, rot=(-0.32, 0, 0.08), stripe=(CORAL, CREAM, 7), seg=72, dimple=0.012)
save('peacock', bake=256, normal=0.5, pattern=0.25, bake_ao=0.45)
