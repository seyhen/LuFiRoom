"""Le joueur de handpan du trottoir (Handpanist.tsx) : l'instrument sur son pied de fer, l'étui ouvert et son bonnet de laine.
Repères : handpan.glb = celui du groupe du handpan (l'origine au centre de la coque, le sol à y = -0.78) ; case.glb = le centre de l'étui au sol ;
hat.glb = les coordonnées du pied du musicien (le bonnet à y = 1.6 .. 2)."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from gummy import *
import gummy

BK = {}  # {} : aperçu rapide ; version finale : voir FINAL
FINAL = True
OUT = os.path.join(os.path.dirname(__file__), '../../../public/models/cafe')
_ell = ell
def ell(n, r, p, c, rot=(0, 0, 0), seg=16):
    return _ell(n, r, p, c, rot, seg)

STEEL, STEEL_L, DIMPLE, DIMPLE_D, IRON, IRON_L = 0x9aa0aa, 0xb8bec8, 0x5c626c, 0x464b54, 0x2a2a30, 0x3c3c44
WOOL, WOOL_LIGHT, CASE, CASE_L, LINING, COIN, BRASS = 0x8e3a46, 0xe8ddc8, 0x3a2c30, 0x4e3c40, 0x9a3a4a, 0xd8b45a, 0xc8a24a
PAN_Y = 0.78

# --- le handpan : deux coques, le « ding » creusé, sept champs de notes, la couture et le pied de fer
reset()
TILT = 0.3
def tilt(x, y, z):  # un point du groupe incliné (rotation x de TILT)
    c, s = math.cos(TILT), math.sin(TILT)
    return (x, y * c - z * s, y * s + z * c)
ell('coque', (0.34, 0.125, 0.34), (0, 0, 0), STEEL, rot=(TILT, 0, 0), seg=28)
ell('ding_creux', (0.1, 0.022, 0.1), tilt(0, 0.1, 0), DIMPLE_D, rot=(TILT, 0, 0), seg=18)
ell('ding', (0.058, 0.02, 0.058), tilt(0, 0.108, 0), STEEL_L, rot=(TILT, 0, 0), seg=14)
for i in range(7):
    a = (i / 7) * math.tau + 0.3
    r = 0.18 * 1.15 * 1.0
    ell('champ', (0.062, 0.016, 0.05), tilt(math.cos(a) * r, 0.07 * 1.15, math.sin(a) * r), DIMPLE, rot=(TILT, -a, 0), seg=12)
    ell('champ_c', (0.02, 0.012, 0.016), tilt(math.cos(a) * r, 0.0805 * 1.15, math.sin(a) * r), STEEL_L, rot=(TILT, -a, 0), seg=8)
torus('couture', 0.33, 0.012, tilt(0, -0.004, 0), IRON_L, rot=(TILT, 0, 0), seg=36, minor=6)
ell('coussinet', (0.2, 0.035, 0.2), (0, -0.115, 0), WOOL, seg=16)
cyl('tige', 0.03, PAN_Y - 0.1, (0, -0.14 - (PAN_Y - 0.14) / 2 + 0.01, 0), IRON, bevel=0.01, seg=10)
cyl('manchon', 0.048, 0.09, (0, -0.2, 0), IRON_L, bevel=0.015, seg=12)
for i in range(3):
    a = (i / 3) * math.tau + 0.5
    rbox('pied', (0.34, 0.05, 0.065), (math.cos(a) * 0.15, -PAN_Y + 0.03, math.sin(a) * 0.15), IRON, r=0.022, rot=(0, -a, 0), seg=4)
    ell('patin', (0.045, 0.035, 0.045), (math.cos(a) * 0.3, -PAN_Y + 0.03, math.sin(a) * 0.3), IRON_L, seg=8)
for o in gummy._objs:
    if o.name.startswith(('coque', 'ding', 'champ', 'couture')): set_kind(o, 'metal')
    elif o.name.startswith('coussinet'): set_kind(o, 'knit')
print('handpan', export(os.path.join(OUT, 'handpan.glb'), **({'bake': 256, 'normal': 0.6, 'pattern': 0.4} if FINAL else {})))

# --- l'étui ouvert : coque, doublure, couvercle redressé (doublure rose), fermoirs, poignée, pièces
reset()
rbox('etui', (0.64, 0.12, 0.44), (0, 0.06, 0), CASE, r=0.05, seg=5)
rbox('doublure', (0.54, 0.03, 0.34), (0, 0.122, 0), LINING, r=0.009, seg=3)
rbox('rebord', (0.66, 0.025, 0.46), (0, 0.108, 0), CASE_L, r=0.008, seg=3)
rbox('couvercle', (0.64, 0.3, 0.07), (0, 0.12 + 0.0746, -0.21 - 0.130), CASE, r=0.025, rot=(-1.05, 0, 0), seg=5)
rbox('doublure_c', (0.54, 0.26, 0.012), (0, 0.12 + 0.0746 + 0.04 * 0.867, -0.34 + 0.04 * 0.498), LINING, r=0.005, rot=(-1.05, 0, 0), seg=3)
for x in (-0.18, 0.18):
    rbox('fermoir', (0.08, 0.06, 0.02), (x, 0.07, 0.228), BRASS, r=0.005, seg=3)
rbox('poignee', (0.16, 0.04, 0.03), (0, 0.065, -0.235), CASE_L, r=0.01, seg=3)
for (x, z, k) in [(-0.14, 0.03, 0), (0.04, -0.06, 1), (0.16, 0.07, 2), (-0.03, 0.09, 3), (0.08, 0.1, 4)]:
    cyl('piece', 0.05, 0.026, (x, 0.152, z), COIN, bevel=0.005, seg=12)
cyl('piece_p', 0.05, 0.026, (-0.1, 0.2, -0.04), COIN, rot=(1.2, 0.3, 0), bevel=0.005, seg=12)
rbox('billet', (0.14, 0.012, 0.09), (0.0, 0.147, 0.12), 0xa8d5a8, r=0.002, rot=(0, 0.4, 0), seg=2)
for o in gummy._objs:
    if o.name.startswith(('etui', 'couvercle', 'poignee', 'rebord')): set_kind(o, 'leather')
    elif o.name.startswith(('fermoir', 'piece')): set_kind(o, 'metal')
print('case', export(os.path.join(OUT, 'case.glb'), **({'bake': 128, 'normal': 0.6, 'pattern': 0.4} if FINAL else {})))

# --- le bonnet : gros dôme, revers côtelé épais, deux rayures, gros pompon ; fondu en une peau
reset()
ell('bonnet', (0.29, 0.18, 0.29), (0, 1.75, -0.02), WOOL, seg=22)
cyl('revers', 0.275, 0.11, (0, 1.665, -0.02), WOOL_LIGHT, bevel=0.04, seg=24, r_top=0.28)
torus('rayure', 0.262, 0.024, (0, 1.82, -0.02), WOOL_LIGHT, rot=(0, 0, 0), seg=24, minor=6)
torus('rayure2', 0.225, 0.024, (0, 1.865, -0.02), WOOL_LIGHT, rot=(0, 0, 0), seg=24, minor=6)
for (x, y, z) in [(0, 1.97, -0.02), (0.05, 1.95, 0.0), (-0.05, 1.95, -0.05), (0.0, 1.95, 0.04), (0.0, 1.95, -0.09)]:
    ell('pompon', (0.07, 0.07, 0.07), (x, y, z), WOOL_LIGHT, seg=10)
for o in gummy._objs: set_kind(o, 'knit')
print('hat', export(os.path.join(OUT, 'hat.glb'), **({'bake': 128, 'normal': 0.6, 'pattern': 0.4} if FINAL else {})))
