"""La cour enneigée : le bonhomme, la luge, le banc, le lampadaire, la pelle, le hibou (chicot, corps, tête), le sapin de Noël (ses paquets), les souches,
la branche tombée, les ronces, l'abri à bois et le chalet lointain. Couleurs de sommets, tous posés avec la même matière (out/materials.ts, `O.vc`) :
un seul tracé pour toute la cour. Pied de chaque objet à l'origine, au niveau de la neige."""
from _lib import *
SNOW, SNOW_D = 0xf5f8ff, 0xdfe8f6
PL, PL_D, PL_L = 0xb08d6e, 0x8a6a52, 0xc6a585
IR, RED, RED_D, GRN = 0x453a40, 0xcf4a5a, 0xa8344f, 0x3f9474
CRM, COAL, CARROT, BRK, BRK_D = 0xfff4e6, 0x2e2a30, 0xf08a3c, 0x8a5e42, 0x6d4731
CUT, CUT_D = 0xf0c897, 0xc9945c
OUTDOOR = dict(VC, ao=0.4, foot=0.0)
snow = lambda r, p, seg=12: ell('neige', r, p, SNOW, seg=seg)


def loglike(a, b, r, col=BRK, seg=9, ends=True):
    """Une bûche : écorce, bouts clairs et leur cerne."""
    a, b = Vector(a), Vector(b)
    d = (b - a).normalized()
    link('buche', a, b, r, col, seg=seg, ends=False)
    if ends:
        for q, s in ((a, -1), (b, 1)):
            turn(cyl('bout', r * 0.9, 0.016, q + d * s * 0.004, CUT, seg=seg), along(d))
            turn(cyl('cerne', r * 0.5, 0.02, q + d * s * 0.005, CUT_D, seg=7), along(d))


def gift(p, sz, ry, paper, rib, snowy=True):
    w, h, d = sz
    with at(p, (0, ry, 0)):
        rbox('papier', sz, (0, h / 2, 0), paper, r=0.045, seg=3)
        rbox('ruban', (0.06, h + 0.016, d + 0.016), (0, h / 2, 0), rib, r=0.015, seg=2)
        rbox('ruban2', (w + 0.016, h + 0.022, 0.06), (0, h / 2, 0), rib, r=0.015, seg=2)
        with at((0, h + 0.07, 0), (-0.5, PI / 4, 0)):
            bow((0, 0, 0), 0.13, rib, mixc(rib, 0x000000, 0.15), tails=False)
        if snowy:
            snow((w * 0.28, 0.025, d * 0.24), (-w * 0.2, h + 0.005, -d * 0.2))


# ---- le bonhomme de neige (face à +z)
reset()
snow((0.62, 0.09, 0.62), (0, 0.02, 0), 20)
snow((0.47, 0.43, 0.47), (0, 0.36, 0), 26)
snow((0.35, 0.32, 0.35), (0, 0.95, 0), 24)
snow((0.245, 0.235, 0.24), (0, 1.41, 0), 22)
for sg in (-1, 1):
    ell('oeil', (0.03, 0.036, 0.02), (sg * 0.085, 1.47, 0.215), COAL, seg=10)
    ell('eclat', (0.009, 0.01, 0.008), (sg * 0.085 + 0.01, 1.482, 0.232), 0xffffff, seg=6)
    ell('joue', (0.045, 0.03, 0.016), (sg * 0.135, 1.385, 0.195), 0xf7b7bd, seg=10)
for i in range(5):
    a = -0.62 + i * 0.31
    ell('sourire', (0.016, 0.016, 0.014), (math.sin(a) * 0.115, 1.385 - math.cos(a) * 0.062, 0.232 - abs(a) * 0.02), COAL, seg=7)
link('carotte', (0, 1.425, 0.22), (0.02, 1.405, 0.44), 0.045, CARROT, 0.012, seg=10)
for y, z in ((1.12, 0.3), (0.99, 0.35), (0.85, 0.335)):
    ell('bouton', (0.036, 0.036, 0.022), (0, y, z), COAL, seg=10)
# les bras : des branches, avec leurs doigts ; une moufle au bout de celui de droite
for a, b, r in (((-0.28, 1.02, 0), (-0.7, 1.3, 0.06), 0.03), ((-0.6, 1.23, 0.04), (-0.66, 1.42, 0.03), 0.016), ((-0.62, 1.245, 0.045), (-0.8, 1.27, 0.12), 0.015), ((0.28, 1.02, 0), (0.64, 0.86, 0.14), 0.03)):
    link('branche', a, b, r, BRK_D, r * 0.6, seg=7)
