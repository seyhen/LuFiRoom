"""Les petites scènes de la cour (repère du monde de la pièce) : la barrique de saké enveloppée de paille (komodaru) avec ses cordes, son
couvercle, son étiquette et le maillet, deux godets masu ; le jizō de pierre au bonnet et à la bavette rouges sur sa pierre, son offrande ;
la chaîne de pluie de cuivre (kusari-doi) et son bassin de pierre sur un lit de galets ; le banc bas de hinoki avec son service à saké et
un coussin ; les geta sur la pierre à sandales ; les deux pas japonais de l'engawa au bassin. Tout est fixe : un seul tracé."""
from _lib import *

reset()
STRAW, STRAW_D, LACQ, JIZO, COPPER = 0xb09256, 0x7a6234, 0xb02a2a, 0xa8a49a, 0xb9774a

# ----- la barrique (komodaru)
g = Grp((2.0, 0, 2.48), ry=-0.2)
lathe('barrique', [(0.0001, 0), (0.22, 0), (0.245, 0.03), (0.275, 0.14), (0.285, 0.28), (0.275, 0.42), (0.25, 0.53), (0.23, 0.56), (0.0001, 0.56)], g.p((0, 0, 0)), STRAW, seg=36, kind='knit')
for y, r in ((0.07, 0.25), (0.22, 0.285), (0.38, 0.288), (0.5, 0.26)):
    torus('corde', r, 0.016, g.p((0, y, 0)), STRAW_D, seg=36, minor=7, kind='knit')
# les quatre cordes verticales qui tiennent les cerclages
for a in (0.4, 1.97, 3.54, 5.11):
    tube('corde_v', [g.p((math.cos(a) * r, y, math.sin(a) * r)) for r, y in ((0.25, 0.07), (0.284, 0.22), (0.288, 0.38), (0.26, 0.5))], 0.011, 0.011, STRAW_D, seg=6, kind='knit')
cyl('couvercle', 0.232, 0.022, g.p((0, 0.57, 0)), HINOKI, seg=32, bevel=0.008, kind='wood')
torus('couvercle_laque', 0.205, 0.01, g.p((0, 0.582, 0)), LACQ, seg=32, minor=6)
# l'étiquette de papier à l'avant (un sceau rouge et deux traits d'encre : pas de lettrage)
rbox('etiquette', (0.21, 0.28, 0.02), g.p((0, 0.3, 0.282)), PAPER, r=0.008, rot=g.r((-0.03, 0, 0)), seg=2)
cyl('sceau', 0.054, 0.012, g.p((0, 0.35, 0.295)), LACQ, rot=g.r((PI2, 0, 0)), seg=18, bevel=0.004)
for y in (0.24, 0.205, 0.17):
    rbox('trait', (0.022 if y != 0.205 else 0.12, 0.014, 0.008), g.p((0.0, y, 0.294)), INK, r=0.004, rot=g.r(), seg=1)
# le maillet (kizuchi) posé sur le couvercle
m = Grp(g.p((0.02, 0.62, -0.02)), ry=-0.2 + 0.9)
cyl('maillet_tete', 0.045, 0.17, m.p((0.1, 0.0, 0)), DECK, rot=m.r((0, 0, PI2)), seg=16, bevel=0.012, kind='wood')
cyl('maillet_manche', 0.013, 0.24, m.p((-0.08, 0.0, 0)), HINOKI, rot=m.r((0, 0, PI2)), seg=8, bevel=0.005, kind='wood_v')
# deux masu au sol, l'un avec son saké
for x, z, ry in ((0.38, 0.25, 0.3), (0.5, 0.12, -0.4)):
    q = Grp(g.p((x, 0, z)), ry=-0.2 + ry)
    rbox('masu', (0.1, 0.07, 0.1), q.p((0, 0.035, 0)), HINOKI, r=0.01, rot=q.r(), seg=3, kind='wood')
    rbox('masu_saké', (0.078, 0.008, 0.078), q.p((0, 0.067, 0)), 0xe8e4d8, r=0.003, rot=q.r(), seg=1)

