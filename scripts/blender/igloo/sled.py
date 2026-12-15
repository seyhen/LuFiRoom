"""Le traîneau d'expédition : deux patins de bois à crosse recourbée, montants, rambarde, plateau de lattes, chargement bâché sanglé avec un
tapis roulé rouille et un peu de neige dessus, la corde de trait lovée devant, la pelle à neige qui s'appuie sur le flanc, un bidon d'essence.
Le patin va de x = -0,68 à 0,68, l'avant (les crosses) est en +x, les patins en z = ±0,22. Pied au sol."""
import os, math
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
reset()
for z in (-0.22, 0.22):
    rbox('patin', (1.25, 0.045, 0.055), (-0.05, 0.03, z), WOOD, r=0.018, seg=4, kind='wood')
    # la crosse : le patin monte en courbe et revient vers la rambarde
    sweep('crosse', [(0.55, 0.03, z), (0.66, 0.06, z), (0.72, 0.13, z), (0.7, 0.2, z), (0.62, 0.23, z)], 0.024, WOOD, r1=0.02, seg=8, sub=5, kind='wood')
    for x in (-0.5, -0.15, 0.2, 0.45):
        cyl('montant', 0.02, 0.2, (x, 0.14, z), WOOD, seg=10, bevel=0.006, kind='wood')
    link('rambarde', (-0.5, 0.37, z), (0.45, 0.37, z), 0.02, WOOD, seg=10)
    for x in (-0.5, 0.45):
        cyl('montant_h', 0.017, 0.14, (x, 0.3, z), WOOD, seg=8, kind='wood')
        ell('bout', (0.024, 0.024, 0.024), (x, 0.375, z), WOOD, seg=8)
    # une fixation de fer : petite bande qui serre le montant sur le patin
    for x in (-0.5, 0.45):
        rbox('ferrure', (0.05, 0.02, 0.07), (x, 0.065, z), STEEL_D, r=0.008, seg=3, kind='metal')
# le plateau de lattes, un bord un peu usé
for i, x in enumerate((-0.45, -0.25, -0.05, 0.15, 0.35)):
    rbox('latte', (0.14, 0.026, 0.54), (x, 0.25, 0), CRATE if i % 2 else 0xb88c56, r=0.01, seg=3, kind='wood')
# le chargement bâché, ses deux sangles de cuir à boucle de laiton
rbox('baches', (0.88, 0.32, 0.48), (-0.1, 0.42, 0), CANVAS, r=0.12, seg=6, kind='fabric')
rbox('bache_pli', (0.5, 0.06, 0.5), (-0.18, 0.585, 0), 0x66714b, r=0.03, seg=4, kind='fabric')
for x in (-0.32, 0.12):
    rbox('sangle', (0.045, 0.35, 0.5), (x, 0.42, 0), LEATHER_D, r=0.02, seg=4, kind='leather')
    rbox('boucle', (0.05, 0.04, 0.02), (x, 0.36, 0.255), BRASS, r=0.008, seg=3, kind='metal')
# le tapis de sol roulé rouille sur le dessus, sa sangle, un bidon d'essence à côté
cyl('tapis', 0.085, 0.46, (-0.1, 0.665, 0.02), RUST, rot=(math.pi / 2, 0, 0), seg=20, bevel=0.02, kind='fabric')
for dz in (-0.1, 0.1):
    torus('sangle_t', 0.088, 0.01, (-0.1, 0.665, 0.02 + dz), LEATHER_D, rot=(math.pi / 2, 0, 0), seg=20, minor=6)
# la neige qui a pris sur la bâche, en trois bosses
ell('neige', (0.16, 0.035, 0.18), (-0.37, 0.595, 0), SNOW, seg=14)
ell('neige2', (0.09, 0.025, 0.1), (0.2, 0.575, 0.12), SNOW, seg=12)
# la corde de trait : un lovage de trois tours sur la neige, devant les patins
for i, r in enumerate((0.11, 0.085, 0.06)):
    torus('corde', r, 0.016, (0.92, 0.018 + i * 0.026, 0), ROPE, seg=20, minor=6)
# l'attache de la corde, du bout des crosses jusqu'au lovage
link('trait', (0.62, 0.22, 0.0), (0.84, 0.06, 0.0), 0.014, ROPE, seg=6)
rbox('barre', (0.03, 0.03, 0.5), (0.64, 0.23, 0), WOOD, r=0.012, seg=3, kind='wood')
# la pelle à neige appuyée au flanc (côté caméra), lame orange, manche de bois, poignée en D de cuir
sh = Vector((0.42, 0.16, -0.38))
b = eul(0.45, 0, 0)
def put(o, loc):
    return place(o, tuple(sh + b @ Vector(loc)), b)
put(rbox('lame', (0.2, 0.22, 0.025), (0, 0, 0), ORANGE, r=0.02, seg=4), (0, -0.08, 0))
put(cyl('manche', 0.016, 0.45, (0, 0, 0), WOOD, seg=10, kind='wood'), (0, 0.24, 0))
put(rbox('poignee', (0.12, 0.028, 0.034), (0, 0, 0), LEATHER_D, r=0.012, seg=3), (0, 0.47, 0))
put(ell('neige3', (0.13, 0.03, 0.08), (0, 0, 0), SNOW, seg=10), (0, -0.17, 0.03))
n = export(os.path.join(OUT, 'sled.glb'), bake=BAKE, bake_ao=0.3, normal=0.5, pattern=0.4)
print('sled', n)
