"""Le mur de gauche, en un seul modèle (repère de la pièce ; le mur est à x = -2,995, tout regarde +x) : l'horloge à coucou, les patères avec le bonnet
et les moufles (l'écharpe à carreaux reste en TSX), le cadre de l'estampe, les deux raquettes, la guirlande d'étoiles, une étagère à épices et bocaux."""
from _lib import *
reset()
WALL = -2.995
# ---- l'horloge à coucou : dans ce repère, z vers la pièce, x vers la droite de qui la regarde
with at((-2.9, 2.25, -1.85), (0, PI2, 0), 1.35):
    CH, CH_L, CH_D = 0xb9794f, 0xd9a878, 0x8a5538
    rbox('caisse', (0.34, 0.4, 0.17), (0, 0, 0), CH, r=0.035, seg=3, kind='wood_v')
    rbox('facade', (0.29, 0.35, 0.03), (0, -0.005, 0.085), CH_L, r=0.012, seg=2, kind='wood_v')
    for sg in (-1, 1):
        with at((sg * 0.125, 0.285, 0.015), (0, 0, -sg * 0.72)):
            rbox('pan', (0.34, 0.045, 0.27), (0, 0, 0), 0xc9566c, r=0.02, seg=2, kind='wood')
            for i in range(4):
                for k in range(4):
                    ell('bardeau', (0.05, 0.02, 0.04), (-0.12 + i * 0.08, 0.026, -0.1 + k * 0.067), (0xd9687d, 0xc9566c)[(i + k) % 2], seg=6)
        turn(ell('feuille', (0.05, 0.095, 0.02), (sg * 0.09, 0.315, 0.125), PINE_L, seg=8), eul(0, 0, -sg * 1.1))
        turn(ell('feuille2', (0.035, 0.07, 0.018), (sg * 0.15, 0.24, 0.13), PINE, seg=8), eul(0, 0, -sg * 0.5))
        turn(ell('volute', (0.045, 0.075, 0.025), (sg * 0.13, -0.225, 0.08), CH_D, seg=8), eul(0, 0, sg * 0.8))
    ell('pomme_f', (0.03, 0.03, 0.03), (0, 0.375, 0.13), 0xd9506a, seg=8)
    turn(cyl('cadran', 0.108, 0.02, (0, -0.05, 0.103), 0xfff1dc, seg=24), eul(PI2, 0, 0))
    turn(torus('lunette', 0.108, 0.014, (0, -0.05, 0.11), 0xe9b948, seg=24, minor=6), eul(PI2, 0, 0))
    for i in range(12):
        a = i / 12 * TAU
        ell('repere', (0.007, 0.007, 0.004) if i % 3 else (0.012, 0.012, 0.005), (math.sin(a) * 0.082, -0.05 + math.cos(a) * 0.082, 0.114), 0x4a3a3f, seg=6)
    link('aig_h', (0, -0.05, 0.118), (-0.042, -0.02, 0.118), 0.007, 0x4a3a3f, seg=5)
    link('aig_m', (0, -0.05, 0.121), (0.055, 0.0, 0.121), 0.006, 0x4a3a3f, seg=5)
    ell('moyeu', (0.012, 0.012, 0.008), (0, -0.05, 0.122), 0xe9b948, seg=7)
    rbox('niche', (0.1, 0.1, 0.02), (0, 0.125, 0.098), 0x4a2f28, r=0.02, seg=2)
    turn(rbox('volet', (0.05, 0.09, 0.012), (-0.075, 0.125, 0.12), CH_D, r=0.005, seg=1), eul(0, -0.9, 0))
    turn(rbox('volet', (0.05, 0.09, 0.012), (0.075, 0.125, 0.12), CH_D, r=0.005, seg=1), eul(0, 0.9, 0))
    ell('oiseau', (0.03, 0.03, 0.036), (0, 0.118, 0.125), 0x6fb7c9, seg=9); ell('oiseau_t', (0.022, 0.022, 0.022), (0, 0.148, 0.14), 0x6fb7c9, seg=8)
    link('bec', (0, 0.146, 0.155), (0, 0.142, 0.182), 0.009, 0xf4c75a, 0.003, seg=5)
    link('balancier', (0, -0.18, 0.02), (0, -0.52, 0.02), 0.008, 0xe9b948, seg=5)
    turn(cyl('lentille', 0.058, 0.022, (0, -0.54, 0.02), 0xf4c75a, seg=16), eul(PI2, 0, 0))
    turn(ell('lentille_c', (0.03, 0.03, 0.015), (0, -0.54, 0.035), 0xd9506a, seg=8), eul(0, 0, 0))
    for x, L in ((-0.1, 0.22), (0.1, 0.33)):
        link('chaine', (x, -0.18, 0.02), (x, -0.18 - L, 0.02), 0.007, 0xe9b948, seg=5)
        pinecone((x, -0.25 - L, 0.02), 0.11)
