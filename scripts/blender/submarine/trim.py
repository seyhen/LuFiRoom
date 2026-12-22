"""L'habillage des deux murs du sous-marin, d'un seul tenant (repère du monde de la pièce : il se pose à l'origine) : lambris d'acajou
à panneaux, filet de laiton et plinthe ; membrures baguées ; corniche ; les trois tuyaux de cuivre et leurs colliers, la vanne à volant
rouge de l'angle ; le cadre boulonné du grand hublot ; deux appliques (platine, bague, cage ; le globe s'allume, il reste dans le TSX) ;
la bouée de sauvetage et sa ligne de vie ; l'écoutille étanche et sa roue ; les palmes et le masque au râtelier ; la fougère de mer dans
son pot de cuivre."""
from _lib import *

reset()
PX, PY, PR = 0.45, 2.45, 0.95   # le hublot (SubShell.tsx, PORT)

# ——— lambris d'acajou : un fond, des panneaux en relief, le filet de laiton, la plinthe ———
rbox('lambris_f', (6.4, 1.15, 0.06), (-0.07, 0.6, -2.97), WOOD, r=0.02, seg=2, kind='wood_v')
rbox('lambris_g', (0.06, 1.15, 6.4), (-2.97, 0.6, -0.07), WOOD, r=0.02, seg=2, kind='wood_v')
for k in range(8):
    x = -3.0 + 0.4 + k * 0.78
    rbox('panneau_f', (0.6, 0.72, 0.03), (x, 0.62, -2.93), WOOD_L, r=0.02, seg=2, kind='wood_v')
    rbox('panneau_g', (0.03, 0.72, 0.6), (-2.93, 0.62, x), WOOD_L, r=0.02, seg=2, kind='wood_v')
rbox('filet_f', (6.44, 0.07, 0.09), (-0.07, 1.2, -2.95), BRASS, r=0.03, seg=3, kind='metal')
rbox('filet_g', (0.09, 0.07, 6.44), (-2.95, 1.2, -0.07), BRASS, r=0.03, seg=3, kind='metal')
rbox('plinthe_f', (6.44, 0.14, 0.09), (-0.07, 0.07, -2.95), WOOD_D, r=0.03, seg=3, kind='wood')
rbox('plinthe_g', (0.09, 0.14, 6.44), (-2.95, 0.07, -0.07), WOOD_D, r=0.03, seg=3, kind='wood')

# ——— membrures baguées ———
for x in (-0.82, 1.82, 2.95):
    rbox('membrure', (0.16, 3.1, 0.08), (x, 2.75, -2.96), HULL_D, r=0.03, seg=3, kind='metal')
    for y in (1.7, 2.6, 3.5):
        rbox('bague', (0.22, 0.06, 0.1), (x, y, -2.95), BAND, r=0.02, seg=2, kind='metal')
        for s in (-1, 1):
            ell('rivet', (0.014, 0.014, 0.01), (x + s * 0.07, y, -2.898), BRASS_D, seg=8, kind='metal')
for z in (-1.65, 2.45):
    rbox('membrure', (0.08, 3.1, 0.16), (-2.96, 2.75, z), HULL_D, r=0.03, seg=3, kind='metal')
    for y in (1.7, 2.6, 3.5):
        rbox('bague', (0.1, 0.06, 0.22), (-2.95, y, z), BAND, r=0.02, seg=2, kind='metal')

# ——— corniche et tuyaux ———
rbox('corniche_f', (6.44, 0.14, 0.14), (-0.07, 4.22, -2.93), BAND, r=0.04, seg=3, kind='metal')
rbox('corniche_g', (0.14, 0.14, 6.44), (-2.93, 4.22, -0.07), BAND, r=0.04, seg=3, kind='metal')


