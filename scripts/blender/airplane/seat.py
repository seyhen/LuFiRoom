"""Siège de cabine d'avion (bleu nuit, regarde +x) : assise bombée à bourrelets et jonc de passepoil, dossier matelassé en quatre bourrelets,
appui-tête à housse blanche et ses ailes. Le dossier est incliné de 0,13 rad autour de (-0,24 ; 0,46 ; 0). Pieds, accoudoirs et ceinture
restent dans Seats.tsx."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from gummy import *

NAVY, NAVY_D, NAVY_L, COVER, PIPE = 0x3f4a7c, 0x2e3760, 0x56639a, 0xf6f1e4, 0x6a79b4
PI2 = math.pi / 2
TILT = 0.13
PX, PY = -0.24, 0.46
c, s = math.cos(TILT), math.sin(TILT)
def B(x, y, z=0.0):
    """un point du dossier (repère avant inclinaison, origine au pivot) -> repère du siège"""
    return (PX + c * x - s * y, PY + s * x + c * y, z)

reset()
Y = 0.43
# l'assise : coque sombre dessous, gros coussin, bourrelets de côté, chute arrondie du devant, jonc de passepoil
rbox('sous', (0.52, 0.05, 0.68), (-0.02, Y - 0.075, 0), NAVY_D, r=0.02, seg=4, kind='fabric')
rbox('coussin', (0.62, 0.15, 0.78), (0, Y, 0), NAVY, r=0.07, seg=6, kind='fabric')
ell('creux', (0.26, 0.04, 0.29), (-0.02, Y + 0.075, 0), NAVY_L, seg=20, kind='fabric')
ell('chute', (0.06, 0.075, 0.36), (0.285, Y - 0.02, 0), NAVY, seg=18, kind='fabric')
for sg in (-1, 1):
    rbox('bourrelet', (0.58, 0.07, 0.08), (-0.01, Y + 0.075, sg * 0.355), NAVY_D, r=0.035, seg=5, kind='fabric')
    cyl('jonc', 0.011, 0.58, (0.0, Y + 0.04, sg * 0.392), PIPE, rot=(0, 0, PI2), seg=10)
cyl('jonc_av', 0.011, 0.72, (0.31, Y + 0.03, 0), PIPE, rot=(PI2, 0, 0), seg=10)
# le dossier : un panneau, un fond creux, quatre bourrelets, le bombé lombaire
rbox('dossier', (0.17, 0.86, 0.77), (*B(-0.07 + 0.0, 0.43 - 0.0)[:2], 0), NAVY, r=0.075, rot=(0, 0, TILT), seg=6, kind='fabric')
rbox('fond', (0.08, 0.80, 0.70), (*B(-0.16, 0.40)[:2], 0), NAVY_D, r=0.03, rot=(0, 0, TILT), seg=4, kind='fabric')
for y in (0.2, 0.4, 0.6, 0.78):
    ell('bourrelet_d', (0.05, 0.075, 0.32), B(0.026, y), NAVY_L, rot=(0, 0, TILT), seg=18, kind='fabric')
ell('lombaire', (0.09, 0.12, 0.34), B(0.01, 0.14), NAVY, rot=(0, 0, TILT), seg=18, kind='fabric')
# la couture du milieu : un jonc vertical entre les bourrelets
for sg in (-1, 1):
    cyl('couture', 0.007, 0.62, B(0.05, 0.45, sg * 0.1), PIPE, rot=(0, 0, TILT), seg=8)
# l'appui-tête : un coussin, sa housse blanche (avec un liseré), deux ailes qui se rabattent
rbox('tete', (0.14, 0.30, 0.50), B(-0.12, 1.04), NAVY, r=0.06, rot=(0, 0, TILT), seg=6, kind='fabric')
rbox('housse', (0.06, 0.25, 0.44), B(-0.05, 1.04), COVER, r=0.03, rot=(0, 0, TILT), seg=5, kind='fabric')
ell('housse_b', (0.03, 0.12, 0.2), B(-0.01, 1.04), COVER, rot=(0, 0, TILT), seg=16, kind='fabric')
for sg in (-1, 1):
    ell('aile', (0.05, 0.13, 0.065), B(-0.045, 1.03, sg * 0.285), NAVY_L, rot=(0, sg * 0.5, TILT), seg=16, kind='fabric')
    ell('aile_c', (0.03, 0.06, 0.04), B(-0.03, 1.1, sg * 0.28), NAVY_D, rot=(0, sg * 0.5, TILT), seg=12, kind='fabric')
n = export(os.path.join(os.path.dirname(__file__), '../../../public/models/airplane/seat.glb'), bake=256, normal=0.4, pattern=0.35)
print('seat', n)