# ---- les patères
with at((-2.99, 2.35, -0.3), (0, PI2, 0)):                          # x' = -z de la pièce, z' = +x
    rbox('planche', (1.36, 0.17, 0.05), (0, 0, 0.025), 0xc58a5e, r=0.022, seg=3, kind='wood')
    for x in (-0.57, 0.57):
        ell('vis', (0.018, 0.018, 0.01), (x, 0.0, 0.052), 0xe9b948, seg=8)
    for x in (-0.45, 0, 0.45):
        turn(cyl('rosace', 0.042, 0.02, (x, 0, 0.055), LOG, seg=12), eul(PI2, 0, 0))
        link('pat', (x, 0, 0.05), (x, 0.035, 0.18), 0.025, LOG, 0.02, seg=8)
        ell('bout', (0.038, 0.038, 0.034), (x, 0.04, 0.19), 0xb9794f, seg=10)
    with at((0, -0.13, 0.16), (0.1, 0, 0.12)):                       # le bonnet
        ell('bonnet', (0.155, 0.17, 0.125), (0, 0, 0), 0xd25c72, seg=16, kind='knit')
        for i in range(7):
            a = -1.3 + i * 0.43
            link('cote', (math.sin(a) * 0.15, -0.04, math.cos(a) * 0.118), (math.sin(a) * 0.05, 0.155, math.cos(a) * 0.045), 0.015, 0xe07d8f, 0.008, seg=5)
        lathe('revers', [(0.001, -0.115), (0.15, -0.12), (0.168, -0.1), (0.17, -0.055), (0.155, -0.035), (0.001, -0.035)], (0, 0, 0), WOOL, seg=18, kind='knit')
        ell('pompon', (0.07, 0.066, 0.07), (0, 0.2, 0), WOOL, seg=10, kind='knit')
    for x, y, r in ((-0.385, -0.2, 0.12), (-0.535, -0.25, -0.1)):    # les moufles
        with at((x, y, 0.12), (0, 0, r)):
            ell('main', (0.075, 0.1, 0.045), (0, -0.03, 0), PINE_L, seg=12, kind='knit')
            turn(ell('pouce', (0.028, 0.05, 0.03), (0.075, -0.01, 0.0), PINE_L, seg=8, kind='knit'), eul(0, 0, -0.6))
            rbox('revers_m', (0.12, 0.05, 0.085), (0, 0.075, 0), WOOL, r=0.022, seg=2, kind='knit')
            for sg in (-1, 1):
                turn(ell('coeur', (0.016, 0.026, 0.01), (sg * 0.011, -0.03, 0.044), 0xd25c72, seg=6), eul(0, 0, sg * 0.7))
    tube('cordon', curve([(-0.385, -0.12, 0.13), (-0.42, 0.0, 0.17), (-0.45, 0.035, 0.18), (-0.5, -0.05, 0.16), (-0.535, -0.17, 0.13)], 3), 0.009, 0xd25c72, seg=5)
# ---- le cadre (l'estampe est un plan peint, à x = -2,92 ; 0,56 × 0,72)
with at((-2.965, 2.75, 0.8), (0, PI2, 0)):
    rbox('dos', (0.62, 0.78, 0.03), (0, 0, 0), 0xfff1dc, r=0.01, seg=1)
    for sg in (-1, 1):
        rbox('montant', (0.075, 0.88, 0.075), (sg * 0.315, 0, 0.02), 0xb9794f, r=0.028, seg=3, kind='wood_v')
        rbox('trav', (0.7, 0.075, 0.07), (0, sg * 0.395, 0.02), 0xc58a5e, r=0.028, seg=3, kind='wood')
    bow((0, 0.42, 0.06), 0.12, 0xd25c72, 0xb8475d)
    for sg in (-1, 1):
        sprig((sg * 0.05, 0.43, 0.05), (sg * 1, -0.05, 0.1), 0.2, PINE_L if sg > 0 else PINE, n=5, up=(0, 0, 1))