def pipe(p, ln, axis, r=0.06):
    rot = (0, 0, PI2) if axis == 'x' else (PI2, 0, 0)
    cyl('tuyau', r, ln, p, COPPER, rot=rot, seg=16, kind='metal')
    n = max(2, round(ln / 1.3))
    for i in range(n):
        o = -ln / 2 + (i + 0.5) * ln / n
        q = (p[0] + o, p[1], p[2]) if axis == 'x' else (p[0], p[1], p[2] + o)
        cyl('collier', r + 0.016, 0.05, q, BRASS, rot=rot, seg=16, bevel=0.008, kind='metal')
        # la patte du collier, vissée au mur
        if axis == 'x':
            rbox('patte', (0.04, 0.03, 0.1), (q[0], q[1], q[2] - 0.06), BRASS_D, r=0.01, seg=2, kind='metal')
        else:
            rbox('patte', (0.1, 0.03, 0.04), (q[0] - 0.06, q[1], q[2]), BRASS_D, r=0.01, seg=2, kind='metal')


pipe((-0.07, 3.98, -2.86), 6.2, 'x')
pipe((-0.07, 3.78, -2.86), 6.2, 'x', 0.045)
pipe((-2.86, 3.98, -0.07), 6.2, 'z')
# le coude qui raccorde les deux grands tuyaux dans l'angle
ell('coude', (0.075, 0.075, 0.075), (-2.86, 3.98, -2.86), COPPER, seg=18, kind='metal')
# la vanne de l'angle
cyl('vanne', 0.1, 0.22, (-2.1, 3.98, -2.86), BRASS, seg=20, bevel=0.02, kind='metal')
cyl('vanne_tige', 0.014, 0.2, (-2.1, 4.18, -2.86), BRASS_D, seg=8, kind='metal')
torus('vanne_volant', 0.08, 0.014, (-2.1, 4.28, -2.86), RED, seg=22, minor=8)
for k in range(3):
    a = k / 3 * PI
    rbox('vanne_rayon', (0.16, 0.012, 0.014), (-2.1, 4.28, -2.86), RED, r=0.005, seg=1, rot=(0, a, 0))

# ——— le cadre du hublot ———
torus('hublot_cadre', PR + 0.04, 0.1, (PX, PY, -3.0), BRASS, rot=(PI2, 0, 0), seg=64, minor=16, kind='metal')
torus('hublot_bride', PR + 0.2, 0.06, (PX, PY, -3.03), COPPER, rot=(PI2, 0, 0), seg=64, minor=10, kind='metal')
torus('hublot_joint', PR - 0.06, 0.05, (PX, PY, -3.04), BRASS_D, rot=(PI2, 0, 0), seg=64, minor=10, kind='metal')
for k in range(16):
    a = k / 16 * PI * 2 + 0.1
    cyl('hublot_boulon', 0.05, 0.05, (PX + math.cos(a) * (PR + 0.2), PY + math.sin(a) * (PR + 0.2), -2.97), BRASS_D, rot=(PI2, 0, 0), seg=6, bevel=0.01, kind='metal')
    ell('hublot_tete', (0.03, 0.03, 0.02), (PX + math.cos(a) * (PR + 0.2), PY + math.sin(a) * (PR + 0.2), -2.94), BRASS, seg=8, kind='metal')
# deux taquets de serrage à papillon, en haut et en bas du cadre
for s in (-1, 1):
    rbox('taquet', (0.2, 0.08, 0.06), (PX + 0.75 * s, PY + 0.75 * -s * 0.2, -2.9), BRASS, r=0.03, seg=3, rot=(0, 0, s * 0.7), kind='metal')


