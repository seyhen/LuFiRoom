"""Ce qui habille les murs et le dessus des lave-linge (Props.tsx, Shelf et WallDecor ; Details.tsx, WallTrim, Poster et MachineTops), dans le
repère de la pièce : l'étagère et ses bidons, la boîte de lessive en poudre et sa doseuse, les boîtes de dosettes ; le cadre des tarifs,
le boîtier de l'horloge, la grille de ventilation et sa gaine annelée, l'extincteur, le cadre des petites annonces ; le split de
climatisation, le bloc « sortie », l'interrupteur et les prises ; la patère, l'imperméable jaune et le manteau menthe ; l'affiche du
soleil levant ; sur les machines, la pile de serviettes, la boîte de feuilles anti-statiques et la succulente dans son pot.
Restent dans le TSX : les faces peintes (tarifs, consignes, cadran et aiguilles, liège, étiquettes des bidons), la goulotte et la corniche."""
from _kit import *

IN = -3.0
TOPM = 0.1 + 0.86
reset()
W = Frame()
# --- l'étagère au-dessus des lave-linge : la planche épaisse à chant arrondi, trois consoles galbées
z0, z1 = -1.85, 1.7
W.box('planche', (0.27, 0.04, z1 - z0), (IN + 0.135, 1.62, (z0 + z1) / 2), LAMINATE, r=0.016, kind='wood')
for z in (z0 + 0.3, 0.0, z1 - 0.3):
    W.box('console', (0.2, 0.03, 0.03), (IN + 0.1, 1.585, z), STEEL, r=0.012, seg=3, kind='metal')
    W.box('console_v', (0.03, 0.16, 0.03), (IN + 0.02, 1.52, z), STEEL, r=0.012, seg=3, kind='metal')
    W.tube('jambe', (IN + 0.03, 1.45, z), (IN + 0.18, 1.585, z), 0.01, STEEL)
jug(W, 'bidon1', (IN + 0.13, 1.64, -1.4), BOT_BLUE, CAP_BLUE, h=0.22)
jug(W, 'bidon2', (IN + 0.13, 1.64, -1.15), BOT_PINK, CAP_PINK, h=0.2)
jug(W, 'bidon3', (IN + 0.13, 1.64, 0.9), BOT_BLUE, CAP_BLUE, h=0.22)
# la boîte de lessive en poudre : le carton beurre, le couvercle corail entrouvert, la doseuse posée dessus, la poudre renversée
Bx = Frame((IN + 0.13, 1.64, -0.35))
Bx.box('carton', (0.16, 0.2, 0.24), (0, 0.1, 0), BUTTER, r=0.018)
Bx.box('bande', (0.164, 0.05, 0.244), (0, 0.11, 0), CORAL, r=0.016, seg=3)
Bx.box('couvercle', (0.165, 0.03, 0.245), (0, 0.205, -0.01), CORAL, r=0.012, R3=R(-0.12, 0, 0))
Bx.cyl('doseuse', 0.035, 0.05, (0.0, 0.245, 0.05), FRAME, seg=16, r_top=0.03, bevel=0.006)
Bx.ell('poudre', (0.05, 0.006, 0.035), (0.04, 0.003, 0.16), 0xf6fbff, seg=12)
for i, (z, c) in enumerate(((0.25, LILAC), (0.45, MINT_C))):
    D = Frame((IN + 0.13, 1.64, z), 0.1 * (i * 2 - 1))
    D.box('dosettes', (0.14, 0.1, 0.14), (0, 0.05, 0), c, r=0.03)
    D.box('fenetre', (0.008, 0.05, 0.08), (0.071, 0.05, 0), 0xf6fbff, r=0.012, seg=2)
    for k in range(3):
        D.ell('dosette', (0.018, 0.012, 0.018), (0.07 + 0.002, 0.04 + (k % 2) * 0.02, -0.025 + k * 0.025), (SKY, PINK_C, BUTTER)[k], seg=10)
