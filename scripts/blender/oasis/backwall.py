"""Ce qui tient au mur du fond de l'oasis, en un seul modèle (repère de la pièce, la face intérieure du mur en z = -3) : le cadre de l'arche sur les
dunes (claveaux d'enduit clair, clef de voûte de bois, deux montants, l'appui usé où le sable entre), les six poutres de palmier qui sortent du mur,
et le mors du dromadaire pendu à sa cheville (sangles de cuir cloutées, anneau de laiton, muserolle à pompons, glands et grelots)."""
from _lib import *

IN = -3.0
PLASTER, PLASTER_D, BEAM, BEAM_END, BEAM_RING = 0xe6c196, 0xcfa478, 0x8a6a44, 0xc89a62, 0xa47a4a
WOOD_D, LEATHER, LEATHER_D, BRASS, ROPE, RED, INDIGO, TASSEL, CREAM = 0x4f2f1a, 0xc4682c, 0x7a3e1c, 0xd9a84a, 0xd8c69a, 0xb5532c, 0x2a417d, 0xd79a2c, 0xefe0bc
ARCH = dict(x0=0.25, x1=1.95, top=2.45)
BACK_H = 3.1

reset()
cx, R = (ARCH['x0'] + ARCH['x1']) / 2, (ARCH['x1'] - ARCH['x0']) / 2
spring, r, N, z = ARCH['top'] - R, R + 0.07, 15, IN + 0.02
for i in range(N):
    if i == (N - 1) // 2:
        continue
    a = (i + 0.5) / N * math.pi
    rbox('claveau', (0.2, 0.13, 0.045), (cx + math.cos(a) * r, spring + math.sin(a) * r, z), PLASTER if i % 2 else PLASTER_D, r=0.022, seg=3, rot=(0, 0, a + math.pi / 2), kind='stone')
rbox('clef', (0.24, 0.22, 0.07), (cx, spring + r + 0.015, z + 0.008), BEAM_END, r=0.03, seg=3, kind='wood')
ell('clef_rosace', (0.035, 0.035, 0.012), (cx, spring + r + 0.015, z + 0.045), BRASS, seg=12)
for x in (ARCH['x0'] - 0.07, ARCH['x1'] + 0.07):
    rbox('montant', (0.13, spring - 0.3, 0.045), (x, (spring + 0.3) / 2, z), PLASTER, r=0.022, seg=3, kind='stone')
    rbox('imposte', (0.17, 0.06, 0.06), (x, spring - 0.01, z + 0.006), PLASTER_D, r=0.022, seg=3, kind='stone')
# les poutres de palmier du mur du fond
for x in (-2.7, -1.8, -0.9, 0.0, 2.35, 2.95):
    cyl('poutre', 0.06, 0.34, (x, BACK_H - 0.4, IN + 0.16), BEAM, rot=(math.pi / 2, 0, 0), seg=12, r_top=0.056, kind='wood')
    o = cyl('poutre_bout', 0.05, 0.012, (x, BACK_H - 0.4, IN + 0.333), BEAM_END, rot=(math.pi / 2, 0, 0), seg=12)
    paint_obj(o, lambda px, py, pz: BEAM_RING if 0.02 < math.hypot(px, pz) < 0.03 or math.hypot(px, pz) < 0.008 else None)
# le mors du dromadaire (agrandi de 1,3), pendu à sa cheville
i0 = begin()
cyl('cheville', 0.018, 0.14, (0, 0, 0.07), WOOD_D, rot=(math.pi / 2, 0, 0), seg=8, kind='wood')
ell('cheville_tete', (0.03, 0.03, 0.022), (0, 0, 0.14), WOOD_D, seg=10)
for s in (-1, 1):
    o = rbox('sangle', (0.034, 0.46, 0.014), (s * 0.07, -0.24, 0.12), LEATHER, r=0.006, seg=2, rot=(0, 0, s * -0.16), kind='leather')
    for k in range(5):
        y = -0.06 - k * 0.085
        ell('clou', (0.008, 0.008, 0.006), (s * (0.07 + (y + 0.24) * 0.16 * -1 * -1) + s * -0.0, y, 0.129), BRASS, seg=6)
tube('tetiere', [(-0.075, -0.12, 0.125), (-0.05, -0.06, 0.125), (0.0, -0.045, 0.125), (0.05, -0.06, 0.125), (0.075, -0.12, 0.125)], 0.012, LEATHER_D, seg=6, steps=3)
torus('muserolle', 0.1, 0.016, (0, -0.35, 0.115), LEATHER, rot=(math.pi / 2, 0, 0), seg=28, minor=6, kind='leather')
torus('anneau', 0.034, 0.008, (0, -0.47, 0.115), BRASS, rot=(math.pi / 2, 0, 0), seg=16, minor=5, kind='metal')
for k, x in enumerate((-0.07, 0.0, 0.07)):
    rock(f'pompon{k}', (x, -0.22 - k * 0.02, 0.14), (0.03, 0.032, 0.026), (RED, INDIGO, RED)[k], seed=k + 1, bump=0.15, kind='fabric')
for x in (-0.1, 0.1):
    cyl('fil', 0.004, 0.06, (x, -0.4, 0.115), ROPE, seg=5)
    ell('gland_tete', (0.016, 0.016, 0.016), (x, -0.432, 0.115), TASSEL, seg=8)
    lathe('gland', [(0.0001, -0.06), (0.012, -0.058), (0.022, -0.035), (0.018, -0.005), (0.0001, 0.0)], (x, -0.44, 0.115), TASSEL, seg=10, kind='fabric')
    ell('grelot', (0.018, 0.018, 0.018), (x, -0.515, 0.115), BRASS, seg=10)
end(i0, (-0.12, 2.05, IN + 0.01), (0, 0, 0), 1.3)
kinds(claveau='stone', montant='stone', poutre='wood', sangle='leather', muserolle='leather', anneau='metal', grelot='metal', clou='metal')
print(save('backwall', bake=BK(256)))
