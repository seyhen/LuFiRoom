"""Le coin lecture et les objets posés au sol, en un modèle : le guéridon tourné et sa pile de livres, le pied du lampadaire, l'échelle aux
plaids, le repose-pieds capitonné, la pile de livres d'art et sa tasse, le panier de dessins roulés. L'abat-jour (qui luit) et le chat
sont à part. Repère : celui de la pièce (coordonnées du monde), le sol à y = 0."""
from _lib import *

reset()
rnd = random.Random(7)
# ---- le guéridon : trois pieds galbés, fût en balustre, plateau à bord roulé
gx, gz = -2.2, 2.55
for k in range(3):
    a = k * math.tau / 3 + 0.5
    d = (math.cos(a), math.sin(a))
    sweep('patte', [(gx + d[0] * 0.03, 0.2, gz + d[1] * 0.03), (gx + d[0] * 0.1, 0.15, gz + d[1] * 0.1), (gx + d[0] * 0.17, 0.05, gz + d[1] * 0.17), (gx + d[0] * 0.235, 0.022, gz + d[1] * 0.235)], 0.03, OAK_D, r1=0.02, seg=10, kind='wood')
    ell('sabot', (0.024, 0.016, 0.024), (gx + d[0] * 0.235, 0.016, gz + d[1] * 0.235), BRASS, seg=10, kind='metal')
lathe('fut', [(0.001, 0.1), (0.03, 0.1), (0.045, 0.13), (0.055, 0.2), (0.035, 0.25), (0.03, 0.29), (0.055, 0.35), (0.05, 0.42), (0.03, 0.47), (0.04, 0.5), (0.09, 0.54), (0.1, 0.565), (0.001, 0.565)], (gx, 0, gz), OAK_D, seg=24, kind='wood_v')
torus('bague', 0.036, 0.009, (gx, 0.27, gz), BRASS, seg=20, minor=6, kind='metal')
lathe('plateau', [(0.001, 0), (0.215, 0), (0.245, 0.012), (0.25, 0.03), (0.235, 0.044), (0.22, 0.038), (0.001, 0.036)], (gx, 0.562, gz), OAK, seg=34, kind='wood')
y = 0.6
for w, h, d, c, a in ((0.27, 0.045, 0.19, TERRA, 0.0), (0.24, 0.036, 0.17, CREAM, 0.3), (0.21, 0.04, 0.16, PRUSS, -0.15)):
    book(gx - 0.04, y, gz - 0.03, w, h, d, c, a + 0.6)
    y += h + 0.002
# les lunettes rondes posées dessus, un marque-page
for s in (-1, 1):
    torus('lunette', 0.023, 0.0045, (gx - 0.04 + s * 0.026, y + 0.006, gz - 0.01 - s * 0.014), BRASS, seg=16, minor=5)
link('pont', (gx - 0.048, y + 0.008, gz - 0.006), (gx - 0.032, y + 0.008, gz - 0.014), 0.004, BRASS, seg=5)
mug(gx + 0.15, 0.6, gz + 0.09, BLUSH, -0.5, r=0.042, h=0.08)
# ---- le pied du lampadaire (le mât s'arrête sous l'abat-jour, à 1,44)
lx, lz = -1.75, 2.95
lathe('socle', [(0.001, 0), (0.17, 0), (0.185, 0.014), (0.18, 0.034), (0.12, 0.055), (0.05, 0.075), (0.03, 0.11), (0.001, 0.11)], (lx, 0, lz), STEEL, seg=30, kind='metal')
torus('socle_f', 0.165, 0.009, (lx, 0.043, lz), BRASS, seg=30, minor=6, kind='metal')
cyl('mat', 0.017, 1.42, (lx, 0.8, lz), BRASS, seg=14, kind='metal')
for yy, r in ((0.12, 0.03), (0.75, 0.028), (1.4, 0.03)):
    ell('noeud', (r, r * 0.8, r), (lx, yy, lz), BRASS, seg=14, kind='metal')
link('tirette', (lx + 0.09, 1.44, lz + 0.05), (lx + 0.09, 1.2, lz + 0.05), 0.004, BRASS, seg=5)
ell('tirette_b', (0.014, 0.022, 0.014), (lx + 0.09, 1.19, lz + 0.05), OAK_D, seg=10)
# ---- l'échelle appuyée au mur : montants ronds, barreaux chevillés, deux plaids épais à glands
def E(y, z=0.0, out=0.0):
    a = 0.18
    return (-2.62 - math.sin(a) * y + math.cos(a) * out, math.cos(a) * y + math.sin(a) * out, 2.95 + z)
for z in (-0.21, 0.21):
    link('montant', E(0, z), E(1.92, z), 0.031, OAK, r1=0.026, seg=12, bevel=0.01)
    ell('bout', (0.03, 0.03, 0.03), E(1.92, z), OAK, seg=12, kind='wood')
    ell('patin', (0.036, 0.022, 0.036), (E(0, z)[0], 0.016, E(0, z)[2]), INK, seg=12)
for yy in (0.4, 0.85, 1.3, 1.7):
    link('barreau', E(yy, -0.23), E(yy, 0.23), 0.02, OAK_D, seg=10)
