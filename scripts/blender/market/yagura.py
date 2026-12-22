"""La yagura de la fête bon-odori, au bout de la rue (le corps fixe, repère du groupe `yagura` du TSX, le devant vers +z) : dalle, socle de bois ceint
d'un bandeau de tissu rouge et blanc à plis, plancher, quatre poteaux, garde-corps, escalier de quatre marches sur le côté, toit en pyramide de
tuiles brun-prune à rives relevées et épi, mât et sa bannière au mon crème. Le tambour, ses baguettes, le joueur et les lanternes restent en TSX."""
import math
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
WOOD, WOOD_P, IRON, RED, CREAM, ROOF, ROOF_D = 0x5a3a2a, 0xc89a68, 0x26242e, 0xd6334f, 0xf2e8d2, 0x6b4a52, 0x4e3540
DECK = 0.95
reset()
rbox('dalle', (2.0, 0.1, 2.0), (0, 0.05, 0), IRON, r=0.03, kind='stone')
rbox('socle', (1.7, 0.8, 1.7), (0, 0.5, 0), WOOD, r=0.04, kind='wood_v')
# le bandeau à plis, sur les deux faces vues (+z, +x)
for k, o in enumerate((-0.68, -0.34, 0, 0.34, 0.68)):
    c = CREAM if k % 2 else RED
    rbox('bandeau', (0.33, 0.7, 0.04), (o, 0.5, 0.865), c, r=0.014, kind='fabric')
    rbox('bandeau', (0.04, 0.7, 0.33), (0.865, 0.5, o), c, r=0.014, kind='fabric')
link('bandeau-corde', (-0.86, 0.86, 0.89), (0.89, 0.86, 0.89), 0.016, RED, seg=8)
link('bandeau-corde', (0.89, 0.86, 0.89), (0.89, 0.86, -0.86), 0.016, RED, seg=8)
rbox('plancher', (1.9, 0.07, 1.9), (0, 0.915, 0), WOOD_P, r=0.03, kind='wood')
for sx in (-1, 1):
    for sz in (-1, 1):
        cyl('poteau', 0.05, 1.55, (sx * 0.88, DECK + 0.775, sz * 0.88), WOOD, r_top=0.045, seg=12, kind='wood_v')
rbox('garde-corps', (1.76, 0.05, 0.04), (0, DECK + 0.42, -0.88), WOOD, r=0.015, kind='wood')
rbox('garde-corps', (0.04, 0.05, 1.76), (-0.88, DECK + 0.42, 0), WOOD, r=0.015, kind='wood')
rbox('garde-corps', (0.04, 0.05, 1.76), (0.88, DECK + 0.42, 0), WOOD, r=0.015, kind='wood')
for z in (-0.44, 0, 0.44):
    rbox('balustre', (0.03, 0.4, 0.03), (0.88, DECK + 0.22, z), WOOD, r=0.01)
    rbox('balustre', (0.03, 0.4, 0.03), (-0.88, DECK + 0.22, z), WOOD, r=0.01)
rbox('traverse-avant', (0.9, 0.05, 0.05), (0, DECK + 1.5, 0.88), WOOD, r=0.015, kind='wood')
# l'escalier sur le côté gauche
for i in range(4):
    rbox('marche', (0.4, 0.05, 0.45), (-1.05 - i * 0.12, 0.85 - i * 0.22, -0.4), WOOD_P, r=0.015, kind='wood')
for z in (-0.64, -0.16):
    link('limon', (-0.95, 0.9, z), (-1.5, 0.1, z), 0.025, WOOD, seg=8)
# le toit en pyramide : quatre pans de tuiles, rives relevées, épi
cyl('toit', 1.48, 0.5, (0, DECK + 1.8, 0), ROOF, r_top=0.1, seg=4, bevel=0.03, kind='stone', rot=(0, math.pi / 4, 0))
for k in range(4):
    a = k * math.pi / 2 + math.pi / 4
    c, s = math.cos(a), math.sin(a)
    link('arete', (c * 1.04, DECK + 1.56, s * 1.04), (c * 0.08, DECK + 2.04, s * 0.08), 0.035, ROOF_D, seg=8)
    ell('rive', (0.07, 0.05, 0.07), (c * 1.06, DECK + 1.58, s * 1.06), ROOF_D, seg=10)
for r in (0.4, 0.75):
    for k in range(4):
        a0 = k * math.pi / 2
        p0 = Vector((math.cos(a0 + math.pi / 4), 0, math.sin(a0 + math.pi / 4))) * r * 1.414
        p1 = Vector((math.cos(a0 + 3 * math.pi / 4), 0, math.sin(a0 + 3 * math.pi / 4))) * r * 1.414
        y = DECK + 2.05 - (r / 1.04) * 0.48
        link('rang-tuiles', (p0.x, y, p0.z), (p1.x, y, p1.z), 0.018, ROOF_D, seg=6)
cyl('mat', 0.02, 0.75, (0, DECK + 2.4, 0), WOOD, seg=8)
ell('epi', (0.05, 0.06, 0.05), (0, DECK + 2.08, 0), ROOF_D, seg=10)
rbox('banniere', (0.42, 0.26, 0.02), (0.23, DECK + 2.62, 0), RED, r=0.01, kind='fabric')
cyl('banniere-mon', 0.07, 0.024, (0.23, DECK + 2.62, 0), CREAM, rot=(math.pi / 2, 0, 0), seg=16)
print('yagura', export(os.path.join(OUT, 'yagura.glb'), bake=BAKE), 'faces')
