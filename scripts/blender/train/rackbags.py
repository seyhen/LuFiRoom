"""Les bagages du filet au-dessus de la fenêtre : une grande valise de cuir à sangles et coins de laiton, un vanity bleu canard
à fermoirs dorés, une boîte à chapeau crème à couvercle bordeaux. Repère : le centre du filet (les rails à y = 0), face avant +z."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

OUT = os.path.join(os.path.dirname(__file__), '../../../public/models/train/')
LEATHER, LEATHER_D, BRASS, CREAM, ROSE = 0x8a5a3a, 0x5e3a26, 0xe2b25a, 0xf3e6cf, 0xd9536a
TEAL, TEAL_D, VELVET, GOLD = 0x2f6b6b, 0x235252, 0x8e2f3a, 0xe2b25a
PI2 = math.pi / 2


def case(px, py, pz, w, h, d, col, dark, rot=0.0, handle=0.06, label=True):
    c = lambda x, y, z: (px + x * math.cos(rot) + z * math.sin(rot), py + y, pz - x * math.sin(rot) + z * math.cos(rot))
    rr = (0, rot, 0)
    rbox('valise', (w, h, d), (px, py, pz), col, r=0.06, rot=rr, seg=6, kind='leather')
    # la ligne du couvercle (une rainure en bourrelet) et sa couture
    rbox('couvercle', (w + 0.012, 0.05, d + 0.012), c(0, h * 0.12, 0), dark, r=0.02, rot=rr, seg=3, kind='leather')
    for s in (-1, 1):
        rbox('sangle', (0.05, h + 0.016, d + 0.016), c(s * w * 0.3, 0, 0), dark, r=0.02, rot=rr, seg=3, kind='leather')
        ell('boucle', (0.028, 0.028, 0.012), c(s * w * 0.3, h * 0.12, d / 2 + 0.014), GOLD, rot=rr, seg=10, kind='metal')
        # les coins de laiton
        for t in (-1, 1):
            for u in (-1, 1):
                ell('coin', (min(0.04, h * 0.11),) * 3, c(t * (w / 2 - 0.02), u * (h / 2 - 0.02), s * (d / 2 - 0.02)), GOLD, seg=10, kind='metal')
    # la poignée : un arc de cuir sur deux attaches de laiton
    torus('poignee', handle, 0.014, c(0, h / 2 + 0.01, 0), LEATHER_D, rot=(0, rot, 0), seg=18, minor=6, kind='leather') if False else None
    for s in (-1, 1):
        ell('attache', (0.022, 0.016, 0.022), c(s * handle, h / 2 + 0.004, 0), GOLD, seg=8, kind='metal')
    bm_pts = []
    for i in range(9):
        a = math.pi * i / 8
        bm_pts.append(c(handle * math.cos(a), h / 2 + 0.01 + handle * 0.9 * math.sin(a), 0))
    tube('anse', bm_pts, 0.014, LEATHER_D, seg=7, kind='leather')
    if label:
        rbox('etiquette', (0.13, 0.085, 0.012), c(-w * 0.12, 0.0, d / 2 + 0.008), CREAM, r=0.006, rot=(0, rot, 0.2), seg=2, kind='fabric')
        cyl('timbre', 0.045, 0.012, c(w * 0.14, -h * 0.18, d / 2 + 0.008), ROSE, rot=(PI2, rot, 0), seg=18, kind='fabric')


reset()
case(-0.6, 0.18, 0, 0.95, 0.32, 0.36, LEATHER, LEATHER_D)
# le vanity bleu canard, à deux fermoirs dorés
case(0.35, 0.14, 0, 0.5, 0.25, 0.3, TEAL, TEAL_D, rot=-0.08, handle=0.05, label=False)
for s in (-1, 1):
    rbox('fermoir', (0.05, 0.04, 0.014), (0.35 + s * 0.12, 0.15, 0.16), GOLD, r=0.01, rot=(0, -0.08, 0), seg=3, kind='metal')
# la boîte à chapeau : corps crème, couvercle bordeaux à rebord, ruban doré noué, étiquette
lathe('chapeau', [(0.001, 0), (0.198, 0), (0.204, 0.012), (0.2, 0.3), (0.001, 0.3)], (1.05, 0.02, 0), CREAM, seg=28, kind='fabric')
lathe('couvercle', [(0.19, 0.27), (0.222, 0.276), (0.224, 0.325), (0.214, 0.345), (0.16, 0.358), (0.001, 0.36)], (1.05, 0.02, 0), VELVET, seg=28, kind='fabric')
cyl('ruban', 0.2065, 0.028, (1.05, 0.2, 0), GOLD, seg=28, kind='fabric')
ell('noeud', (0.045, 0.03, 0.025), (1.05, 0.22, 0.208), GOLD, seg=10, kind='fabric')
for s in (-1, 1):
    ell('noeud_b', (0.04, 0.02, 0.012), (1.05 + s * 0.05, 0.19, 0.21), GOLD, rot=(0, 0, s * 0.6), seg=8, kind='fabric')
cyl('sticker', 0.06, 0.01, (1.05 + 0.205 * math.sin(0.96), 0.14, 0.205 * math.cos(0.96)), 0xe2b25a, rot=(PI2, 0.96, 0), seg=18, kind='fabric')
ell('bouton', (0.03, 0.022, 0.03), (1.05, 0.39, 0), GOLD, seg=10, kind='metal')
# le filet lui-même (passe 2) : deux tringles de laiton à embouts, quatre consoles en volute vissées au mur, et le filet de cordes tendu entre
for z in (-0.12, 0.12):
    cyl('tringle', 0.02, 3.0, (0, 0, z), BRASS, rot=(0, 0, PI2), seg=12, kind='metal')
    for x in (-1.5, 1.5):
        ell('embout', (0.03, 0.03, 0.03), (x, 0, z), BRASS, seg=10, kind='metal')
for x in (-1.4, -0.45, 0.45, 1.4):
    rbox('platine', (0.08, 0.14, 0.02), (x, 0.06, -0.175), BRASS, r=0.01, seg=2, kind='metal')
    tube('console', [(x, 0.1, -0.17), (x, 0.06, -0.08), (x, 0.0, 0.0), (x, -0.02, 0.12)], 0.013, BRASS, seg=6)
    tube('console_jambe', [(x, -0.08, -0.17), (x, -0.04, -0.12), (x, 0.0, -0.12)], 0.011, BRASS, seg=6)
for k in range(5):
    z = -0.1 + k * 0.05
    cyl('corde', 0.006, 2.98, (0, -0.012 - 0.01 * math.sin(math.pi * k / 4), z), 0xc9a06a, rot=(0, 0, PI2), seg=5, kind='knit')
for k in range(31):
    cyl('corde_t', 0.005, 0.24, (-1.48 + k * 0.0987, -0.018, 0), 0xc9a06a, rot=(PI2, 0, 0), seg=5, kind='knit')
print('rackbags', export(OUT + 'rackbags.glb', bake=BK(256), normal=0.5, pattern=0.35))