ell('moufle', (0.075, 0.09, 0.06), (0.69, 0.82, 0.16), GRN, seg=12)
ell('pouce', (0.03, 0.05, 0.03), (0.63, 0.8, 0.21), GRN, seg=8)
torus('poignet', 0.05, 0.022, (0.645, 0.87, 0.14), CRM, rot=(0, 0, 0.8), seg=14, minor=6)
# l'écharpe : un gros tour, deux pans rayés et leurs franges
torus('echarpe', 0.215, 0.07, (0, 1.2, 0.0), RED, seg=28, minor=9)
for x, y, rz, L in ((0.12, 1.0, -0.12, 0.42), (0.2, 1.05, 0.22, 0.3)):
    with at((x, y, 0.33), (0.1, 0.25, rz)):
        rbox('pan', (0.13, L, 0.05), (0, 0, 0), RED, r=0.022, seg=3)
        for yy in (-0.28, 0.05):
            rbox('raie', (0.136, 0.045, 0.056), (0, yy * L, 0), CRM, r=0.015, seg=2)
        for fx in (-0.042, 0, 0.042):
            link('frange', (fx, -L / 2, 0), (fx, -L / 2 - 0.07, 0), 0.02, CRM, 0.024, seg=6)
# le bonnet à côtes, son revers et son pompon
ell('bonnet', (0.225, 0.2, 0.22), (0, 1.53, -0.02), RED, seg=20)
for i in range(9):
    a = i / 9 * TAU
    link('cote', (math.cos(a) * 0.218, 1.56, math.sin(a) * 0.213 - 0.02), (math.cos(a) * 0.1, 1.705, math.sin(a) * 0.1 - 0.02), 0.02, RED_D, 0.012, seg=5)
turn(torus('revers', 0.212, 0.05, (0, 1.565, -0.015), CRM, seg=26, minor=8), eul(-0.1, 0, 0))
ell('pompon', (0.085, 0.08, 0.085), (0, 1.77, -0.03), CRM, seg=12)
save('snowman', **OUTDOOR)

# ---- la luge et son paquet
reset()
for s in (-0.23, 0.23):
    tube('patin', curve([(-0.6, 0.05, s), (-0.2, 0.035, s), (0.25, 0.035, s), (0.46, 0.07, s), (0.58, 0.17, s), (0.6, 0.3, s), (0.52, 0.39, s), (0.42, 0.36, s), (0.41, 0.29, s)], 3), 0.032, RED, seg=7)
    for x in (-0.42, -0.06, 0.28):
        link('montant', (x, 0.05, s), (x, 0.2, s * 0.92), 0.028, RED_D, seg=7)
link('barre', (0.54, 0.36, -0.24), (0.54, 0.36, 0.24), 0.026, RED_D, seg=8)
for i, x in enumerate((-0.5, -0.32, -0.14, 0.04, 0.22)):
    rbox('latte', (0.155, 0.045, 0.62), (x, 0.225, 0), (0xe0b07c, 0xd4a06a, 0xeabf8e)[i % 3], r=0.02, seg=3)
tube('corde', curve([(0.55, 0.35, -0.22), (0.72, 0.24, -0.18), (0.92, 0.05, -0.05), (1.02, 0.03, 0.14), (0.92, 0.035, 0.32), (0.75, 0.12, 0.32), (0.55, 0.35, 0.22)]), 0.018, 0xe7d3a8, seg=5)
gift((-0.18, 0.25, -0.02), (0.4, 0.28, 0.34), 0.22, GRN, 0xf4c75a)
gift((0.2, 0.25, 0.1), (0.2, 0.17, 0.2), -0.4, 0xf3a3b8, CRM, False)
snow((0.09, 0.02, 0.12), (-0.5, 0.25, 0.18)); snow((0.75, 0.05, 0.36), (0, 0.0, 0), 14)
save('sled', **OUTDOOR)

# ---- le banc de rondins
reset()
for x in (-0.62, 0.62):
    loglike((x, 0.02, 0.17), (x, 0.44, 0.15), 0.075, BRK, ends=False)
    link('montant', (x, 0.0, -0.17), (x, 1.02, -0.28), 0.062, BRK_D, seg=9)
    link('accoudoir', (x, 0.68, -0.26), (x, 0.66, 0.2), 0.045, PL, seg=8)
    link('pied_acc', (x, 0.42, 0.17), (x, 0.66, 0.17), 0.035, BRK_D, seg=7)
    snow((0.14, 0.05, 0.13), (x, 0.02, 0.16))
for i, z in enumerate((-0.15, 0.0, 0.15)):
    rbox('assise', (1.56, 0.07, 0.14), (0, 0.46, z), (PL, PL_L, PL)[i], r=0.028, seg=3)
for i, y in enumerate((0.68, 0.88)):
    turn(rbox('dossier', (1.56, 0.15, 0.06), (0, y, -0.225 - (y - 0.46) * 0.1), (PL_L, PL)[i], r=0.028, seg=3), eul(-0.12, 0, 0))
turn(ell('coeur_g', (0.034, 0.052, 0.02), (-0.02, 0.89, -0.225), RED, seg=8), eul(0, 0, 0.75)); turn(ell('coeur_d', (0.034, 0.052, 0.02), (0.022, 0.89, -0.225), RED, seg=8), eul(0, 0, -0.75))
# les coussins de neige : posés en vagues sur l'assise et le dossier
for x, w in ((-0.34, 0.33), (0.02, 0.24)):
    snow((w, 0.065, 0.2), (x, 0.505, -0.03), 14)
