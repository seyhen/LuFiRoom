"""Le banjo de la cabane (repère de Banjo.tsx, avant l'échelle de 1,35 : le centre du fût à l'origine, le manche vers +x).
Résonateur de noyer, fût d'érable, peau claire usée devant le chevalet, cercle de tension chromé et ses seize tirants, bride, manche
d'érable et touche de noyer à neuf frettes et trois repères de nacre, tête et ses cinq clés, chevalet, cordier, capo, sangle tissée.
Les cinq cordes (qui vibrent et s'allument avec la musique) restent dans le TSX."""
from _lib import *
reset()
R_, H_ = 0.19, 0.075
NECK = 0.62
Y = 0.05 + H_  # le dessus du fût
cyl('resonateur', R_ + 0.015, 0.05, (0, 0.025, 0), WALNUT, r_top=R_ + 0.01, seg=40, bevel=0.012, kind='wood')
cyl('fut', R_, H_, (0, 0.05 + H_ / 2, 0), MAPLE, seg=40, bevel=0.008, kind='wood')
cyl('peau', R_ - 0.012, 0.008, (0, Y + 0.0, 0), 0xf3ead6, seg=40)
ell('peau_usee', (0.07, 0.0025, 0.045), (0, Y + 0.0045, 0), 0xe0cfae, seg=16)
torus('cercle', R_ - 0.008, 0.009, (0, Y + 0.004, 0), CHROME, seg=40, minor=8, kind='metal')
torus('bride', R_ + 0.021, 0.008, (0, 0.052, 0), CHROME, seg=44, minor=8, kind='metal')
for i in range(16):
    a = i / 16 * math.tau
    cyl('tirant', 0.006, 0.07, (math.cos(a) * (R_ + 0.006), 0.085, math.sin(a) * (R_ + 0.006)), CHROME, seg=6, kind='metal')
# l'appui-bras, un arc de chrome du côté de la musicienne
bpy_tube = [(math.cos(a) * (R_ + 0.004), Y + 0.016, math.sin(a) * (R_ + 0.004)) for a in [0.7 + i * 1.3 / 12 for i in range(13)]]
tube('appui', bpy_tube, 0.006, CHROME, seg=6, kind='metal')
# le manche, la touche, les frettes, les repères de nacre
rbox('manche', (NECK, 0.035, 0.065), (R_ + NECK / 2 - 0.04, Y - 0.01 + 0.0, 0), MAPLE, r=0.012, seg=3, kind='wood')
rbox('touche', (NECK - 0.02, 0.012, 0.058), (R_ + NECK / 2 - 0.03, Y + 0.012, 0), WALNUT, r=0.004, seg=2, kind='wood')
for i in range(9):
    rbox('frette', (0.006, 0.006, 0.06), (R_ + 0.03 + i * 0.065 * (1 - i * 0.03), Y + 0.019, 0), CHROME, r=0.002, seg=1, kind='metal')
for i in (2, 4, 6):
    ell('nacre', (0.008, 0.003, 0.008), (R_ + 0.06 + i * 0.065 * (1 - i * 0.03), Y + 0.019, 0), PAPER, seg=8)
# la tête, un peu renversée, ses quatre clés
g = Grp((R_ + NECK - 0.02, Y - 0.01, 0), rz=0.18)
rbox('tete', (0.16, 0.035, 0.1), g.p((0.07, 0, 0)), WALNUT, r=0.02, seg=4, rot=g.r(), kind='wood')
for px in (0.03, 0.1):
    for s in (-1, 1):
        cyl('cle', 0.006, 0.04, g.p((px, 0, s * 0.06)), CHROME, rot=g.r((PI2, 0, 0)), seg=6, kind='metal')
        ell('cle_bouton', (0.012, 0.016, 0.01), g.p((px, 0, s * 0.082)), PAPER, rot=g.r(), seg=8)
# la cinquième clé, à mi-manche
cyl('cle5', 0.005, 0.03, (R_ + 0.25, Y - 0.01, 0.045), CHROME, rot=(PI2, 0, 0), seg=6, kind='metal')
ell('cle5_bouton', (0.01, 0.014, 0.008), (R_ + 0.25, Y - 0.01, 0.065), PAPER, seg=8)
# le capo
cx = R_ + 0.03 + 3 * 0.065 * (1 - 3 * 0.03) + 0.032
STR_Y = 0.136
rbox('capo', (0.016, 0.012, 0.085), (cx, STR_Y + 0.016, 0), CHROME, r=0.004, seg=2, kind='metal')
for sz in (-1, 1):
    rbox('capo_bras', (0.016, 0.034, 0.008), (cx, STR_Y - 0.003, sz * 0.041), CHROME, r=0.003, seg=2, kind='metal')
ell('capo_molette', (0.009, 0.009, 0.009), (cx, STR_Y + 0.028, 0), IRON, seg=8)
# le chevalet et le cordier
rbox('chevalet', (0.014, 0.022, 0.07), (-0.03, Y + 0.014, 0), MAPLE, r=0.004, seg=2, kind='wood')
rbox('cordier', (0.11, 0.012, 0.045), (-0.12, Y + 0.012, 0), CHROME, r=0.005, seg=2, kind='metal')
# la sangle tissée : deux boutons de chrome, la bande qui sort sur le couvercle et pend sur le devant de la malle, sa boucle de laiton
BANJO_S, BANJO_Z, BANJO_RY = 1.35, -2.5 - 0.02, -0.32
A = 0.8
BX, BZ = math.cos(A) * (R_ + 0.026), math.sin(A) * (R_ + 0.026)
Z0 = BANJO_Z + BANJO_S * (-BX * math.sin(BANJO_RY) + BZ * math.cos(BANJO_RY))
LEN = max(0.03, (-2.5 + (0.56 + 0.05) / 2 + 0.012 - Z0) / (BANJO_S * math.cos(BANJO_RY)) - 0.022)
cyl('bouton_sangle', 0.009, 0.022, (-R_ - 0.026, 0.03, 0), CHROME, rot=(0, 0, PI2), seg=8, kind='metal')
cyl('bouton_sangle', 0.009, 0.022, (BX, 0.03, BZ), CHROME, rot=(0, -A, PI2), seg=8, kind='metal')
rbox('sangle_anneau', (0.034, 0.03, 0.007), (BX + 0.012, 0.0165, BZ + 0.012), MUSTARD, r=0.002, seg=2, rot=(0, -A + 0.3, 0), kind='knit')
rbox('sangle', (0.034, 0.006, LEN + 0.02), (BX + 0.02, 0.005, BZ + 0.012 + LEN / 2), MUSTARD, r=0.002, seg=2, kind='knit')
rbox('sangle_pend', (0.034, 0.16, 0.007), (BX + 0.02, -0.07, BZ + 0.012 + LEN + 0.01), MUSTARD, r=0.002, seg=2, kind='knit')
rbox('boucle', (0.04, 0.016, 0.01), (BX + 0.02, -0.1, BZ + 0.012 + LEN + 0.012), BRASS, r=0.003, seg=2, kind='metal')
finish('banjo', 256)
