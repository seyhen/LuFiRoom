"""La joueuse de koto du dehors, en trois modèles (repères de KotoPlayer dans out/Koto.tsx, à l'intérieur du groupe à l'échelle 0,9) :
- koto.glb : ce qui ne bouge pas (repère du tatami : la joueuse à genoux à l'origine, face à +z) : le tatami à bordures, le coussin, ses
  genoux dans le hakama et ses pieds repliés, le koto (caisse de paulownia bombée, sabots, treize cordes, treize chevalets), le plateau
  de thé (théière de terre, tasse) ;
- kotobody.glb : le buste qui se balance (repère du groupe `upper`, pivot aux hanches) : yukata, col croisé, obi et son nœud dans le dos,
  cou, tête au visage paisible, cheveux relevés en chignon et leur épingle, le bras gauche et sa manche ;
- kotoarm.glb : le bras droit qui plonge sur les cordes (repère du groupe `hand`, l'épaule à l'origine)."""
from _lib import *

YUKATA, YUKATA_L, COLLAR, OBI, HAKAMA = 0x3a4f80, 0x4a62a0, 0xf2e8d8, 0xd9a441, 0x2d3552
SKIN, HAIR, WOOD, ROSE, IVORY = 0xe8b894, 0x2a2024, 0xc99c6a, 0x4a2c24, 0xf3ead2
TOP, KZ, KW = 0.06, 0.53, 0.22


def arm(name, a, b):
    """Une manche (yukata) de l'épaule a à la main b, la manche large qui pend dessous, la main et ses doigts."""
    A, B = Vector(a), Vector(b)
    d = (B - A)
    w = A.lerp(B, 0.9)
    tube(name + '_manche', [tuple(A), tuple(A.lerp(B, 0.45) + Vector((0, -0.02, 0))), tuple(w)], 0.075, 0.062, YUKATA, seg=12, kind='fabric')
    ell(name + '_epaule', (0.085, 0.085, 0.085), tuple(A), YUKATA, seg=14, kind='fabric')
    # la manche large (tamoto) qui pend sous l'avant-bras
    ell(name + '_tamoto', (0.06, 0.12, 0.1), tuple(A.lerp(B, 0.55) + Vector((0, -0.09, 0))), YUKATA_L, seg=14, kind='fabric')
    torus(name + '_poignet', 0.058, 0.012, tuple(w), COLLAR, rot=tuple(Vector((0, 1, 0)).rotation_difference(d.normalized()).to_euler('XYZ')), seg=12, minor=5)
    H = A.lerp(B, 0.97)
    ell(name + '_main', (0.045, 0.032, 0.058), tuple(H), SKIN, seg=12)
    for k in (-1, 0, 1):
        ell(name + '_doigt', (0.012, 0.01, 0.03), tuple(H + d.normalized() * 0.05 + Vector((k * 0.018, -0.01, 0))), SKIN, seg=8)


# ----- ce qui ne bouge pas
reset()
rbox('tatami', (2.8, 0.26, 1.5), (0.4, -0.07, 0.3), 0xb8c488, r=0.03, seg=3, kind='fabric')
for k in range(9):
    rbox('tatami_trame', (2.72, 0.006, 0.012), (0.4, TOP + 0.001, -0.35 + k * 0.155), 0xa4b078, r=0.003, seg=1)
for z in (-0.45, 1.05):
    rbox('bordure', (2.82, 0.03, 0.08), (0.4, TOP - 0.006, z + (0.04 if z < 0 else -0.04)), 0x2c3a3a, r=0.01, seg=2, kind='fabric')
rbox('coussin', (0.64, 0.075, 0.62), (0, TOP + 0.04, 0.05), 0x8a2f3c, r=0.035, seg=4, kind='fabric')
rbox('genoux', (0.56, 0.18, 0.5), (0, TOP + 0.16, 0.12), HAKAMA, r=0.085, seg=5, kind='fabric')
for s in (-1, 1):
    ell('pied', (0.06, 0.045, 0.1), (s * 0.12, TOP + 0.12, -0.2), 0xf4f0e8, seg=12, kind='fabric')
    rbox('pli', (0.03, 0.12, 0.42), (s * 0.13, TOP + 0.2, 0.15), 0x262e48, r=0.012, seg=2, kind='fabric')
# le koto
for x in (0.05, 1.25):
    rbox('sabot', (0.12, 0.05, 0.2), (x, 0.085, KZ), ROSE, r=0.018, seg=3, kind='wood')
rbox('caisse', (1.8, 0.08, 0.27), (0.65, 0.15, KZ), WOOD, r=0.035, seg=4, kind='wood')
ell('dos', (0.9, 0.075, 0.14), (0.65, 0.19, KZ), WOOD, seg=28, kind='wood')
rbox('liseré', (1.78, 0.014, 0.014), (0.65, 0.108, KZ + 0.138), IVORY, r=0.006, seg=1)
for x in (-0.23, 1.53):
    rbox('tete', (0.1, 0.12, 0.29), (x, 0.18, KZ), ROSE, r=0.035, seg=3, kind='wood')
    rbox('sillet', (0.025, 0.025, 0.25), (x + (0.06 if x < 0 else -0.06), 0.26, KZ), IVORY, r=0.008, seg=2)
