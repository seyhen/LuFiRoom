"""La table d'appoint et ce qui est posé dessus (repère de la table : pied au sol, au centre) : plateau tourné, pied ventru à trois griffes, napperon au
crochet, gros mug au flocon avec son chocolat, guimauves et sucre d'orge, assiette de pain d'épice, bâton de cannelle, orange piquée de clous de girofle.
La lampe champignon (à -0,45 ; -0,08) et la vapeur restent dans le TSX ; le mug est à (0,4 ; 0,12)."""
from _lib import *
reset()
T, TL, TD = 0xc77f5e, 0xe2b08b, 0xa8654a
Y = 0.62
lathe('plateau', [(0.001, 0.555), (0.55, 0.555), (0.63, 0.562), (0.672, 0.58), (0.682, 0.598), (0.67, 0.616), (0.64, 0.622), (0.61, 0.618), (0.001, 0.618)], (0, 0, 0), TL, seg=44, kind='wood')
torus('filet', 0.6, 0.008, (0, 0.619, 0), T, seg=44, minor=5)
lathe('fut', [(0.001, 0.1), (0.1, 0.1), (0.115, 0.14), (0.07, 0.19), (0.062, 0.23), (0.105, 0.3), (0.11, 0.35), (0.065, 0.42), (0.075, 0.455), (0.06, 0.47), (0.1, 0.52), (0.2, 0.555), (0.001, 0.556)], (0, 0, 0), T, seg=22, kind='wood_v')
torus('bague', 0.075, 0.016, (0, 0.2, 0), 0xe9b948, seg=20, minor=6)
for i in range(3):
    a = i / 3 * TAU + 0.5
    c, s = math.cos(a), math.sin(a)
    tube('griffe', curve([(c * 0.05, 0.17, s * 0.05), (c * 0.17, 0.15, s * 0.17), (c * 0.27, 0.07, s * 0.27), (c * 0.36, 0.045, s * 0.36)], 3), [0.05, 0.05, 0.05, 0.05, 0.048, 0.046, 0.044, 0.042, 0.04, 0.04], T, seg=8, kind='wood')
    ell('patin', (0.055, 0.038, 0.055), (c * 0.37, 0.038, s * 0.37), TD, seg=10)
with at((0.4, Y, 0.12)):
    # le napperon : un rond et ses festons
    cyl('napperon', 0.235, 0.012, (-0.01, 0.004, 0.0), 0xfff7ef, seg=28, kind='knit')
    for i in range(16):
        a = i / 16 * TAU
        turn(ell('feston', (0.052, 0.009, 0.042), (-0.01 + math.cos(a) * 0.235, 0.004, math.sin(a) * 0.235), 0xfff7ef, seg=8, kind='knit'), eul(0, -a - PI2, 0))
        if i % 2:
            ell('jour', (0.014, 0.005, 0.014), (-0.01 + math.cos(a) * 0.2, 0.0105, math.sin(a) * 0.2), 0xe3bfae, seg=6)
    MUG, MUG_D = 0xcf4f66, 0xb03a52
    lathe('mug', [(0.001, 0.01), (0.1, 0.01), (0.128, 0.025), (0.138, 0.07), (0.138, 0.22), (0.143, 0.25), (0.136, 0.262), (0.122, 0.255), (0.118, 0.225), (0.001, 0.225)], (0, 0, 0), MUG, seg=26)
    lathe('levre', [(0.121, 0.252), (0.13, 0.264), (0.142, 0.262), (0.146, 0.25), (0.14, 0.238)], (0, 0, 0), 0xfff1dc, seg=26)
    cyl('chocolat', 0.12, 0.014, (0, 0.231, 0), 0x8a5642, seg=22)
    turn(torus('mousse', 0.095, 0.014, (0, 0.237, 0), 0xb98468, seg=20, minor=5), eul(0, 0, 0))
    with at((0.1, 0.14, -0.1), (0, PI / 4, 0)):
        tube('anse', curve([(0.02, 0.085, 0), (0.09, 0.075, 0), (0.115, 0.0, 0), (0.085, -0.07, 0), (0.015, -0.08, 0)], 3), 0.025, MUG, seg=8)
    with at((0.097, 0.135, 0.097), (0, PI / 4, 0)):                  # le flocon en relief, face à nous
        for i in range(3):
            a = i / 3 * PI
            d = (math.cos(a) * 0.055, math.sin(a) * 0.055, 0)
            link('flocon', (-d[0], -d[1], 0), d, 0.0095, 0xfff1dc, seg=5)
        ell('flocon_c', (0.017, 0.017, 0.009), (0, 0, 0.006), 0xfff1dc, seg=7)
    for x, z, r in ((-0.05, 0.035, 0.3), (0.045, 0.045, -0.4), (-0.02, -0.055, 0.9), (0.0, 0.0, 0.2)):
        turn(rbox('guimauve', (0.06, 0.05, 0.06), (x, 0.252 + (0.018 if x == 0.0 else 0), z), 0xfffaf4 if x else 0xf9d3da, r=0.02, seg=3), eul(0, r, 0.1))
    with at((0.062, 0.2, -0.045), (0.1, 0.8, -0.24)):
        tube('sucre', curve([(0, 0, 0), (0, 0.13, 0), (0, 0.2, 0), (-0.03, 0.245, 0), (-0.075, 0.24, 0), (-0.09, 0.2, 0)], 3), 0.018, 0xfff7ef, seg=7)
        for i in range(5):
            turn(cyl('raie', 0.0195, 0.018, (0, 0.05 + i * 0.036, 0), 0xd9506a, seg=7), eul(0, 0, 0.45))