snow((0.7, 0.045, 0.065), (0, 0.98, -0.285), 14)
# le thermos, la tasse émaillée et la moufle oubliée
lathe('thermos', [(0.001, 0), (0.05, 0), (0.055, 0.015), (0.055, 0.17), (0.04, 0.2), (0.001, 0.2)], (0.52, 0.5, -0.05), GRN, seg=12)
lathe('gobelet', [(0.001, 0.2), (0.042, 0.2), (0.042, 0.25), (0.032, 0.265), (0.001, 0.265)], (0.52, 0.5, -0.05), CRM, seg=12)
lathe('tasse', [(0.001, 0), (0.05, 0), (0.06, 0.02), (0.062, 0.1), (0.054, 0.1), (0.05, 0.075), (0.001, 0.075)], (0.36, 0.5, 0.1), RED, seg=12)
torus('anse', 0.032, 0.011, (0.43, 0.55, 0.1), RED, rot=(PI2, 0, 0), seg=10, minor=5)
save('bench', **OUTDOOR)

# ---- le lampadaire (la vitre dorée, à (0,4 ; 1,63 ; 0), reste dans le TSX : elle s'allume)
reset()
snow((0.26, 0.1, 0.26), (0, 0.03, 0), 14)
lathe('poteau', [(0.001, -0.05), (0.1, -0.05), (0.1, 0.16), (0.075, 0.22), (0.062, 0.6), (0.055, 2.05), (0.07, 2.09), (0.05, 2.14), (0.001, 2.15)], (0, 0, 0), BRK, seg=12)
link('potence', (-0.12, 1.99, 0), (0.52, 1.99, 0), 0.04, BRK_D, seg=8)
tube('fer', curve([(0.02, 1.62, 0), (0.1, 1.72, 0), (0.22, 1.8, 0), (0.3, 1.94, 0)], 3), 0.018, IR, seg=6)
snow((0.3, 0.045, 0.07), (0.22, 2.04, 0)); snow((0.085, 0.06, 0.085), (0, 2.15, 0))
with at((0.4, 1.62, 0)):
    link('chaine', (0, 0.2, 0), (0, 0.36, 0), 0.014, IR, seg=6)
    lathe('toit', [(0.001, 0.13), (0.16, 0.13), (0.175, 0.145), (0.12, 0.2), (0.06, 0.24), (0.03, 0.27), (0.001, 0.275)], (0, 0, 0), IR, seg=8)
    snow((0.13, 0.05, 0.13), (0, 0.215, 0), 10)
    for i in range(4):
        a = i * PI2 + PI / 4
        link('montant', (math.cos(a) * 0.135, -0.12, math.sin(a) * 0.135), (math.cos(a) * 0.135, 0.14, math.sin(a) * 0.135), 0.014, IR, seg=5)
    lathe('fond', [(0.001, -0.19), (0.05, -0.18), (0.09, -0.15), (0.155, -0.14), (0.155, -0.115), (0.001, -0.115)], (0, 0, 0), IR, seg=8)
with at((0.0, 1.5, 0.075)):                                         # le houx, son nœud
    for a in (0.5, 2.6, 3.9, 5.5):
        turn(ell('houx', (0.055, 0.12, 0.02), (math.cos(a) * 0.09, math.sin(a) * 0.09, 0.02), 0x2f7d5d if a < 3 else GRN, seg=8), eul(0, 0, a - PI2))
    bow((0, -0.03, 0.04), 0.14, RED, RED_D)
    for x, y in ((-0.03, 0.05), (0.03, 0.06), (0.0, 0.09)):
        ell('baie', (0.024, 0.024, 0.024), (x, y, 0.06), 0xe05a68, seg=8)
save('lamppost', **OUTDOOR)

# ---- la pelle plantée dans son tas
reset()
snow((0.4, 0.2, 0.32), (-0.12, 0, -0.18), 16); snow((0.25, 0.1, 0.2), (0.16, 0, -0.05), 12)
with at((0, 0, 0), (0, 0, -0.18)):
    grid('tole', lambda u, v: ((u - 0.5) * 0.4 * (1 - 0.18 * v), -0.05 + v * 0.44, 0.05 * (1 - (2 * u - 1) ** 2) * (0.5 + v)), 8, 4, RED, th=0.035)
    rbox('lame', (0.41, 0.045, 0.05), (0, -0.04, 0.02), 0xc9cdd6, r=0.018, seg=2)
    link('douille', (0, 0.32, 0.045), (0, 0.5, 0.03), 0.04, 0xc9cdd6, seg=8)
    link('manche', (0, 0.4, 0.035), (0, 1.14, 0.0), 0.03, 0xd9a873, seg=8)
    turn(torus('poignee', 0.08, 0.026, (0, 1.21, 0), RED_D, seg=16, minor=7), eul(PI2, 0, 0))
    snow((0.13, 0.04, 0.05), (0.02, 0.1, 0.08))
