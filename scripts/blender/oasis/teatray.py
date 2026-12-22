"""Le thé à la menthe de l'oasis : le pied pliant en X (deux croisillons de bois tourné, moyeux de fer, planchette ronde), le plateau de cuivre
(fond, rebord roulé, poignées), la théière d'argent à long bec (pied, panse côtelée, bague de laiton, épaule, couvercle en dôme, fleuron, bec en S,
anse), le pain de sucre dans son papier bleu ficelé, une coupelle de laiton à sucre, le bouquet de menthe ficelé, deux morceaux de sucre tombés.
Les verres (transparents), le dessus gravé du plateau (texture peinte) et la vapeur restent dans le TSX. Pied à y = 0, repère de `TeaTray`."""
from _lib import *

WOOD_D, IRON, COPPER, COPPER_D, SILVER, SILVER_D, BRASS = 0x4f2f1a, 0x3a3836, 0xc0663a, 0x9a4a28, 0xe0ddd2, 0xb4b1a6, 0xd9a84a
SUGAR, INDIGO, ROPE, MINT, MINT_D = 0xf6f0e2, 0x2a417d, 0xd8c69a, 0x5a9a46, 0x3f7a34
STAND_H = 0.34
TRAY_TOP = STAND_H + 0.0245  # le dessus du fond du plateau (le disque gravé du TSX est posé 0,006 au-dessus)

reset()
# --- le pied pliant : deux X de bois tourné (des fuseaux renflés au milieu), moyeux de fer, embouts, planchette ronde
for z in (-0.2, 0.2):
    for s in (-1, 1):
        o = lathe('pied', [(0.0001, -0.2), (0.016, -0.2), (0.02, -0.17), (0.017, -0.08), (0.021, 0.0), (0.017, 0.08), (0.02, 0.17), (0.016, 0.2), (0.0001, 0.2)],
                  (0, 0.17, z), WOOD_D, seg=10)
        turn(o, (0, 0, s * 0.5))
        ell('embout', (0.026, 0.016, 0.026), (s * 0.096, 0.012, z), WOOD_D, seg=10)
    cyl('moyeu', 0.026, 0.024, (0, 0.17, z), IRON, rot=(math.pi / 2, 0, 0), seg=12)
    ell('rivet', (0.012, 0.012, 0.008), (0, 0.17, z + (0.016 if z > 0 else -0.016)), BRASS, seg=8)
# la sangle de cuir qui retient le X ouvert
for s in (-1, 1):
    rbox('sangle', (0.012, 0.03, 0.42), (s * 0.085, 0.1, 0), 0x7a3e1c, r=0.006, seg=2)
cyl('planchette', 0.3, 0.024, (0, STAND_H - 0.0005, 0), WOOD_D, seg=36, bevel=0.008)
# --- le plateau : fond, rebord roulé, deux poignées en anse, des perles repoussées sur la tranche
cyl('plateau', 0.4, 0.025, (0, STAND_H + 0.012, 0), COPPER, seg=48, bevel=0.006, r_top=0.405)
torus('rebord', 0.398, 0.016, (0, TRAY_TOP + 0.004, 0), COPPER, seg=56, minor=8)
for a in range(24):
    t = a / 24 * math.tau
    ell('perle', (0.009, 0.007, 0.009), (math.cos(t) * 0.405, STAND_H + 0.012, math.sin(t) * 0.405), BRASS, seg=6)
for s in (-1, 1):
    o = torus('poignee', 0.05, 0.011, (s * 0.43, TRAY_TOP + 0.012, 0), COPPER_D, seg=16, minor=6)
    turn(o, (0, 0, s * 0.25))
# --- la théière (agrandie de 1,3 comme avant) : tout dans son repère, puis posée
i0 = begin()
lathe('panse', [(0.0001, 0.0), (0.062, 0.0), (0.07, 0.008), (0.075, 0.014), (0.095, 0.05), (0.1, 0.08), (0.094, 0.11), (0.075, 0.14), (0.056, 0.16), (0.054, 0.172), (0.0001, 0.172)],
      (0, 0, 0), SILVER, seg=32)
torus('pied_bague', 0.068, 0.007, (0, 0.008, 0), SILVER_D, seg=28, minor=6)
torus('bague', 0.098, 0.009, (0, 0.06, 0), BRASS, seg=32, minor=6)
for k in range(12):  # les côtes de la panse, en relief
    t = k / 12 * math.tau
    ell('cote', (0.012, 0.035, 0.012), (math.cos(t) * 0.092, 0.095, math.sin(t) * 0.092), SILVER, seg=8)
