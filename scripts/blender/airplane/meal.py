"""Les deux tablettes rabattues de la rangée 2 (sièges B et C), le plateau repas et la tablette tactile, en un seul modèle dans le repère
du monde. Constantes de layout.ts et Table.tsx : ROW_X[1] = 0,9 ; SEAT_Z.B = -1,42, SEAT_Z.C = -0,54 ; TY = 0,995 (le dessus d'une
tablette) ; TABLE_X = 0,55.

Une tablette : un plateau gris perle bombé, son rebord d'aluminium, le creux du gobelet, le bras qui sort de l'accoudoir et sa charnière.
Le plateau repas (siège B) : un plateau crème à compartiments moulés et rebord, la barquette d'aluminium du plat chaud (riz, tomates,
opercule à demi levé), la salade dans son bol de carton, le petit pain et son beurre, la crème dessert, la serviette roulée et ses
couverts, le gobelet d'eau, la tasse de thé sur sa soucoupe (thé dedans, le fil et l'étiquette du sachet). La tablette tactile (siège C) :
l'étui lilas et la coque ; l'écran et l'avion qui avance restent dans Table.tsx, la vapeur aussi."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

TABLE, EDGE, ALU = 0xdad6cc, 0x8f98ad, 0xcbd1da
TRAY, TRAY_D, FOIL, FOIL_D = 0xe9e1cf, 0xd9cfb8, 0xdde1e6, 0xb7bcc4
RICE, TOMATO, SALAD, SALAD_D, KRAFT, BREAD, BREAD_D, BUTTER = 0xf6f0e2, 0xe8604a, 0x8fcf8a, 0x6fb06c, 0xd8b98a, 0xd7a15a, 0xb98040, 0xf7e49a
PUDDING, CREAM, NAPKIN, STEEL, CERAMIC, TEA, WATER, PAPER = 0xf3d9a8, 0xfff6ec, 0xf6f2e6, 0xdde2e8, 0xfdf8f2, 0xb86a2c, 0xbfe0f4, 0xf2eee4
FOLIO, TABLET, NAVY = 0x7a63c0, 0x20243a, 0x31407c
TY, TX = 0.995, 0.9 + 0.55
PI2 = math.pi / 2

reset()


def tray_table(z):
    rbox('tab', (0.6, 0.032, 0.76), (TX, TY - 0.016, z), TABLE, r=0.022, seg=4)
    rbox('tab_rebord', (0.028, 0.044, 0.76), (TX + 0.3, TY - 0.012, z), EDGE, r=0.012, seg=3)
    cyl('tab_creux', 0.05, 0.006, (TX - 0.18, TY - 0.001, z - 0.27), 0xc9c4b8, seg=20)
    torus('tab_creux_b', 0.052, 0.005, (TX - 0.18, TY + 0.001, z - 0.27), EDGE, seg=20, minor=5)
    # le bras : un montant qui sort de l'accoudoir, une barre sous le plateau, une charnière
    bar('tab_montant', (0.9 + 0.24, 0.78, z + 0.42), (0.9 + 0.24, TY - 0.044, z + 0.42), 0.02, ALU, seg=10, kind='metal')
    rbox('tab_bras', (0.38, 0.028, 0.05), (0.9 + 0.41, TY - 0.046, z + 0.34), ALU, r=0.012, seg=3, kind='metal')
    cyl('tab_charn', 0.028, 0.06, (0.9 + 0.24, TY - 0.044, z + 0.39), 0xb0b7c2, rot=(PI2, 0, 0), seg=12)


tray_table(-1.42)
tray_table(-0.54)

# ------------------------------------------------------------------------------------------------- le plateau repas
k = mark()
Y0 = 0.0
rbox('plateau', (0.52, 0.03, 0.7), (0, 0.015, 0), TRAY, r=0.014, seg=3)
# le rebord moulé et les cloisons des compartiments
for sz in (-1, 1):
    bar('rebord', (-0.25, 0.034, sz * 0.34), (0.25, 0.034, sz * 0.34), 0.009, TRAY_D, seg=8)
for sx in (-1, 1):
    bar('rebord', (sx * 0.25, 0.034, -0.34), (sx * 0.25, 0.034, 0.34), 0.009, TRAY_D, seg=8)
bar('cloison', (-0.25, 0.034, 0.06), (0.25, 0.034, 0.06), 0.006, TRAY_D, seg=6)
bar('cloison', (0.06, 0.034, 0.06), (0.06, 0.034, 0.34), 0.006, TRAY_D, seg=6)
Y = 0.03
# le plat chaud : barquette d'aluminium à bord roulé, riz, tomates, opercule à demi levé
g = mark()
rbox('barq', (0.2, 0.045, 0.17), (0, 0.0225, 0), FOIL, r=0.018, seg=4, kind='metal')
rbox('barq_bord', (0.215, 0.01, 0.185), (0, 0.047, 0), FOIL_D, r=0.004, seg=2, kind='metal')
ell('riz', (0.08, 0.03, 0.064), (-0.01, 0.05, 0.0), RICE, seg=20, kind='knit')
for x, z in ((-0.04, 0.03), (0.03, -0.01), (0.005, 0.045), (0.055, 0.03)):
    ell('tomate', (0.019, 0.017, 0.019), (x, 0.074, z), TOMATO, seg=12)
ell('sauce', (0.04, 0.012, 0.035), (0.05, 0.055, -0.03), 0xd9884a, seg=14)
k2 = mark()
rbox('opercule', (0.205, 0.006, 0.175), (0, 0.003, 0.0875), FOIL_D, r=0.003, seg=2, kind='metal')
rbox('opercule_l', (0.205, 0.008, 0.03), (0, 0.006, 0.16), 0xe8eaee, r=0.003, seg=2)
group(k2, T(0, 0.05, -0.085) @ Rx(-0.55))
group(g, T(-0.06, Y, -0.2))
# la salade dans son bol de carton
g = mark()
lathe('bol', [(0.0001, 0.0), (0.058, 0.0), (0.08, 0.05), (0.083, 0.055), (0.074, 0.055), (0.052, 0.008), (0.0001, 0.008)], (0, 0, 0), KRAFT, seg=24, kind='fabric')
for i in range(6):
    a = i * 1.1
    ell('feuille', (0.04, 0.016, 0.028), (math.cos(a) * 0.03, 0.04 + (i % 2) * 0.01, math.sin(a) * 0.03), SALAD if i % 2 else SALAD_D, rot=(0, a, 0.3), seg=12)
ell('cerise', (0.016, 0.016, 0.016), (0.012, 0.06, -0.012), TOMATO, seg=12)
ell('cerise', (0.014, 0.014, 0.014), (-0.025, 0.058, 0.02), TOMATO, seg=12)
group(g, T(-0.14, Y, 0.18))
# le pain, son beurre
ell('pain', (0.065, 0.036, 0.05), (0.14, Y + 0.034, 0.24), BREAD, seg=20, kind='stone')
ell('pain_f', (0.045, 0.01, 0.008), (0.14, Y + 0.064, 0.24), BREAD_D, rot=(0, 0.4, 0), seg=10)
rbox('beurre', (0.05, 0.014, 0.038), (0.15, Y + 0.007, 0.13), BUTTER, r=0.005, rot=(0, 0.4, 0), seg=2)
rbox('beurre_l', (0.052, 0.003, 0.04), (0.15, Y + 0.015, 0.13), 0xf4f0e0, r=0.001, rot=(0, 0.4, 0), seg=1)
# la crème dessert : un pot et son dôme
lathe('pot', [(0.0001, 0.0), (0.036, 0.0), (0.046, 0.055), (0.048, 0.058), (0.0001, 0.058)], (0.17, Y, -0.06), PAPER, seg=22)
ell('creme', (0.042, 0.022, 0.042), (0.17, Y + 0.058, -0.06), CREAM, seg=18)
ell('caramel', (0.016, 0.008, 0.016), (0.17, Y + 0.078, -0.06), 0xd99050, seg=12)
# la serviette roulée, son rond de papier, la fourchette et le couteau qui dépassent
cyl('serviette', 0.03, 0.24, (0.17, Y + 0.03, 0.0), NAPKIN, rot=(0, 0.1, PI2), seg=16, kind='fabric')
cyl('rond', 0.032, 0.03, (0.17, Y + 0.03, 0.0), NAVY, rot=(0, 0.1, PI2), seg=16)
rbox('fourchette', (0.06, 0.006, 0.016), (0.32, Y + 0.035, 0.0), STEEL, r=0.003, rot=(0, 0.1, 0), seg=2, kind='metal')
rbox('couteau', (0.07, 0.005, 0.012), (0.33, Y + 0.025, -0.014), STEEL, r=0.002, rot=(0, 0.1, 0), seg=2, kind='metal')
# le gobelet d'eau : du carton, l'eau dedans
lathe('gobelet', [(0.0001, 0.0), (0.032, 0.0), (0.04, 0.09), (0.042, 0.093), (0.037, 0.093), (0.03, 0.006), (0.0001, 0.006)], (-0.17, Y, -0.02), PAPER, seg=22)
cyl('eau', 0.036, 0.004, (-0.17, Y + 0.075, -0.02), WATER, seg=20)
bar('gob_bande', (-0.17, Y + 0.04, -0.02), (-0.17, Y + 0.055, -0.02), 0.0365, NAVY, seg=22)
# la tasse de thé sur sa soucoupe, ouverte : paroi, fond, thé, anse, le fil et l'étiquette du sachet
g = mark()
lathe('soucoupe', [(0.0001, 0.0), (0.05, 0.0), (0.075, 0.01), (0.077, 0.014), (0.07, 0.014), (0.05, 0.007), (0.0001, 0.007)], (0, 0, 0), CERAMIC, seg=26)
lathe('tasse', [(0.0001, 0.007), (0.04, 0.007), (0.052, 0.07), (0.054, 0.077), (0.048, 0.077), (0.036, 0.016), (0.0001, 0.016)], (0, 0, 0), CERAMIC, seg=26)
cyl('the', 0.045, 0.004, (0, 0.063, 0), TEA, seg=22)
tube('tasse_anse', [(-0.05, 0.06, 0), (-0.08, 0.055, 0), (-0.08, 0.028, 0), (-0.045, 0.024, 0)], 0.008, CERAMIC, seg=8)
tube('fil', [(0.02, 0.07, 0.0), (0.05, 0.085, 0.0), (0.065, 0.06, 0.0), (0.068, 0.03, 0.0)], 0.0025, NAPKIN, seg=5)
rbox('etiquette', (0.004, 0.028, 0.022), (0.07, 0.025, 0.0), BUTTER, r=0.002, seg=1)
group(g, T(0.1, Y, -0.21))
group(k, T(TX, TY, -1.42))

# ------------------------------------------------------------------------------------------------- la tablette tactile (siège C)
k = mark()
rbox('etui', (0.38, 0.016, 0.285), (0.01, 0.008, 0.008), FOLIO, r=0.012, seg=3, kind='leather')
rbox('etui_rabat', (0.05, 0.02, 0.285), (-0.18, 0.01, 0.008), 0x6a54b0, r=0.01, seg=3, kind='leather')
rbox('coque', (0.35, 0.016, 0.26), (0, 0.02, 0), TABLET, r=0.012, seg=3)
cyl('bouton', 0.006, 0.004, (0.168, 0.029, 0), STEEL, rot=(0, 0, 0), seg=10)
group(k, T(0.9 + 0.48, TY, -0.54 + 0.2) @ Ry(0.28))

save('meal', bake=256, normal=0.35, pattern=0.3)
