"""Le dehors proche de la laverie (out/Surroundings.tsx), dans le repère de la pièce : le platane d'alignement taillé en tête de chat (tronc en
plaques, charpentières à moignons, houppier en masses de feuilles), le scooter crème-menthe garé le long du trottoir, la borne à incendie, les
sacs-poubelle sortis pour la nuit, le banc public, les deux poubelles vertes de la cour. Restent dans le TSX : la grille du pied d'arbre,
le réverbère (son propre modèle) et ce qui s'allume, les voitures, la passante, la colonne Morris."""
from _kit import *

SW = -0.2
BARK, BARK_D, BARK_L = 0x9a8a6e, 0x7a6a52, 0xc8bc98
LEAVES = (0x7d9650, 0x8fa058, 0xa09a48)
IRON_C, GREEN_C, RED_C, WOOD_C, SCOOT, SEAT, TYRE = 0x2a3236, 0x37725a, 0xc8403a, 0x8a5e3e, 0x86c9bd, 0x3a2e2a, 0x1f2326
reset()
# --- le platane (échelle 0,7 du dessin d'origine)
s = 0.7
T = Frame((5.85, SW, 0.0))
T.cyl('patte', 0.36 * s, 0.22 * s, (0, 0.11 * s, 0), BARK, seg=16, r_top=0.27 * s, kind='stone')
T.cyl('tronc', 0.27 * s, 1.25 * s, (0, 0.8 * s, 0), BARK, seg=16, r_top=0.2 * s, kind='stone')
for k in range(7):
    a = k * 2.1
    y = (0.3 + 0.15 * k) * s
    T.put(ell('plaque', (0.1 * s, 0.13 * s, 0.03 * s), (0, 0, 0), (BARK_L, BARK_D)[k % 2], seg=12), (math.cos(a) * (0.25 - 0.006 * k) * s, y, math.sin(a) * (0.25 - 0.006 * k) * s), R(0, -a + PI2, 0))
T.ell('noeud', (0.1 * s, 0.13 * s, 0.1 * s), (0.2 * s, 0.7 * s, 0.12 * s), BARK_D, seg=12)
FORK = Vector((0, 1.3 * s, 0))
T.ell('fourche', (0.26 * s, 0.2 * s, 0.26 * s), tuple(FORK), BARK, seg=16)
tips = [(1.25, 2.0, 0.35), (-1.2, 2.05, 0.5), (0.4, 2.1, -0.8), (0.0, 2.5, 0.1), (1.7, 1.95, -0.25), (-1.7, 1.95, -0.25)]
for i, t in enumerate(tips):
    tp = Vector(t) * s
    T.tube('charpentiere', tuple(FORK), tuple(tp), 0.12 * s, BARK, r1=0.075 * s, seg=10)
    T.ell('moignon', (0.11 * s, 0.1 * s, 0.11 * s), tuple(tp), BARK_D, seg=12)
    for k in (-1, 0, 1):
        T.tube('rejet', tuple(tp), tuple(tp + Vector((k * 0.16, 0.3, (0.1 if (i + k) % 2 else -0.1))) * s), 0.03 * s, BARK_D, r1=0.012 * s, seg=6)
masses = [
    (1.25, 2.1, 0.4, 0.62, 0.5, 0.55), (-1.2, 2.15, 0.55, 0.6, 0.5, 0.55), (0.4, 2.25, -0.85, 0.6, 0.48, 0.5),
    (-0.05, 2.65, 0.1, 0.7, 0.55, 0.62), (1.0, 2.7, -0.4, 0.5, 0.42, 0.45), (-0.9, 2.65, -0.45, 0.5, 0.44, 0.45),
    (0.3, 2.0, 1.0, 0.45, 0.4, 0.42), (-0.5, 3.1, -0.2, 0.42, 0.38, 0.38), (1.75, 2.0, -0.25, 0.4, 0.34, 0.38),
    (-1.75, 2.0, -0.25, 0.4, 0.34, 0.38), (0.6, 3.05, 0.4, 0.38, 0.34, 0.34), (-0.7, 2.0, -0.95, 0.4, 0.36, 0.36),
]
for i, (mx, my, mz, sx, sy, sz) in enumerate(masses):
    c = LEAVES[i % 3]
    cy = my + sy * 0.5
    # une masse de feuillage : un cœur aplati et des touffes autour, en dessous plus sombre ; des feuilles plates qui dépassent du bord
    T.ell('masse', (sx * 0.85 * s, sy * 0.55 * s, sz * 0.85 * s), (mx * s, cy * s, mz * s), c, seg=18, kind='fabric')
    for k in range(6):
        a = k / 6 * math.tau + i
        T.ell('touffe', (sx * 0.42 * s, sy * 0.42 * s, sz * 0.42 * s), ((mx + math.cos(a) * sx * 0.62) * s, (cy + (0.12 if k % 2 else -0.05) * sy) * s, (mz + math.sin(a) * sz * 0.62) * s), LEAVES[(i + k) % 3], seg=12, kind='fabric')
    T.ell('dessus', (sx * 0.5 * s, sy * 0.35 * s, sz * 0.5 * s), (mx * s, (cy + sy * 0.4) * s, mz * s), LEAVES[(i + 1) % 3], seg=14, kind='fabric')
