"""Le décor du manteau (repère de la cheminée ; le dessus du manteau est à y = 1,9, son bord avant à z = 0,51) : la guirlande de sapin en deux festons avec
baies, pommes de pin, oranges séchées et nœuds, une maison de pain d'épice, deux petits sapins, un casse-noisette, trois bougeoirs, et les deux chaussettes.
Restent dans MantelDecor.tsx : les ampoules qui scintillent et les bougies (flammes)."""
from _lib import *
reset()
TOP = 1.9
def alg(f):
    sag = math.sin(PI * ((f * 2) % 1))
    return Vector((-1.12 + 2.24 * f, TOP + 0.03 - 0.17 * sag, 0.48 + 0.06 * sag))
G = [0x3f9474, 0x58a886, 0x4a9d7c, 0x6db492]
tube('ame', [alg(i / 40) for i in range(41)], 0.04, 0x2f7d63, seg=6)
for i in range(44):
    f = (i + 0.5) / 44
    p, q = alg(f), alg(min(1, f + 0.01))
    d = (q - p).normalized()
    s = 1 if i % 2 else -1
    v = Vector((d.x * 0.8 * (1 if i % 4 < 2 else -1), 0.55 * s + d.y * 0.5, 0.45 + hash(i) * 0.35))
    sprig(p + Vector((0, 0, 0.01)), v, 0.17 + hash(i + 3) * 0.05, G[i % 4], n=4, seg=5, up=(0, 0, 1))
for i in range(20):                                                  # des rameaux couchés sur le dessus : on ne voit pas l'âme d'en haut
    p = alg((i + 0.5) / 20)
    sprig(p + Vector((0, 0.03, -0.02)), (1 if i % 2 else -1, 0.35, -0.35 + hash(i) * 0.5), 0.17, G[(i + 1) % 4], n=4, seg=5, up=(0, 1, 0), w=0.36)
for i in range(9):
    p = alg((i + 0.3 + hash(i + 40) * 0.4) / 9)
    for k in range(3):
        a = k * 2.1 + i
        ell('baie', (0.027, 0.027, 0.027), p + Vector((math.cos(a) * 0.03, math.sin(a) * 0.03, 0.105)), 0xd9506a, seg=7)
for f in (0.13, 0.63, 0.87):
    p = alg(f)
    pinecone(p + Vector((0, -0.04, 0.11)), 0.11, (0.7, 0, 0.5))
for f in (0.25, 0.38, 0.75):
    p = alg(f) + Vector((0, -0.02, 0.115))
    turn(cyl('orange', 0.062, 0.022, p, 0xf2a04a, seg=14, bevel=0.006), eul(PI2 - 0.2, 0, 0))
    turn(cyl('pulpe', 0.049, 0.028, p, 0xf9c06a, seg=12), eul(PI2 - 0.2, 0, 0))
    ell('coeur_o', (0.01, 0.01, 0.018), p, 0xfff1d6, seg=6)
for f in (0.0, 0.5, 1.0):
    bow(alg(f) + Vector((0, 0.01, 0.12)), 0.19, 0xd25c72, 0xb8475d)
# ---- la maison de pain d'épice, sur sa planche
with at((-0.93, TOP, 0.1), (0, 0.45, 0), 1.0):
    GB, GB_D, ICE = 0xc98b52, 0xa96c3b, 0xfffaf3
    cyl('plat', 0.23, 0.025, (0, 0.0125, 0), ICE, seg=20, bevel=0.008)
    rbox('murs', (0.26, 0.17, 0.22), (0, 0.105, 0), GB, r=0.02, seg=2)
    turn(rbox('pignon', (0.17, 0.17, 0.215), (0, 0.185, 0), GB, r=0.015, seg=2), eul(0, 0, PI / 4))
    for sg in (-1, 1):
        with at((sg * 0.085, 0.235, 0), (0, 0, -sg * 0.79)):
            rbox('toit', (0.25, 0.032, 0.29), (0, 0, 0), ICE, r=0.014, seg=2)
            for i in range(3):
                for k in range(3):
                    ell('bonbon', (0.021, 0.014, 0.021), (-0.075 + i * 0.075, 0.018, -0.09 + k * 0.09), (0xd9506a, 0x6db492, 0xf4c75a, 0xf3a3b8)[(i + k * 2) % 4], seg=7)
    rbox('chem', (0.055, 0.12, 0.055), (0.08, 0.31, -0.05), GB_D, r=0.015, seg=2); ell('chem_n', (0.038, 0.022, 0.038), (0.08, 0.375, -0.05), ICE, seg=8)
    rbox('porte', (0.066, 0.1, 0.02), (0, 0.075, 0.112), GB_D, r=0.018, seg=2)
    turn(torus('arche', 0.042, 0.009, (0, 0.11, 0.115), ICE, seg=12, minor=5), eul(PI2, 0, 0))
    turn(torus('coeur_r', 0.022, 0.009, (0, 0.215, 0.112), 0xd9506a, seg=10, minor=5), eul(PI2, 0, 0))
    for sg in (-1, 1):
        rbox('fen', (0.045, 0.045, 0.016), (sg * 0.085, 0.115, 0.112), 0xffe29a, r=0.01, seg=1)
        rbox('fen_c', (0.016, 0.055, 0.055), (0.134, 0.11, sg * 0.055), 0xffe29a, r=0.01, seg=1)
        P = [(sg * 0.165, 0.02, 0.13), (sg * 0.165, 0.09, 0.13), (sg * 0.15, 0.115, 0.13), (sg * 0.125, 0.105, 0.13)]
        tube('sucre', curve(P, 3), 0.011, 0xfff7ef, seg=5)
        ell('sucre_b', (0.013, 0.012, 0.013), (sg * 0.165, 0.055, 0.13), 0xd9506a, seg=6)
        ell('glacage', (0.13, 0.018, 0.022), (0, 0.186, sg * 0.112), ICE, seg=8)
