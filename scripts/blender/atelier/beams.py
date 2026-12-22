"""La charpente de vieux chêne : une sablière au-dessus de chaque mur, trois entraits et leurs jambettes courbes, chevilles, ferrures, nœuds et
fentes du bois, une poutre d'angle. Repère : la pièce (mêmes places que Rafters.tsx)."""
from _lib import *

reset()
rnd = random.Random(2)
C, CD, CL = 0x9a6a42, 0x6e4a2e, 0xb58556
rbox('sab_g', (0.24, 0.24, 6.5), (-2.885, 4.2, -0.07), C, r=0.05, seg=4)
rbox('sab_f', (6.5, 0.236, 0.236), (-0.07, 4.2, -2.885), C, r=0.05, seg=4)
# des fentes et des nœuds sur les faces visibles
for i in range(16):
    z = -2.6 + i * 0.36 + rnd.uniform(-0.1, 0.1)
    y = 4.2 + rnd.uniform(-0.06, 0.06)
    ell('fente', (0.004, 0.007, rnd.uniform(0.08, 0.2)), (-2.764, y, z), CD, seg=8)
    ell('fente', (rnd.uniform(0.08, 0.2), 0.007, 0.004), (z + 0.1, y, -2.766), CD, seg=8)
for z in (-1.0, 1.5, 2.75):
    for r, c in ((0.045, CD), (0.03, CL), (0.014, CD)):
        ell('noeud', (0.006 + (0.05 - r) * 0.08, r * 0.7, r), (-2.764, 4.21, z), c, seg=12)
for x in (-1.9, 0.35, 2.2):
    for r, c in ((0.045, CD), (0.03, CL), (0.014, CD)):
        ell('noeud', (r, r * 0.7, 0.006 + (0.05 - r) * 0.08), (x, 4.19, -2.766), c, seg=12)
for z in (-1.6, 0.4, 2.4):
    rbox('entrait', (0.7, 0.2, 0.18), (-2.69, 4.05, z), C, r=0.045, seg=4)
    rbox('entrait_b', (0.03, 0.15, 0.13), (-2.338, 4.05, z), CL, r=0.012, seg=3)
    for r, c in ((0.045, CD), (0.036, CL), (0.022, CD), (0.014, CL)):
        torus('cerne', r, 0.0035, (-2.322, 4.05, z), CD, rot=(0, 0, PI / 2), seg=16, minor=5) if c == CD else None
    # la jambette courbe
    pts = [(-2.95, 3.5, z), (-2.86, 3.72, z), (-2.7, 3.88, z), (-2.48, 3.96, z)]
    sweep('jambette', pts, 0.066, C, r1=0.06, seg=10, sub=5)
    for x, y in ((-2.56, 4.05), (-2.9, 4.03)):
        put(cyl('cheville', 0.02, 0.2, (0, 0, 0), CL, seg=10, bevel=0.005), (x, y, z), PI / 2, 0, 0)
    # la ferrure : un étrier de fer et ses boulons
    rbox('etrier', (0.055, 0.216, 0.196), (-2.775 + 0.05, 4.05, z), STEEL, r=0.012, seg=2)
    for s in (-1, 1):
        ell('boulon', (0.016, 0.016, 0.012), (-2.725, 4.05 + s * 0.05, z + 0.098), 0x5a5b64, seg=8)
rbox('coin', (0.3, 0.3, 0.3), (-2.88, 4.2, -2.88), CD, r=0.06, seg=4)
for s in (-1, 1):
    ell('clou_c', (0.012, 0.022, 0.022), (-2.728, 4.2 + s * 0.07, -2.86), 0x5a5b64, seg=8)
    ell('clou_c', (0.022, 0.022, 0.012), (-2.86, 4.2 + s * 0.07, -2.728), 0x5a5b64, seg=8)
savev('beams', maxlen=0.5, cap=7500, vary=0.12, ao_dist=0.25)