save('shovel', **OUTDOOR)

# ---- le hibou : le chicot, puis le corps et la tête à part (ils bougent)
reset()
lathe('chicot', [(0.001, -0.05), (0.33, -0.05), (0.27, 0.08), (0.21, 0.3), (0.185, 0.8), (0.175, 1.3), (0.2, 1.4), (0.17, 1.44), (0.12, 1.41), (0.001, 1.41)], (0, 0, 0), BRK, seg=14)
lathe('coupe', [(0.001, 1.425), (0.15, 1.425), (0.15, 1.435), (0.001, 1.44)], (0, 0, 0), CUT, seg=12)
for a, L in ((0.3, 0.36), (2.2, 0.32), (4.3, 0.36), (5.4, 0.3)):
    link('racine', (math.cos(a) * 0.14, 0.14, math.sin(a) * 0.14), (math.cos(a) * L, -0.03, math.sin(a) * L), 0.08, BRK_D, 0.04, seg=7)
for i in range(9):
    a = i / 9 * TAU
    link('ecorce', (math.cos(a) * 0.2, 0.25 + (i % 3) * 0.1, math.sin(a) * 0.2), (math.cos(a) * 0.178, 1.1 + (i % 2) * 0.15, math.sin(a) * 0.178), 0.018, BRK_D, seg=5)
turn(torus('noeud_bois', 0.055, 0.02, (0.13, 0.85, 0.14), BRK_D, seg=12, minor=6), along((0.66, 0, 0.75)))
turn(ell('trou', (0.045, 0.02, 0.045), (0.135, 0.85, 0.145), 0x3c2a22, seg=8), along((0.66, 0, 0.75)))
link('branche', (0.1, 0.95, -0.06), (0.5, 1.26, -0.12), 0.06, BRK_D, 0.035, seg=8)
link('rameau', (0.34, 1.14, -0.1), (0.42, 1.36, 0.0), 0.028, BRK_D, 0.016, seg=6)
snow((0.13, 0.04, 0.05), (0.38, 1.2, -0.1)); snow((0.1, 0.045, 0.09), (-0.1, 1.45, -0.07))
snow((0.42, 0.12, 0.4), (0.02, 0.0, 0.05), 16)
for i, a in enumerate((0.9, 1.5)):                                  # deux champignons de souche
    turn(ell('champignon', (0.09 - i * 0.015, 0.025, 0.07), (math.cos(a) * 0.215, 0.42 + i * 0.13, math.sin(a) * 0.215), 0xf0d2a6, seg=9), eul(0, -a, 0))
save('owl_stump', **OUTDOOR)

FE, FE_D, FE_L, OC = 0xa97f59, 0x745338, 0xc79d74, 0xf3e6cc
reset()
ell('corps', (0.215, 0.28, 0.2), (0, 0.28, 0), FE, seg=22)
ell('ventre', (0.165, 0.215, 0.09), (0, 0.255, 0.125), OC, seg=18)
for r in range(4):                                                   # le plastron en écailles
    n = 4 - (r % 2)
    for i in range(n):
        x = (i - (n - 1) / 2) * 0.066
        ell('plume', (0.026, 0.03, 0.012), (x, 0.36 - r * 0.062, 0.212 - abs(x) * 0.25 - abs(r - 1.4) * 0.008), FE_L, seg=8)
for sg in (-1, 1):
    turn(ell('aile', (0.06, 0.21, 0.15), (sg * 0.185, 0.29, -0.01), FE_D, seg=14), eul(0.12, 0, sg * 0.1))
    for i in range(3):
        turn(ell('remige', (0.03, 0.1, 0.045), (sg * (0.215 - i * 0.012), 0.2 - i * 0.045, 0.045 - i * 0.06), FE if i % 2 else FE_L, seg=8), eul(0.35, 0, sg * 0.08))
    for t in (-0.024, 0.0, 0.024):
        ell('serre', (0.018, 0.022, 0.045), (sg * 0.075 + t, 0.02, 0.15 - abs(t)), 0xe0a94f, seg=7)
turn(rbox('queue', (0.17, 0.045, 0.26), (0, 0.075, -0.18), FE_D, r=0.02, seg=2), eul(-0.5, 0, 0))
save('owl_body', **OUTDOOR)

reset()
ell('tete', (0.215, 0.18, 0.185), (0, 0, 0), FE, seg=22)
for sg in (-1, 1):
    turn(ell('disque', (0.115, 0.118, 0.05), (sg * 0.085, -0.005, 0.135), OC, seg=16), eul(0, sg * 0.25, 0))
    turn(torus('cerne', 0.1, 0.014, (sg * 0.087, -0.004, 0.158), FE_L, seg=20, minor=5), eul(PI2, 0, -sg * 0.25))
    ell('oeil', (0.06, 0.064, 0.03), (sg * 0.083, 0.006, 0.17), 0xf6b93f, seg=14)
    ell('pupille', (0.034, 0.038, 0.018), (sg * 0.081, 0.006, 0.19), 0x2a2224, seg=10)
    ell('eclat', (0.011, 0.012, 0.008), (sg * 0.081 + 0.012, 0.022, 0.207), 0xffffff, seg=6)
    link('sourcil', (sg * 0.035, 0.13, 0.155), (sg * 0.18, 0.105, 0.09), 0.026, FE_D, 0.016, seg=7)
    link('aigrette', (sg * 0.13, 0.1, 0.03), (sg * 0.19, 0.25, 0.0), 0.05, FE_D, 0.014, seg=8)