# --- le cadre émaillé des tarifs (la face peinte est posée par le TSX à IN + 0,012)
W.box('tarifs', (0.016, 0.76, 1.1), (IN + 0.004, 2.35, -0.55), FRAME, r=0.014, seg=3)
for z in (-1.06, -0.04):
    for y in (2.68, 2.02):
        W.ell('vis', (0.008, 0.012, 0.012), (IN + 0.014, y, z), CHROME, seg=8)
# --- le boîtier de l'horloge murale : la lunette épaisse, le dos (cadran et aiguilles dans le TSX)
C = Frame((IN + 0.03, 2.62, 1.55))
C.cyl('lunette', 0.275, 0.05, (0, 0, 0), FRAME, R3=R(0, 0, PI2), seg=40, bevel=0.016)
C.torus('jonc', 0.26, 0.016, (0.025, 0, 0), STEEL_D, R3=R(0, 0, PI2), seg=40, minor=8)
C.ell('anneau', (0.01, 0.03, 0.03), (-0.0, 0.29, 0), STEEL, seg=10)
# --- la grille de ventilation au-dessus des séchoirs, ses lames, sa gaine annelée qui monte
V = Frame((IN + 0.02, 2.6, -2.5))
V.box('grille', (0.04, 0.36, 0.52), (0, 0, 0), FRAME, r=0.02)
for y in (-0.11, -0.04, 0.03, 0.1):
    V.box('lame', (0.024, 0.032, 0.44), (0.025, y, 0), STEEL_D, r=0.012, seg=3, R3=R(0, 0, 0.3))
W.cyl('gaine', 0.07, 0.6, (IN + 0.1, 2.12, -2.5), STEEL, seg=18, kind='metal')
for y in (1.87, 1.97, 2.07, 2.17, 2.27, 2.37):
    W.torus('anneau', 0.072, 0.01, (IN + 0.1, y, -2.5), STEEL, seg=20, minor=6)
W.box('collier', (0.03, 0.04, 0.17), (IN + 0.04, 1.9, -2.5), STEEL_D, r=0.012, seg=2)
# --- l'extincteur rouge sur son crochet : le corps, le dôme, la tête, la poignée, le tuyau, l'étiquette, le support
E = Frame((IN + 0.1, 0.55, -1.98))
E.cyl('corps', 0.078, 0.42, (0, 0.21, 0), CORAL, seg=22, bevel=0.03)
E.ell('dome', (0.076, 0.04, 0.076), (0, 0.42, 0), CORAL, seg=18)
E.box('tete', (0.05, 0.07, 0.12), (0, 0.475, 0), FRAME_D, r=0.016, seg=3)
E.box('poignee', (0.03, 0.016, 0.14), (0, 0.52, -0.02), FRAME_D, r=0.008, seg=2, R3=R(0.2, 0, 0))
E.sweep('tuyau', [(0, 0.47, 0.06), (0.03, 0.44, 0.1), (0.06, 0.3, 0.1), (0.07, 0.18, 0.08)], 0.012, FRAME_D, seg=8)
E.box('etiquette', (0.01, 0.13, 0.1), (0.074, 0.24, 0), WHITE, r=0.006, seg=2)
E.box('bande', (0.012, 0.03, 0.08), (0.08, 0.27, 0), CORAL, r=0.004, seg=1)
E.box('support', (0.03, 0.08, 0.1), (-0.075, 0.3, 0), STEEL_D, r=0.01, seg=2)
# --- le cadre des petites annonces au-dessus du distributeur (le liège est un plan du TSX)
W.box('annonces', (0.7, 0.57, 0.016), (2.72, 2.35, IN + 0.004), WOOD_D, r=0.014, seg=3, kind='wood')
# --- le split de climatisation : la coque bombée, la fente de soufflage, la bavette, le voyant, sa gaine de condensat
A = Frame((-2.05, 3.72, IN + 0.12))
A.box('coque', (1.05, 0.3, 0.22), (0, 0, 0), FRAME, r=0.09, seg=6)
A.box('fente', (0.9, 0.04, 0.16), (0, -0.1, 0.03), FRAME_D, r=0.016, seg=3)
A.put(rbox('bavette', (0.86, 0.022, 0.11), (0, 0, 0), FRAME, r=0.01, seg=3), (0, -0.135, 0.075), R(0.45, 0, 0))
A.box('joint', (0.5, 0.012, 0.012), (-0.17, 0.07, 0.112), STEEL_D, r=0.005, seg=1)
for x in (0.4, 0.36):
    A.ell('voyant', (0.011, 0.011, 0.008), (x, 0.06, 0.112), CORAL if x > 0.38 else MINT_P, seg=8)
