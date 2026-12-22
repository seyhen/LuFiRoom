"""Les affaires des passagers, en un seul modèle dans le repère du monde (origine de la pièce) : le sac à dos corail et la veste lilas
roulée du coffre ouvert (avec la sangle qui pend), le coussin de nuque menthe et le masque de nuit du siège D de la rangée 2, le plaid de
la rangée 1, les deux baskets sur la moquette. Constantes de layout.ts : IN = -3, BIN = {y0 3,1, depth 0,62}, ROW_X = [-1,5 ; 0,9],
SEAT_Z.D = 1,62, dessus de l'assise 0,512."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from gummy import *
import gummy as _g
from mathutils import Matrix, Vector

PI2 = math.pi / 2
T2B4 = Matrix(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1)))

def group(build, M):
    """construit `build()` puis applique la matrice (repère three, 4x4) à tout ce qu'il a créé"""
    n = len(_g._objs)
    build()
    Mb = T2B4 @ M @ T2B4.inverted()
    for o in _g._objs[n:]:
        o.matrix_basis = Mb @ o.matrix_basis

def T(x, y, z): return Matrix.Translation(Vector((x, y, z)))
def Ry(a): return Matrix.Rotation(a, 4, 'Y')
def Rx(a): return Matrix.Rotation(a, 4, 'X')

reset()
FACE = -3.0 + 0.62 + 0.008
cx, y0 = 0.6, 3.1 + 0.17

# ---- le sac à dos corail, dans le coffre (centre 0,36 ; 3,51 ; FACE-0,03)
CO, CO_L, CO_D, STRAP, STEEL, CREAM = 0xf08a78, 0xf59a88, 0xd86a58, 0x6a74a0, 0xdde2e8, 0xf0ecdf
bx, by, bz = cx - 0.24, y0 + 0.24, FACE - 0.03
rbox('sac', (0.42, 0.46, 0.26), (bx, by, bz), CO, r=0.09, seg=6, kind='fabric')
rbox('sac_fond', (0.40, 0.06, 0.25), (bx, by - 0.22, bz + 0.005), CO_D, r=0.03, seg=4, kind='fabric')
ell('sac_haut', (0.2, 0.05, 0.12), (bx, by + 0.215, bz), CO_L, seg=18, kind='fabric')
rbox('poche', (0.30, 0.2, 0.07), (bx, by - 0.08, bz + 0.15), CO_L, r=0.04, seg=5, kind='fabric')
cyl('zip', 0.007, 0.26, (bx, by - 0.02, bz + 0.188), 0xdfe4ea, rot=(0, 0, PI2), seg=8)
ell('tirette', (0.018, 0.03, 0.01), (bx + 0.11, by - 0.04, bz + 0.192), 0xdfe4ea, seg=10)
for sg in (-1, 1):
    ell('gourde', (0.035, 0.12, 0.05), (bx + sg * 0.215, by - 0.08, bz + 0.03), CO_D, seg=14, kind='fabric')
torus('poignee', 0.06, 0.012, (bx, by + 0.255, bz + 0.02), STRAP, rot=(0, 0, 0), seg=18, minor=6)
# la sangle qui pend hors du coffre, sa boucle
rbox('sangle', (0.05, 0.5, 0.014), (cx - 0.4, y0 - 0.2, FACE + 0.05), STRAP, r=0.006, rot=(0, 0, 0.06), seg=3, kind='fabric')
rbox('boucle', (0.065, 0.04, 0.022), (cx - 0.41, y0 - 0.33, FACE + 0.06), STEEL, r=0.01, seg=3, kind='metal')

# ---- la veste lilas roulée, sa manche qui retombe, son revers crème
LI, LI_D = 0xb4a4dc, 0xa494cc
jx, jy, jz = cx + 0.24, y0 + 0.14, FACE - 0.02
cyl('rouleau', 0.13, 0.48, (jx, jy, jz), LI, rot=(0, 0, PI2), seg=22, kind='fabric')
ell('bout_r', (0.06, 0.125, 0.125), (jx + 0.245, jy, jz), LI_D, seg=16, kind='fabric')
ell('bout_l', (0.05, 0.12, 0.12), (jx - 0.245, jy, jz), LI_D, seg=16, kind='fabric')
ell('capuche', (0.14, 0.05, 0.09), (jx - 0.02, jy + 0.1, jz - 0.04), LI_D, seg=16, kind='fabric')
cyl('zip_v', 0.008, 0.46, (jx, jy + 0.0, jz + 0.128), CREAM, rot=(0, 0, PI2), seg=8)
cyl('manche', 0.06, 0.42, (jx + 0.1, jy - 0.20, jz + 0.1), LI, rot=(0, 0, 0.06), seg=14, kind='fabric')
ell('coude', (0.065, 0.05, 0.065), (jx + 0.1, jy + 0.0, jz + 0.1), LI, seg=12, kind='fabric')
cyl('poignet', 0.055, 0.06, (jx + 0.1 - 0.012, jy - 0.405, jz + 0.1), CREAM, rot=(0, 0, 0.06), seg=14, kind='knit')

