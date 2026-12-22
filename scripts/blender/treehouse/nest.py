"""La vigie dans le chêne voisin (repère de la pièce, d'après out/Surroundings.tsx `Nest` et `TireSwing`) : le tronc noueux et ses
racines d'écorce, les branches maîtresses, le plancher rond de planches rayonnantes et sa rive, les jambes de force, le garde-corps
de balustres ouvert côté pont, le mât, le toit pointu de bardeaux terracotta en écailles, son épi et le fanion ; la longue-vue sur
trépied, une caisse et une lanterne ; la branche basse de la balançoire. Le feuillage reste dans le TSX."""
from _lib import *
reset()
X, Z, Y, R = 7.0, -1.9, 0.35, 1.05
BARK, BARK_D = 0x7a6656, 0x5e4a3c
SH, SH_D = 0xd0714e, 0xb85a3a
# le tronc : un fût qui s'amincit, des côtes d'écorce, des nœuds
lathe('tronc', [(0.0001, -4.4), (0.5, -4.4), (0.46, -2.0), (0.38, -0.5), (0.3, 1.0), (0.24, 2.4), (0.18, 2.7), (0.0001, 2.7)], (X, Y, Z), BARK, seg=24, kind='wood_v')
for k in range(9):
    a = k / 9 * math.tau
    tube('cote', [(X + math.cos(a) * rr, Y + yy, Z + math.sin(a) * rr) for rr, yy in ((0.47, -3.6), (0.4, -1.6), (0.33, 0.2), (0.27, 1.6), (0.21, 2.5))], 0.035, BARK_D if k % 2 else BARK, seg=6, kind='wood_v')
for (yy, a) in ((-0.9, 0.5), (1.1, 2.6), (1.9, 4.4)):
    ell('noeud', (0.09, 0.12, 0.06), (X + math.cos(a) * 0.33, Y + yy, Z + math.sin(a) * 0.33), BARK_D, rot=(0, -a, 0), seg=12, kind='wood')
# les branches maîtresses qui portent le houppier, et la branche basse de la balançoire
for pts, r0, r1 in (([(X + 0.1, Y + 1.6, Z - 0.1), (X + 0.6, Y + 2.3, Z - 0.6), (X + 1.0, Y + 3.0, Z - 1.1)], 0.18, 0.08),
                    ([(X - 0.05, Y + 1.4, Z - 0.1), (X - 0.55, Y + 2.1, Z - 0.9), (X - 0.95, Y + 2.6, Z - 1.4)], 0.15, 0.07),
                    ([(X + 0.15, Y - 0.55, Z + 0.15), (X + 0.8, Y - 0.3, Z + 0.6), (X + 1.45, Y - 0.22, Z + 1.0)], 0.12, 0.06)):
    n = len(pts)
    for i in range(n - 1):
        rod('branche', pts[i], pts[i + 1], r0 + (r1 - r0) * i / (n - 1), BARK, seg=12, r2=r0 + (r1 - r0) * (i + 1) / (n - 1), kind='wood')
        ell('coude', (r0 + (r1 - r0) * (i + 1) / (n - 1),) * 3, pts[i + 1], BARK, seg=12)
# le plancher : planches rayonnantes sur un disque, la rive, une trappe
cyl('plancher', R, 0.1, (X, Y - 0.06, Z), PLANK_D, seg=40, bevel=0.03, kind='wood')
for k in range(16):
    a = k / 16 * math.tau
    rbox('planche', (R * 0.95, 0.03, 0.17), (X + math.cos(a) * R * 0.5, Y + 0.003, Z + math.sin(a) * R * 0.5), PLANK if k % 3 else 0xd6b07c, r=0.012, seg=2, rot=(0, -a, 0), kind='wood')
torus('rive', R - 0.01, 0.045, (X, Y - 0.04, Z), BEAM, seg=48, minor=8, kind='wood')
rbox('trappe', (0.4, 0.02, 0.4), (X - 0.25, Y + 0.022, Z - 0.35), PLANK_D, r=0.01, seg=2, kind='wood')
torus('trappe_anneau', 0.03, 0.006, (X - 0.12, Y + 0.035, Z - 0.35), IRON, seg=12, minor=4)
# les jambes de force
for i in range(3):
    a = i * 2.1
    rod('jambe', (X + math.cos(a) * 0.22, Y - 0.95, Z + math.sin(a) * 0.22), (X + math.cos(a) * 0.75, Y - 0.12, Z + math.sin(a) * 0.75), 0.045, BEAM, seg=8, kind='wood')
# le garde-corps : balustres tournés, main courante, ouvert côté pont (-x)
for i in range(16):
    a = i / 16 * math.tau
    if math.cos(a) < -0.85:
        continue
    px, pz = X + math.cos(a) * (R - 0.07), Z + math.sin(a) * (R - 0.07)
    lathe('balustre', [(0.0001, 0.0), (0.035, 0.0), (0.03, 0.08), (0.022, 0.2), (0.032, 0.32), (0.022, 0.46), (0.03, 0.58), (0.0001, 0.6)], (px, Y + 0.02, pz), BEAM if i % 2 else PLANK_D, seg=10, kind='wood_v')