# ——— deux appliques ———
def sconce(pos, ry):
    g = Grp(pos, ry=ry)
    cyl('applique_platine', 0.17, 0.04, g.p((0, 0, 0.02)), BRASS, rot=g.r((PI2, 0, 0)), seg=32, bevel=0.012, kind='metal')
    for i in range(4):
        a = i / 4 * PI * 2 + 0.78
        ell('applique_vis', (0.018, 0.018, 0.012), g.p((math.cos(a) * 0.14, math.sin(a) * 0.14, 0.042)), BRASS_D, rot=g.r(), seg=8, kind='metal')
    torus('applique_bague', 0.115, 0.02, g.p((0, 0, 0.05)), BRASS_D, rot=g.r((PI2, 0, 0)), seg=28, minor=8, kind='metal')
    # la cage : deux arceaux croisés par-dessus le globe et leur bouton
    for v in (0, 1):
        pts = []
        for k in range(13):
            t = k / 12 * PI
            u, w = math.cos(t) * 0.125, math.sin(t) * 0.125
            pts.append(g.p((u, 0, 0.05 + w) if v == 0 else (0, u, 0.05 + w)))
        tube('applique_cage', pts, 0.009, BRASS, seg=6, kind='metal')
    ell('applique_bouton', (0.02, 0.02, 0.02), g.p((0, 0, 0.175)), BRASS, rot=g.r(), seg=10, kind='metal')


sconce((-1.05, 2.4, -2.93), 0)
sconce((-2.93, 3.0, -1.2), PI2)

# ——— la bouée de sauvetage ———
BX, BY, BZ = 2.35, 3.26, -2.86
rbox('bouee_patte', (0.12, 0.07, 0.06), (BX, 3.68, -2.93), BRASS, r=0.02, seg=3, kind='metal')
ell('bouee_piton', (0.022, 0.022, 0.04), (BX, 3.68, -2.89), BRASS_D, seg=10, kind='metal')
torus('bouee', 0.28, 0.085, (BX, BY, BZ), RED, rot=(PI2, 0, 0), seg=40, minor=16, kind='fabric')
for i in range(4):
    a = i / 4 * PI * 2 + PI / 4
    # les bandes crème, enroulées autour du boudin
    torus('bouee_bande', 0.088, 0.012, (BX + math.cos(a) * 0.28, BY + math.sin(a) * 0.28, BZ), CREAM, rot=(0, 0, a), seg=18, minor=6, kind='fabric')
    for d in (-0.035, 0.035):
        b = a + d / 0.28
        torus('bouee_bande', 0.088, 0.012, (BX + math.cos(b) * 0.28, BY + math.sin(b) * 0.28, BZ), CREAM, rot=(0, 0, b), seg=18, minor=6, kind='fabric')
# la ligne de vie : une cordelette qui pend en festons entre les bandes, et la boucle qui tient la bouée au piton
for i in range(4):
    a0 = i / 4 * PI * 2 + PI / 4
    a1 = a0 + PI / 2
    pts = []
    for k in range(9):
        t = k / 8
        a = a0 + (a1 - a0) * t
        rr = 0.37 + math.sin(t * PI) * 0.05
        pts.append((BX + math.cos(a) * rr, BY + math.sin(a) * rr - math.sin(t * PI) * 0.03, BZ + 0.02))
    tube('bouee_ligne', pts, 0.01, CREAM, seg=6, kind='fabric')
tube('bouee_cordon', [(BX, 3.67, -2.88), (BX - 0.04, 3.6, -2.87), (BX, 3.56, -2.86)], 0.01, CREAM, seg=6, kind='fabric')

# ——— l'écoutille étanche (mur de gauche, tournée vers +x) ———
h = Grp((-2.96, 2.35, -2.38), ry=PI2)
torus('ecoutille_cadre', 0.5, 0.06, h.p((0, 0, 0)), COPPER, rot=h.r((PI2, 0, 0)), seg=44, minor=12, kind='metal')
cyl('ecoutille_porte', 0.46, 0.07, h.p((0, 0, 0.015)), HULL_D, rot=h.r((PI2, 0, 0)), seg=44, bevel=0.025, kind='metal')
cyl('ecoutille_disque', 0.38, 0.02, h.p((0, 0, 0.055)), IRON, rot=h.r((PI2, 0, 0)), seg=44, bevel=0.008, kind='metal')
for k in range(16):
    a = k / 16 * PI * 2
    ell('ecoutille_boulon', (0.026, 0.026, 0.022), h.p((math.cos(a) * 0.5, math.sin(a) * 0.5, 0.05)), BRASS, rot=h.r(), seg=8, kind='metal')
