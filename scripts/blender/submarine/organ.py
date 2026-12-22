"""L'orgue du capitaine (repère du groupe de Organ.tsx : centre du coffre au sol, contre le mur de gauche, la façade vers +x) :
coffre d'acajou à corniche moulurée, trois panneaux à cadre en relief et cabochon, pieds en boule, pédalier ; le pied, la lumière et la
bague de chaque tuyau (le corps des tuyaux rougeoie : il reste dans le TSX), une traverse qui les tient ; le pupitre, les joues du
clavier, la barre de feutre, la planche des registres et leurs tirants d'ivoire, un porte-partition et deux partitions, un bougeoir
de laiton et sa bougie coulée. Les touches (elles s'enfoncent) restent dans le TSX."""
from _lib import *

reset()
# ——— le coffre ———
rbox('caisse', (0.62, 1.04, 3.2), (0, 0.6, 0), WOOD, r=0.07, seg=4, kind='wood_v')
rbox('plinthe', (0.72, 0.12, 3.3), (0, 0.13, 0), WOOD_D, r=0.04, seg=3, kind='wood')
rbox('corniche', (0.72, 0.07, 3.3), (0, 1.12, 0), WOOD_L, r=0.03, seg=3, kind='wood')
rbox('corniche2', (0.68, 0.05, 3.25), (0, 1.075, 0), WOOD_D, r=0.02, seg=3, kind='wood')
cyl('jonc_corniche', 0.022, 3.28, (0.36, 1.1, 0), BRASS_D, rot=(PI2, 0, 0), seg=10, kind='metal')
# pieds en boule aplatie sous la plinthe
for z in (-1.5, 1.5):
    for x in (-0.24, 0.24):
        ell('pied', (0.07, 0.05, 0.07), (x, 0.05, z), WOOD_D, seg=14, kind='wood')
# trois panneaux à cadre en relief et cabochon de laiton
for z in (-1.0, 0.0, 1.0):
    rbox('panneau_cadre', (0.04, 0.66, 0.84), (0.315, 0.5, z), WOOD_D, r=0.02, seg=3, kind='wood')
    rbox('panneau', (0.04, 0.54, 0.72), (0.33, 0.5, z), WOOD_L, r=0.025, seg=3, kind='wood_v')
    ell('cabochon', (0.02, 0.05, 0.05), (0.352, 0.5, z), BRASS, seg=14, kind='metal')
    torus('cabochon_bague', 0.055, 0.008, (0.35, 0.5, z), BRASS_D, rot=(0, 0, PI2), seg=18, minor=6, kind='metal')
# des coins de laiton sur les arêtes avant du coffre
for z in (-1.6, 1.6):
    rbox('coin', (0.06, 0.16, 0.06), (0.3, 0.98, z * 0.985), BRASS_D, r=0.02, seg=3, kind='metal')
# le pédalier : un cadre bas et cinq pédales de bois clair, la pédale du milieu usée
rbox('pedalier', (0.34, 0.06, 1.3), (0.48, 0.03, 0), WOOD_D, r=0.025, seg=3, kind='wood')
for i, z in enumerate((-0.48, -0.24, 0.0, 0.24, 0.48)):
    rbox('pedale', (0.3, 0.035, 0.12), (0.5, 0.075, z), WOOD_L if i != 2 else 0xa86a48, r=0.015, seg=3, rot=(0, 0, -0.06), kind='wood')

# ——— les tuyaux : pied, lumière (bouche), bague du haut ; le corps est dans le TSX ———
N = 13
for i in range(N):
    u = 1 - abs(i - (N - 1) / 2) / ((N - 1) / 2 + 1)
    h = 0.6 + u ** 0.9 * 1.65
    r = 0.062 + u * 0.03
    z = (i - (N - 1) / 2) * 0.235
    cyl('tuyau_pied', r * 0.4, 0.16, (-0.12, 1.16 + 0.08, z), BRASS_D, r_top=r * 0.96, seg=16, kind='metal')
    torus('tuyau_col', r + 0.004, 0.009, (-0.12, 1.32, z), BRASS, seg=20, minor=6, kind='metal')
    # la lumière : une bouche sombre en arc, tournée vers la pièce, sous une lèvre de laiton
    y = 1.16 + 0.32 + r * 1.4
    rbox('bouche', (0.03, 0.09, r * 1.1), (-0.12 + r - 0.005, y, z), IRON, r=0.012, seg=3, kind='metal')
    ell('levre', (0.016, 0.022, r * 0.62), (-0.12 + r + 0.006, y + 0.055, z), BRASS, seg=12, kind='metal')
    torus('tuyau_bague', r + 0.006, 0.012, (-0.12, 1.32 + h, z), BAND, seg=20, minor=6, kind='metal')
