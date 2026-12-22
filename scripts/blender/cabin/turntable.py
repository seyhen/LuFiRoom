"""La valise du tourne-disque (repère du TSX : le pied au centre de la valise) : coque sapin aux coins de laiton, platine crème, plateau d'acier et sa
feutrine, boutons, repose-bras, socle du bras, couvercle ouvert adossé avec son haut-parleur, charnières et poignée. Restent dans Turntable.tsx : le disque,
le bras, le voyant. Le plateau est centré en (-0,16 ; 0), le bras pivote en (0,38 ; -0,2)."""
from _lib import *
reset()
D, DL, DD, BR, PLT, ST = 0x3a9080, 0x4fa593, 0x2a6e60, 0xe9b948, 0xfff1dc, 0xd9d3df
rbox('valise', (1.14, 0.19, 0.7), (0, 0.105, 0), D, r=0.075, seg=5, kind='leather')
rbox('jonc', (1.155, 0.03, 0.715), (0, 0.19, 0), DL, r=0.014, seg=2)
rbox('platine', (1.04, 0.035, 0.6), (0, 0.214, 0), PLT, r=0.015, seg=3)
for sx in (-1, 1):
    for sz in (-1, 1):
        ell('coin', (0.075, 0.07, 0.075), (sx * 0.52, 0.09, sz * 0.3), BR, seg=12, kind='metal')
        ell('pied', (0.035, 0.022, 0.035), (sx * 0.46, 0.012, sz * 0.25), 0x3d2c30, seg=8)
    rbox('fermoir', (0.09, 0.075, 0.025), (sx * 0.3, 0.16, 0.356), BR, r=0.012, seg=2, kind='metal')
tube('poignee', curve([(-0.12, 0.1, 0.35), (-0.11, 0.09, 0.4), (0, 0.085, 0.415), (0.11, 0.09, 0.4), (0.12, 0.1, 0.35)], 4), 0.02, 0xb9794f, seg=8, kind='leather')
# le plateau, la feutrine
lathe('plateau', [(0.001, 0.225), (0.285, 0.225), (0.295, 0.24), (0.29, 0.262), (0.275, 0.268), (0.001, 0.268)], (-0.16, 0, 0), ST, seg=40, kind='metal')
cyl('feutrine', 0.268, 0.012, (-0.16, 0.2705, 0), 0xb8475d, seg=36, kind='fabric')
for i in range(20):
    a = i / 20 * TAU
    ell('strobo', (0.009, 0.009, 0.009), (-0.16 + math.cos(a) * 0.292, 0.246, math.sin(a) * 0.292), 0x8d8794, seg=5)
# le socle du bras, son repos
lathe('socle_b', [(0.001, 0.225), (0.07, 0.225), (0.072, 0.245), (0.055, 0.258), (0.05, 0.286), (0.001, 0.288)], (0.38, 0, -0.2), ST, seg=18, kind='metal')
link('repos', (0.4, 0.23, 0.07), (0.4, 0.27, 0.07), 0.013, BR, seg=7)
# les réglages : deux gros boutons crantés, un curseur, la grille de vis
for x in (0.29, 0.41):
    lathe('bouton', [(0.001, 0.23), (0.044, 0.23), (0.045, 0.245), (0.036, 0.25), (0.034, 0.276), (0.028, 0.282), (0.001, 0.282)], (x, 0, 0.215), BR, seg=16, kind='metal')
    link('repere', (x, 0.285, 0.215), (x + 0.018, 0.285, 0.233), 0.005, 0x4a3a3f, seg=5)
rbox('rail', (0.03, 0.01, 0.16), (0.485, 0.236, 0.02), 0x4a3a3f, r=0.004, seg=1); rbox('curseur', (0.045, 0.028, 0.03), (0.485, 0.248, 0.04), 0xd25c72, r=0.01, seg=2)
for x, z in ((-0.48, -0.26), (0.48, -0.26), (-0.48, 0.26)):
    ell('vis', (0.013, 0.007, 0.013), (x, 0.233, z), ST, seg=8)
# une petite étiquette de feutre cousue, un cœur
rbox('etiq', (0.12, 0.008, 0.06), (0.36, 0.233, 0.115), 0xf3a3b8, r=0.003, seg=1)
# le couvercle adossé (repère : charnière à (0, 0,2, -0,35), incliné de -1,45 rad)
with at((0, 0.2, -0.35), (-1.45, 0, 0)):
    rbox('couvercle', (1.14, 0.085, 0.7), (0, 0.03, 0.35), D, r=0.04, seg=4, kind='leather')
    for sx in (-1, 1):                                               # le rebord : le couvercle est un bac, le fond est crème
        rbox('bord', (0.045, 0.07, 0.68), (sx * 0.545, -0.02, 0.35), D, r=0.02, seg=2, kind='leather')
        ell('coin_c', (0.07, 0.055, 0.07), (sx * 0.52, 0.01, 0.65), BR, seg=10, kind='metal')
    rbox('bord_h', (1.13, 0.07, 0.045), (0, -0.02, 0.68), D, r=0.02, seg=2, kind='leather')
    rbox('doublure', (1.05, 0.03, 0.63), (0, -0.012, 0.35), 0xf6e3c8, r=0.012, seg=2, kind='fabric')
    turn(torus('cercle', 0.235, 0.022, (-0.2, -0.03, 0.35), BR, seg=32, minor=7, kind='metal'), eul(0, 0, 0))
    cyl('toile', 0.225, 0.016, (-0.2, -0.026, 0.35), 0x9a7a5c, seg=30, kind='fabric')
    for i in range(3):
        torus('onde', 0.06 + i * 0.055, 0.007, (-0.2, -0.036, 0.35), 0xc9a57e, seg=22, minor=5)
    ell('dome', (0.045, 0.02, 0.045), (-0.2, -0.036, 0.35), BR, seg=12)
    # la poche de tissu et deux pochettes de 45 tours
    rbox('pochette1', (0.27, 0.012, 0.27), (0.28, -0.034, 0.4), 0xd25c72, r=0.004, seg=1)
    turn(rbox('pochette2', (0.27, 0.012, 0.27), (0.31, -0.045, 0.37), 0x7fb4d6, r=0.004, seg=1), eul(0, 0.12, 0))
    rbox('poche', (0.38, 0.03, 0.2), (0.29, -0.052, 0.2), 0xdcae82, r=0.014, seg=2, kind='leather')
    ell('bouton_p', (0.018, 0.01, 0.018), (0.29, -0.07, 0.27), BR, seg=8)
for x in (-0.36, 0.36):
    link('charniere', (x - 0.05, 0.205, -0.36), (x + 0.05, 0.205, -0.36), 0.02, BR, seg=8)
save('turntable', bake=256, normal=0.35, pattern=0.2, bake_ao=0.35)
