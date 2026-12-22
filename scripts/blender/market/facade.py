"""La façade du fond et ce qui y est accroché, en repère du monde : le cadre d'acier de la baie (meneaux en croix, appui de bois), le store (armature,
bande festonnée), deux climatiseurs (grille ronde, ailettes, bavette rouillée, consoles, tuyau d'évacuation), la descente d'eau et le tuyau de gaz avec
leurs colliers, le compteur électrique et sa boîte de dérivation, les câbles qui pendent, les corniches de tôle, le bras et le caisson de l'enseigne au
néon, les caissons et les potences des quatre petits néons en drapeau, et le poteau électrique de béton (traverses, isolateurs, transformateur,
échelons, miroir de carrefour, bande rouge et blanche). Les plans peints (vitre, affiches, néons, toile rayée) et les fils restent en TSX."""
import math
from _lib import *
BAKE = int(os.environ.get('BAKE', '384'))
STEEL, STEEL_D, IRON, RUST, WOOD_D, WOOD_P, CREAM, INDIGO, CONCRETE, YELLOW, RED, GLASS = 0xa5b0c2, 0x4b5568, 0x2c2838, 0x9a5a3a, 0x4e3128, 0xd8a878, 0xf0e6d0, 0x27358c, 0x8e8c98, 0xf2c04a, 0xd6334f, 0xb8c8e0
X0, X1, Y0, Y1 = 0.2, 2.6, 2.1, 3.85
CX, CY = (X0 + X1) / 2, (Y0 + Y1) / 2
reset()
# la baie : cadre, meneaux, appui
for y in (Y0 - 0.02, Y1 + 0.02):
    rbox('baie-h', (X1 - X0 + 0.16, 0.1, 0.1), (CX, y, -3.08), STEEL_D, r=0.03, kind='metal')
for x in (X0 - 0.02, X1 + 0.02):
    rbox('baie-v', (0.1, Y1 - Y0 + 0.16, 0.1), (x, CY, -3.08), STEEL_D, r=0.03, kind='metal')
rbox('meneau-v', (0.06, Y1 - Y0, 0.06), (CX, CY, -3.08), STEEL_D, r=0.02, kind='metal')
rbox('meneau-h', (X1 - X0, 0.06, 0.06), (CX, CY + 0.3, -3.08), STEEL_D, r=0.02, kind='metal')
for x in (X0 + 0.1, X1 - 0.1):
    for y in (Y0 + 0.05, Y1 - 0.05):
        ell('vis', (0.012, 0.012, 0.012), (x, y, -3.025), STEEL, seg=8)
rbox('appui', (2.9, 0.08, 0.32), (CX, Y0 - 0.11, -2.9), WOOD_D, r=0.03, kind='wood')
for x in (CX - 1.2, CX + 1.2):
    rbox('appui-console', (0.04, 0.14, 0.18), (x, Y0 - 0.22, -2.98), IRON, r=0.012, kind='metal')
# le store : deux bras, une barre de rive, la bande festonnée (la toile rayée reste peinte en TSX)
m = mark()
for x in (-1.4, 1.4):
    rbox('store-bras', (0.04, 0.04, 0.6), (x, -0.02, 0.28), IRON, r=0.012, kind='metal')
link('store-barre', (-1.45, -0.02, 0.56), (1.45, -0.02, 0.56), 0.018, IRON, seg=10)
for i in range(12):
    ell('feston', (0.12, 0.04, 0.05), (-1.32 + i * 0.24, 0, 0.58), CREAM if i % 2 else INDIGO, seg=14, kind='fabric')
group(m, (CX, Y1 + 0.2, -2.98), Rx(0.5))


def aircon(px, py, pz):
    m = mark()
    rbox('clim', (0.78, 0.52, 0.42), (0, 0, 0), STEEL, r=0.08, kind='metal')
    cyl('clim-grille', 0.19, 0.03, (-0.1, 0, 0.215), STEEL_D, rot=(math.pi / 2, 0, 0), seg=28)
    for k in range(4):
        torus('clim-anneau', 0.05 + k * 0.04, 0.006, (-0.1, 0, 0.232), IRON, rot=(math.pi / 2, 0, 0), seg=24, minor=5)
    for k in range(4):
        link('clim-pale', (-0.1, 0, 0.236), (-0.1 + 0.14 * math.cos(k * 1.57 + 0.4), 0.14 * math.sin(k * 1.57 + 0.4), 0.236), 0.012, IRON, seg=6)
    for k in range(6):
        rbox('clim-ailette', (0.12, 0.012, 0.02), (0.28, -0.15 + k * 0.06, 0.22), STEEL_D, r=0.004, seg=1)
    rbox('clim-bavette', (0.82, 0.04, 0.5), (0, -0.28, 0.02), RUST, r=0.015, kind='metal')
    for x in (-0.28, 0.28):
        rbox('clim-console', (0.04, 0.04, 0.3), (x, -0.3, -0.12), IRON, r=0.012, kind='metal')
    sweep('clim-evac', [(0.3, -0.3, 0.1), (0.3, -0.5, 0.12), (0.34, -0.7, 0.06)], 0.012, IRON, seg=6, sub=4)
    ell('clim-tache', (0.12, 0.002, 0.07), (0.0, -0.257, 0.12), 0x6a4a3a, seg=10)
    group(m, (px, py, pz))


