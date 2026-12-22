"""Les petites scènes des grosses bulles du dehors (out/Big.tsx) : un canard de bain, un monstera en pot, un pot de bougie, trois serviettes
roulées, un savon sur sa coupelle sous la mousse, une étoile de mer. Six modèles en couleurs de sommets (pas de texture : ils prennent le
matériau des bulles, `O.thing`, et le fondu du dehors). Mêmes cotes que les géométries du code qu'ils remplacent (l'échelle et le décalage
de chaque bulle sont dans THINGS de Big.tsx)."""
import math, os
from _lib import *


def out(name):
    n = export(os.path.join(OUT, name + '.glb'))
    print(name, n, 'faces')


# ---- le canard de bain, tourné vers +x, sur trois flocons de mousse (haut ~0,23)
Y, Y2, OR = 0xf8d24c, 0xf1c23c, 0xf49a3c
reset()
ell('corps', (0.1, 0.072, 0.082), (0, 0.07, 0), Y, seg=24)
ell('poitrine', (0.06, 0.05, 0.065), (0.05, 0.08, 0), Y, seg=18)
link('queue', (-0.07, 0.09, 0), (-0.125, 0.125, 0), 0.036, Y, r1=0.02, seg=14)
ball('queue_b', 0.02, (-0.125, 0.125, 0), Y, seg=10)
ell('tete', (0.058, 0.055, 0.052), (0.068, 0.172, 0), Y, seg=22)
ell('bec', (0.038, 0.016, 0.033), (0.123, 0.162, 0), OR, seg=16)
ell('bec_b', (0.03, 0.01, 0.028), (0.118, 0.148, 0), 0xe8882c, seg=12)
ell('houppe', (0.02, 0.02, 0.012), (0.05, 0.228, 0), Y, rot=(0, 0, 0.6), seg=10)
for s in (-1, 1):
    ell('aile', (0.055, 0.038, 0.026), (-0.005, 0.088, s * 0.07), Y2, rot=(0, 0, -0.25), seg=16)
    ball('oeil', 0.0125, (0.1, 0.19, s * 0.035), 0x2b2233, seg=10)
    ball('reflet', 0.004, (0.108, 0.196, s * 0.04), 0xffffff, seg=6)
    ell('joue', (0.014, 0.012, 0.006), (0.09, 0.165, s * 0.046), 0xf6a89a, seg=8)
for (x, y, z, r, c) in ((-0.02, -0.006, 0.03, 0.065, 0xfff4ee), (0.07, -0.011, -0.04, 0.055, 0xf7bdcb), (0.0, -0.008, -0.06, 0.05, 0xffffff), (-0.09, -0.01, -0.02, 0.04, 0xfff4ee)):
    ell('mousse', (r, r * 0.8, r), (x, y, z), c, seg=14)
out('bub_duck')

# ---- un monstera en pot rose (pot de 0,3, feuilles jusqu'à ~0,75)
reset()
lathe_p('pot', [(0.001, 0), (0.11, 0), (0.15, 0.18), (0.166, 0.19), (0.166, 0.215), (0.145, 0.21), (0.001, 0.2)], (0, 0, 0), 0xf2bcc6, seg=24)
torus('bord', 0.158, 0.012, (0, 0.2, 0), 0xf7ccd3, seg=24, minor=6)
cyl('terre', 0.145, 0.012, (0, 0.206, 0), 0x5a4639, seg=18)
for i in range(7):
    a = i / 7 * math.tau
    lean, hh = 0.3 + (i % 3) * 0.12, 0.4 + (i % 4) * 0.1
    o = Vector((math.cos(a), 0, -math.sin(a)))
    b = Vector((0, 0.215, 0))
    tip = b + o * math.sin(lean) * hh + Vector((0, math.cos(lean) * hh, 0))
    link('tige', tuple(b), tuple(tip), 0.012, 0x3f8a5a, r1=0.008, seg=6)
    d = o * math.sin(1.0) + Vector((0, math.cos(1.0), 0))
    monstera_leaf(tuple(tip), tuple(d), 0.3, 0.3, (0x6fbf7e, 0x58a96e, 0x84cf8f, 0x4f9d68)[i % 4], 0x9fdcaa, th=0.012)
out('bub_monstera')