link('bec', (0, 0.005, 0.18), (0, -0.075, 0.205), 0.03, 0xe0a94f, 0.012, seg=8)
ell('calotte', (0.1, 0.05, 0.11), (0, 0.155, -0.02), FE_D, seg=10)
save('owl_head', **OUTDOOR)

# ---- les paquets sous le sapin du dehors, et une petite échelle de bois appuyée
reset()
gift((0.95, 0.02, 0.55), (0.36, 0.3, 0.36), 0.5, RED, 0xf4c75a)
gift((1.32, 0.02, -0.02), (0.3, 0.22, 0.3), -0.3, GRN, CRM)
gift((0.68, 0.02, 1.08), (0.24, 0.38, 0.24), 0.9, 0x4fb0bf, 0xf4c75a)
gift((0.25, 0.0, 1.32), (0.32, 0.2, 0.26), 0.2, 0xf3a3b8, CRM)
snow((1.45, 0.08, 1.45), (0, -0.02, 0), 22)
save('xmas_gifts', **OUTDOOR)

# ---- la souche, la branche, les ronces, le piquet
reset()
lathe('souche', [(0.001, -0.04), (0.38, -0.04), (0.31, 0.08), (0.26, 0.22), (0.25, 0.4), (0.235, 0.42), (0.001, 0.42)], (0, 0, 0), BRK, seg=16)
for i in range(10):
    a = i / 10 * TAU + 0.2
    link('ecorce', (math.cos(a) * 0.3, 0.06, math.sin(a) * 0.3), (math.cos(a) * 0.25, 0.39, math.sin(a) * 0.25), 0.022, BRK_D, seg=5)
for r, y, c in ((0.215, 0.425, CUT), (0.155, 0.43, CUT_D), (0.13, 0.434, CUT), (0.07, 0.438, CUT_D), (0.045, 0.442, CUT)):
    cyl('cerne', r, 0.02, (0, y, 0), c, seg=16)
for a, L in ((0.5, 0.52), (2.4, 0.48), (4.2, 0.5)):
    link('racine', (math.cos(a) * 0.2, 0.1, math.sin(a) * 0.2), (math.cos(a) * L, -0.02, math.sin(a) * L), 0.085, BRK_D, 0.04, seg=7)
snow((0.2, 0.075, 0.18), (-0.07, 0.45, -0.06), 14); snow((0.48, 0.07, 0.48), (0, 0.0, 0), 18)
for x, z, s in ((0.27, 0.2, 1.0), (0.34, 0.13, 0.7)):                 # deux petits champignons rouges
    link('pied_c', (x, 0.03, z), (x, 0.03 + 0.09 * s, z), 0.02 * s, CRM, seg=7)
    ell('chapeau', (0.05 * s, 0.034 * s, 0.05 * s), (x, 0.03 + 0.1 * s, z), RED, seg=10)
    ell('pois', (0.012 * s, 0.008 * s, 0.012 * s), (x + 0.02 * s, 0.03 + 0.128 * s, z + 0.02 * s), CRM, seg=6)
save('stump', **OUTDOOR)

reset()
tube('tronc', [(-0.9, 0.06, 0.05), (-0.45, 0.1, 0), (0.1, 0.09, 0.03), (0.6, 0.06, -0.04), (0.95, 0.05, -0.02)], [0.1, 0.095, 0.085, 0.07, 0.05], BRK, seg=9)
turn(cyl('bout', 0.088, 0.02, (-0.905, 0.06, 0.05), CUT, seg=9), along((-1, -0.05, 0.05)))
for a, b, r in (((0.2, 0.1, 0.02), (0.55, 0.42, 0.26), 0.05), ((-0.3, 0.12, 0), (-0.02, 0.42, -0.2), 0.045), ((0.42, 0.3, 0.17), (0.62, 0.34, 0.42), 0.025), ((-0.15, 0.27, -0.1), (0.1, 0.34, -0.02), 0.022)):
    link('rameau', a, b, r, BRK_D, r * 0.55, seg=7)
snow((0.5, 0.05, 0.09), (-0.15, 0.17, 0), 14); snow((0.28, 0.04, 0.06), (0.55, 0.125, -0.02)); snow((1.0, 0.05, 0.24), (0, -0.0, 0), 16)
save('branch', **OUTDOOR)