# ----- le jizō
g = Grp((-1.2, 0, 2.88), ry=0.7)
rock('jizo_pierre', g.p((0, 0, 0)), (0.3, 0.1, 0.26), 0x6a6662, ry=0.9, seed=3, moss=MOSS_D, sub=3, flat=True)
b = Grp(g.p((0, 0.09, 0)), ry=0.7)
lathe('jizo_corps', [(0.0001, 0), (0.16, 0), (0.168, 0.03), (0.152, 0.1), (0.127, 0.2), (0.107, 0.29), (0.1, 0.36), (0.085, 0.4), (0.0001, 0.4)], b.p((0, 0, 0)), JIZO, seg=28, kind='stone')
lathe('jizo_bavette', [(0.108, 0.372), (0.126, 0.33), (0.142, 0.26), (0.137, 0.215), (0.118, 0.215), (0.112, 0.27), (0.101, 0.345)], b.p((0, 0, 0)), LACQ, seg=28, kind='fabric')
ell('jizo_tete', (0.094, 0.097, 0.092), b.p((0, 0.47, 0)), JIZO, seg=22, kind='stone')
lathe('jizo_bonnet', [(0.0001, 0.475), (0.1, 0.475), (0.098, 0.495), (0.082, 0.535), (0.05, 0.57), (0.0001, 0.585)], b.p((0, 0, 0)), LACQ, seg=22, kind='fabric')
ell('jizo_mains', (0.04, 0.05, 0.032), b.p((0, 0.28, 0.105)), JIZO, seg=14, kind='stone')
for s in (-1, 1):
    ell('jizo_oeil', (0.022, 0.006, 0.006), b.p((s * 0.034, 0.47, 0.088)), INK, seg=8)
    ell('jizo_oreille', (0.018, 0.04, 0.02), b.p((s * 0.09, 0.455, 0.0)), JIZO, seg=10, kind='stone')
    ell('jizo_manche', (0.05, 0.09, 0.05), b.p((s * 0.1, 0.24, 0.05)), JIZO, rot=b.r((0.3, 0, s * -0.2)), seg=14, kind='stone')
ell('jizo_sourire', (0.016, 0.005, 0.006), b.p((0, 0.437, 0.091)), 0xeaa690, seg=8)
lathe('offrande_coupe', [(0.0001, 0), (0.018, 0), (0.03, 0.02), (0.033, 0.034), (0.029, 0.034), (0.022, 0.018), (0.0001, 0.012)], g.p((0.2, 0.0, 0.26)), CERAMIC, seg=14)
ell('offrande_pomme', (0.036, 0.032, 0.036), g.p((-0.2, 0.032, 0.26)), LACQ, seg=14)
cyl('offrande_queue', 0.004, 0.02, g.p((-0.2, 0.068, 0.26)), 0x4a3a30, seg=5)
rock('offrande_galet', g.p((-0.05, 0, 0.3)), (0.04, 0.028, 0.035), STONE_A, seed=5, sub=1)
ell('mousse_jizo', (0.12, 0.03, 0.09), g.p((0.2, 0.0, -0.2)), MOSS, seg=12, kind='fabric')

# ----- la chaîne de pluie
x, z, top, n = -1.58, 0.75, 3.1, 14
ell('chaine_crochet', (0.04, 0.02, 0.04), (x, top, z), COPPER, seg=12, kind='metal')
cyl('chaine_fil', 0.007, top - 0.3, (x, 0.3 + (top - 0.3) / 2, z), 0x9a5e38, seg=6, kind='metal')
for i in range(n):
    y = 0.34 + i * ((top - 0.55) / n)
    lathe('chaine_coupe', [(0.012, y), (0.028, y + 0.008), (0.046, y + 0.05), (0.052, y + 0.075), (0.045, y + 0.079), (0.038, y + 0.052), (0.02, y + 0.02)], (x, 0, z), COPPER, seg=14, kind='metal')
    torus('chaine_maille', 0.018, 0.005, (x, y + 0.1, z), 0x9a5e38, rot=(PI2, i * 1.3, 0), seg=10, minor=4, kind='metal')