for i in range(13):
    z = KZ - KW / 2 + i * KW / 12
    cyl('corde', 0.0045, 1.72, (0.65, 0.272, z), 0xf8f2e4, rot=(0, 0, PI2), seg=5)
    x = 1.25 - i * 0.07
    # un chevalet (ji) : deux pieds en V et une tête
    for s in (-1, 1):
        rbox('ji_pied', (0.012, 0.05, 0.02), (x + s * 0.01, 0.25, z), IVORY, r=0.005, rot=(0, 0, s * 0.35), seg=1)
    rbox('ji_tete', (0.03, 0.012, 0.022), (x, 0.276, z), IVORY, r=0.005, seg=1)
# le plateau de thé
T = (-0.8, TOP, 0.2)
cyl('plateau', 0.2, 0.03, (T[0], T[1] + 0.015, T[2]), 0xa8905a, seg=24, bevel=0.01, kind='wood_v')
ell('theiere', (0.09, 0.075, 0.09), (T[0] - 0.05, T[1] + 0.1, T[2]), 0x3a3434, seg=18)
cyl('theiere_couvercle', 0.035, 0.02, (T[0] - 0.05, T[1] + 0.175, T[2]), 0x3a3434, seg=12, bevel=0.006)
ell('theiere_bouton', (0.012, 0.01, 0.012), (T[0] - 0.05, T[1] + 0.19, T[2]), 0x3a3434, seg=8)
cyl('theiere_bec', 0.014, 0.07, (T[0] + 0.03, T[1] + 0.115, T[2]), 0x3a3434, r_top=0.009, rot=(0, 0, -1.0), seg=8)
rbox('theiere_anse', (0.02, 0.07, 0.035), (T[0] - 0.15, T[1] + 0.11, T[2]), 0x3a3434, r=0.008, seg=2)
lathe('tasse', [(0.0001, 0), (0.03, 0), (0.042, 0.055), (0.037, 0.055), (0.026, 0.01), (0.0001, 0.01)], (T[0] + 0.1, T[1] + 0.03, T[2] + 0.07), 0xf2efe6, seg=16)
cyl('the', 0.035, 0.006, (T[0] + 0.1, T[1] + 0.073, T[2] + 0.07), 0x8a9a3a, seg=14)
save('koto', bake=256)

# ----- le buste (repère du groupe `upper` : 0,3 au-dessus du tatami)
reset()
O_ = -0.3
rbox('torse', (0.4, 0.5, 0.27), (0, 0.54 + O_, 0), YUKATA, r=0.11, seg=5, kind='fabric')
# les fleurs de liseron (asagao) du yukata, petites et d'un bleu clair : un motif, pas des boutons
for k, (mx, my) in enumerate(((-0.08, 0.47), (0.0, 0.45), (0.08, 0.49), (-0.07, 0.6), (0.075, 0.62))):
    ell('motif', (0.018, 0.018, 0.005), (mx, my + O_, 0.137), 0x7a92cc, seg=8)
rbox('obi', (0.46, 0.11, 0.3), (0, 0.37 + O_, 0), OBI, r=0.04, seg=4, kind='fabric')
rbox('obijime', (0.462, 0.018, 0.302), (0, 0.37 + O_, 0), 0xc23a3a, r=0.009, seg=2, kind='fabric')
rbox('otaiko', (0.3, 0.22, 0.09), (0, 0.42 + O_, -0.17), OBI, r=0.04, seg=4, kind='fabric')
for d in (-1, 1):
    rbox('col', (0.05, 0.25, 0.025), (d * 0.05, 0.7 + O_, 0.135), COLLAR, r=0.012, rot=(0, 0, -d * 0.32), seg=2, kind='fabric')
cyl('cou', 0.06, 0.09, (0, 0.84 + O_, 0), SKIN, r_top=0.055, seg=12)
ell('tete', (0.15, 0.16, 0.145), (0, 0.98 + O_, 0), SKIN, seg=22)
ell('cheveux', (0.165, 0.14, 0.16), (0, 1.04 + O_, -0.03), HAIR, seg=20, kind='fabric')
ell('frange', (0.15, 0.055, 0.07), (0, 1.07 + O_, 0.07), HAIR, rot=(0.35, 0, 0), seg=16, kind='fabric')
ell('chignon', (0.08, 0.075, 0.075), (0, 1.13 + O_, -0.1), HAIR, seg=16, kind='fabric')
cyl('kanzashi', 0.006, 0.26, (0.0, 1.14 + O_, -0.1), 0xd9a84a, rot=(0, 0, 1.2), seg=6, kind='metal')
ell('kanzashi_perle', (0.022, 0.022, 0.022), (0.12, 1.19 + O_, -0.1), 0xc23a3a, seg=10)
for s in (-1, 1):
    ell('oeil', (0.026, 0.0075, 0.008), (s * 0.055, 0.99 + O_, 0.138), HAIR, rot=(0, 0, s * -0.12), seg=8)
    ell('joue', (0.026, 0.013, 0.01), (s * 0.085, 0.94 + O_, 0.118), 0xf0a090, seg=8)
    ell('oreille', (0.02, 0.035, 0.02), (s * 0.148, 0.97 + O_, -0.01), SKIN, seg=8)
ell('nez', (0.018, 0.016, 0.014), (0, 0.955 + O_, 0.148), SKIN, seg=8)
ell('bouche', (0.014, 0.0055, 0.006), (0, 0.912 + O_, 0.138), 0xc8605a, seg=8)
arm('bras_g', (0.2, 0.42, 0.0), (0.5, 0.0, 0.5))
save('kotobody', bake=256)

# ----- le bras droit (repère du groupe `hand` : l'épaule à l'origine)
reset()
arm('bras_d', (0.0, 0.0, 0.0), (0.11, -0.4, 0.43))
save('kotoarm', bake=128)