aircon(-2.27, 3.72, -2.78)
aircon(-0.55, 3.85, -2.78)
# la descente d'eau et le tuyau de gaz, leurs colliers
cyl('descente', 0.06, 4.2, (2.88, 2.15, -2.88), STEEL_D, seg=14, kind='metal')
lathe('descente-pied', [(0.0001, 0), (0.09, 0), (0.06, 0.12), (0.0001, 0.12)], (2.88, 0.0, -2.88), STEEL_D, seg=14)
for y in (0.7, 1.9, 3.1):
    cyl('collier', 0.08, 0.05, (2.88, y, -2.88), IRON, seg=14, bevel=0.01)
cyl('gaz', 0.05, 4.1, (-2.86, 2.0, -1.15), RUST, seg=12, kind='metal')
for y in (0.6, 1.8, 3.0):
    cyl('collier', 0.07, 0.05, (-2.86, y, -1.15), IRON, seg=12, bevel=0.01)
cyl('gaz-vanne', 0.03, 0.06, (-2.79, 1.2, -1.15), YELLOW, rot=(0, 0, math.pi / 2), seg=10, bevel=0.01)
# le compteur électrique, sa vitre, la boîte de dérivation, les câbles
rbox('compteur', (0.5, 0.62, 0.14), (-2.55, 2.0, -2.9), STEEL_D, r=0.04, kind='metal')
rbox('compteur-plaque', (0.34, 0.34, 0.03), (-2.55, 2.06, -2.815), CREAM, r=0.012)
cyl('compteur-vitre', 0.1, 0.02, (-2.55, 2.06, -2.79), GLASS, rot=(math.pi / 2, 0, 0), seg=20, bevel=0.006)
rbox('compteur-disque', (0.12, 0.012, 0.005), (-2.55, 2.04, -2.778), RED, r=0.003, seg=1)
rbox('derivation', (0.22, 0.18, 0.1), (-2.3, 1.55, -2.92), STEEL, r=0.03, kind='metal')
sweep('cable', [(-2.55, 1.68, -2.88), (-2.55, 1.2, -2.86), (-2.3, 0.9, -2.84), (-1.9, 0.7, -2.86)], 0.016, IRON, seg=6)
sweep('cable', [(-2.7, 2.3, -2.88), (-2.5, 2.8, -2.86), (-2.4, 3.2, -2.82), (-2.27, 3.3, -2.78)], 0.012, IRON, seg=6)
sweep('cable', [(-1.55, 3.4, -2.8), (-1.2, 3.1, -2.88), (-0.9, 2.9, -2.9), (-0.6, 3.2, -2.9), (-0.2, 3.5, -2.9)], 0.01, IRON, seg=6)
sweep('cable', [(-0.2, 3.95, -2.88), (0.6, 4.15, -2.86), (1.8, 4.2, -2.86), (2.6, 3.9, -2.86), (2.9, 3.5, -2.88)], 0.009, IRON, seg=6)
# les corniches de tôle en haut des deux murs
rbox('corniche', (6.44, 0.12, 0.16), (-0.07, 4.25, -2.93), STEEL_D, r=0.04, kind='metal')
rbox('corniche', (0.16, 0.12, 6.44), (-2.93, 4.25, -0.07), STEEL_D, r=0.04, kind='metal')
# l'enseigne au néon : bras, platine, tiges, caisson, vis (les tubes peints restent en TSX)
NX, NY, NZ = -1.45, 2.5, -2.55
rbox('neon-bras', (0.05, 0.05, 0.5), (NX, NY + 0.72, NZ - 0.22), IRON, r=0.015, kind='metal')
rbox('neon-platine', (0.14, 0.2, 0.04), (NX, NY + 0.72, -2.96), STEEL_D, r=0.015, kind='metal')
m = mark()
for x in (-0.22, 0.22):
    cyl('neon-tige', 0.008, 0.1, (x, 0.7, 0), IRON, seg=6)
rbox('neon-caisson', (0.7, 1.34, 0.1), (0, 0, 0), IRON, r=0.04, kind='metal')
rbox('neon-tranche', (0.72, 0.04, 0.11), (0, 0.65, 0), STEEL_D, r=0.015)
for x in (-0.3, 0.3):
    ell('neon-vis', (0.025, 0.025, 0.025), (x, 0.64, 0.05), STEEL_D, seg=8)
