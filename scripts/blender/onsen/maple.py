"""L'érable du Japon de la cour (repère de Maple dans Garden.tsx : pied du tronc au sol, en (2,75, 0, -2,75)) : un tronc qui se tord et
s'incline vers le bassin, ses charpentières qui montent jusque dans chaque masse de feuillage, les racines qui affleurent dans un
coussin de mousse, un peu d'écorce claire (les lichens) et un nichoir de bois accroché à la fourche. Les masses de feuillage (`Foliage`),
la pluie de feuilles et le rebond restent dans le TSX."""
from _lib import *

reset()
BARK, BARK_L, LICHEN = 0x4a3a30, 0x5e4a3c, 0x9aa47a
# les masses de feuillage (TSX) : [x, bas, z, demi-largeur, hauteur]
CANOPY = [(-1.3, 2.25, 0.75, 0.48, 0.55), (-0.55, 2.5, 0.35, 0.6, 0.7), (0.1, 2.4, -0.2, 0.5, 0.6), (-0.95, 2.95, 0.0, 0.52, 0.6),
          (-0.2, 3.1, 0.45, 0.48, 0.55), (-1.7, 2.65, 1.05, 0.36, 0.42), (0.35, 2.9, 0.35, 0.4, 0.48), (-0.6, 2.15, 1.1, 0.4, 0.42),
          (-0.4, 3.45, -0.05, 0.36, 0.4)]
# le tronc : il part droit, se tord, s'incline vers le bassin (-x, +z)
trunk = [(0, -0.05, 0), (0.02, 0.5, 0.02), (-0.08, 1.0, 0.06), (-0.22, 1.45, 0.12), (-0.32, 1.8, 0.2)]
tube('tronc', trunk, 0.14, 0.085, BARK, seg=12, kind='wood_v')
# les charpentières : de la fourche vers le cœur bas de chaque masse
fork = Vector((-0.3, 1.75, 0.18))
for i, (x, y, z, w, h) in enumerate(CANOPY):
    end = Vector((x, y + h * 0.25, z))
    mid = fork.lerp(end, 0.5) + Vector((0.08 * ((i % 3) - 1), 0.18, -0.05 * (i % 2)))
    tube('branche', [tuple(fork + Vector((0, -0.05, 0))), tuple(mid), tuple(end)], 0.07 - 0.004 * (i % 4), 0.022, BARK if i % 3 else BARK_L, seg=8, kind='wood_v')
    # une rameau secondaire qui part de la branche
    tip = end + Vector((w * 0.5 * (1 if i % 2 else -1), h * 0.15, w * 0.3))
    tube('rameau', [tuple(mid), tuple(mid.lerp(tip, 0.5) + Vector((0, 0.08, 0))), tuple(tip)], 0.03, 0.012, BARK, seg=6, kind='wood_v')
# les racines qui affleurent en éventail
for a in (0.4, 1.5, 2.6, 3.8, 5.0):
    tube('racine', [(math.cos(a) * 0.08, 0.16, math.sin(a) * 0.08), (math.cos(a) * 0.22, 0.05, math.sin(a) * 0.22), (math.cos(a) * 0.38, -0.01, math.sin(a) * 0.38)], 0.07, 0.025, BARK, seg=8, kind='wood_v')
# des plaques de lichen sur l'écorce
for y, a in ((0.45, 0.6), (0.9, 2.0), (1.3, 0.2)):
    ell('lichen', (0.05, 0.07, 0.02), (math.cos(a) * 0.12 - y * 0.12, y, math.sin(a) * 0.12 + y * 0.05), LICHEN, rot=(0, -a + PI2, 0), seg=10)
# le coussin de mousse au pied et deux pierres
ell('mousse', (0.5, 0.05, 0.44), (0, 0.0, 0), MOSS, seg=24, kind='fabric')
ell('mousse2', (0.25, 0.05, 0.2), (0.25, 0.02, 0.3), MOSS_D, seg=16, kind='fabric')
rock('pierre', (0.42, 0, -0.1), (0.16, 0.12, 0.13), 0x868b92, ry=0.5, seed=3, sub=2)
# un petit nichoir de bois accroché à la fourche, son toit de cèdre et son trou rond
n = Grp((-0.22, 1.25, 0.24), ry=0.7)
rbox('nichoir', (0.14, 0.18, 0.13), n.p((0, 0, 0)), HINOKI, r=0.025, rot=n.r(), seg=3, kind='wood')
rbox('nichoir_toit', (0.19, 0.03, 0.18), n.p((0, 0.105, 0)), CEDAR, r=0.012, rot=n.r((0, 0, 0)), seg=2, kind='wood')
cyl('nichoir_trou', 0.025, 0.01, n.p((0, 0.03, 0.066)), INK, rot=n.r((PI2, 0, 0)), seg=12)
cyl('nichoir_perchoir', 0.006, 0.05, n.p((0, -0.025, 0.085)), HINOKI_D, rot=n.r((PI2, 0, 0)), seg=6)
torus('nichoir_corde', 0.05, 0.006, n.p((0, 0.12, -0.02)), 0xb8a45c, rot=n.r((0, 0, 0)), seg=12, minor=4)
save('maple', bake=256)