torus('ecoutille_roue', 0.2, 0.024, h.p((0, 0, 0.11)), BRASS, rot=h.r((PI2, 0, 0)), seg=32, minor=10, kind='metal')
for k in range(6):
    a = k / 6 * PI * 2 + 0.3
    limb('ecoutille_rayon', h.p((0, 0, 0.11)), h.p((math.cos(a) * 0.2, math.sin(a) * 0.2, 0.11)), 0.012, BRASS_D, seg=8, kind='metal')
    ell('ecoutille_pommeau', (0.026, 0.026, 0.026), h.p((math.cos(a) * 0.2, math.sin(a) * 0.2, 0.11)), BRASS, rot=h.r(), seg=10, kind='metal')
cyl('ecoutille_moyeu', 0.055, 0.08, h.p((0, 0, 0.09)), BRASS, rot=h.r((PI2, 0, 0)), seg=16, bevel=0.015, kind='metal')
for y in (-0.28, 0.28):
    rbox('ecoutille_charniere', (0.14, 0.14, 0.08), h.p((-0.5, y, 0.02)), BRASS, r=0.025, seg=3, rot=h.r(), kind='metal')
    cyl('ecoutille_gond', 0.03, 0.18, h.p((-0.56, y, 0.04)), BRASS_D, rot=h.r(), seg=12, kind='metal')
rbox('ecoutille_loquet', (0.12, 0.05, 0.05), h.p((0.42, 0.0, 0.07)), BAND, r=0.02, seg=3, rot=h.r(), kind='metal')
# un rond rouge peint au pochoir sous l'écoutille (sas)
cyl('ecoutille_pastille', 0.05, 0.01, h.p((0.0, -0.62, -0.025)), RED, rot=h.r((PI2, 0, 0)), seg=18)

# ——— le râtelier : palmes rouges croisées et masque (mur de gauche, tourné vers +x) ———
gr = Grp((-2.95, 2.0, 2.8), ry=PI2)
rbox('ratelier', (0.6, 0.06, 0.05), gr.p((0, 0.45, 0)), WOOD_D, r=0.02, seg=3, rot=gr.r(), kind='wood')
for x in (-0.22, 0.22):
    ell('ratelier_piton', (0.024, 0.024, 0.04), gr.p((x, 0.45, 0.04)), BRASS, rot=gr.r(), seg=10, kind='metal')
FIN = [(-0.045, 0), (0.045, 0), (0.05, 0.14), (0.09, 0.22), (0.115, 0.36), (0.115, 0.5), (0.09, 0.56), (-0.09, 0.56), (-0.115, 0.5), (-0.115, 0.36), (-0.09, 0.22), (-0.05, 0.14)]
for s in (-1, 1):
    rz = s * 0.28
    off = (s * 0.02, 0.06, 0.01 + (s + 1) * 0.012)

    def fp(q, rz=rz, off=off):
        c, n = math.cos(rz), math.sin(rz)
        return gr.p((q[0] * c - q[1] * n + off[0], q[0] * n + q[1] * c + off[1], q[2] + off[2]))
    prism('palme', [(x, y - 0.28) for x, y in FIN], 0.018, RED, pos=fp((0, 0, 0)), rot=gr.r((0, 0, rz)), r=0.006, seg=2)
    rbox('palme_chausson', (0.12, 0.12, 0.05), fp((0, -0.2, 0.025)), 0xa82e38, r=0.024, seg=3, rot=gr.r((0, 0, rz)))
    for k in (-1, 1):
        rbox('palme_nervure', (0.014, 0.36, 0.01), fp((k * 0.05, 0.06, 0.012)), 0xb8343e, r=0.005, seg=2, rot=gr.r((0, 0, rz - k * 0.08)))
