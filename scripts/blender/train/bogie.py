"""Le bogie de la voiture-lits et son essieu monté (couleurs de sommets, sans texture) : longerons, boîtes d'essieu et leurs couvercles
dorés, ressorts à lames, traverse danseuse, amortisseurs ; l'essieu monté a ses deux roues à six rayons dorés, bandage d'acier, boudin.
Les roues tournent dans le TSX (Bogie.tsx). Repères : le bogie, son centre (y = 0 du plancher) ; l'essieu, son axe."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

RAILS = (1.63, -1.77)
MID = sum(RAILS) / 2
WR, BASE = 0.3, 1.0
AXLE = -1.11 + WR
IR, GL, ST = 0x2a2730, 0xe2b25a, 0xc9ccd2
reset()
for rz in RAILS:
    out = 1 if rz > MID else -1
    z = rz + out * 0.17
    rbox('longeron', (BASE + 0.62, 0.16, 0.08), (0, AXLE + 0.16, z), IR, r=0.04, seg=3)
    for dx in (-BASE / 2, BASE / 2):
        rbox('boite', (0.2, 0.2, 0.12), (dx, AXLE, z + out * 0.01), IR, r=0.05, seg=3)
        cyl('couvercle', 0.06, 0.04, (dx, AXLE, z + out * 0.085), GL, rot=(PI2, 0, 0), seg=14)
        for k in range(4):
            a = k * math.tau / 4 + 0.78
            ell('boulon', (0.012, 0.012, 0.012), (dx + math.cos(a) * 0.075, AXLE + math.sin(a) * 0.075, z + out * 0.075), GL, seg=6)
    for k in range(3):
        rbox('lame', (0.5 - k * 0.12, 0.026, 0.07), (0, AXLE + 0.06 - k * 0.03, z + out * 0.012), GL, r=0.012, seg=2)
    for dx in (-0.2, 0.2):
        rbox('bride', (0.03, 0.12, 0.09), (dx, AXLE + 0.06, z), IR, r=0.012, seg=2)
    # les ressorts hélicoïdaux de la suspension secondaire, sous la traverse
    for dx in (-0.16, 0.16):
        for k in range(4):
            torus('spire', 0.045, 0.012, (dx, AXLE + 0.2 + k * 0.03, rz - out * 0.15), GL, seg=12, minor=5)
rbox('traverse', (0.24, 0.24, abs(RAILS[0] - RAILS[1]) + 0.42), (0, AXLE + 0.3, MID), IR, r=0.05, seg=3)
save('bogie', 0, decimate=0.6)

reset()
cyl('essieu', 0.045, abs(RAILS[0] - RAILS[1]) + 0.3, (0, 0, MID), IR, rot=(PI2, 0, 0), seg=10)
for rz in RAILS:
    inner = -1 if rz > MID else 1
    cyl('voile', WR - 0.04, 0.03, (0, 0, rz), IR, rot=(PI2, 0, 0), seg=28)
    torus('bandage', WR - 0.035, 0.04, (0, 0, rz), ST, rot=(PI2, 0, 0), seg=32, minor=8)
    cyl('boudin', WR + 0.04, 0.022, (0, 0, rz + inner * 0.065), ST, rot=(PI2, 0, 0), seg=32)
    for k in range(3):
        rbox('rayon', (0.045, 2 * WR - 0.1, 0.05), (0, 0, rz), GL, r=0.015, rot=(0, 0, k * math.pi / 3), seg=2)
    cyl('moyeu', 0.075, 0.1, (0, 0, rz), GL, rot=(PI2, 0, 0), seg=18)
save('wheelset', 0)
