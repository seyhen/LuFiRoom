"""La cheminée du café, en quatre modèles (repère du groupe : x = -2.7 du monde, +x vers la salle, z le long du mur).
- hearth_body : âtre d'ardoise, jambages peints (socles, chapiteaux, panneaux), manteau, foyer de fonte, grille, livres du manteau.
- hearth_brass : la grille, le garde-feu, la pendule (matériau laiton du moteur).
- chimney : le conduit de grès à chaînages d'angle, ses moulures de chêne.
- chimney_brass : le cadre du tableau, la lampe de tableau, les deux appliques."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from corner_lib import *

CRM, CRM2, PILLOW, SLATE, SLATE2, IRON, IRON2 = 0xf1e9dc, 0xe8dcc6, 0xf4eee2, 0x3b3a44, 0x4a4954, 0x2a2428, 0x3a3338
STONE, STONE2 = 0xd8bf95, 0xc9ac7c
OUT = os.path.join(os.path.dirname(__file__), '../../../public/models/cafe/')


NICHE_Y, NICHE_R, NICHE_W = 0.66, 0.26, 0.26  # centre de l'arche, rayon, demi-largeur du foyer creusé


def cutter(*objs):
    """Creuse le foyer (une niche à toit en arche) dans les volumes donnés, par booléen exact."""
    ops = []
    op1 = rbox('_c1', (0.32, NICHE_Y - 0.1, 2 * NICHE_W), (-0.04, (NICHE_Y + 0.1) / 2, 0), 0, r=0)
    op2 = cyl('_c2', NICHE_R, 0.32, (-0.04, NICHE_Y, 0), 0, rot=(0, 0, math.pi / 2), seg=40)
    for o in (op1, op2):
        gummy._objs.remove(o)
        ops.append(o)
    for t in objs:
        for o in ops:
            m = t.modifiers.new('cut', 'BOOLEAN')
            m.operation = 'DIFFERENCE'
            m.object = o
            m.solver = 'EXACT'


def body():
    reset()
    # âtre d'ardoise épais, sol de carreaux crème et verts modelés devant l'ouverture
    rbox('atre', (0.72, 0.08, 1.9), (0.06, 0.04, 0), SLATE, r=0.035, seg=4)
    for i in range(13):
        for j in range(3):
            if (i + j) % 2:
                col = 0x2f7a52
            else:
                col = 0xf1e9dc
            rbox('carreau', (0.088, 0.02, 0.09), (0.1 + j * 0.095, 0.09, -0.57 + i * 0.095), col, r=0.012, seg=2)
    # jambages lisses : gros socle, fût très arrondi, chapiteau net
    for s in (-1, 1):
        z = s * 0.76
        rbox('socle', (0.3, 0.2, 0.38), (0.12, 0.18, z), CRM2, r=0.07, seg=5)
        rbox('jambage', (0.2, 1.1, 0.28), (0.11, 0.7, z), CRM, r=0.1, seg=5)
        rbox('chapiteau', (0.3, 0.16, 0.38), (0.12, 1.2, z), CRM2, r=0.07, seg=5)
    # manteau : frise, médaillon, tablette épaisse qui déborde, moulures étagées dessous
    rbox('frise', (0.22, 0.26, 1.78), (0.11, 1.3, 0), CRM, r=0.07, seg=4)
    rbox('medaillon', (0.07, 0.16, 0.4), (0.22, 1.3, 0), PILLOW, r=0.04, seg=4)
    for s in (-1, 1):
        rbox('cartouche', (0.05, 0.14, 0.4), (0.21, 1.3, s * 0.58), CRM2, r=0.03, seg=3)
    rbox('tablette', (0.48, 0.14, 2.12), (0.12, 1.41, 0), CRM, r=0.06, seg=5)
    rbox('marche1', (0.36, 0.05, 1.96), (0.15, 1.305, 0), CRM2, r=0.02, seg=3)
    cyl('tore', 0.03, 1.86, (0.3, 1.265, 0), CRM, rot=(math.pi / 2, 0, 0), seg=14)
    for s in (-1, 1):
        rbox('console', (0.16, 0.2, 0.12), (0.2, 1.17, s * 0.88), CRM2, r=0.05, seg=3)
    # le foyer : fonte (face à x = 0,04), relief épais
    cutter(rbox('foyer', (0.08, 1.06, 0.86), (0, 0.63, 0), IRON, r=0.03, seg=4))
    for s in (-1, 1):
        rbox('relief', (0.03, 0.4, 0.11), (0.055, 0.4, s * 0.34), IRON2, r=0.008, seg=2)
    rbox('relief_c', (0.03, 0.12, 0.2), (0.055, 1.08, 0), IRON2, r=0.008, seg=2)
    # les livres du manteau, plus gros et plus francs
    y = 1.482
    for i, (c, h) in enumerate(((0xc0283c, 0.05), (0x1f7a52, 0.045), (0xf0b020, 0.042))):
        yaw = i * 0.2
        rbox('livre', (0.26, h, 0.19), (0.12, y + h / 2, -0.32), c, r=0.014, rot=(0, yaw, 0), seg=2)
        y += h + 0.002
    assign_kinds([('atre', 'stone'), ('carreau', 'stone'), ('foyer', 'metal'), ('relief', 'metal'), ('cheek', 'metal'), ('plateau', 'metal'), ('livre', 'alt')], default='marble')
    return gummy.export(OUT + 'hearth_body.glb', bake=BK(256), pattern=0.45)


def brass():
    reset()
    # la grille : barreaux épais, traverses, boules
    for z in (-0.18, -0.06, 0.06, 0.18):
        cyl('barreau', 0.02, 0.2, (-0.02, 0.27, z), BRASS, seg=10)
    for y in (0.17, 0.36):
        cyl('traverse', 0.022, 0.46, (-0.02, y, 0), BRASS, rot=(math.pi / 2, 0, 0), seg=10)
    for s in (-1, 1):
        ell('boule', (0.035, 0.035, 0.035), (-0.02, 0.38, s * 0.23), BRASS, seg=12)
    # le garde-feu, devant les jambages : lisse haute, lisse basse, quelques gros fuseaux, boules
    for y in (0.05, 0.14):
        cyl('lisse', 0.024, 1.7, (0.38, y, 0), BRASS, rot=(math.pi / 2, 0, 0), seg=12)
    for i in range(9):
        cyl('fuseau', 0.012, 0.09, (0.38, 0.095, -0.74 + i * 0.185), BRASS, seg=8)
    for s in (-1, 1):
        for y in (0.05, 0.14):
            cyl('retour', 0.024, 0.18, (0.29, y, s * 0.85), BRASS, rot=(0, 0, math.pi / 2), seg=12)
        ell('pomme', (0.05, 0.05, 0.05), (0.38, 0.15, s * 0.85), BRASS, seg=14)
    # la pendule du manteau, plus grande
    rbox('pendule', (0.12, 0.27, 0.22), (0.12, 1.62, 0), BRASS, r=0.05, seg=4)
    rbox('pendule_socle', (0.15, 0.04, 0.26), (0.12, 1.5, 0), BRASS, r=0.02, seg=3)
    ell('pendule_tete', (0.05, 0.05, 0.11), (0.12, 1.75, 0), BRASS, seg=16)
    cyl('cadran', 0.075, 0.015, (0.18, 1.63, 0), CREAM, rot=(0, 0, math.pi / 2), seg=24)
    for a, ln in ((0.55, 0.055), (-1.3, 0.045)):
        rbox('aiguille', (0.012, ln, 0.014), (0.192, 1.63 + math.cos(a) * ln / 2, math.sin(a) * ln / 2), 0x2a2428, r=0.003, rot=(-a, 0, 0), seg=1)
    cyl('rosace', 0.06, 0.02, (0.26, 1.3, 0), BRASS, rot=(0, 0, math.pi / 2), seg=20)
    return gummy.export(OUT + 'hearth_brass.glb')


def chimney():
    reset()
    cutter(rbox('conduit', (0.3, 4.3, 1.9), (-0.15, 2.15, 0), STONE, r=0.1, seg=4))
    n = 9
    for s in (-1, 1):
        for i in range(n):
            long_ = i % 2 == 0
            ln = 0.15 if long_ else 0.1
            y = 0.32 + i * 0.43
            rbox('chainage', (0.34, 0.38, ln), (-0.13, y, s * (0.97 - ln / 2)), 0xb89a68 if long_ else 0xcdb080, r=0.06, seg=3)
    cutter(rbox('plinthe', (0.36, 0.16, 2.0), (-0.12, 0.08, 0), 0xb89a68, r=0.06, seg=3))
    rbox('corniche', (0.4, 0.16, 2.06), (-0.12, 4.22, 0), OAK, r=0.07, seg=4)
    rbox('gorge', (0.36, 0.09, 1.98), (-0.13, 4.08, 0), OAK_L, r=0.035, seg=3)
    rbox('couronne', (0.44, 0.07, 2.12), (-0.14, 4.33, 0), OAK, r=0.03, seg=3)
    # la doublure noircie du foyer : fond, plancher, deux joues, voûte en arche
    SOOT, SOOT2 = 0x241c1e, 0x30262a
    rbox('doublure_fond', (0.04, 0.84, 0.6), (-0.19, 0.52, 0), SOOT, r=0.01, seg=2)
    rbox('doublure_sol', (0.26, 0.03, 0.5), (-0.08, 0.115, 0), SOOT2, r=0.01, seg=2)
    for s in (-1, 1):
        rbox('doublure_joue', (0.26, NICHE_Y - 0.1, 0.03), (-0.08, (NICHE_Y + 0.1) / 2, s * (NICHE_W - 0.013)), SOOT, r=0.008, seg=2)
    v = cyl('doublure_voute', NICHE_R, 0.26, (-0.08, NICHE_Y, 0), SOOT, rot=(0, 0, math.pi / 2), seg=40)
    for name, o in (('in', cyl('_v1', NICHE_R - 0.03, 0.4, (-0.08, NICHE_Y, 0), 0, rot=(0, 0, math.pi / 2), seg=40)), ('lo', rbox('_v2', (0.4, 0.6, 0.7), (-0.08, NICHE_Y - 0.3, 0), 0, r=0))):
        gummy._objs.remove(o)
        m = v.modifiers.new(name, 'BOOLEAN')
        m.operation = 'DIFFERENCE'
        m.object = o
        m.solver = 'EXACT'
    # un manteau de pierre sculpté autour de l'ouverture : deux bandeaux de marbre sombre
    assign_kinds([('doublure', 'stone'), ('corniche', 'wood'), ('gorge', 'wood'), ('couronne', 'wood')], default='stone')
    return gummy.export(OUT + 'chimney.glb', bake=BK(256), pattern=0.4)


def chimney_brass():
    reset()
    fz, fy, cx, cy = 1.22, 0.9, 0.025, 2.38
    t = 0.09
    rbox('cadre_h', (0.08, t, fz), (cx, cy + fy / 2 - t / 2, 0), BRASS, r=0.035, seg=3)
    rbox('cadre_b', (0.08, t, fz), (cx, cy - fy / 2 + t / 2, 0), BRASS, r=0.035, seg=3)
    for s in (-1, 1):
        rbox('cadre_c', (0.08, fy - 2 * t + 0.02, t), (cx, cy, s * (fz / 2 - t / 2)), BRASS, r=0.035, seg=3)
    rbox('fond', (0.02, fy - 0.02, fz - 0.02), (-0.002, cy, 0), 0x3a3338, r=0.004, seg=1)
    for sy in (-1, 1):
        for sz in (-1, 1):
            ell('fleuron', (0.045, 0.045, 0.045), (0.06, cy + sy * fy / 2, sz * fz / 2), BRASS, seg=10)
    rbox('lampe_plaque', (0.03, 0.1, 0.1), (0.015, 2.97, 0), BRASS, r=0.015, seg=2)
    tube('lampe_bras', [(0.03, 2.97, 0), (0.09, 2.99, 0), (0.14, 2.93, 0)], 0.018, BRASS, seg=8)
    rbox('lampe_capot', (0.1, 0.075, 0.6), (0.15, 2.9, 0), BRASS, r=0.035, seg=4)
    for z in (-0.78, 0.78):
        cyl('applique_plaque', 0.07, 0.03, (0.025, 2.5, z), BRASS, rot=(0, 0, math.pi / 2), seg=18, bevel=0.0)
        tube('applique_bras', [(0.03, 2.5, z), (0.07, 2.48, z), (0.1, 2.5, z), (0.12, 2.52, z), (0.12, 2.545, z)], 0.02, BRASS, seg=8)
        lathe('applique_godet', [(0.0001, 0), (0.02, 0), (0.04, 0.025), (0.055, 0.045), (0.045, 0.055), (0.0001, 0.055)], (0.12, 2.54, z), BRASS, seg=16)
    return gummy.export(OUT + 'chimney_brass.glb')


if __name__ == '__main__':
    print('hearth_body', body())
    print('hearth_brass', brass())
    print('chimney', chimney())
    print('chimney_brass', chimney_brass())
