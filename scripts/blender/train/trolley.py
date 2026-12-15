"""Le chariot de thé du wagon-restaurant : deux plateaux d'acajou, montants de laiton, roulettes, poignée, nappe de lin, théière d'argent,
deux tasses sur soucoupes (thé dedans), pot à lait, sucrier, assiette de biscuits. Repère : le pied du chariot, poignée vers -x."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

OUT = os.path.join(os.path.dirname(__file__), '../../../public/models/train/')
MAHO, BRASS, IRON, SHEET = 0x7a3528, 0xe2b25a, 0x2a2730, 0xfbf8f2
PORC, PORC_IN, RIM, TEA = 0xf4f0e6, 0xe4dfd2, 0x2f4a8a, 0xb5552a
SILVER, BISC, BISC_D = 0xc9ccd2, 0xd99a52, 0xc07f3c
PI2 = math.pi / 2

def cup(x, y, z, k=1.0, tea=True):
    lathe('soucoupe', [(0.001, 0), (0.04 * k, 0), (0.062 * k, 0.008 * k), (0.066 * k, 0.014 * k), (0.04 * k, 0.012 * k), (0.001, 0.01 * k)], (x, y, z), PORC, seg=22, kind='stone')
    prof = [(0.001, 0.01 * k), (0.03 * k, 0.012 * k), (0.045 * k, 0.04 * k), (0.047 * k, 0.062 * k), (0.043 * k, 0.062 * k), (0.039 * k, 0.04 * k), (0.026 * k, 0.02 * k), (0.001, 0.02 * k)]
    lathe('tasse', prof, (x, y, z), PORC, seg=22, kind='stone')
    torus('tasse_liseré', 0.045 * k, 0.003 * k, (x, y + 0.062 * k, z), RIM, seg=22, minor=5, kind='stone')
    if tea:
        cyl('the', 0.04 * k, 0.004, (x, y + 0.052 * k, z), TEA, seg=20, kind='stone')
    torus('tasse_anse', 0.018 * k, 0.005 * k, (x + 0.05 * k, y + 0.037 * k, z), PORC, rot=(PI2, 0, 0), seg=14, minor=5, kind='stone')

reset()
for y in (0.25, 0.7):
    rbox('plateau', (0.8, 0.04, 0.48), (0, y, 0), MAHO, r=0.02, seg=4, kind='wood')
    rbox('galerie', (0.82, 0.03, 0.5), (0, y - 0.03, 0), 0x5a2418, r=0.012, seg=3, kind='wood')
for x, z in ((-0.38, -0.22), (0.38, -0.22), (-0.38, 0.22), (0.38, 0.22)):
    cyl('montant', 0.018, 0.82, (x, 0.45, z), BRASS, seg=10, kind='metal')
    ell('pommeau', (0.026, 0.026, 0.026), (x, 0.875, z), BRASS, seg=10, kind='metal')
    cyl('roue', 0.05, 0.03, (x, 0.05, z + (0.03 if z > 0 else -0.03)), IRON, rot=(0, 0, PI2), seg=16, kind='metal') if False else None
    cyl('roue', 0.05, 0.03, (x + (0.015 if x > 0 else -0.015), 0.05, z), IRON, rot=(0, 0, PI2), seg=16, kind='metal')
    cyl('moyeu', 0.02, 0.036, (x + (0.015 if x > 0 else -0.015), 0.05, z), BRASS, rot=(0, 0, PI2), seg=10, kind='metal')
# la poignée : un arc de laiton qui part du bord gauche
pts = [(-0.4 - 0.2 * math.sin(math.pi * i / 10), 0.7 + 0.18 * math.sin(math.pi * i / 10) * 0 + 0.0, -0.2 + 0.4 * i / 10) for i in range(11)]
pts = [(-0.4 - 0.1 * math.sin(math.pi * i / 10), 0.7 + 0.18 * math.sin(math.pi * i / 10), -0.2 + 0.4 * i / 10) for i in range(11)]
tube('poignee', pts, 0.015, BRASS, seg=8, kind='metal')
# nappe de lin, théière d'argent, pot à lait, sucrier
rbox('nappe', (0.82, 0.012, 0.5), (0, 0.726, 0), SHEET, r=0.006, seg=2, kind='fabric')
lathe('theiere', [(0.001, 0.0), (0.07, 0.0), (0.115, 0.045), (0.125, 0.1), (0.1, 0.16), (0.05, 0.19), (0.04, 0.2), (0.001, 0.2)], (-0.15, 0.732, 0), SILVER, seg=24, kind='metal')
ell('theiere_bouton', (0.03, 0.028, 0.03), (-0.15, 0.95, 0), BRASS, seg=10, kind='metal')
cyl('theiere_couv', 0.05, 0.03, (-0.15, 0.935, 0), SILVER, seg=18, kind='metal')
tube('bec', [(-0.04, 0.8, 0), (0.0, 0.83, 0), (0.05, 0.9, 0), (0.08, 0.95, 0)], 0.02, SILVER, seg=10, kind='metal')
tube('anse_theiere', [(-0.26, 0.9, 0), (-0.32, 0.88, 0), (-0.33, 0.83, 0), (-0.28, 0.78, 0)], 0.012, 0x5a2418, seg=8, kind='wood') if False else None
torus('anse_theiere', 0.06, 0.013, (-0.27, 0.85, 0), 0x5a2418, rot=(0, 0, 0), seg=18, minor=6, kind='wood')
lathe('pot_lait', [(0.001, 0), (0.04, 0), (0.05, 0.03), (0.045, 0.08), (0.055, 0.1), (0.001, 0.1)], (0.0, 0.732, -0.16), PORC, seg=18, kind='stone')
torus('pot_anse', 0.025, 0.006, (0.06, 0.78, -0.16), PORC, rot=(PI2, 0, 0), seg=12, minor=5, kind='stone')
lathe('sucrier', [(0.001, 0), (0.05, 0), (0.06, 0.04), (0.055, 0.075), (0.001, 0.08)], (0.1, 0.732, 0.18), PORC, seg=18, kind='stone')
ell('sucrier_bouton', (0.014, 0.012, 0.014), (0.1, 0.815, 0.18), RIM, seg=8, kind='stone')
cup(0.2, 0.732, -0.06)
cup(0.27, 0.732, 0.1, 1.0)
# l'assiette de biscuits en bas
lathe('assiette', [(0.001, 0), (0.09, 0), (0.125, 0.012), (0.13, 0.02), (0.1, 0.014), (0.001, 0.012)], (0.05, 0.27, 0), SHEET, seg=24, kind='stone')
for x, z, c in [(0.0, 0.03, BISC), (0.07, -0.03, BISC_D), (0.03, -0.07, BISC), (0.1, 0.04, BISC_D)]:
    cyl('biscuit', 0.035, 0.016, (0.02 + x, 0.292, z), c, seg=14, kind='fabric')
    ell('biscuit_c', (0.014, 0.004, 0.014), (0.02 + x, 0.3, z), 0x8a5a3a, seg=8, kind='fabric')
print('trolley', export(OUT + 'trolley.glb', bake=BK(256), normal=0.5, pattern=0.35))