reset()
snow((0.44, 0.12, 0.4), (0, 0.02, 0), 16)
for i, (a, sp, h) in enumerate(((0, 0.3, 0.9), (1.2, 0.42, 1.0), (2.3, 0.3, 0.75), (3.6, 0.45, 0.95), (4.7, 0.28, 0.7), (5.6, 0.4, 0.85))):
    t = (math.cos(a) * sp * h, h, math.sin(a) * sp * h)
    m = (t[0] * 0.35, h * 0.5, t[2] * 0.35)
    tube('tige', [(0, 0, 0), m, t], [0.034, 0.026, 0.016], BRK_D, seg=6)
    for k in range(4):
        u = 0.5 + k * 0.15
        q = Vector(m).lerp(Vector(t), (u - 0.5) * 2 if u < 1 else 1)
        s = 1 if k % 2 else -1
        e = q + Vector((-math.sin(a) * 0.07 * s, 0.05, math.cos(a) * 0.07 * s))
        link('brin', q, e, 0.01, BRK_D, seg=4)
        ell('baie', (0.034, 0.034, 0.034), e, RED if k % 2 else 0xe05a68, seg=8)
    ell('baie', (0.038, 0.038, 0.038), t, RED, seg=8)
save('brambles', **OUTDOOR)

reset()
rbox('piquet', (0.15, 0.95, 0.15), (0, 0.32, 0), PL_D, r=0.045, seg=3)
snow((0.13, 0.08, 0.13), (0, 0.82, 0)); snow((0.24, 0.08, 0.24), (0, 0.0, 0))
torus('corde', 0.095, 0.02, (0, 0.6, 0), 0xe7d3a8, seg=12, minor=5)
save('stake', **OUTDOOR)

# ---- la barrière : un segment de 2 m (le TSX l'étire à la distance entre deux poteaux) : deux perches et leur neige, le long de +x
reset()
for y, dy in ((0.35, 0.02), (0.68, -0.03)):
    tube('perche', [(-0.1, y, 0.0), (0.5, y + dy, 0.01), (1.2, y - dy * 0.5, -0.01), (2.1, y, 0)], [0.05, 0.055, 0.05, 0.045], PL if dy > 0 else PL_L, seg=8)
snow((0.62, 0.035, 0.05), (0.7, 0.735, 0)); snow((0.35, 0.03, 0.045), (1.6, 0.735, 0)); snow((0.4, 0.028, 0.045), (1.3, 0.41, 0))
save('rail', **OUTDOOR)

reset()
rbox('poteau', (0.16, 1.15, 0.16), (0, 0.35, 0), PL_D, r=0.05, seg=3)
snow((0.14, 0.1, 0.14), (0, 0.95, 0), 12); snow((0.24, 0.08, 0.24), (0, 0.0, 0))
for y in (0.35, 0.68):
    torus('lien', 0.1, 0.022, (0, y, 0), 0xe7d3a8, seg=12, minor=5)
save('post', **OUTDOOR)

# ---- l'abri à bois, son billot (pied à (0,0,0) ; la face ouverte regarde +x)
reset()
for dx, h in ((-0.5, 1.74), (0.5, 1.4)):
    for dz in (-0.92, 0.92):
        link('poteau', (dx, -0.05, dz), (dx, h, dz), 0.075, PL_D, seg=9)
        snow((0.15, 0.07, 0.15), (dx, 0.0, dz))
for i in range(8):
    rbox('fond', (0.055, 1.6, 0.215), (-0.52, 0.8, -0.8 + i * 0.228), (PL_D, PL, PL_L)[(i * 2) % 3], r=0.022, seg=2)
for y in (0.3, 0.72, 1.14):
    rbox('cote', (1.0, 0.13, 0.05), (0, y, -0.94), PL, r=0.022, seg=2)
rbox('sol', (1.06, 0.08, 1.9), (0, 0.04, 0), PL_D, r=0.03, seg=2)
rbox('linteau', (0.1, 0.12, 2.0), (0.5, 1.33, 0), PL_D, r=0.035, seg=3)
for dz in (-0.72, 0.72):
    link('jambe_f', (0.5, 1.08, dz * 1.27), (0.5, 1.3, dz * 0.95), 0.035, PL_D, seg=7)
with at((0, 1.56, 0), (0, 0, -math.atan2(0.34, 1.0))):
    for i in range(7):
        rbox('planche', (1.4, 0.07, 0.3), (0, 0, -0.93 + i * 0.31), (PL, PL_L)[i % 2], r=0.025, seg=2)
    grid('neige', lambda u, v: ((u - 0.5) * 1.42, 0.05 + 0.23 * min(1, 5 * min(u, 1 - u) + 0.12) ** 0.5 * min(1, 7 * min(v, 1 - v) + 0.1) ** 0.5 + 0.02 * math.sin(v * 11) + 0.015 * math.sin(u * 7 + v * 5), (0.5 - v) * 2.24), 12, 18, SNOW)
    tube('bourrelet', [(0.7, 0.08 + 0.02 * math.sin(i * 1.9), -1.1 + i * 0.157) for i in range(15)], [0.085 + 0.025 * math.sin(i * 1.3) for i in range(15)], SNOW, seg=8)
    for i in range(9):
        L = 0.12 + hash(i + 3) * 0.17
        z = -0.92 + i * 0.23 + hash(i) * 0.05
        with at((0.72, 0.02, z), (0, 0, math.atan2(0.34, 1.0))):
            link('glacon', (0, 0.02, 0), (0, -L, 0), 0.035, 0xe4eefc, 0.01, seg=7)