W.cyl('condensat', 0.012, 0.9, (-1.57, 3.2, IN + 0.03), STEEL, seg=8)
# --- le bloc « sortie » au-dessus de la porte : caisson, face verte, le petit bonhomme qui court et la flèche, la tige
X = Frame((1.75, 3.86, IN + 0.05))
X.box('caisson', (0.56, 0.22, 0.08), (0, 0, 0), FRAME, r=0.035, seg=5)
X.box('face', (0.5, 0.16, 0.014), (0, 0, 0.042), MINT_C, r=0.014, seg=3)
X.ell('tete', (0.018, 0.018, 0.008), (-0.07, 0.045, 0.052), WHITE, seg=10)
X.box('torse', (0.03, 0.08, 0.008), (-0.07, -0.01, 0.052), WHITE, r=0.004, seg=1, R3=R(0, 0, -0.35))
X.box('jambe', (0.07, 0.016, 0.008), (-0.095, -0.05, 0.052), WHITE, r=0.004, seg=1, R3=R(0, 0, 0.8))
X.box('jambe2', (0.07, 0.016, 0.008), (-0.045, -0.055, 0.052), WHITE, r=0.004, seg=1, R3=R(0, 0, -0.6))
X.box('bras', (0.1, 0.015, 0.008), (0.0, -0.01, 0.052), WHITE, r=0.004, seg=1, R3=R(0, 0, 0.15))
X.box('fleche', (0.14, 0.022, 0.008), (0.12, 0.0, 0.052), WHITE, r=0.006, seg=1)
for s in (-1, 1):
    X.box('pointe', (0.05, 0.022, 0.008), (0.2, s * 0.014, 0.052), WHITE, r=0.006, seg=1, R3=R(0, 0, -s * 0.7))
X.cyl('tige', 0.01, 0.1, (0, 0.16, -0.01), CHROME, seg=8)
# --- l'interrupteur double et les deux prises, entre les séchoirs et la vitrine
for y, kind in ((1.2, 'inter'), (0.95, 'prise')):
    Q = Frame((-1.72, y, IN + 0.012))
    Q.box('plaque', (0.1, 0.155 if kind == 'inter' else 0.1, 0.018), (0, 0, 0), FRAME, r=0.012, seg=3)
    if kind == 'inter':
        for yy in (-0.036, 0.036):
            Q.box('bascule', (0.045, 0.055, 0.014), (0, yy, 0.012), PAPER, r=0.008, seg=2)
    else:
        for x in (-0.024, 0.024):
            Q.cyl('trou', 0.013, 0.012, (x, 0, 0.012), STEEL_D, R3=R(PI2, 0, 0), seg=12)
# --- la patère au-dessus de la sansevieria : la planche, trois chevilles à boule, l'imperméable jaune et le manteau menthe
Pt = Frame((IN, 1.95, 2.2))
Pt.box('patere', (0.045, 0.1, 0.8), (0.022, 0, 0), WOOD, r=0.018, kind='wood')
for z in (-0.28, 0, 0.28):
    Pt.cyl('cheville', 0.013, 0.09, (0.08, -0.005, z), CHROME, R3=R(0, 0, PI2), seg=10)
    Pt.ell('boule', (0.022, 0.022, 0.022), (0.13, -0.005, z), CHROME, seg=10)
