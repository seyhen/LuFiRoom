"""La peau de mouton : le corps ovale, quatre pattes étirées, le cou, la queue et un pourtour de touffes, fondus en une seule peau bouclée."""
from _lib import *
reset()
RX, RZ = 0.85, 0.46
ell('corps', (RX, 0.05, RZ), (0, 0.05, 0), WOOL, seg=36)
for sx, sz in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
    ell('patte', (0.24, 0.045, 0.12), (sx * 0.7, 0.05, sz * 0.44), WOOL, rot=(0, -sx * sz * 0.65, 0), seg=18)
ell('cou', (0.18, 0.045, 0.2), (0.95, 0.05, 0), WOOL, seg=18)
ell('queue', (0.12, 0.04, 0.09), (-0.92, 0.05, 0), WOOL, seg=14)
for i in range(30):
    a = i / 30 * TAU
    w = 1 + 0.06 * math.sin(i * 2.7)
    ell('touffe', (0.1, 0.05, 0.1), (math.cos(a) * RX * w, 0.06, math.sin(a) * RZ * w), WOOL, seg=10)
# un second rang de touffes, plus haut, pour qu'on voie la laine bouclée
for i in range(16):
    a = i / 16 * TAU + 0.2
    ell('boucle', (0.08, 0.045, 0.08), (math.cos(a) * RX * 0.78, 0.075, math.sin(a) * RZ * 0.78), 0xfff4e4, seg=10)
save('sheepskin', blend=0.025, polish=True, disp=0.008, disp_freq=26, ao=0.35, edge=0.2, vary=0.05, maxlen=0.06, cap=14000)
