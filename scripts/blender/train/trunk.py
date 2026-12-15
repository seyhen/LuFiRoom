"""La malle-cabine debout, grande ouverte comme une penderie (les cintres restent dans le TSX) et son volet à tiroirs, bandes de laiton,
étiquettes de voyage ; et les deux boîtes à chapeaux de l'angle du fond (modèle à part : hatboxes).
Repère de la malle : son pied, la penderie vers -x, ouverte vers +z (comme Lounge.tsx)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

OUT = os.path.join(os.path.dirname(__file__), '../../../public/models/train/')
LEATHER, LEATHER_D, VELVET, VELVET_D = 0x8a5a3a, 0x5e3a26, 0x8e2f3a, 0x6a1f2a
CANVAS, BRASS, CREAM, TEAL = 0xd9c9a8, 0xe2b25a, 0xf3e6cf, 0x2f6b6b
STK = [0xe2b25a, 0x4f8a5a, 0xd9536a, 0x6a8ab8]
PI2 = math.pi / 2

reset()
CX = -0.3
# la moitié penderie : une vraie caisse ouverte (dos, deux flancs, dessus, dessous), doublure de velours, tringle
rbox('dos', (0.55, 1.25, 0.05), (CX, 0.63, -0.225), LEATHER, r=0.03, seg=4, kind='leather')
for s in (-1, 1):
    rbox('flanc', (0.05, 1.25, 0.5), (CX + s * 0.25, 0.63, 0), LEATHER, r=0.03, seg=4, kind='leather')
for y in (0.025, 1.235):
    rbox('plateau', (0.55, 0.05, 0.5), (CX, y, 0), LEATHER, r=0.03, seg=4, kind='leather')
rbox('doublure', (0.45, 1.15, 0.012), (CX, 0.63, -0.195), VELVET_D, r=0.005, seg=2, kind='fabric')
for s in (-1, 1):
    rbox('doublure_flanc', (0.012, 1.15, 0.43), (CX + s * 0.2225, 0.63, 0), VELVET_D, r=0.005, seg=2, kind='fabric')
cyl('tringle', 0.011, 0.44, (CX, 1.12, 0.12), BRASS, rot=(0, 0, PI2), seg=8, kind='metal')
# les coins et bandes de laiton
for y in (0.06, 1.2):
    rbox('bande', (0.58, 0.045, 0.53), (CX, y, 0), BRASS, r=0.015, seg=3, kind='metal')
for s in (-1, 1):
    for y in (0.0, 1.26):
        ell('coin', (0.035, 0.035, 0.035), (CX + s * 0.275, y, 0.26), BRASS, seg=10, kind='metal')
# la moitié aux tiroirs : un volet ouvert à 1,1 rad autour de sa charnière
ang = -1.1
hx, hz = 0.02, 0.25
def vol(x, y, z):
    return (hx + x * math.cos(ang) + z * math.sin(ang), y, hz - x * math.sin(ang) + z * math.cos(ang))
rbox('volet', (0.55, 1.25, 0.12), vol(0.28, 0.63, 0), LEATHER, r=0.035, rot=(0, ang, 0), seg=4, kind='leather')
for y in (0.3, 0.55, 0.8, 1.05):
    rbox('tiroir', (0.46, 0.2, 0.026), vol(0.28, y, 0.07), CANVAS, r=0.01, rot=(0, ang, 0), seg=3, kind='fabric')
    ell('bouton', (0.017, 0.017, 0.014), vol(0.28, y, 0.095), BRASS, rot=(0, ang, 0), seg=8, kind='metal')
rbox('bande_volet', (0.03, 1.27, 0.13), vol(0.545, 0.63, 0), BRASS, r=0.01, rot=(0, ang, 0), seg=3, kind='metal')
# poignée de cuir sur le flanc, étiquettes de voyage sur le flanc gauche (vu de la caméra)
tube('poignee', [(CX - 0.3, 0.8, -0.1), (CX - 0.34, 0.8, -0.1), (CX - 0.34, 0.8, 0.1), (CX - 0.3, 0.8, 0.1)], 0.014, LEATHER_D, seg=6, kind='leather')
for (z, y, c) in [(-0.2, 0.95, STK[0]), (-0.05, 0.4, STK[2]), (0.15, 0.75, STK[1])]:
    cyl('etiquette', 0.07, 0.008, (CX - 0.28, y, z), c, rot=(0, 0, PI2), seg=18, kind='fabric')
    cyl('etiquette_c', 0.04, 0.012, (CX - 0.282, y, z), CREAM, rot=(0, 0, PI2), seg=14, kind='fabric')
rbox('plaque', (0.012, 0.12, 0.18), (CX - 0.284, 0.6, -0.12), STK[3], r=0.004, seg=2, kind='fabric')
print('trunk', export(OUT + 'trunk.glb', bake=BK(256), normal=0.5, pattern=0.35))

# les deux boîtes à chapeaux : repère du pied de la grande
reset()
BODY = [(0.001, 0), (0.214, 0), (0.222, 0.012), (0.218, 0.28), (0.001, 0.28)]
LID = [(0.2, 0.262), (0.234, 0.268), (0.236, 0.31), (0.226, 0.332), (0.17, 0.345), (0.001, 0.348)]
lathe('corps', BODY, (0, 0, 0), CREAM, seg=30, kind='fabric')
lathe('couvercle', LID, (0, 0, 0), VELVET, seg=30, kind='fabric')
cyl('ruban', 0.2265, 0.02, (0, 0.2, 0), BRASS, seg=30, kind='fabric')
ell('noeud', (0.045, 0.03, 0.025), (0, 0.2, 0.228), BRASS, seg=10, kind='fabric')
for s in (-1, 1):
    ell('noeud_b', (0.045, 0.02, 0.012), (s * 0.055, 0.19, 0.23), BRASS, rot=(0, 0, s * 0.6), seg=8, kind='fabric')
cyl('etiquette', 0.07, 0.01, (0.225 * math.sin(0.69), 0.13, 0.225 * math.cos(0.69)), STK[0], rot=(PI2, 0.69, 0), seg=18, kind='fabric')
ell('bouton', (0.03, 0.022, 0.03), (-0.17, 0.35, 0.08), BRASS, seg=10, kind='metal')
ox, oy, oz = 0.03, 0.346, 0.02
lathe('petit', [(0.001, 0), (0.152, 0), (0.16, 0.012), (0.158, 0.18), (0.001, 0.18)], (ox, oy, oz), TEAL, seg=26, kind='fabric')
lathe('petit_couv', [(0.145, 0.168), (0.17, 0.173), (0.172, 0.2), (0.16, 0.218), (0.001, 0.224)], (ox, oy, oz), BRASS, seg=26, kind='fabric')
ell('petit_bouton', (0.025, 0.02, 0.025), (ox, oy + 0.23, oz), CREAM, seg=10, kind='metal')
cyl('petit_etiquette', 0.075, 0.01, (ox + 0.162 * math.sin(0.74), oy + 0.07, oz + 0.162 * math.cos(0.74)), 0xd9536a, rot=(PI2, 0.74, 0), seg=18, kind='fabric')
print('hatboxes', export(OUT + 'hatboxes.glb', bake=BK(256), normal=0.5, pattern=0.35))