# --- le scooter garé : les roues, la caisse bombée, le plancher, le bouclier, la selle, le guidon à rétroviseurs, le phare, le top-case
Sc = Frame((3.2, SW, 5.2))
for dx in (-0.52, 0.55):
    Sc.cyl('pneu', 0.17, 0.09, (dx, 0.17, 0), TYRE, R3=R(PI2, 0, 0), seg=22, bevel=0.035)
    Sc.cyl('jante', 0.09, 0.11, (dx, 0.17, 0), CHROME, R3=R(PI2, 0, 0), seg=16, bevel=0.015, kind='metal')
    Sc.ell('garde', (0.2, 0.08, 0.1), (dx, 0.32, 0), SCOOT, seg=16)
Sc.box('caisse', (0.95, 0.28, 0.36), (-0.28, 0.38, 0), SCOOT, r=0.12, seg=6)
Sc.ell('flanc', (0.42, 0.16, 0.19), (-0.38, 0.4, 0), SCOOT, seg=18)
Sc.box('plancher', (0.52, 0.06, 0.3), (0.2, 0.24, 0), SCOOT, r=0.025)
Sc.box('tapis', (0.42, 0.012, 0.24), (0.2, 0.275, 0), TYRE, r=0.005, seg=2)
Sc.box('bouclier', (0.1, 0.64, 0.34), (0.5, 0.58, 0), SCOOT, r=0.045, seg=5, R3=R(0, 0, -0.18))
Sc.box('selle', (0.58, 0.1, 0.3), (-0.28, 0.585, 0), SEAT, r=0.045, seg=5, kind='leather')
Sc.box('passepoil', (0.585, 0.014, 0.305), (-0.28, 0.555, 0), WHITE, r=0.006, seg=2)
Sc.cyl('colonne', 0.03, 0.42, (0.56, 0.8, 0), CHROME, seg=10, kind='metal')
Sc.cyl('guidon', 0.024, 0.66, (0.5, 1.0, 0), CHROME, R3=R(PI2, 0, 0), seg=10, kind='metal')
for k in (-1, 1):
    Sc.cyl('poignee', 0.034, 0.12, (0.5, 1.0, k * 0.36), SEAT, R3=R(PI2, 0, 0), seg=12, bevel=0.01)
    Sc.cyl('tige', 0.012, 0.2, (0.5, 1.12, k * 0.3), CHROME, seg=6)
    Sc.ell('retro', (0.02, 0.04, 0.06), (0.5, 1.24, k * 0.31), CHROME, seg=12)
Sc.box('tablier', (0.22, 0.12, 0.26), (0.56, 0.98, 0), SCOOT, r=0.05)
Sc.ell('phare', (0.04, 0.08, 0.08), (0.67, 0.98, 0), 0xfbe4b8, seg=14)
Sc.box('feu', (0.06, 0.06, 0.16), (-0.78, 0.46, 0), RED_C, r=0.02, seg=3)
Sc.box('topcase', (0.3, 0.2, 0.34), (-0.6, 0.72, 0), WHITE, r=0.07, seg=5)
Sc.box('porte_bagage', (0.36, 0.02, 0.28), (-0.58, 0.62, 0), CHROME, r=0.008, seg=2, kind='metal')
Sc.box('bequille', (0.03, 0.14, 0.03), (-0.1, 0.07, 0.12), CHROME, r=0.01, seg=2, R3=R(0.3, 0, 0))
# --- la borne à incendie : le fût, le chapeau, les deux sorties et leurs bouchons, l'écrou du haut, la chaîne
H = Frame((5.4, SW, 1.6))
H.cyl('socle', 0.17, 0.08, (0, 0.04, 0), RED_C, seg=20, bevel=0.02)
H.cyl('fut', 0.13, 0.5, (0, 0.3, 0), RED_C, seg=20, r_top=0.12, bevel=0.03)
H.ell('chapeau', (0.15, 0.1, 0.15), (0, 0.56, 0), RED_C, seg=20)
H.cyl('ecrou', 0.04, 0.06, (0, 0.66, 0), CHROME, seg=6, bevel=0.01, kind='metal')
H.torus('bague', 0.135, 0.02, (0, 0.5, 0), 0xa8302c, seg=24, minor=8)
for k in (-1, 1):
    H.cyl('sortie', 0.055, 0.12, (k * 0.16, 0.35, 0), RED_C, R3=R(0, 0, PI2), seg=14, bevel=0.012)
    H.cyl('bouchon', 0.06, 0.04, (k * 0.23, 0.35, 0), CHROME, R3=R(0, 0, PI2), seg=6, bevel=0.01, kind='metal')