rs = 0
for row in range(5):                                                 # la réserve de bûches
    n = 8 - max(0, row - 2)
    for k in range(n):
        rr = 0.092 * (0.88 + hash(row * 9 + k) * 0.24)
        z = -0.76 + (k + (row % 2) * 0.5) * 0.195
        if z > 0.8:
            continue
        x = (hash(row + k * 3) - 0.5) * 0.08
        y = 0.08 + rr + row * 0.17
        link('buche', (x - 0.3, y, z), (x + 0.33, y, z), rr, (BRK, BRK_D, 0x9a6b4b)[(row + k * 2) % 3], seg=9, ends=False)
        turn(cyl('bout', rr * 0.92, 0.014, (x + 0.332, y, z), CUT if (row + k) % 3 else 0xe6b985, seg=9), along((1, 0, 0)))
        turn(cyl('cerne', rr * 0.5, 0.018, (x + 0.333, y, z), CUT_D, seg=7), along((1, 0, 0)))
snow((0.12, 0.03, 0.5), (0.24, 0.95, -0.2))
with at((1.05, 0.0, 1.15)):                                          # le billot, la hache, les bûches fendues
    lathe('billot', [(0.001, -0.05), (0.34, -0.05), (0.3, 0.06), (0.28, 0.2), (0.285, 0.38), (0.27, 0.4), (0.001, 0.4)], (0, 0, 0), BRK, seg=14)
    for r, y, c in ((0.25, 0.402, CUT), (0.17, 0.407, CUT_D), (0.145, 0.411, CUT)):
        cyl('cerne', r, 0.02, (0, y, 0), c, seg=14)
    link('manche', (-0.02, 0.46, -0.02), (0.16, 0.98, 0.26), 0.032, 0xd9a873, 0.036, seg=8)
    turn(rbox('fer', (0.07, 0.15, 0.26), (-0.01, 0.48, -0.03), IR, r=0.028, seg=3), eul(0.45, 0, 0))
    turn(rbox('tranchant', (0.045, 0.16, 0.05), (-0.01, 0.42, -0.14), 0xd3d7df, r=0.018, seg=2), eul(0.45, 0, 0))
    loglike((0.34, 0.08, 0.05), (0.72, 0.08, 0.25), 0.085)
    loglike((0.05, 0.08, 0.5), (0.46, 0.09, 0.42), 0.08, 0x9a6b4b)
    loglike((-0.55, 0.08, 0.28), (-0.3, 0.08, 0.6), 0.085, BRK_D)
    snow((0.12, 0.035, 0.09), (0.12, 0.425, 0.12)); snow((0.42, 0.06, 0.42), (0, 0, 0), 16)
save('woodshed', **OUTDOOR)

# ---- le chalet lointain (pignon et porte en +z ; les vitres, qui s'allument, restent dans le TSX)
reset()
rbox('socle', (2.2, 0.26, 1.7), (0, 0.06, 0), 0x9ea3b4, r=0.08, seg=3)
rbox('ame', (1.96, 1.1, 1.36), (0, 0.72, 0), 0x9a7052, r=0.05, seg=2)
for i in range(6):
    y = 0.28 + i * 0.18
    c = (0xc39870, 0xb58a63)[i % 2]
    link('rondin', (-1.12, y, 0.69), (1.12, y, 0.69), 0.095, c, seg=8)
    link('rondin_c', (1.0, y + 0.02, 0.8), (1.0, y + 0.02, -0.8), 0.095, c, seg=8)
    for q, d in (((-1.13, y, 0.69), (-1, 0, 0)), ((1.13, y, 0.69), (1, 0, 0)), ((1.0, y + 0.02, 0.81), (0, 0, 1))):
        turn(cyl('bout', 0.08, 0.02, q, CUT, seg=8), along(d))
for sg in (-1, 1):
    with at((0, 1.5, sg * 0.44), (sg * 0.62, 0, 0)):
        rbox('pan', (2.5, 0.08, 1.12), (0, 0, 0), PL_D, r=0.03, seg=2)
        rbox('edredon', (2.46, 0.24, 1.08), (0, 0.13, 0), SNOW, r=0.11, seg=4)
tube('faitage', [(-1.22 + i * 0.244, 1.98 + 0.02 * math.sin(i * 2), 0) for i in range(11)], [0.13 + 0.02 * math.sin(i * 1.7) for i in range(11)], SNOW, seg=9)
for i in range(8):
    L = 0.1 + hash(i) * 0.12
    link('glacon', (-1.0 + i * 0.28, 1.2, 0.93), (-1.0 + i * 0.28, 1.2 - L, 0.93), 0.03, 0xe4eefc, 0.01, seg=6)