# ---- deux petits sapins dans leur pot
for x, z, s in ((-0.6, 0.33, 0.3), (-0.4, 0.31, 0.21)):
    with at((x, TOP, z), (0, 0, 0), s):
        lathe('pot', [(0.001, 0), (0.17, 0), (0.22, 0.24), (0.25, 0.25), (0.25, 0.3), (0.001, 0.3)], (0, 0, 0), 0xd25c72, seg=12)
        for k, (y, R) in enumerate(((0.36, 0.42), (0.64, 0.33), (0.9, 0.23))):
            skirt(y, R, 0.42, 7, k, 0x3f9474, 0x6db492, 21, 3)
        ell('etoile', (0.07, 0.07, 0.07), (0, 1.32, 0), GOLD, seg=7)
        for i in range(8):
            a = i * 2.4
            ell('boule', (0.055, 0.055, 0.055), (math.cos(a) * (0.37 - i * 0.032), 0.36 + i * 0.09, math.sin(a) * (0.37 - i * 0.032)), (0xfff4e6, 0xd9506a, GOLD)[i % 3], seg=6)
# ---- le casse-noisette, à droite
with at((0.38, TOP, 0.33), (0, 0.35, 0), 0.95):
    rbox('socle', (0.15, 0.035, 0.12), (0, 0.0175, 0), 0xf4c75a, r=0.012, seg=2)
    for sg in (-1, 1):
        rbox('botte', (0.05, 0.1, 0.06), (sg * 0.032, 0.08, 0), 0x3d2c30, r=0.016, seg=2)
        rbox('jambe', (0.046, 0.07, 0.05), (sg * 0.032, 0.155, 0), 0xfff4e6, r=0.014, seg=2)
        link('bras', (sg * 0.075, 0.275, 0), (sg * 0.09, 0.175, 0.015), 0.024, 0xc9475f, seg=7)
        ell('epaulette', (0.03, 0.018, 0.034), (sg * 0.072, 0.292, 0), 0xf4c75a, seg=8)
        ell('main', (0.022, 0.022, 0.022), (sg * 0.09, 0.165, 0.018), 0xf6cfae, seg=7)
        ell('oeil', (0.008, 0.011, 0.006), (sg * 0.02, 0.352, 0.05), 0x2a2224, seg=6)
        ell('moustache', (0.022, 0.009, 0.01), (sg * 0.017, 0.33, 0.054), 0xfffaf3, seg=6)
    rbox('veste', (0.12, 0.13, 0.09), (0, 0.24, 0), 0xc9475f, r=0.028, seg=3)
    rbox('ceinture', (0.125, 0.022, 0.095), (0, 0.197, 0), 0x3d2c30, r=0.008, seg=1)
    for y in (0.225, 0.255, 0.285):
        rbox('galon', (0.07, 0.01, 0.012), (0, y, 0.046), 0xf4c75a, r=0.004, seg=1)
    rbox('tete', (0.09, 0.09, 0.085), (0, 0.345, 0), 0xf6cfae, r=0.032, seg=3)
    ell('barbe', (0.038, 0.032, 0.022), (0, 0.302, 0.046), 0xfffaf3, seg=8)
    ell('nez', (0.01, 0.011, 0.012), (0, 0.342, 0.06), 0xf0a98c, seg=6)
    lathe('shako', [(0.001, 0), (0.05, 0), (0.058, 0.02), (0.05, 0.03), (0.055, 0.11), (0.06, 0.12), (0.001, 0.125)], (0, 0.385, 0), 0x2f7d6d, seg=12)
    ell('cocarde', (0.017, 0.022, 0.01), (0, 0.45, 0.052), 0xf4c75a, seg=7); ell('plumet', (0.016, 0.035, 0.016), (0, 0.54, 0.02), 0xd9506a, seg=7)