torus('col', 0.055, 0.008, (0, 0.17, 0), BRASS, seg=24, minor=6)
lathe('couvercle', [(0.0001, 0.0), (0.058, 0.0), (0.058, 0.008), (0.05, 0.03), (0.03, 0.05), (0.018, 0.056), (0.0001, 0.058)], (0, 0.172, 0), SILVER, seg=28)
lathe('fleuron', [(0.0001, 0.0), (0.012, 0.0), (0.02, 0.012), (0.014, 0.024), (0.006, 0.03), (0.014, 0.04), (0.012, 0.05), (0.0001, 0.056)], (0, 0.226, 0), BRASS, seg=14)
tube('bec', [(0.085, 0.05, 0), (0.13, 0.085, 0), (0.165, 0.15, 0), (0.185, 0.215, 0), (0.205, 0.235, 0)], 0.017, SILVER, seg=10, r_end=0.011, steps=5)
torus('bec_bague', 0.017, 0.006, (0.168, 0.16, 0), BRASS, rot=(0, 0, -0.5), seg=14, minor=5)
ell('bec_bout', (0.014, 0.01, 0.013), (0.207, 0.237, 0), SILVER_D, seg=10)
tube('anse', [(-0.07, 0.045, 0), (-0.12, 0.06, 0), (-0.15, 0.11, 0), (-0.14, 0.16, 0), (-0.09, 0.18, 0), (-0.05, 0.172, 0)], 0.012, SILVER_D, seg=8, steps=4)
for y in (0.08, 0.135):
    rbox('isolant', (0.024, 0.022, 0.03), (-0.148 + (0.005 if y > 0.1 else 0), y, 0), 0x1f130c, r=0.009, seg=3)
end(i0, (-0.06, TRAY_TOP + 0.006, 0.04), (0, 0.5, 0), 1.3)
# --- le pain de sucre dans son papier bleu, ficelé, debout au bord
lathe('sucre', [(0.0001, 0.0), (0.042, 0.0), (0.04, 0.03), (0.03, 0.075), (0.016, 0.1), (0.006, 0.112), (0.0001, 0.114)], (-0.27, TRAY_TOP + 0.006, -0.14), SUGAR, seg=18)
lathe('papier', [(0.0001, 0.0), (0.046, 0.0), (0.047, 0.03), (0.044, 0.058), (0.052, 0.066), (0.0001, 0.06)], (-0.27, TRAY_TOP + 0.004, -0.14), INDIGO, seg=18)
torus('ficelle', 0.045, 0.004, (-0.27, TRAY_TOP + 0.04, -0.14), ROPE, seg=18, minor=4)
# --- la coupelle de laiton et ses morceaux de sucre
lathe('coupelle', [(0.0001, 0.0), (0.03, 0.0), (0.033, 0.006), (0.06, 0.026), (0.064, 0.032), (0.058, 0.032), (0.03, 0.012), (0.0001, 0.01)], (0.13, TRAY_TOP + 0.005, -0.28), BRASS, seg=24)
for k, (dx, dz, ry) in enumerate([(-0.015, -0.01, 0.3), (0.018, 0.004, 1.1), (0.0, 0.02, 2.0), (-0.005, -0.004, 0.8)]):
    rbox('morceau', (0.022, 0.018, 0.022), (0.13 + dx, TRAY_TOP + 0.024 + (0.012 if k == 3 else 0), -0.28 + dz), SUGAR, r=0.005, seg=2, rot=(0, ry, 0))
# deux morceaux tombés sur le plateau (la trace d'usage)
rbox('morceau', (0.022, 0.018, 0.022), (0.3, TRAY_TOP + 0.015, -0.02), SUGAR, r=0.005, seg=2, rot=(0, 0.6, 0))
rbox('morceau', (0.022, 0.018, 0.022), (-0.33, 0.36, 0.17), SUGAR, r=0.005, seg=2, rot=(0, 1.3, 0))
# --- le bouquet de menthe couché sur le bord de devant, noué
i0 = begin()
for k in range(7):
    a = (k - 3) * 0.16
    tube('tige', [(0, 0.008, 0), (0.06 * math.cos(a), 0.012, 0.06 * math.sin(a)), (0.13 * math.cos(a), 0.016, 0.13 * math.sin(a))], 0.004, MINT_D, seg=5, steps=3)
    for j, t in enumerate((0.07, 0.1, 0.13)):
        for s in (-1, 1):
            leaf('menthe', (t * math.cos(a), 0.016 + j * 0.004, t * math.sin(a)), 0.042 - j * 0.006, 0.016, MINT if (k + j) % 2 else MINT_D,
                 rot=(-0.25, a + math.pi / 2 - s * 0.7, 0), thick=0.003, fold=0.2, seg=4)
torus('noeud', 0.014, 0.005, (0.01, 0.011, 0), ROPE, rot=(0, 0, math.pi / 2), seg=12, minor=4)
end(i0, (-0.2, TRAY_TOP + 0.002, 0.26), (0, 2.2, 0))
kinds(pied='wood', embout='wood', planchette='wood', moyeu='metal', rivet='metal', sangle='leather', plateau='metal', rebord='metal', perle='metal', poignee='metal',
      panse='metal', pied_bague='metal', bague='metal', cote='metal', col='metal', couvercle='metal', fleuron='metal', bec='metal', anse='metal',
      sucre='fabric', papier='fabric', coupelle='metal')
print(save('teatray', bake=BK(256)))
