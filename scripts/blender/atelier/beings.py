"""Les vivants du dehors et du dedans : l'accordéoniste (jambes ; buste, bras, tête et béret d'un seul tenant ; les deux caisses de son accordéon)
et sa table de bistrot, les pigeons (posé, et en vol : corps et aile), le ballon captif, les cumulus d'une seule peau, le chat noir."""
from _lib import *
OUTK = dict(ao=0.35, ao_dist=0.15, vary=0.04)
SKIN, PANT, SHOE, HAIR, BERET, SCARF = 0xe8b894, 0x39405a, 0x4a322a, 0x4a3a30, 0xa53848, 0xe0603e
CREME, BLEU = 0xf4eee2, 0x36507e

# ---------------------------------------------------------------- l'accordéoniste, pied à l'origine, face +z (cotes de l'ancien : hanches 0,74, mains à (±0,37 ; 1,0 ; 0,3))
reset()
for s in (-1, 1):
    sweep('jambe', [(s * 0.105, 0.78, 0), (s * 0.115, 0.44, 0.03 if s > 0 else 0.0), (s * 0.125, 0.12, 0.0)], 0.108, PANT, r1=0.088, seg=14, sub=4)
    torus('revers', 0.088, 0.02, (s * 0.125, 0.135, 0.0), 0x525c7c, seg=16, minor=6)
    ell('cheville', (0.06, 0.06, 0.06), (s * 0.125, 0.1, 0.0), BERET, seg=10)
    rbox('chaussure', (0.15, 0.1, 0.29), (s * 0.13, 0.06, 0.055), SHOE, r=0.045, seg=3)
    rbox('semelle', (0.16, 0.025, 0.305), (s * 0.13, 0.0135, 0.055), 0x2a1c18, r=0.01, seg=1)
    ell('lacet', (0.03, 0.012, 0.03), (s * 0.13, 0.11, 0.09), CREME, seg=8)
savev('player_legs', **OUTK)

reset()
o = lathe('buste', [(0.001, 0.7), (0.2, 0.7), (0.235, 0.74)] + [(0.24 + 0.015 * math.sin((y - 0.76) * 6), y) for y in [0.76 + k * 0.02 for k in range(21)]] + [(0.235, 1.2), (0.21, 1.25), (0.165, 1.29), (0.1, 1.32), (0.001, 1.33)], (0, 0, 0), CREME, seg=26)
def stripes(x, y, z, i):
    return PANT if y < 0.77 else (BLEU if int((y - 0.77) / 0.04) % 2 else CREME)