# ---- le coussin de nuque (rangée 2, siège D) : un C de boudins fondus, fermé par une bride et une pression
nx, ny, nz = 0.9, 0.512, 1.62
MINT, MINT_D = 0x9fdcc6, 0x84c9b0
def neck():
    R, N = 0.125, 16
    for i in range(N + 1):
        a = 0.35 + i / N * math.pi * 1.4
        col = MINT_D if i < 2 or i > N - 2 else MINT
        ell('nuque', (0.062, 0.056, 0.062), (math.cos(a) * R, 0.0, math.sin(a) * R), col, seg=14, kind='fabric')
    for e in (0.35, 0.35 + math.pi * 1.4):
        ell('bout', (0.05, 0.05, 0.05), (math.cos(e) * R * 0.99, 0.0, math.sin(e) * R * 0.99), MINT_D, seg=12, kind='fabric')
    ell('pression', (0.02, 0.012, 0.02), (math.cos(0.85) * 0.125, 0.056, math.sin(0.85) * 0.125), CREAM, seg=10)
group(neck, T(nx - 0.04, ny + 0.056, nz - 0.08) @ Ry(0.5))
# le masque de nuit : bandeau, deux coques, pont, élastique
def mask():
    rbox('bandeau', (0.1, 0.018, 0.22), (0, 0.009, 0), CO, r=0.008, seg=3, kind='fabric')
    for sg in (-1, 1):
        ell('coque', (0.05, 0.02, 0.055), (0, 0.017, sg * 0.055), CO_L, seg=14, kind='fabric')
        rbox('elastique', (0.012, 0.008, 0.08), (-0.02, 0.005, sg * 0.15), CREAM, r=0.003, rot=(0, sg * 0.3, 0), seg=2, kind='knit')
    ell('pont', (0.02, 0.012, 0.014), (0.01, 0.025, 0), CO_D, seg=8)
group(mask, T(nx + 0.06, ny + 0.012, nz + 0.2) @ Ry(0.4))

# ---- le plaid de la compagnie (rangée 1, siège D) : lilas à bande ivoire, oreiller crème, un pan qui retombe devant
def plaid():
    rbox('base', (0.5, 0.056, 0.6), (0, 0.03, 0), LI, r=0.024, seg=4, kind='knit')
    rbox('pli', (0.34, 0.08, 0.44), (-0.04, 0.08, 0.05), LI, r=0.035, rot=(0, -0.3, 0.06), seg=5, kind='knit')
    rbox('bande', (0.36, 0.012, 0.07), (-0.04, 0.126, 0.05), CREAM, r=0.005, rot=(0, -0.3, 0.06), seg=2, kind='knit')
    ell('oreiller', (0.18, 0.045, 0.035), (-0.04, 0.115, 0.05), CREAM, rot=(0, -0.3, 0.06), seg=14, kind='fabric')
    cyl('rouleau', 0.05, 0.6, (0.3, 0.035, 0.03), LI, rot=(PI2, 0, 0), seg=16, kind='knit')
    rbox('pan', (0.026, 0.26, 0.5), (0.37, -0.1, 0.03), LI, r=0.011, rot=(0, 0, 0.36), seg=3, kind='knit')
    cyl('ourlet', 0.036, 0.47, (0.425, -0.25, 0.03), 0xaa9ad2, rot=(PI2, 0, 0), seg=12, kind='knit')
    rbox('bande_p', (0.03, 0.04, 0.5), (0.405, -0.19, 0.03), CREAM, r=0.004, rot=(0, 0, 0.36), seg=2, kind='knit')
group(plaid, T(-1.5, 0.512 + 0.03 - 0.03, 1.62) @ Ry(0.08))