# ---- les raquettes à neige
def shoe(y, z, rot):
    with at((-2.915, y, z), (0, PI2, 0), 1.22):
        with at((0, 0, 0), (0, 0, rot)):
            pts = []
            for i in range(29):
                t = i / 28 * TAU
                yy = 0.36 * math.cos(t)
                w = 0.15 * (0.62 + 0.38 * math.cos(t * 0.5) ** 2)
                pts.append((math.sin(t) * w * (1 if yy > -0.1 else 1 - ((-0.1 - yy) / 0.26) * 0.75), yy, 0))
            tube('cadre', pts, 0.019, 0xe3b880, seg=6)
            link('queue', (0, -0.35, 0), (0, -0.46, 0), 0.022, 0xd6a56c, 0.014, seg=6)
            for i in range(9):
                y0 = 0.29 - i * 0.068
                w = 0.13 * math.sqrt(max(0.04, 1 - (y0 / 0.37) ** 2)) * (1 if y0 > -0.05 else 1 - (-0.05 - y0) * 1.9)
                for sg in (-1, 1):
                    link('laniere', (-w, y0 + sg * 0.028, sg * 0.004), (w, y0 - sg * 0.028, sg * 0.004), 0.0065, 0xfff3dc, seg=4)
            rbox('barre', (0.27, 0.035, 0.035), (0, 0.12, 0), 0xd6a56c, r=0.014, seg=2, kind='wood')
            rbox('barre2', (0.24, 0.035, 0.035), (0, -0.13, 0), 0xd6a56c, r=0.014, seg=2, kind='wood')
            rbox('semelle', (0.1, 0.24, 0.03), (0, 0.0, 0.025), 0x8a5538, r=0.012, seg=2, kind='leather')
            for yy in (0.055, -0.045):
                rbox('sangle', (0.15, 0.04, 0.05), (0, yy, 0.035), 0xc25a4a, r=0.014, seg=2, kind='leather')
                rbox('boucle', (0.035, 0.05, 0.014), (0.03, yy, 0.063), 0xe9b948, r=0.005, seg=1)
shoe(1.98, 2.16, 0.1)
shoe(1.94, 2.62, -0.08)
with at((-2.99, 2.58, 2.39), (0, PI2, 0)):
    rbox('patere', (0.34, 0.1, 0.05), (0, 0, 0.02), 0xc58a5e, r=0.022, seg=3, kind='wood')
    for x in (-0.09, 0.09):
        link('cheville', (x, 0, 0.03), (x, 0.03, 0.13), 0.022, LOG, seg=8)
for a, b in (((-2.89, 2.6, 2.3), (-2.915, 2.4, 2.17)), ((-2.89, 2.6, 2.48), (-2.915, 2.36, 2.61))):
    link('ganse', a, b, 0.009, 0xfff3dc, seg=5)
# ---- la guirlande d'étoiles (mêmes points qu'avant : 9 étoiles entre z = 3,05 et 1,4)
P = lambda t: Vector((-2.94, 3.42 - 0.34 * math.sin(PI * t), 3.05 - t * 1.65))
tube('fil', [P(i / 24) for i in range(25)], 0.01, WOOL, seg=5)
COL = [0xfff1d6, 0xf4c75a, 0xf7bcc9]
for i in range(9):
    q = P((i + 0.5) / 9)
    d = 0.03 + (i % 3) * 0.015
    link('ficelle', q + Vector((0.01, 0, 0)), q + Vector((0.01, -d - 0.02, 0)), 0.006, WOOL, seg=4)
    rbox('pince', (0.03, 0.06, 0.026), q + Vector((0.012, 0.004, 0)), 0xe3b880, r=0.008, seg=1)
    with at((q.x + 0.025, q.y - d - 0.1, q.z), (0, PI2, (hash(i) - 0.5) * 0.3)):
        c = COL[i % 3]
        ell('etoile', (0.052, 0.052, 0.024), (0, 0, 0), c, seg=10)
        for k in range(5):
            a = PI2 + k / 5 * TAU
            link('branche', (0, 0, 0), (math.cos(a) * 0.098, math.sin(a) * 0.098, 0), 0.042, c, 0.013, seg=6)
save('leftwall', bake=512, normal=0.35, pattern=0.18, bake_ao=0.35)