recolor(o, stripes)
warp(o, lambda x, y, z: (x, y, z * 0.72 + (0.03 if y < 1.0 else 0.0)))
torus('ceinture', 0.2, 0.022, (0, 0.765, 0.02), SHOE, seg=24, minor=6)
# les bretelles de cuir de l'accordéon, par-dessus les épaules
for s in (-1, 1):
    sweep('bretelle', [(s * 0.2, 1.15, 0.24), (s * 0.19, 1.29, 0.14), (s * 0.17, 1.325, 0.0), (s * 0.18, 1.2, -0.17), (s * 0.19, 0.98, -0.19)], 0.026, 0x7a5238, seg=8, sub=4)
    # le bras : épaule, coude écarté, poignet ; raies le long de la manche
    pts = [(s * 0.21, 1.24, 0), (s * 0.35, 1.08, 0.0), (s * 0.44, 0.96, 0.1), (s * 0.41, 0.985, 0.24)]
    a = sweep('bras', pts, 0.078, CREME, r1=0.06, seg=12, sub=8)
    recolor(a, lambda x, y, z, i: BLEU if (i // 12) % 4 >= 2 else CREME)
    torus('poignet', 0.05, 0.016, (s * 0.41, 0.985, 0.25), BLEU, rot=(PI / 2, 0, 0), seg=14, minor=6)
    ell('main', (0.052, 0.062, 0.06), (s * 0.385, 0.99, 0.3), SKIN, seg=14)
    for k in range(4):
        ell('doigt', (0.03, 0.013, 0.016), (s * 0.345, 1.035 - k * 0.028, 0.345), SKIN, seg=8)
# le foulard noué
torus('foulard', 0.1, 0.045, (0, 1.33, 0.0), SCARF, seg=22, minor=10)
ell('noeud', (0.04, 0.035, 0.03), (0.02, 1.31, 0.13), SCARF, seg=12)
for s in (-1, 1):
    put(ell('pan', (0.03, 0.065, 0.018), (0, 0, 0), SCARF, seg=10), (0.02 + s * 0.035, 1.25, 0.15), 0.2, 0, s * 0.45)
# la tête : crâne, joues, oreilles, nez rond, moustache qui rebique, yeux fermés souriants, cheveux dessous le béret
cyl('cou', 0.075, 0.12, (0, 1.36, 0), SKIN, seg=14)
ell('crane', (0.205, 0.215, 0.2), (0, 1.57, 0.01), SKIN, seg=26)
ell('machoire', (0.165, 0.12, 0.155), (0, 1.49, 0.035), SKIN, seg=20)
for s in (-1, 1):
    ell('oreille', (0.03, 0.05, 0.035), (s * 0.205, 1.56, 0.0), SKIN, seg=12)
    ell('joue', (0.04, 0.028, 0.02), (s * 0.115, 1.505, 0.168), 0xf0a08c, seg=10)
    sweep('oeil', [(s * 0.047, 1.578, 0.206), (s * 0.075, 1.594, 0.2), (s * 0.104, 1.578, 0.188)], 0.0085, 0x2a2024, seg=6)
    sweep('sourcil', [(s * 0.04, 1.633, 0.2), (s * 0.078, 1.648, 0.195), (s * 0.115, 1.634, 0.18)], 0.0125, HAIR, seg=6)
    sweep('moustache', [(s * 0.004, 1.488, 0.216), (s * 0.045, 1.478, 0.212), (s * 0.088, 1.487, 0.195), (s * 0.112, 1.515, 0.182)], 0.02, HAIR, r1=0.006, seg=8)
    ell('favori', (0.025, 0.065, 0.05), (s * 0.188, 1.575, 0.045), HAIR, seg=10)
ell('nez', (0.034, 0.036, 0.038), (0, 1.53, 0.222), 0xeaa88a, seg=12)
ell('bouche', (0.026, 0.009, 0.01), (0, 1.447, 0.19), 0xa8504a, seg=8)
ell('nuque', (0.21, 0.17, 0.17), (0, 1.6, -0.045), HAIR, seg=20)
# le béret : bandeau, galette qui tombe de côté, queue
torus('bandeau', 0.18, 0.026, (0, 1.68, -0.005), 0x7a2836, rot=(-0.06, 0, 0), seg=26, minor=8)
put(ell('beret', (0.275, 0.075, 0.265), (0, 0, 0), BERET, seg=28), (0.045, 1.745, -0.015), -0.08, 0, -0.14)
put(cyl('queue', 0.011, 0.05, (0, 0, 0), BERET, seg=6), (0.055, 1.83, -0.015), 0, 0, 0.3)
savev('player_top', **OUTK)

NOIR, NACRE = 0x9c2f3c, 0xf6ecd8
def end(name, treble):
    reset()
    s = -1 if treble else 1
    rbox('caisse', (0.12, 0.37, 0.31), (0, 0, 0), NOIR, r=0.035, seg=3)
    rbox('filet', (0.126, 0.02, 0.314), (0, 0.13, 0), BRASS, r=0.006, seg=1)
    rbox('filet', (0.126, 0.02, 0.314), (0, -0.13, 0), BRASS, r=0.006, seg=1)
    if treble:
        rbox('clavier', (0.1, 0.33, 0.04), (-0.005, 0, 0.168), NACRE, r=0.012, seg=2)
        for k in range(8):
            rbox('touche', (0.085, 0.032, 0.022), (-0.005, 0.135 - k * 0.0385, 0.19), WHITE, r=0.008, seg=1)
            if k not in (2, 6, 7):
                rbox('diese', (0.045, 0.018, 0.022), (0.02, 0.116 - k * 0.0385, 0.203), INK, r=0.006, seg=1)
    else:
        for i in range(3):
            for j in range(6):
                ell('basse', (0.0125, 0.0125, 0.011), (-0.032 + i * 0.032, 0.1 - j * 0.04, 0.16), NACRE if (i + j) % 4 else 0xf0b54a, seg=6)
    for k in range(4):
        rbox('grille', (0.012, 0.2, 0.024), (s * 0.06, 0, -0.09 + k * 0.05), BRASS, r=0.005, seg=1)
    savev(name, ao_dist=0.05, ao=0.3)
end('box_bass', False)
end('box_treble', True)

# ---------------------------------------------------------------- la chaise de bistrot cannée et le guéridon (chaise à l'origine, face +z ; table à (0 ; 0,72))
reset()
WOOD, WOOD_D = 0xa8744a, 0x7d5232
for x in (-0.15, 0.15):
    sweep('pied_av', [(x * 1.15, 0, 0.17), (x, 0.44, 0.13)], 0.018, WOOD_D, r1=0.022, seg=7, sub=2)
    sweep('pied_ar', [(x * 1.2, 0, -0.2), (x, 0.44, -0.15), (x * 0.95, 0.7, -0.19), (x * 0.7, 0.9, -0.22)], 0.018, WOOD_D, seg=7, sub=3)
lathe('assise', [(0.001, 0), (0.19, 0), (0.215, 0.015), (0.21, 0.04), (0.17, 0.045), (0.001, 0.04)], (0, 0.43, 0), WOOD, seg=22)
lathe('cannage', [(0.001, 0), (0.16, 0), (0.155, 0.01), (0.001, 0.014)], (0, 0.47, 0), 0xe6c896, seg=22)
band('cercle', 0.185, 0.011, 0.2, WOOD_D, (0, 0, -0.01), seg=20, minor=5)
sweep('arceau', [(-0.105, 0.9, -0.22), (0, 0.96, -0.225), (0.105, 0.9, -0.22)], 0.02, WOOD_D, seg=8, sub=4)
for y in (0.62, 0.76):
    sweep('barre', [(-0.145, y, -0.18), (0, y + 0.01, -0.2), (0.145, y, -0.18)], 0.017, WOOD, seg=7, sub=3)
tz = 0.74
lathe('table_p', [(0.001, 0), (0.19, 0), (0.2, 0.02), (0.08, 0.05), (0.035, 0.1), (0.03, 0.3), (0.045, 0.36), (0.03, 0.42), (0.03, 0.6), (0.08, 0.66), (0.001, 0.66)], (0, 0, tz), IRON, seg=18)
lathe('table_t', [(0.001, 0), (0.29, 0), (0.31, 0.012), (0.31, 0.032), (0.29, 0.042), (0.001, 0.042)], (0, 0.655, tz), 0xf0eae0, seg=28)
torus('table_c', 0.309, 0.014, (0, 0.677, tz), BRASS, seg=28, minor=6)
t = 0.698
lathe('bouteille', [(0.001, 0), (0.05, 0), (0.054, 0.015), (0.054, 0.17), (0.045, 0.21), (0.02, 0.25), (0.018, 0.32), (0.023, 0.325), (0.023, 0.34), (0.001, 0.342)], (-0.1, t, tz - 0.08), 0x3e6a48, seg=14)
cyl('etiquette', 0.0555, 0.08, (-0.1, t + 0.1, tz - 0.08), CREAM, seg=14)
cyl('capsule', 0.024, 0.045, (-0.1, t + 0.335, tz - 0.08), 0xa53848, seg=10)
lathe('verre', [(0.001, 0), (0.032, 0), (0.008, 0.01), (0.006, 0.06), (0.03, 0.085), (0.036, 0.12), (0.032, 0.14), (0.001, 0.135)], (0.06, t, tz - 0.12), 0x8a2438, seg=12)
cyl('planche', 0.12, 0.016, (0.08, t + 0.008, tz + 0.09), WOOD, seg=18, bevel=0.005)
prism('brie', [(0, 0), (0.12, -0.045), (0.12, 0.045)], 0.045, 0xf6e6b0, pos=(0.02, t + 0.04, tz + 0.1), R3=eul(-PI / 2, 0, 0), r=0.01, seg=2)
link('pain', (-0.16, t + 0.03, tz + 0.12), (-0.02, t + 0.03, tz + 0.2), 0.03, 0xd9a066, seg=10, bevel=0.012)
ell('raisin', (0.03, 0.022, 0.03), (0.14, t + 0.035, tz + 0.05), 0x7a4a7a, seg=8)
savev('bistro', **OUTK)

# ---------------------------------------------------------------- le pigeon posé (face +z) et en vol
G, GD, IRI, IRI2 = 0x9aa2b2, 0x6c7488, 0x5f8f8c, 0x8a6a9a
def pigeon_body(fly=False):
    ell('corps', (0.064, 0.058, 0.1), (0, 0.1, -0.005), G, rot=(-0.12 if not fly else 0, 0, 0), seg=16)
    ell('poitrail', (0.056, 0.058, 0.058), (0, 0.108, 0.055), 0xa99ab4, seg=14)
    link('cou', (0, 0.12, 0.07), (0, 0.17, 0.09) if not fly else (0, 0.125, 0.12), 0.04, IRI, r1=0.03, seg=12)
    h = Vector((0, 0.18, 0.096)) if not fly else Vector((0, 0.13, 0.14))
    torus('collier', 0.033, 0.009, h - Vector((0, 0.035, 0.012) if not fly else (0, 0.006, 0.035)), IRI2, rot=(0.3 if not fly else 1.4, 0, 0), seg=12, minor=5)
    ell('tete', (0.034, 0.034, 0.037), h, G, seg=14)
    link('bec', h + Vector((0, -0.004, 0.03)), h + Vector((0, -0.012, 0.062)), 0.011, 0x5a5058, r1=0.004, seg=6)
    ell('cire', (0.01, 0.007, 0.009), h + Vector((0, 0.005, 0.036)), 0xf2ece4, seg=6)
    for s in (-1, 1):
        ell('oeil', (0.005, 0.0085, 0.0085), h + Vector((s * 0.031, 0.006, 0.014)), 0xf08a3c, seg=8)
        ell('pupille', (0.004, 0.0045, 0.0045), h + Vector((s * 0.0345, 0.006, 0.015)), 0x1a161c, seg=6)
    put(rbox('queue', (0.07, 0.014, 0.12), (0, 0, 0), G, r=0.006, seg=1), (0, 0.082 if not fly else 0.1, -0.135), 0.2 if not fly else 0)
    put(rbox('queue_b', (0.074, 0.016, 0.03), (0, 0, 0), GD, r=0.006, seg=1), (0, 0.0725 if not fly else 0.1, -0.182), 0.2 if not fly else 0)
reset()
pigeon_body()
for s in (-1, 1):
    put(ell('aile', (0.02, 0.043, 0.094), (0, 0, 0), 0x8790a4, seg=14), (s * 0.055, 0.108, -0.025), 0.1, s * 0.08)
    for k in range(2):
        put(rbox('bande', (0.012, 0.05, 0.014), (0, 0, 0), GD, r=0.005, seg=1), (s * 0.0705, 0.1, -0.045 - k * 0.03), 0.4)
    link('patte', (s * 0.025, 0.05, 0.015), (s * 0.028, 0.008, 0.02), 0.007, 0xe08a80, seg=5)
    for a in (-0.5, 0, 0.5):
        link('doigt', (s * 0.028, 0.006, 0.02), (s * 0.028 + math.sin(a) * 0.028, 0.004, 0.02 + math.cos(a) * 0.028), 0.0055, 0xe08a80, seg=4)
savev('pigeon', ao_dist=0.03, ao=0.3)
reset()
pigeon_body(True)
savev('bird_body', ao_dist=0.03, ao=0.2)
# l'aile droite (+x), à plat, l'épaule à l'origine : bras, main, rémiges étagées
reset()
N = [(0.0, 0.045), (0.07, 0.062), (0.14, 0.05), (0.2, 0.015), (0.245, -0.035), (0.215, -0.045), (0.18, -0.05), (0.13, -0.065), (0.07, -0.07), (0.0, -0.06)]
prism('aile', [(x, y) for x, y in N[::-1]], 0.013, 0xa7afbf, pos=(0, 0, 0), R3=eul(PI / 2, 0, 0), r=0.005, seg=1)
for x in (0.06, 0.09):
    prism('bande', [(x, -0.055), (x + 0.016, -0.055), (x + 0.03, 0.02), (x + 0.014, 0.02)], 0.0165, GD, R3=eul(PI / 2, 0, 0), r=0.003, seg=1)
prism('bout', [(0.185, -0.052), (0.243, -0.036), (0.21, 0.004)], 0.0165, GD, R3=eul(PI / 2, 0, 0), r=0.003, seg=1)
savev('bird_wing', ao=0.1)

# ---------------------------------------------------------------- le ballon captif : fuseaux bombés, couronne, filet, nacelle d'osier, sacs de lest, fanions
reset()
prof = [(0.001, 1.34), (0.12, 1.33), (0.3, 1.27), (0.46, 1.15), (0.58, 0.97), (0.635, 0.77), (0.62, 0.58), (0.53, 0.38), (0.4, 0.22), (0.27, 0.1), (0.2, 0.03), (0.17, 0.0), (0.15, 0.0), (0.18, 0.05), (0.001, 0.09)]
o = lathe('enveloppe', prof[::-1], (0, 0, 0), 0xee6a62, seg=96)
recolor(o, lambda x, y, z, i: (0xe5605c, 0xfaf0dc)[int((math.atan2(z, x) + PI) / math.tau * 12) % 2] if not 0.7 < y < 0.8 else 0xf0b54a)
warp(o, lambda x, y, z: ((lambda k: (x * k, y, z * k))(1 + 0.045 * abs(math.sin(math.atan2(z, x) * 6)))))
for k in range(12):
    a = k / 12 * math.tau
    ell('grelot', (0.024, 0.03, 0.024), (math.cos(a) * 0.655, 0.685, math.sin(a) * 0.655), 0xf0b54a, seg=8)
ell('couronne', (0.1, 0.03, 0.1), (0, 1.345, 0), 0xf0b54a, seg=16)
torus('gorge', 0.17, 0.02, (0, 0.0, 0), 0xb8842e, seg=24, minor=6)
rbox('nacelle', (0.3, 0.2, 0.3), (0, -0.33, 0), 0xc99a66, r=0.035, seg=3)
for y in (-0.39, -0.34, -0.29):
    rbox('tresse', (0.312, 0.02, 0.312), (0, y, 0), 0xa87848, r=0.01, seg=1)
rbox('rebord', (0.34, 0.04, 0.34), (0, -0.23, 0), 0x8a5e3a, r=0.018, seg=2)
rbox('creux', (0.25, 0.012, 0.25), (0, -0.209, 0), 0x4a362a, r=0.004, seg=1)
for sx in (-1, 1):
    for sz in (-1, 1):
        link('corde', (sx * 0.14, -0.22, sz * 0.14), (sx * 0.115, 0.0, sz * 0.115), 0.01, 0x7a5a40, seg=5)
    ell('lest', (0.035, 0.055, 0.035), (sx * 0.175, -0.31, 0.06), 0xe6d2ac, seg=10)
    ell('lest', (0.035, 0.055, 0.035), (0.06, -0.31, sx * 0.175), 0xe6d2ac, seg=10)
cyl('cable', 0.009, 4.0, (0, -2.4, 0), 0x6a5a56, seg=5)
savev('balloon', ao=0.2)

# ---------------------------------------------------------------- trois cumulus d'une seule peau : ventre plat bleuté, dessus clair, des bourgeons bien ronds
def cloud(name, seed, lumps):
    reset()
    for x, y, z, r in lumps:
        def tone(fx, fy, fz, i, y0=y):
            t = max(0.0, min(1.0, (y0 + fy + 0.16) / 0.5))
            return sum(int(a + (b - a) * t) << k for a, b, k in ((0xc4, 0xf0, 16), (0xca, 0xee, 8), (0xde, 0xf3, 0)))
        recolor(ell('bouffee', (r, r * 0.92, r), (x, y, z), 0xf0eef2, seg=28), tone)
    n = export(os.path.join(OUT, name + '.glb'), blend=0.06)
    print(name, n)
cloud('cloud_a', 1, [(0, 0.12, 0, 0.42), (-0.34, 0.04, 0.05, 0.33), (0.36, 0.03, 0.04, 0.34), (-0.68, -0.05, 0, 0.24), (0.7, -0.06, 0.02, 0.23), (0.14, 0.34, -0.02, 0.32), (-0.2, 0.3, 0.05, 0.26), (0.0, -0.02, 0.26, 0.28), (-0.92, -0.12, 0, 0.13), (0.93, -0.13, 0, 0.13), (0.42, 0.2, 0.12, 0.2)])
cloud('cloud_b', 2, [(-0.2, 0.1, 0, 0.4), (0.25, 0.05, 0.05, 0.35), (-0.55, 0.0, 0.03, 0.3), (0.6, -0.04, 0, 0.26), (-0.3, 0.36, 0, 0.29), (-0.02, 0.28, 0.1, 0.24), (0.86, -0.1, 0.02, 0.17), (-0.85, -0.09, 0, 0.18), (0.4, 0.24, 0.05, 0.22)])
cloud('cloud_c', 3, [(0.1, 0.05, 0, 0.36), (-0.3, 0.02, 0.05, 0.32), (0.48, 0.0, 0.0, 0.3), (0.24, 0.27, 0.03, 0.28), (-0.62, -0.05, 0, 0.23), (0.8, -0.08, 0, 0.18), (-0.12, 0.2, 0.12, 0.22), (-0.86, -0.12, 0, 0.13)])

# ---------------------------------------------------------------- le chat noir roulé en boule, un « smoking » (repère : dessous à y = 0, visage vers +x et un peu +z)
reset()
N, NL, WHT, ROSE = 0x35313d, 0x47424f, 0xf3ede4, 0xe39aa8
ell('dos', (0.185, 0.095, 0.185), (-0.04, 0.09, -0.02), N, seg=28)
ell('hanche', (0.115, 0.1, 0.12), (-0.13, 0.1, 0.04), N, seg=20)
ell('epaule', (0.105, 0.085, 0.1), (0.05, 0.09, -0.08), N, seg=20)
ell('plastron', (0.075, 0.05, 0.07), (0.1, 0.055, 0.09), WHT, seg=16)
yaw = 0.5
fx, fz = math.cos(yaw), math.sin(yaw)
Hc = Vector((0.115, 0.115, 0.065))
def A(a, u, s):
    return Hc + Vector((a * fx - s * fz, u, a * fz + s * fx))
fr = eul(0, -yaw, 0)
def E(name, r, p, c, seg=16):
    return place(ell(name, r, (0, 0, 0), c, seg=seg), p, fr)
E('tete', (0.088, 0.078, 0.1), A(0, 0, 0), N, 26)
E('museau', (0.046, 0.034, 0.052), A(0.062, -0.026, 0), WHT)
E('liste', (0.024, 0.036, 0.016), A(0.073, 0.014, 0), WHT)
for s in (-1, 1):
    E('babine', (0.026, 0.022, 0.026), A(0.092, -0.03, s * 0.02), WHT)
E('nez', (0.01, 0.009, 0.0135), A(0.116, -0.012, 0), ROSE, 10)
tail = [(math.cos(math.radians(d)) * (0.215 - i * 0.004) - 0.01, 0.046 - i * 0.001, math.sin(math.radians(d)) * (0.215 - i * 0.004)) for i, d in enumerate((195, 165, 135, 105, 78, 55))]
sweep('queue', tail, 0.037, N, r1=0.033, seg=12, sub=4)
ell('bout', (0.035, 0.033, 0.035), tail[-1], WHT, seg=14)
for z0, x0 in ((0.12, 0.15), (0.165, 0.1)):
    link('patte', (x0 - 0.1, 0.035, z0 - 0.02), (x0, 0.03, z0 + 0.015), 0.034, N, r1=0.031, seg=12)
    ell('chaussette', (0.037, 0.029, 0.033), (x0 + 0.012, 0.03, z0 + 0.018), WHT, seg=14)
for s in (-1, 1):
    b, t = A(-0.012, 0.045, s * 0.056), A(-0.022, 0.125, s * 0.077)
    link('oreille', b, t, 0.042, N, r1=0.008, seg=12)
    b2, t2 = A(0.008, 0.05, s * 0.056), A(-0.008, 0.11, s * 0.073)
    link('oreille_i', b2, t2, 0.026, ROSE, r1=0.005, seg=10)
    pts = [A(0.066 - 0.012 * abs(k), 0.02 - 0.012 * (1 - k * k), s * (0.049 + k * 0.024)) for k in (-1, 0, 1)]
    sweep('oeil', [p + Vector((0.013 * fx, 0.0, 0.013 * fz)) for p in pts], 0.0055, 0xd8c9b8, seg=6)
    for k in range(2):
        link('vibrisse', A(0.088, -0.028 + k * 0.012, s * 0.036), A(0.092, -0.03 + k * 0.026, s * 0.115), 0.0022, 0xf6f2ea, seg=4)
put(torus('collier', 0.062, 0.011, (0, 0, 0), TERRA, seg=20, minor=6), A(-0.075, -0.035, 0), 0.3, -yaw, 1.25)
savev('cat', ao=0.25, ao_dist=0.05, vary=0.05)