# la traverse d'acajou qui tient les tuyaux, derrière eux, avec ses colliers
rbox('traverse', (0.06, 0.08, 3.0), (-0.25, 1.75, 0), WOOD_D, r=0.025, seg=3, kind='wood')
for z in (-1.4, 1.4):
    rbox('montant', (0.06, 0.62, 0.06), (-0.25, 1.46, z), WOOD_D, r=0.025, seg=3, kind='wood')

# ——— le clavier ———
rbox('pupitre', (0.5, 0.08, 1.74), (0.5, 0.87, 0), WOOD_L, r=0.035, seg=3, kind='wood')
rbox('pupitre_chant', (0.04, 0.05, 1.76), (0.75, 0.86, 0), WOOD_D, r=0.018, seg=3, kind='wood')
rbox('feutre', (0.08, 0.026, 1.6), (0.34, 0.923, 0), WINE_D, r=0.01, seg=2, kind='fabric')
# les joues du clavier, au bout des touches : de petits blocs galbés
for s in (-1, 1):
    rbox('joue', (0.46, 0.13, 0.07), (0.52, 0.975, s * 0.81), WOOD, r=0.03, seg=3, kind='wood')
    ell('joue_tete', (0.05, 0.05, 0.04), (0.74, 1.02, s * 0.81), WOOD_L, seg=12, kind='wood')
# la planche des registres, derrière les touches, et cinq tirants d'ivoire à tête de laiton
rbox('registres', (0.07, 0.2, 1.62), (0.265, 1.08, 0), WOOD_D, r=0.025, seg=3, kind='wood')
for z in (-0.6, -0.3, 0.0, 0.3, 0.6):
    cyl('tirant', 0.03, 0.1, (0.345, 1.12, z), CREAM, rot=(0, 0, PI2), seg=12, kind='marble')
    ell('tirant_tete', (0.022, 0.038, 0.038), (0.4, 1.12, z), BRASS, seg=14, kind='metal')
    ell('tirant_pastille', (0.006, 0.022, 0.022), (0.421, 1.12, z), CREAM, seg=10)
# le porte-partition et deux partitions, l'une penchée
rbox('pupitre_part', (0.03, 0.05, 1.0), (0.265, 1.205, -0.25), WOOD, r=0.015, seg=3, kind='wood')
rbox('partition', (0.014, 0.32, 0.44), (0.24, 1.37, -0.42), PAPER, r=0.005, seg=2, rot=(0, 0, 0.22), kind='fabric')
rbox('partition2', (0.012, 0.28, 0.4), (0.255, 1.35, -0.05), 0xe8dcb8, r=0.005, seg=2, rot=(0.08, 0, 0.26), kind='fabric')
# des portées (lignes) sur la partition de devant
for k in range(5):
    rbox('portee', (0.004, 0.012, 0.36), (0.25 + 0.02 * k * 0.22, 1.27 + k * 0.045, -0.05), 0x5a4a40, r=0.002, seg=1, rot=(0.08, 0, 0.26))
# le bougeoir de laiton sur la joue de droite, et sa bougie coulée
lathe('bougeoir', [(0.0, 0), (0.07, 0), (0.075, 0.01), (0.05, 0.022), (0.022, 0.04), (0.018, 0.1), (0.03, 0.115), (0.034, 0.125), (0.0, 0.125)], (0.56, 1.04, 0.81), BRASS, seg=20, kind='metal')
torus('bougeoir_anse', 0.035, 0.008, (0.62, 1.07, 0.81), BRASS_D, rot=(PI2, 0, 0), seg=14, minor=6, kind='metal')
cyl('bougie', 0.022, 0.13, (0.56, 1.23, 0.81), CREAM, seg=14)
ell('coulure', (0.008, 0.03, 0.008), (0.58, 1.24, 0.815), 0xfaf2dc, seg=8)
ell('coulure2', (0.007, 0.02, 0.007), (0.548, 1.25, 0.828), 0xfaf2dc, seg=8)
ell('flaque_cire', (0.03, 0.006, 0.03), (0.565, 1.168, 0.81), 0xfaf2dc, seg=12)
cyl('meche', 0.003, 0.025, (0.56, 1.305, 0.81), IRON, seg=6)
finish('organ', 512)