rbox('cheminee', (0.4, 0.95, 0.4), (0.62, 1.85, -0.05), 0xb4a6a2, r=0.07, seg=3)
for i in range(5):
    rbox('pierre', (0.2, 0.13, 0.05), (0.54 + (i % 2) * 0.16, 1.62 + i * 0.15, 0.16), (0xc9bdb8, 0xa3969a)[i % 2], r=0.03, seg=2)
rbox('mitre', (0.5, 0.08, 0.5), (0.62, 2.32, -0.05), 0x9a8d8c, r=0.03, seg=2)
snow((0.24, 0.1, 0.24), (0.62, 2.39, -0.05))
rbox('cadre_p', (0.52, 0.8, 0.08), (0, 0.6, 0.77), PL_D, r=0.03, seg=2)
rbox('porte', (0.42, 0.72, 0.07), (0, 0.57, 0.81), RED, r=0.03, seg=3)
ell('bouton', (0.025, 0.025, 0.025), (0.14, 0.52, 0.86), 0xf4c75a, seg=8)
turn(torus('couronne', 0.09, 0.035, (0, 0.46, 0.86), GRN, seg=14, minor=6), eul(PI2, 0, 0))
for x in (-0.66, 0.66):
    rbox('cadre_f', (0.5, 0.46, 0.06), (x, 0.76, 0.77), PL_D, r=0.03, seg=2)
    for sg in (-1, 1):
        rbox('volet', (0.13, 0.46, 0.05), (x + sg * 0.33, 0.76, 0.79), GRN, r=0.022, seg=2)
    rbox('jardiniere', (0.5, 0.1, 0.12), (x, 0.47, 0.84), PL, r=0.03, seg=2)
    snow((0.26, 0.06, 0.08), (x, 0.53, 0.84))
rbox('lucarne', (0.56, 0.5, 0.6), (0, 1.66, 0.6), 0xb58a63, r=0.04, seg=2)
rbox('cadre_l', (0.4, 0.36, 0.06), (0, 1.67, 0.9), PL_D, r=0.03, seg=2)
for sg in (-1, 1):
    with at((sg * 0.2, 1.99, 0.6), (0, 0, -sg * 0.65)):
        rbox('toit_l', (0.52, 0.14, 0.78), (0, 0, 0), SNOW, r=0.06, seg=3)
rbox('perron', (0.8, 0.12, 0.4), (0, 0.06, 1.0), 0xb4a6a2, r=0.04, seg=2)
snow((0.3, 0.05, 0.14), (-0.3, 0.13, 1.1))
for row in range(3):
    for k in range(4 - row):
        loglike((-1.42, 0.14 + row * 0.15, 0.15 + (k + row * 0.5) * 0.17), (-1.14, 0.14 + row * 0.15, 0.15 + (k + row * 0.5) * 0.17), 0.08, seg=7)
snow((1.5, 0.1, 1.2), (0, -0.05, 0.1), 20)
save('chalet', **OUTDOOR)

# ---- le bouleau nu, haut de 1 (posé à l'échelle de sa hauteur) : tronc crème à lenticelles, branches montantes, coussins de neige
reset()
lathe('tronc', [(0.001, -0.02), (0.05, -0.02), (0.043, 0.06), (0.036, 0.3), (0.027, 0.6), (0.014, 0.9), (0.008, 0.975), (0.001, 0.98)], (0, 0, 0), 0xf1eadf, seg=9)
for i in range(11):
    y = 0.06 + i * 0.072
    a = hash(i) * TAU if i % 2 else 0.9 + hash(i) * 0.6
    r = 0.041 - y * 0.032
    turn(ell('lenticelle', (0.017, 0.0055, 0.006), (math.cos(a) * r, y, math.sin(a) * r), 0x4a3f40, seg=6), eul(0, PI2 - a, 0))
snow((0.13, 0.045, 0.13), (0, 0.005, 0), 12)
for i in range(9):
    a, t = i * 2.4, 0.36 + i * 0.062
    L = 0.3 - t * 0.17
    b = Vector((0.0, t, 0.0))
    d = Vector((math.cos(a) * 0.75, 0.75, math.sin(a) * 0.75))
    e = b + d * L
    link('branche', b, e, 0.013, 0x8d7466, 0.006, seg=5)
    for s_ in (-1, 1):
        q = b + d * L * 0.5
        link('rameau', q, q + Vector((d.x * 0.5 + s_ * math.sin(a) * 0.5, 0.75, d.z * 0.5 - s_ * math.cos(a) * 0.5)) * L * 0.45, 0.007, 0x8d7466, 0.0035, seg=4)
    turn(ell('neige', (0.018, L * 0.26, 0.013), b + d * L * 0.36 + Vector((0, 0.012, 0)), SNOW, seg=7), along(d))
    ell('neige2', (0.019, 0.014, 0.019), e, SNOW, seg=6)
ell('neige_c', (0.02, 0.022, 0.02), (0.012, 0.975, 0), SNOW, seg=7)
save('birch', **dict(OUTDOOR, ao_dist=0.05))