H.sweep('chaine', [(0.23, 0.32, 0.03), (0.18, 0.24, 0.1), (0.05, 0.22, 0.13), (-0.05, 0.25, 0.12)], 0.008, CHROME, seg=6)
# --- les sacs-poubelle : le ventre affaissé, l'épaule, le col froncé, le nœud et ses deux oreilles, des plis
for i, (x, z, sz, c, ry) in enumerate(((5.3, 3.0, 0.32, IRON_C, 0.3), (5.0, 3.42, 0.26, GREEN_C, -0.6), (5.6, 3.6, 0.24, IRON_C, 1.2))):
    G = Frame((x, SW, z), ry)
    G.ell('ventre', (sz * 1.05, sz * 0.66, sz), (0, sz * 0.62, 0), c, seg=20, kind='leather')
    G.ell('epaule', (sz * 0.62, sz * 0.5, sz * 0.6), (0.02 * sz, sz * 1.1, 0), c, seg=16, kind='leather')
    G.cyl('col', sz * 0.1, sz * 0.3, (0, sz * 1.62, 0), c, r_top=sz * 0.2, seg=12, bevel=0.01)
    G.ell('noeud', (sz * 0.12, sz * 0.1, sz * 0.12), (0, sz * 1.8, 0), c, seg=10)
    for k in (-1, 1):
        G.ell('oreille', (sz * 0.14, sz * 0.05, sz * 0.07), (k * sz * 0.15, sz * 1.9, 0), c, R3=R(0, 0, k * 0.6), seg=10)
    for k in range(3):
        a = k * 2.1 + 0.4
        G.ell('pli', (sz * 0.04, sz * 0.4, sz * 0.03), (math.cos(a) * sz * 0.9, sz * 0.7, math.sin(a) * sz * 0.88), c, R3=R(0, -a, 0.2), seg=8)
# --- le banc public : trois lattes d'assise, deux de dossier, les pieds de fonte galbés, les accoudoirs
Bc = Frame((5.3, SW, -1.6), -PI2)
for dz in (-0.18, 0, 0.18):
    Bc.box('latte', (1.5, 0.05, 0.14), (0, 0.45, dz), WOOD_C, r=0.02, kind='wood')
for dy in (0.62, 0.78):
    Bc.box('dossier', (1.5, 0.12, 0.04), (0, dy, -0.29), WOOD_C, r=0.018, R3=R(-0.15, 0, 0), kind='wood')
for dx in (-0.65, 0.65):
    Bc.box('pied', (0.06, 0.44, 0.08), (dx, 0.22, 0.16), IRON_C, r=0.025)
    Bc.box('pied_ar', (0.06, 0.86, 0.08), (dx, 0.43, -0.25), IRON_C, r=0.025, R3=R(-0.1, 0, 0))
    Bc.box('traverse', (0.06, 0.05, 0.46), (dx, 0.4, -0.04), IRON_C, r=0.02)
    Bc.sweep('accoudoir', [(dx, 0.4, 0.2), (dx, 0.62, 0.18), (dx, 0.64, -0.02), (dx, 0.6, -0.22)], 0.025, IRON_C, seg=8)
# --- les deux poubelles vertes de la cour : la cuve, le couvercle bombé à charnière, les roues, la poignée
for x, z in ((-1.4, 4.6), (-0.4, 4.7)):
    Pb = Frame((x, SW, z))
    Pb.box('cuve', (0.7, 0.82, 0.65), (0, 0.43, 0), GREEN_C, r=0.07, seg=5)
    Pb.box('cerclage', (0.72, 0.05, 0.67), (0, 0.72, 0), 0x2f6650, r=0.025, seg=3)
    Pb.box('couvercle', (0.76, 0.07, 0.72), (0, 0.88, -0.02), GREEN_C, r=0.03, R3=R(-0.08, 0, 0))
    Pb.box('poignee', (0.4, 0.04, 0.05), (0, 0.85, -0.37), 0x2f6650, r=0.018, seg=3)
    for dx in (-0.22, 0.22):
        Pb.cyl('roue', 0.07, 0.05, (dx, 0.07, -0.3), TYRE, R3=R(0, 0, PI2), seg=14, bevel=0.015)
    Pb.box('numero', (0.2, 0.08, 0.01), (0, 0.55, 0.33), WHITE, r=0.01, seg=2)

n = export(os.path.join(OUT, 'street.glb'), bake=BAKE and 512, bake_ao=0.35, normal=0.35, pattern=0.3)
print('street', n)