garment(Pt, 'impermeable', (0.1, -0.025, -0.28), YELLOW, kind='shirt', ry=PI2, s=0.74, hang=WOOD, trim=0xe0b42a, accent=FRAME_D)
garment(Pt, 'manteau', (0.1, -0.025, 0.28), MINT_C, kind='coat', ry=PI2, s=0.66, hang=WOOD, trim=0x7cc4aa)
# --- l'affiche du soleil levant au mur de gauche : le cadre de bois, le papier, le soleil, trois collines, la bande de titre
Po = Frame((IN + 0.016, 2.45, -1.55))
Po.box('cadre', (0.034, 0.68, 0.5), (0, 0, 0), WOOD_D, r=0.014, kind='wood')
Po.box('papier', (0.012, 0.6, 0.42), (0.016, 0, 0), PAPER, r=0.005, seg=1)
Po.cyl('soleil', 0.1, 0.012, (0.024, 0.09, 0), CORAL, R3=R(0, 0, PI2), seg=28, bevel=0.004)
for k, (z, r_, c) in enumerate(((-0.12, 0.17, MINT_P), (0.1, 0.2, SKY), (-0.02, 0.13, CORAL))):
    Po.put(ell('colline', (0.01, r_ * 0.55, r_), (0, 0, 0), c, seg=20), (0.026 + k * 0.003, -0.13, z))
Po.box('pied', (0.014, 0.1, 0.42), (0.03, -0.22, 0), BLUE_D, r=0.005, seg=1)
Po.box('titre', (0.012, 0.05, 0.3), (0.026, 0.23, 0), INK, r=0.006, seg=1)
Po.box('sous', (0.012, 0.022, 0.2), (0.04, -0.245, 0), PAPER, r=0.005, seg=1)
# --- sur les lave-linge : la pile de trois serviettes (pli vers la rue), la boîte de feuilles anti-statiques, la succulente
for i, (a, b) in enumerate(((CORAL, 0xfff2e8), (SKY, WHITE), (BUTTER, 0xe88a5a))):
    towel(W, 'serv%d' % i, (-2.69 + i * 0.012, TOPM + i * 0.046, 0.55), 0.4, 0.3, a, b, ry=(i - 1) * 0.12)
Fs = Frame((-2.82, TOPM, 0.15), 0.3)
Fs.box('feuilles', (0.13, 0.17, 0.07), (0, 0.085, 0), CORAL, r=0.018)
Fs.box('ouverture', (0.08, 0.014, 0.04), (0, 0.17, 0), WHITE, r=0.006, seg=2)
Fs.ell('feuille', (0.03, 0.02, 0.006), (0, 0.19, 0), WHITE, seg=10, kind='fabric')
Fs.box('logo', (0.1, 0.06, 0.006), (0, 0.09, 0.036), WHITE, r=0.012, seg=2)
Su = Frame((-2.8, TOPM, -1.2))
tub(Su, 'pot', (0, 0, 0), 0.055, 0.068, 0.085, 0.008, 0xe8705a, inner=0xc85a48)
Su.cyl('terre', 0.058, 0.01, (0, 0.074, 0), 0x5a4030, seg=18)
for k in range(9):
    a = k * 2.4
    rise = 0.5 + 0.08 * (k % 3)
    Rk = R(0, -a, 0) @ R(0, 0, rise)
    Su.put(ell('feuille', (0.06, 0.016, 0.026), (0, 0, 0), 0x3f8a5a if k % 2 else 0x5a9a5a, seg=12), tuple(Vector((0, 0.09, 0)) + Rk @ Vector((0.045, 0, 0))), Rk)
Su.ell('coeur', (0.025, 0.03, 0.025), (0, 0.1, 0), 0x9cbf5a, seg=12)

n = export(os.path.join(OUT, 'wall.glb'), bake=BAKE, bake_ao=0.35, normal=0.3, pattern=0.3)
print('wall', n)