# l'assiette de pain d'épice, devant à gauche
with at((0.03, Y, 0.4)):
    lathe('assiette', [(0.001, 0), (0.1, 0), (0.15, 0.022), (0.158, 0.03), (0.15, 0.034), (0.1, 0.016), (0.001, 0.014)], (0, 0, 0), 0xfff7ef, seg=24)
    torus('filet_a', 0.147, 0.006, (0, 0.032, 0), 0x6db492, seg=24, minor=5)
    for (x, z, ry, y) in ((-0.03, 0.025, 0.4, 0.032), (0.045, -0.03, 1.9, 0.054)):
        with at((x, y, z), (0, ry, 0), 1.25):
            G = 0xb8763d if y < 0.05 else 0xe0b070
            ell('tete', (0.032, 0.013, 0.032), (0, 0, -0.05), G, seg=9); ell('corps', (0.034, 0.014, 0.042), (0, 0, 0), G, seg=9)
            for sg in (-1, 1):
                link('bras', (sg * 0.02, 0, -0.012), (sg * 0.06, 0, -0.026), 0.014, G, seg=6)
                link('jambe', (sg * 0.014, 0, 0.03), (sg * 0.028, 0, 0.072), 0.0155, G, seg=6)
                ell('oeil', (0.005, 0.004, 0.005), (sg * 0.012, 0.013, -0.055), 0x3b2a30, seg=5)
            for zz in (-0.012, 0.01):
                ell('bouton', (0.007, 0.005, 0.007), (0, 0.014, zz), 0xd9506a, seg=6)
    ell('miette', (0.007, 0.005, 0.007), (0.12, 0.034, 0.05), 0xb8763d, seg=5)
# l'orange aux clous de girofle et deux bâtons de cannelle noués
ell('orange', (0.066, 0.062, 0.066), (-0.27, Y + 0.06, 0.33), 0xf2a04a, seg=16)
for i in range(12):
    a, p = i * 2.4, math.acos(1 - 2 * (i + 0.5) / 12)
    ell('clou', (0.008, 0.008, 0.008), (-0.27 + math.sin(p) * math.cos(a) * 0.066, Y + 0.06 + math.cos(p) * 0.062, 0.33 + math.sin(p) * math.sin(a) * 0.066), 0x6a4030, seg=5)
for i, dz in enumerate((0, 0.034, 0.016)):
    link('cannelle', (0.2, Y + 0.016 + (0.028 if i == 2 else 0), -0.36 + dz), (0.42, Y + 0.016 + (0.028 if i == 2 else 0), -0.28 + dz), 0.017, 0xa8653d, seg=7)
torus('ficelle', 0.036, 0.008, (0.31, Y + 0.032, -0.305), 0xd25c72, rot=(0, 0, PI2), seg=12, minor=5)
save('tabletop', bake=256, normal=0.35, pattern=0.2, bake_ao=0.35)