lathe('bassin', [(0.0001, 0), (0.17, 0), (0.22, 0.03), (0.255, 0.1), (0.268, 0.17), (0.256, 0.192), (0.23, 0.19), (0.212, 0.16), (0.19, 0.12), (0.0001, 0.11)], (x, 0, z), 0x868b92, seg=30, kind='stone')
for i in range(11):
    a = i / 11 * TAU + 0.3
    rr = 0.33 + (i % 3) * 0.04
    rock('chaine_galet', (x + math.cos(a) * rr, -0.004, z + math.sin(a) * rr), (0.05 + (i % 2) * 0.02, 0.03, 0.045), (0xb8b2a6, 0x9fa3a6, 0xc4b8a8, 0xd2ccc0)[i % 4], ry=a, seed=5 + i % 3, sub=1)

# ----- le banc bas et son service
g = Grp((0.1, 0, 2.93), ry=0.04)
rbox('banc_assise', (1.05, 0.055, 0.32), g.p((0, 0.272, 0)), HINOKI, r=0.022, rot=g.r(), seg=3, kind='wood')
rbox('banc_tablier', (1.0, 0.045, 0.03), g.p((0, 0.232, 0.135)), DECK, r=0.012, rot=g.r(), seg=2, kind='wood')
for sx in (-0.43, 0.43):
    rbox('banc_pied', (0.055, 0.25, 0.28), g.p((sx, 0.125, 0)), DECK, r=0.015, rot=g.r(), seg=3, kind='wood_v')
rbox('banc_entretoise', (0.84, 0.035, 0.035), g.p((0, 0.1, 0)), DECK, r=0.012, rot=g.r(), seg=2, kind='wood')
s = Grp(g.p((0.12, 0.3, 0)), ry=0.04)
cyl('banc_plateau', 0.12, 0.014, s.p((0, 0.007, 0)), LACQ, seg=22, bevel=0.005)
lathe('banc_tokkuri', [(0.0001, 0), (0.034, 0), (0.04, 0.012), (0.046, 0.04), (0.044, 0.07), (0.028, 0.095), (0.02, 0.115), (0.022, 0.135), (0.028, 0.142), (0.02, 0.146), (0.0001, 0.145)], s.p((-0.03, 0.014, 0)), CERAMIC, seg=16)
for i, xx in enumerate((0.11, 0.055)):
    lathe('banc_coupe', [(0.0001, 0), (0.018, 0), (0.03, 0.02), (0.033, 0.034), (0.029, 0.034), (0.022, 0.018), (0.0001, 0.012)], s.p((xx, 0.014, 0.07 if i else -0.06)), CELADON, seg=14)
rbox('banc_coussin', (0.28, 0.055, 0.22), g.p((-0.33, 0.325, 0)), INDIGO, r=0.022, rot=g.r((0, 0.2, 0)), seg=4, kind='fabric')
ell('banc_coussin_noeud', (0.02, 0.012, 0.02), g.p((-0.33, 0.355, 0)), RED, seg=8)

# ----- les geta sur la pierre à sandales : semelle, deux dents, la bride rouge
for gx, gz in ((-1.68, -0.25), (-1.52, -0.08)):
    q = Grp((gx, 0.185, gz), ry=0.3)
    rbox('geta', (0.11, 0.025, 0.24), q.p((0, 0, 0)), HINOKI, r=0.01, rot=q.r(), seg=3, kind='wood')
    for dz in (-0.06, 0.06):
        rbox('geta_dent', (0.1, 0.04, 0.022), q.p((0, -0.03, dz)), HINOKI_D, r=0.007, rot=q.r(), seg=2, kind='wood')
    torus('geta_bride', 0.04, 0.007, q.p((0, 0.014, -0.04)), RED, rot=q.r((0, PI2, 0)), seg=14, minor=5)
# ----- les pas japonais
for i, (px, pz, sc) in enumerate(((-1.05, -0.05, 0.3), (-0.55, -0.35, 0.25))):
    rock('pas', (px, 0, pz), (sc, 0.07, sc * 0.8), STONES[i] if False else (0x9c968c, 0x868b92)[i], ry=i * 1.3 + 0.4, seed=6 + i, flat=True, sub=2)
save('court', bake=512)