mg = Grp(gr.p((0, 0.05, 0.07)), ry=PI2)
torus('masque_jupe', 0.075, 0.024, mg.p((0, 0, 0)), IRON, rot=mg.r((PI2, 0, 0)), seg=24, minor=10)
cyl('masque_verre', 0.07, 0.012, mg.p((0, 0, 0.012)), 0x9fc6cc, rot=mg.r((PI2, 0, 0)), seg=22)
torus('masque_cercle', 0.074, 0.008, mg.p((0, 0, 0.02)), STEEL, rot=mg.r((PI2, 0, 0)), seg=24, minor=6, kind='metal')
tube('masque_sangle', [mg.p((-0.09, 0, -0.01)), mg.p((-0.12, 0.08, -0.03)), mg.p((0, 0.15, -0.04)), mg.p((0.12, 0.08, -0.03)), mg.p((0.09, 0, -0.01))], 0.012, IRON, seg=6)

# ——— la fougère de mer dans son pot de cuivre (au sol, entre le sonar et l'orgue) ———
FX, FZ = -2.5, -1.56
lathe('pot_soucoupe', [(0.0, 0), (0.2, 0), (0.26, 0.012), (0.28, 0.03), (0.268, 0.034), (0.24, 0.02), (0.0, 0.016)], (FX, 0, FZ), BRASS_D, seg=30, kind='metal')
lathe('pot', [(0.0, 0), (0.1, 0), (0.12, 0.02), (0.16, 0.1), (0.19, 0.2), (0.2, 0.27), (0.19, 0.3), (0.2, 0.31), (0.218, 0.32), (0.222, 0.336), (0.206, 0.348), (0.19, 0.336), (0.186, 0.31), (0.0, 0.31)], (FX, 0.034, FZ), COPPER_D, seg=30, kind='metal')
torus('pot_bague', 0.196, 0.011, (FX, 0.2, FZ), BRASS, seg=30, minor=6, kind='metal')
for s in (-1, 1):
    torus('pot_anse', 0.04, 0.008, (FX + s * 0.208, 0.27, FZ), BRASS, rot=(0, 0, PI2), seg=14, minor=6, kind='metal')
ell('pot_vdg', (0.05, 0.03, 0.02), (FX + 0.12, 0.17, FZ + 0.14), VERD, rot=(0, 0.8, 0), seg=10, kind='metal')
ell('terre', (0.18, 0.02, 0.18), (FX, 0.335, FZ), 0x4a3426, seg=24, kind='stone')
# les frondes : une tige qui s'arque, des folioles par paires qui rapetissent vers le bout
FERN_D, FERN_L = 0x3f8a74, 0x6fb89a
for i in range(12):
    a = i / 12 * PI * 2 + 0.3
    ln = 0.5 + (i % 3) * 0.08
    up = 0.75 + (i % 2) * 0.25
    pts = []
    for k in range(8):
        t = k / 7
        d = 0.03 + t * ln * 0.85
        y = 0.35 + math.sin(t * PI * 0.62) * ln * up - t * t * 0.08
        pts.append((FX + math.cos(a) * d, y, FZ + math.sin(a) * d))
    col = FERN_D if i % 2 else FERN_L
    tube('fronde_tige', pts, 0.009, col, seg=5)
    for k in range(1, 8):
        t = k / 8
        j = min(int(t * 7), 6)
        p0 = pts[j]
        p1 = pts[j + 1]
        f = t * 7 - j
        p = tuple(p0[q] + (p1[q] - p0[q]) * f for q in range(3))
        size = 0.075 * (1 - t * 0.65)
        for s in (-1, 1):
            b = a + s * 1.2
            ell('foliole', (size, 0.008, size * 0.38), (p[0] + math.cos(b) * size * 0.8, p[1] + 0.004, p[2] + math.sin(b) * size * 0.8), FERN_L if (i + k) % 2 else FERN_D, rot=(0, -b, s * 0.25), seg=8)
finish('trim', 512)