# ---- trois bougeoirs de laiton (les bougies du TSX y sont plantées : (0,98 ; 0,12), (0,84 ; 0,33), (0,63 ; 0,35))
for x, z, r in ((0.98, 0.12, 0.055), (0.84, 0.33, 0.055), (0.63, 0.35, 0.05)):
    lathe('bougeoir', [(0.001, 0), (0.09, 0), (0.1, 0.012), (0.095, 0.02), (r + 0.012, 0.014), (r + 0.012, 0.045), (r + 0.002, 0.05), (r + 0.001, 0.02), (0.001, 0.02)], (x, TOP, z), 0xe9b948, seg=14, kind='metal')
    torus('anneau', 0.022, 0.007, (x + 0.085, TOP + 0.03, z + 0.05), 0xe9b948, rot=(PI2, 0, 0), seg=10, minor=5)
# ---- les chaussettes, bien rembourrées, un cadeau qui dépasse
def sock(x0, s, col, stripe, tilt, k):
    with at((x0, 1.66, 0.46), (0, 0, tilt)):
        tube('jambe', [(0, -0.07, 0), (0, -0.2, 0), (0, -0.33, 0), (s * 0.01, -0.43, 0), (s * 0.05, -0.51, 0.005), (s * 0.13, -0.545, 0.01), (s * 0.22, -0.545, 0.01)], [0.1, 0.098, 0.093, 0.095, 0.098, 0.088, 0.07], col, seg=13, kind='knit')
        turn(ell('talon', (0.09, 0.075, 0.092), (-s * 0.015, -0.5, 0.003), 0xfff3dc, seg=12, kind='knit'), eul(0, 0, s * 0.6))
        ell('bout', (0.082, 0.08, 0.08), (s * 0.225, -0.545, 0.01), 0xfff3dc, seg=12, kind='knit')
        for y in (-0.21, -0.29, -0.37):
            torus('bande', 0.094, 0.017, (0, y, 0), stripe, seg=16, minor=6, kind='knit')
        for i in range(12):
            a = i / 12 * TAU
            ell('revers', (0.038, 0.075, 0.038), (math.cos(a) * 0.098, -0.06, math.sin(a) * 0.098), 0xfffaf3, seg=7, kind='knit')
        torus('boucle', 0.036, 0.011, (-s * 0.06, 0.055, 0), stripe, rot=(PI2, 0, 0), seg=12, minor=5)
        ell('crochet', (0.032, 0.032, 0.032), (-s * 0.06, 0.09, 0.03), GOLD, seg=9)
        if k:
            rbox('paquet', (0.09, 0.12, 0.07), (0.02, 0.05, 0.02), 0x4fb0bf, r=0.015, seg=2); rbox('paquet_r', (0.02, 0.124, 0.074), (0.02, 0.05, 0.02), GOLD, r=0.006, seg=1)
        else:
            tube('canne', curve([(-0.02, -0.03, 0.03), (-0.02, 0.1, 0.03), (0.01, 0.145, 0.03), (0.05, 0.125, 0.03)], 3), 0.016, 0xfff7ef, seg=6)
            for yy in (0.03, 0.08):
                cyl('canne_r', 0.0175, 0.02, (-0.02, yy, 0.03), 0xd9506a, seg=6)
sock(-0.86, -1, 0xd25c72, 0xfff3dc, -0.05, 0)
sock(0.88, 1, 0x6db492, 0xd25c72, 0.05, 1)
# ---- les deux bûches du bas de l'âtre et les bouts coupés des trois (celle du dessus, qui rougeoie, reste en TSX : y 0,36 ; z 0,07 ; penchée de 0,08)
for z, c in ((-0.06, 0x7d5239), (0.2, 0x8a5c40)):
    link('buche', (-0.45, 0.2, z), (0.45, 0.2, z), 0.1, c, seg=14, kind='wood')
    for i in range(5):
        a = i * 1.26 + z
        link('ecorce', (-0.42, 0.2 + math.sin(a) * 0.094, z + math.cos(a) * 0.094), (0.42, 0.2 + math.sin(a + 0.2) * 0.094, z + math.cos(a + 0.2) * 0.094), 0.014, 0x5f3d2b, seg=5)
for y, z, r, tl in ((0.2, -0.06, 0.1, 0), (0.2, 0.2, 0.1, 0), (0.324, 0.07, 0.09, -0.08)):
    for k, (q, c) in enumerate(((0.92, 0xf0c897), (0.66, 0xd9a56c), (0.52, 0xf0c897), (0.24, 0xd9a56c))):
        with at((0.452 + k * 0.004, y, z), (0, 0, PI2 + tl)):
            cyl('bout', r * q, 0.02, (0, 0, 0), c, seg=14)
for i in range(9):                                                  # les braises éteintes et la cendre sous les bûches
    ell('cendre', (0.07, 0.03, 0.06), (-0.4 + i * 0.1, 0.09, 0.06 + (hash(i) - 0.5) * 0.3), (0xb9aeb6, 0x8d838c, 0x5a4a50)[i % 3], seg=7)
save('mantel', bake=512, normal=0.3, pattern=0.2, bake_ao=0.35)