# ---- un pot de bougie bleu givré, étiquette crème, cire, mèche (0,6 de large, la flamme reste dans le TSX à 0,74)
reset()
lathe_p('pot', [(0.001, 0), (0.28, 0), (0.3, 0.03), (0.3, 0.5), (0.27, 0.5), (0.27, 0.06), (0.001, 0.06)], (0, 0, 0), 0x9ccbe0, seg=36)
torus('levre', 0.29, 0.022, (0, 0.5, 0), 0xb3d9ea, seg=36, minor=8)
lathe_p('etiquette', [(0.302, 0.12), (0.31, 0.13), (0.31, 0.32), (0.302, 0.33)], (0, 0, 0), 0xfff1de, seg=36)
for k in range(3):
    a = 0.6 + k * 0.25
    ell('fleur', (0.004, 0.03, 0.03), (math.cos(a) * 0.31, 0.225, -math.sin(a) * 0.31), 0xf2b6c2, rot=(0, a, 0), seg=10)
cyl('cire', 0.27, 0.03, (0, 0.47, 0), 0xfff6e8, seg=30)
ell('coulure', (0.06, 0.018, 0.045), (0.12, 0.49, 0.08), 0xfff6e8, seg=12)
ell('creux', (0.08, 0.012, 0.08), (0, 0.49, 0), 0xf6ead6, seg=16)
link('meche', (0, 0.48, 0), (0.005, 0.56, 0), 0.012, 0x3b2c2c, seg=6)
out('bub_candle')

# ---- trois serviettes roulées en pyramide (rose, crème, sauge), leurs spirales et un liseré
reset()
R, L = 0.27, 0.86
roll((-0.3, -0.2, 0), R, L, 0xf2b6c2, 0xe49aab, band=0xfff0e0)
roll((0.3, -0.2, 0), R, L, 0xfff0e0, 0xe3d2bd, band=0xf2b6c2)
roll((0, 0.27, 0), R, L, 0xbcd9c0, 0x9cc2a2, band=0xfff0e0)
out('bub_towels')

# ---- un savon rose gravé, sur sa coupelle turquoise, sous des bulles de mousse
reset()
lathe_p('coupelle', [(0.001, 0), (0.42, 0), (0.5, 0.03), (0.56, 0.08), (0.54, 0.095), (0.47, 0.07), (0.001, 0.065)], (0, 0, 0), 0x9edbe0, seg=36)
o = place(lathe_p('coupelle_o', [(0.001, 0), (0.001, 0.001)], (0, 0, 0), 0x9edbe0, seg=4), (0, 0, 0))
rbox('savon', (0.8, 0.27, 0.5), (0, 0.2, 0), 0xf4b3c6, r=0.1, seg=6)
ell('gravure', (0.27, 0.02, 0.15), (0, 0.335, 0), 0xf9cfdb, seg=20)
for (x, y, z, r, c) in ((-0.1, 0.4, 0.04, 0.19, 0xffffff), (0.08, 0.5, -0.02, 0.15, 0xfff4ee), (0.17, 0.4, 0.07, 0.11, 0xf7bdcb), (-0.2, 0.52, -0.04, 0.1, 0xfff4ee), (-0.02, 0.62, 0.03, 0.075, 0xffffff), (0.3, 0.52, 0.12, 0.06, 0xffffff)):
    ell('bulle', (r, r, r), (x, y, z), c, seg=18)
out('bub_soap')

# ---- une étoile de mer corail à gros bras ronds, pustules claires, cœur (regarde +z, centrée)
reset()
ell('coeur', (0.25, 0.25, 0.12), (0, 0, 0), 0xf08a6a, seg=24)
for k in range(5):
    th = math.pi / 2 + k * 0.4 * math.pi
    d = (math.cos(th), math.sin(th), 0)
    place(ell('bras', (0.165, 0.29, 0.11), (0, 0, 0), 0xf08a6a, seg=24), (math.cos(th) * 0.29, math.sin(th) * 0.29, 0), frame_of(d, (0, 0, 1)))
    for j in range(5):
        dd = 0.13 + j * 0.09
        w = 0.042 - j * 0.004
        ball('pustule', w, (math.cos(th) * dd, math.sin(th) * dd, (0.118, 0.114, 0.108, 0.094, 0.068)[j]), 0xffcfb0 if j % 2 else 0xffb897, seg=10, sy=0.8)
ell('centre', (0.08, 0.08, 0.05), (0, 0, 0.105), 0xffe0c8, seg=14)
out('bub_starfish')