pts = [(X + math.cos(t) * (R - 0.07), Y + 0.63, Z + math.sin(t) * (R - 0.07)) for t in [PI * 1.17 * 0 + (-PI + 0.55) + i / 30 * (2 * PI - 1.1) for i in range(31)]]
tube('main_courante', pts, 0.04, BEAM, seg=8, kind='wood')
# le mât du toit et le toit pointu : des rangs d'écailles de bardeaux sur un cône
rbox('mat', (0.14, 1.75, 0.14), (X + 0.55, Y + 0.87, Z - 0.55), BEAM, r=0.035, seg=3, kind='wood_v')
cone('toit_coeur', R + 0.2, 0.85, (X, Y + 2.05, Z), SH_D, seg=24)
tilt = math.atan2(0.85, R + 0.2)
slant = math.hypot(0.85, R + 0.2)
rows = 6
for row in range(rows):
    # le bas du rang, le long de la pente ; chaque rang recouvre le haut du précédent
    t = row / rows
    rr = (R + 0.2) * (1 - t) + 0.035
    yy = Y + 1.625 + t * 0.85 + 0.02
    n = max(5, int(math.tau * rr / 0.2))
    L = slant / rows * 1.45
    for j in range(n):  # 0,09 de relevé : chaque rang passe franchement sur le précédent (au même plan, ils clignotaient)
        a = (j + 0.5 * (row % 2)) / n * math.tau
        w = math.tau * rr / n * 1.02
        M = Euler((0, -a, 0), 'XYZ').to_matrix() @ Euler((0, 0, 0.09 - tilt), 'XYZ').to_matrix()
        c = Vector((X, yy, Z)) + M @ Vector((-L / 2 + 0.03, 0.012 + 0.005 * (j % 2), 0)) + Vector((math.cos(a) * rr, 0, math.sin(a) * rr)) - M @ Vector((0, 0, 0))
        e = M.to_euler('XYZ')
        rbox('bardeau', (L, 0.028, w * 0.96), tuple(c), SH if (j * 7 + row) % 4 else SH_D, r=0.012, seg=2, rot=(e.x, e.y, e.z), kind='wood')
        # le bout arrondi de l'écaille
        ell('bardeau_bout', (0.03, 0.016, w * 0.46), tuple(Vector((X + math.cos(a) * rr, yy, Z + math.sin(a) * rr)) + M @ Vector((0.0, 0.012, 0))), SH if (j * 7 + row) % 4 else SH_D, rot=(e.x, e.y, e.z), seg=8)
ell('epi', (0.08, 0.08, 0.08), (X, Y + 2.5, Z), 0xb4603e, seg=14)
rod('epi_tige', (X, Y + 2.55, Z), (X, Y + 3.02, Z), 0.014, IRON, seg=6)
ell('epi_boule', (0.03, 0.03, 0.03), (X, Y + 3.03, Z), BRASS, seg=10)
flat_shape('fanion', [(0, 0), (0.32, 0.03), (0.3, 0.09), (0.0, 0.16)], [], 0.014, TERRA, pos=(X + 0.01, Y + 2.82, Z), rot=(0, 0.3, 0), bevel=0, cuts=1, kind='fabric')
# la longue-vue sur son trépied
g = Grp((X + 0.3, Y, Z + 0.45))
for a in (0, 2.1, 4.2):
    rod('pied', g.p((0, 0.52, 0)), g.p((math.cos(a) * 0.15, 0.0, math.sin(a) * 0.15)), 0.016, WALNUT, seg=6, kind='wood')
rod('lunette', g.p((-0.12, 0.5, -0.02)), g.p((0.3, 0.7, 0.1)), 0.04, BRASS, seg=14, r2=0.05, kind='metal')
rod('lunette_gaine', g.p((-0.02, 0.545, 0.01)), g.p((0.1, 0.6, 0.04)), 0.047, LEATHER, seg=14, kind='leather')
# une caisse et une lanterne sur le plancher
rbox('caisse', (0.32, 0.26, 0.26), (X + 0.45, Y + 0.15, Z - 0.1), CHEST_L, r=0.03, rot=(0, 0.4, 0), kind='wood')
for k in (-1, 1):
    rbox('caisse_latte', (0.34, 0.04, 0.27), (X + 0.45, Y + 0.15 + k * 0.07, Z - 0.1), CHEST, r=0.015, seg=2, rot=(0, 0.4, 0), kind='wood')
lathe('lanterne', [(0.0001, 0.0), (0.06, 0.0), (0.06, 0.03), (0.045, 0.04), (0.045, 0.16), (0.07, 0.18), (0.02, 0.24), (0.0001, 0.25)], (X + 0.45, Y + 0.28, Z - 0.1), IRON, seg=12, kind='metal')
cyl('lanterne_verre', 0.043, 0.11, (X + 0.45, Y + 0.38, Z - 0.1), 0xffe6a8, seg=12)
finish('nest', 512)