# ---- les baskets sur la moquette : semelle blanche, tige violette, bout rond, languette, collerette, lacets
VI, VI_D, WH = 0x7a63c0, 0x5f4aa6, 0xf4f1ea
def sneaker():
    rbox('semelle', (0.31, 0.045, 0.114), (0, 0.022, 0), WH, r=0.02, seg=4, kind='leather')
    rbox('bande_s', (0.30, 0.01, 0.118), (0, 0.016, 0), 0xb6b0c4, r=0.004, seg=2)
    ell('tige', (0.105, 0.06, 0.05), (-0.04, 0.08, 0), VI, seg=18, kind='fabric')
    ell('avant', (0.085, 0.04, 0.052), (0.07, 0.05, 0), VI, seg=16, kind='fabric')
    ell('bout', (0.04, 0.03, 0.054), (0.12, 0.045, 0), WH, seg=14, kind='leather')
    ell('talon', (0.04, 0.065, 0.048), (-0.115, 0.075, 0), VI_D, seg=14, kind='fabric')
    ell('langue', (0.04, 0.03, 0.03), (-0.03, 0.125, 0), 0xf0e6d8, seg=12, kind='fabric')
    torus('col', 0.04, 0.012, (-0.075, 0.128, 0), VI_D, seg=18, minor=6)
    ell('dedans', (0.04, 0.008, 0.03), (-0.078, 0.128, 0), 0x2a2440, seg=12)
    for i in range(3):
        rbox('lacet', (0.012, 0.008, 0.075), (i * 0.03, 0.12 - i * 0.017 + 0.012, 0), CREAM, r=0.003, seg=2)
    ell('logo', (0.03, 0.012, 0.004), (-0.04, 0.075, 0.052), WH, seg=8)
base = T(1.78, 0, 1.42) @ Matrix.Scale(1.6, 4)
group(sneaker, base @ Ry(0.5))
group(sneaker, base @ T(0.06, 0, 0.16) @ Rx(PI2 - 0.1) @ Ry(-0.3) @ T(0, -0.055, 0))

# ---- rangée 1, siège B : un livre de poche posé ouvert en toit, une trousse de toilette jaune à la tirette ouverte
BOOKC, PAGESC, POUCH, POUCH_L = 0x4a8f86, 0xf4ecdc, 0xf4d27c, 0xf8dc92
def book():
    for sg in (-1, 1):
        rbox('couv', (0.16, 0.008, 0.22), (sg * 0.07, 0.03, 0), BOOKC, r=0.004, rot=(0, 0, -sg * 0.5), seg=2, kind='leather')
        rbox('pages', (0.13, 0.03, 0.2), (sg * 0.052, 0.02, 0), PAGESC, r=0.006, rot=(0, 0, -sg * 0.5), seg=2)
    rbox('dos', (0.03, 0.03, 0.22), (0, 0.062, 0), BOOKC, r=0.012, seg=3, kind='leather')
    rbox('titre', (0.032, 0.01, 0.08), (0, 0.075, 0.04), CREAM, r=0.004, seg=1)
group(book, T(-1.5 + 0.02, 0.512, -1.42 - 0.12) @ Ry(0.35))
def pouch():
    ell('trousse', (0.13, 0.055, 0.075), (0, 0.05, 0), POUCH, seg=22, kind='fabric')
    ell('trousse_h', (0.12, 0.03, 0.06), (0, 0.075, 0), POUCH_L, seg=18, kind='fabric')
    cyl('zip', 0.006, 0.22, (0, 0.104, 0), 0x2a3354, rot=(0, 0, PI2), seg=6)
    rbox('tirette', (0.035, 0.012, 0.024), (0.08, 0.108, 0.0), STEEL, r=0.005, seg=2, kind='metal')
    ell('anse', (0.03, 0.02, 0.012), (-0.135, 0.06, 0), CO, seg=10)
group(pouch, T(-1.5 - 0.02, 0.512, -1.42 + 0.2) @ Ry(-0.3))
# ---- rangée 1, siège C : le plaid plié et l'oreiller de la compagnie, dans leurs sachets (le plastique reste dans Props.tsx)
def bagged():
    rbox('plaid_p', (0.34, 0.08, 0.28), (0, 0.045, 0), LI, r=0.035, seg=5, kind='knit')
    rbox('plaid_b', (0.345, 0.082, 0.05), (0, 0.045, 0.06), CREAM, r=0.03, seg=4, kind='knit')
group(bagged, T(-1.5 - 0.02, 0.512, -0.54) @ Ry(0.1))
def pillowb():
    rbox('oreiller', (0.3, 0.075, 0.24), (0, 0.13, 0), 0xfffcf2, r=0.035, seg=5, kind='fabric')
    ell('oreiller_b', (0.13, 0.02, 0.1), (0, 0.168, 0), 0xf3efe2, seg=16, kind='fabric')
    rbox('oreiller_l', (0.06, 0.006, 0.04), (0.08, 0.17, 0.07), 0x9fdcc6, r=0.003, seg=1)
group(pillowb, T(-1.5, 0.512, -0.54 + 0.02) @ Ry(-0.15))

n = export(os.path.join(os.path.dirname(__file__), '../../../public/models/airplane/belongings.glb'), bake=512, normal=0.4, pattern=0.35)
print('belongings', n)
