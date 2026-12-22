"""Le bureau du journal de bord (avant gauche) : un plateau de chêne clair à chant mouluré, quatre pieds fuselés à bague, une
traverse, un tiroir à bouton de laiton, une tablette basse avec deux vieux journaux empilés ; dessus, le journal ouvert (couverture
de cuir, deux pages, les lignes déjà écrites à gauche, un signet rouge, une tache d'encre), l'encrier de verre bleu et son bouchon de
liège, la cire à cacheter et son cachet, le pied du sablier (son verre est dans le TSX), un plumier de bois. Repère : celui du groupe
de LogDesk.tsx avant l'échelle DS (pied du bureau à l'origine, plateau à TOP = 0,64). La plume et les lignes qu'elle écrit restent
dans le TSX."""
from _lib import *
reset()
TOP = 0.64
PAGE = TOP + 0.054
INK = (0.36, -0.12)
rbox('plateau', (0.95, 0.05, 0.58), (0, TOP - 0.025, 0), OAK_P, r=0.02, seg=4, kind='wood')
rbox('chant', (0.97, 0.02, 0.6), (0, TOP - 0.052, 0), OAK, r=0.008, seg=2, kind='wood')
LEG = [(0.0001, 0), (0.02, 0), (0.024, 0.03), (0.028, 0.2), (0.03, 0.42), (0.036, 0.45), (0.036, 0.47), (0.032, 0.5), (0.034, TOP - 0.06), (0.0001, TOP - 0.06)]
for x, z in ((-0.4, -0.22), (0.4, -0.22), (-0.4, 0.22), (0.4, 0.22)):
    lathe('pied', LEG, (x, 0, z), OAK_D, seg=12, kind='wood')
rbox('ceinture', (0.86, 0.09, 0.5), (0, TOP - 0.1, 0), OAK, r=0.015, seg=2, kind='wood')
rbox('tiroir', (0.3, 0.07, 0.03), (0.12, TOP - 0.1, 0.26), OAK_P, r=0.012, seg=3, kind='wood')
ell('bouton', (0.022, 0.022, 0.02), (0.12, TOP - 0.1, 0.28), BRASS, seg=10, kind='metal')
# la tablette basse et deux vieux journaux
rbox('tablette', (0.84, 0.03, 0.46), (0, 0.16, 0), OAK_D, r=0.01, seg=2, kind='wood')
for k, (c, ry) in enumerate(((LEATHER_D, 0.1), (NAVY, -0.15))):
    with grp((-0.18, 0.175 + k * 0.045, 0.02), ry=ry):
        rbox('vieux', (0.3, 0.04, 0.22), (0, 0.02, 0), c, r=0.012, seg=3, kind='leather')
        rbox('vieux_p', (0.29, 0.028, 0.205), (0.006, 0.02, 0), 0xe9dcc0, r=0.006, seg=2, kind='fabric')
# le journal ouvert
with grp((-0.03, 0, 0.02), ry=-0.06):
    rbox('couverture', (0.62, 0.03, 0.4), (0, TOP + 0.015, 0), LEATHER_D, r=0.012, seg=3, kind='leather')
    for s in (-1, 1):
        rbox('page', (0.29, 0.022, 0.36), (s * 0.145, PAGE - 0.011, 0), 0xf4ecd6, r=0.008, seg=2, rot=(0, 0, -s * 0.02), kind='fabric')
    ell('pli', (0.012, 0.012, 0.18), (0, PAGE - 0.012, 0), 0xd9ccb0, seg=8)
    for i, w in enumerate((0.18, 0.2, 0.15, 0.2, 0.12, 0.19)):
        rbox('ligne', (w, 0.004, 0.009), (-0.27 + w / 2 + 0.03, PAGE + 0.004, -0.12 + i * 0.05), NAVY_D, r=0.002, seg=1)
    rbox('signet', (0.012, 0.003, 0.105), (-0.004, PAGE + 0.0055, 0.1275), RED, r=0.001, seg=1, kind='fabric')
    rbox('signet_b', (0.014, 0.027, 0.004), (-0.004, PAGE - 0.011, 0.182), RED, r=0.001, seg=1, kind='fabric')
    ell('tache', (0.016, 0.002, 0.011), (0.22, PAGE + 0.001, 0.15), NAVY_D, seg=10)
# l'encrier, son bouchon de liège posé à côté, une goutte au col
lathe('encrier', [(0.0001, 0), (0.05, 0), (0.056, 0.02), (0.052, 0.06), (0.03, 0.075), (0.026, 0.09), (0.03, 0.1), (0.0001, 0.1)], (INK[0], TOP, INK[1]), NAVY, seg=18)
cyl('encre', 0.02, 0.004, (INK[0], TOP + 0.1, INK[1]), 0x10182a, seg=12)
cyl('bouchon', 0.022, 0.03, (0.36, TOP + 0.015, 0.14), ROPE, seg=10, bevel=0.004, kind='wood')
ell('goutte', (0.008, 0.012, 0.006), (INK[0] + 0.03, TOP + 0.07, INK[1] + 0.02), 0x10182a, seg=6)
# la cire à cacheter et son cachet
rbox('cire', (0.014, 0.014, 0.09), (0.41, TOP + 0.007, 0.06), RED, r=0.005, seg=2, rot=(0, 0.2, 0))
lathe('cachet', [(0.0001, 0), (0.024, 0), (0.024, 0.008), (0.012, 0.014), (0.01, 0.05), (0.016, 0.06), (0.0001, 0.065)], (0.4, TOP, -0.03), BRASS, seg=12, kind='metal')
# le plumier
with grp((0.1, TOP, -0.23), ry=0.05):
    rbox('plumier', (0.34, 0.03, 0.07), (0, 0.015, 0), OAK, r=0.01, seg=2, kind='wood')
    rbox('creux', (0.3, 0.012, 0.04), (0, 0.026, 0), OAK_D, r=0.006, seg=2, kind='wood')
    cyl('crayon', 0.007, 0.2, (0.02, 0.036, 0), RED, rot=(0, 0, PI2), seg=6)
# le pied du sablier (le verre est dans le TSX) : deux disques de laiton, trois montants, le sable
with grp((-0.415, TOP, -0.215), s=1.25):
    for y in (0.006, 0.114):
        cyl('disque', 0.042, 0.012, (0, y, 0), BRASS, seg=18, bevel=0.003, kind='metal')
    for i in range(3):
        a = i / 3 * TAU + 0.5
        lathe('montant', [(0.0001, 0.012), (0.006, 0.012), (0.0045, 0.03), (0.006, 0.06), (0.0045, 0.09), (0.006, 0.108), (0.0001, 0.108)], (math.cos(a) * 0.034, 0, math.sin(a) * 0.034), OAK_D, seg=6)
    ell('sable', (0.022, 0.012, 0.022), (0, 0.022, 0), 0xe0c890, seg=10)
    cyl('sable_h', 0.018, 0.018, (0, 0.082, 0), 0xe0c890, r_top=0.004, seg=10)
save('logdesk', bake=256, normal=0.4, pattern=0.25, bake_ao=0.45)
