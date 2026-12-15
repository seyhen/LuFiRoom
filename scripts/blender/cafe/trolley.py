"""Le chariot à thé du café : plateau et claie de noyer, galerie de laiton à petits barreaux, poignée tournée avec son torchon, deux grandes roues
à rayons derrière, deux roulettes à chape devant, plaque de laiton. Le service (théière, cloche, tasses, livres, panier) reste dans CafeExtras.tsx.
Repère : le centre du chariot au sol, la poignée à -x, le plateau à y = 0,8."""
from deco import *

WALNUT, WALNUT_D, BRASS, SOOT, CREAM, NAVY, STEEL = 0x7a4228, 0x55291a, 0xe0a93c, 0x1f1a22, 0xfff1d8, 0x1d2f63, 0xe3e9ee
TOWEL = 0xfff1d8
Y = 0.8
reset()
rbox('plateau', (0.88, 0.06, 0.48), (0, Y - 0.0275, 0), WALNUT, r=0.028, seg=5)
rbox('claie', (0.86, 0.05, 0.46), (0, 0.29, 0), WALNUT, r=0.024, seg=5)
rbox('plaque', (0.16, 0.034, 0.012), (0.05, Y - 0.028, 0.2425), BRASS, r=0.005, seg=3)
# la galerie du plateau, sur trois côtés : une lisse de laiton, des barreaux, une boule à chaque angle
for z in (-0.225, 0.225):
    tube('lisse', [(-0.43, Y + 0.05, z), (0.0, Y + 0.05, z), (0.43, Y + 0.05, z)], 0.017, BRASS, seg=10, steps=2)
tube('lisse', [(0.43, Y + 0.05, -0.225), (0.43, Y + 0.05, 0.0), (0.43, Y + 0.05, 0.225)], 0.017, BRASS, seg=10, steps=2)
for x in (-0.43, 0.43):
    for z in (-0.225, 0.225):
        ell('boule', (0.03, 0.03, 0.03), (x, Y + 0.05, z), BRASS, seg=8)
# les lisses de la claie, sur trois côtés (le bout de devant reste libre : les livres dépassent un peu)
for z in (-0.212, 0.212):
    tube('lisse_claie', [(-0.405, 0.337, z), (0.0, 0.337, z), (0.39, 0.337, z)], 0.013, BRASS, seg=8, steps=2)
tube('lisse_claie', [(-0.405, 0.337, -0.212), (-0.405, 0.337, 0.0), (-0.405, 0.337, 0.212)], 0.013, BRASS, seg=8, steps=2)
# les montants : devant jusqu'à la chape, derrière jusqu'à l'axe des roues et la poignée
for z in (-0.2, 0.2):
    cyl('montant_av', 0.024, 0.7, (0.39, 0.45, z), BRASS, seg=12)
    cyl('montant_ar', 0.024, 0.93, (-0.39, 0.615, z), BRASS, seg=12)
    for y in (0.3, Y):
        torus('collet', 0.03, 0.012, (0.39, y + (0.026 if y == Y else 0.016), z), BRASS, seg=14, minor=5)
        torus('collet', 0.03, 0.012, (-0.39, y + (0.026 if y == Y else 0.016), z), BRASS, seg=14, minor=5)
# la poignée de noyer tournée, ses bouts à boule de laiton, ses viroles
lathe('poignee', [(0.0001, -0.235), (0.02, -0.235), (0.03, -0.2), (0.026, -0.14), (0.03, 0.0), (0.026, 0.14), (0.03, 0.2), (0.02, 0.235), (0.0001, 0.235)],
      (-0.39, 1.08, 0), WALNUT, rot=(math.pi / 2, 0, 0), seg=14)
for z in (-0.2328, 0.2328):
    ell('bout', (0.034, 0.034, 0.034), (-0.39, 1.08, z), BRASS, seg=10)
for z in (-0.125, 0.125):
    torus('virole', 0.031, 0.01, (-0.39, 1.08, z), BRASS, rot=(math.pi / 2, 0, 0), seg=14, minor=5)
# le torchon de coton qui pend à la poignée
rbox('torchon_av', (0.014, 0.2, 0.15), (-0.355, 0.985, -0.09), TOWEL, r=0.006, seg=3, rot=(0, 0, 0.03))
rbox('torchon_ar', (0.014, 0.15, 0.15), (-0.425, 1.01, -0.09), TOWEL, r=0.006, seg=3, rot=(0, 0, -0.03))
rbox('torchon_haut', (0.09, 0.016, 0.15), (-0.39, 1.1, -0.09), TOWEL, r=0.004, seg=2)
rbox('rayure', (0.0155, 0.02, 0.15), (-0.355, 0.9, -0.09), NAVY, r=0.006, seg=3, rot=(0, 0, 0.03))
# les grandes roues à rayons : pneu, jante crème, huit rayons de laiton, moyeu ; l'essieu les relie
tube('essieu', [(-0.39, 0.15, -0.29), (-0.39, 0.15, 0.0), (-0.39, 0.15, 0.29)], 0.014, STEEL, seg=8, steps=2)
for z in (-0.26, 0.26):
    torus('pneu', 0.135, 0.03, (-0.39, 0.15, z), SOOT, rot=(math.pi / 2, 0, 0), seg=32, minor=8)
    torus('jante', 0.1, 0.014, (-0.39, 0.15, z), CREAM, rot=(math.pi / 2, 0, 0), seg=32, minor=6)
    cyl('moyeu', 0.045, 0.04, (-0.39, 0.15, z), BRASS, rot=(math.pi / 2, 0, 0), seg=14, bevel=0.007)
    ell('capuchon', (0.03, 0.03, 0.02), (-0.39, 0.15, z + (0.02 if z > 0 else -0.02)), BRASS, seg=8)
    for k in range(6):
        a = k / 6 * math.tau + 0.2
        tube('rayon', [(-0.39 + math.cos(a) * 0.03, 0.15 + math.sin(a) * 0.03, z), (-0.39 + math.cos(a) * 0.1, 0.15 + math.sin(a) * 0.1, z)], 0.013, BRASS, seg=6, steps=1)
# les roulettes à chape, devant
for z in (-0.21, 0.21):
    cyl('roulette', 0.065, 0.048, (0.39, 0.06, z), SOOT, rot=(math.pi / 2, 0, 0), seg=18, bevel=0.009)
    cyl('moyeu_r', 0.03, 0.07, (0.39, 0.06, z), BRASS, rot=(math.pi / 2, 0, 0), seg=10, bevel=0.005)
    for dz in (-0.036, 0.036):
        rbox('chape', (0.02, 0.085, 0.014), (0.39, 0.1025, z + dz), BRASS, r=0.006, seg=3)
    rbox('plaque_chape', (0.07, 0.02, 0.09), (0.39, 0.15, z), BRASS, r=0.009, seg=3)
# des barreaux à la galerie, deux volutes de laiton sous les coins du plateau
for z in (-0.225, 0.225):
    for k in range(7):
        tube('barreau', [(-0.36 + k * 0.12, Y + 0.02, z), (-0.36 + k * 0.12, Y + 0.05, z)], 0.009, BRASS, seg=6, steps=1)
kinds(plateau='wood', claie='wood', poignee='wood', torchon='fabric', rayure='fabric', pneu='leather', roulette='leather')
for p in ('plaque', 'lisse', 'boule', 'montant', 'collet', 'bout', 'virole', 'essieu', 'rayon', 'moyeu', 'capuchon', 'chape', 'barreau', 'volute'):
    kinds(**{p: 'metal'})
print(save('trolley', bake=256))