def plaid(yy, drop, c, c2):
    p = Vector(E(yy))
    ell('pli', (0.062, 0.036, 0.165), p + Vector((0, 0.022, 0)), c, seg=18, kind='knit')
    for s, k in ((1, 1.0), (-1, 0.72)):
        L = drop * k
        o = rbox('pan', (0.04, L, 0.33), (0, 0, 0), c, r=0.018, seg=3, kind='knit')
        put(o, p + Vector((s * 0.046, 0.01 - L / 2, 0)))
        for j in (0.62, 0.8):
            rbox('raie', (0.043, 0.026, 0.332), p + Vector((s * 0.046, 0.01 - L * j, 0)), c2, r=0.006, seg=1, kind='knit')
        for i in range(6):
            z = -0.135 + i * 0.054
            ell('gland', (0.014, 0.03, 0.017), p + Vector((s * 0.046, 0.0 - L - 0.022, z)), c2 if i % 2 else c, seg=8, kind='knit')
plaid(1.3, 0.4, TERRA, CREAM)
plaid(0.85, 0.3, CREAM, SAGE)
# ---- le repose-pieds : coussin ocre capitonné (creux aux boutons), passepoil, quatre pieds fuselés
px, pz = -0.5, 2.5
for i in range(4):
    a = i * PI / 2 + PI / 4 - 0.4
    link('pied_p', (px + math.cos(a) * 0.235, 0, pz + math.sin(a) * 0.235), (px + math.cos(a) * 0.19, 0.16, pz + math.sin(a) * 0.19), 0.015, OAK_D, r1=0.03, seg=12)
    ell('bague_p', (0.02, 0.014, 0.02), (px + math.cos(a) * 0.231, 0.02, pz + math.sin(a) * 0.231), BRASS, seg=10)
o = lathe('coussin', [(0.001, 0), (0.22, 0), (0.27, 0.02), (0.295, 0.06), (0.298, 0.11), (0.28, 0.155), (0.24, 0.185), (0.16, 0.2), (0.08, 0.203), (0.001, 0.203)], (0, 0, 0), OCHRE, seg=48, kind='fabric')
warp(o, lambda x, y, z: ((x * (1 + 0.022 * math.cos(12 * math.atan2(z, x))), y, z * (1 + 0.022 * math.cos(12 * math.atan2(z, x))))))
place(o, (px, 0.13, pz))
torus('passep', 0.29, 0.011, (px, 0.165, pz), OCHRE_D, seg=36, minor=7, kind='fabric')
torus('passep2', 0.272, 0.009, (px, 0.298, pz), OCHRE_D, seg=36, minor=7, kind='fabric')
for i in range(8):
    a = i * math.tau / 8
    ell('clou', (0.013, 0.013, 0.013), (px + math.cos(a) * 0.3, 0.215, pz + math.sin(a) * 0.3), BRASS, seg=8, kind='metal')
# ---- la pile de livres d'art et la tasse dessus ; un livre ouvert à côté
bx, bz = 0.2, 2.82
y = 0.0
for w, h, d, c, a in ((0.38, 0.055, 0.28, PRUSS, 0.2), (0.34, 0.045, 0.26, SAGE, 0.45), (0.33, 0.06, 0.24, CREAM, 0.15), (0.29, 0.042, 0.21, TERRA, 0.5)):
    book(bx, y, bz, w, h, d, c, a, page=PAPER if c != CREAM else 0xd8c8a4)
    y += h + 0.002
mug(bx + 0.03, y, bz, WHITE, -0.6, r=0.045, h=0.085)
# ---- le panier de dessins roulés, tressé, à deux anses
kx, kz = 2.55, 0.55
o = lathe('panier', [(0.001, 0), (0.14, 0), (0.16, 0.02), (0.185, 0.18), (0.19, 0.34), (0.198, 0.36), (0.18, 0.365), (0.17, 0.33), (0.15, 0.04), (0.001, 0.04)], (kx, 0, kz), 0xc9a26a, seg=30, kind='fabric')
for i in range(8):
    yy = 0.025 + i * 0.043
    torus('tresse', 0.163 + 0.026 * min(1, yy / 0.2), 0.0125, (kx, yy, kz), 0xd6b27c if i % 2 else 0xb98f58, seg=30, minor=6, kind='fabric')
torus('bord', 0.19, 0.019, (kx, 0.362, kz), OAK_D, seg=30, minor=8, kind='fabric')
for s in (-1, 1):
    put(torus('anse_p', 0.055, 0.013, (0, 0, 0), OAK_D, seg=18, minor=7), (kx + s * 0.195, 0.385, kz), 0, 0, PI / 2)
for x, z, h, tx, tz, c in ((0.05, 0.03, 0.64, 0.08, 0.03, CREAM), (-0.06, 0.05, 0.74, -0.09, 0.05, PAPER), (0.03, -0.07, 0.57, 0.1, -0.07, 0xc9d8e4), (-0.05, -0.05, 0.66, -0.06, -0.08, CREAM), (0.0, 0.09, 0.52, 0.02, 0.12, BLUSH)):
    a, b = Vector((kx + x, 0.05, kz + z)), Vector((kx + x + tx, h, kz + z + tz))
    u = (b - a).normalized()
    o = hollow('rouleau', [(0.036, 0), (0.036, (b - a).length), (0.029, (b - a).length), (0.027, 0.2), (0.0001, 0.2)], (0, 0, 0), c, seg=14, kind='fabric')
    place(o, a, rot_to(u))
    place(torus('ruban', 0.037, 0.006, (0, 0, 0), TERRA if c != BLUSH else PRUSS, seg=14, minor=5), a + u * (b - a).length * 0.72, rot_to(u))
savev('nook', decimate=0.62)