group(m, (NX, NY, NZ), Ry(math.pi / 4))
# les petits néons en drapeau : caisson, potence jusqu'au mur le plus proche, deux tiges
for (bx, by, bz, w, h) in ((-2.72, 3.1, -1.55, 0.34, 0.68), (-2.72, 3.0, -0.95, 0.3, 0.62), (-2.4, 3.45, -2.72, 0.3, 0.62), (-0.3, 2.75, -2.72, 0.3, 0.62)):
    rbox('drapeau-caisson', (w + 0.06, h + 0.06, 0.06), (bx, by, bz), IRON, r=0.025, kind='metal')
    top = by + h / 2 + 0.1
    if bx < -2.6:
        link('drapeau-potence', (-2.95, top, bz), (bx + w / 2, top, bz), 0.016, IRON, seg=8)
    else:
        link('drapeau-potence', (bx, top, -2.95), (bx, top, bz), 0.016, IRON, seg=8)
    for x in (-w / 2 + 0.04, w / 2 - 0.04):
        cyl('drapeau-tige', 0.006, 0.07, (bx + x, by + h / 2 + 0.065, bz), IRON, seg=6)
# le poteau électrique de béton
PX, PZ = 3.22, -3.2
cyl('poteau', 0.115, 4.5, (PX, 2.25, PZ), CONCRETE, r_top=0.085, seg=18, kind='stone')
for y, ln in ((4.32, 0.9), (3.96, 0.7)):
    rbox('traverse', (0.07, 0.07, ln), (PX, y, PZ), WOOD_P, r=0.02, kind='wood')
    link('jambe', (PX, y - 0.3, PZ), (PX, y - 0.02, PZ + ln * 0.35), 0.012, IRON, seg=6)
    for k in (-1, 0, 1):
        z = PZ + k * ln * 0.4
        cyl('isolateur', 0.026, 0.05, (PX, y + 0.06, z), CREAM, r_top=0.018, seg=10)
        for j in range(2):
            band('isolateur-jupe', 0.03 - j * 0.006, 0.006, y + 0.05 + j * 0.02, CREAM, pos=(PX, 0, z), seg=12, minor=5)
        ell('isolateur-tete', (0.026, 0.02, 0.026), (PX, y + 0.095, z), CREAM, seg=10)
TX, TY, TZ = PX + 0.17, 3.45, PZ + 0.05
cyl('transfo', 0.13, 0.46, (TX, TY, TZ), STEEL, seg=20, bevel=0.02, kind='metal')
for k in range(3):
    band('transfo-nervure', 0.133, 0.008, TY - 0.15 + k * 0.15, STEEL_D, pos=(TX, 0, TZ), seg=20, minor=5)
cyl('transfo-couvercle', 0.14, 0.03, (TX, TY + 0.24, TZ), STEEL_D, seg=20, bevel=0.01)
for x in (-0.05, 0.05):
    cyl('transfo-borne', 0.012, 0.07, (TX + x, TY + 0.29, TZ), IRON, seg=8)
    ell('transfo-borne-tete', (0.02, 0.014, 0.02), (TX + x, TY + 0.33, TZ), CREAM, seg=8)
link('transfo-sangle', (PX + 0.05, TY + 0.1, PZ + 0.08), (TX + 0.0, TY + 0.1, TZ + 0.13), 0.012, IRON, seg=6)
for i in range(8):
    a = 0.9 if i % 2 else -0.9
    y = 0.8 + i * 0.27
    link('echelon', (PX, y, PZ), (PX + 0.2 * math.cos(a), y, PZ + 0.2 * math.sin(a) * -1), 0.011, IRON, seg=6)
rbox('plaque', (0.15, 0.22, 0.012), (PX, 2.6, PZ + 0.106), YELLOW, r=0.004, seg=2)
cyl('bande-rouge', 0.12, 0.28, (PX, 0.34, PZ), RED, r_top=0.117, seg=18)
cyl('bande-blanche', 0.123, 0.07, (PX, 0.34, PZ), CREAM, seg=18)
m = mark()
link('miroir-bras', (0, 0, 0), (0, 0, 0.24), 0.012, IRON, seg=6)
cyl('miroir-cadre', 0.17, 0.045, (0, 0, 0.25), RUST, rot=(math.pi / 2, 0, 0), seg=28, bevel=0.012)
ell('miroir', (0.155, 0.155, 0.04), (0, 0, 0.262), 0xd8e4f0, seg=24, kind='metal')
group(m, (PX + 0.08, 2.15, PZ + 0.1), Ry(math.pi / 4))
print('facade', export(os.path.join(OUT, 'facade.glb'), bake=BAKE), 'faces')
