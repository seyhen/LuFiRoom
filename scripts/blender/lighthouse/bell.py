"""La cloche de bord et sa potence. Deux modèles : `bellbracket` (fixe : la platine de fer à quatre rivets, le bras, une console en
volute qui le soutient) et `bell` (ce qui se balance : l'étrier de fer, la couronne de laiton, la cloche épaisse à deux filets et à
lèvre roulée, creuse dessous, la longe tressée qui pend sous la lèvre, sa pomme de touline et sa houppe). Le battant reste dans
Bell.tsx. Repères : `bellbracket` dans le groupe de la cloche (BELL), `bell` dans le groupe qui se balance (pivot à l'origine)."""
from _lib import *
reset()
rbox('platine', (0.16, 0.34, 0.045), (0, 0.04, -0.25), IRON, r=0.018, seg=3, kind='metal')
for dx in (-0.05, 0.05):
    for dy in (-0.08, 0.16):
        ell('rivet', (0.016, 0.016, 0.012), (dx, 0.04 + dy, -0.226), IRON_L, seg=8, kind='metal')
rbox('bras', (0.06, 0.055, 0.44), (0, 0.2, -0.04), IRON, r=0.02, seg=3, kind='metal')
ell('bout', (0.04, 0.04, 0.04), (0, 0.2, 0.18), IRON, seg=10, kind='metal')
# la console : un fer rond qui part du bas de la platine, monte sous le bras et s'enroule en volute
pts = [(0, -0.08, -0.23), (0, -0.02, -0.15), (0, 0.08, -0.06), (0, 0.15, 0.02)]
tube('console', pts, 0.016, IRON, seg=8, kind='metal')
sp = [(0, 0.06 + 0.05 * math.cos(t) * (1 - t / 9), -0.12 + 0.05 * math.sin(t) * (1 - t / 9)) for t in [k * 0.5 for k in range(13)]]
tube('volute', sp, 0.012, IRON, seg=6, kind='metal')
save('bellbracket', bake=128, normal=0.4, pattern=0.25, bake_ao=0.4)

reset()
# l'étrier et la couronne
cyl('axe', 0.014, 0.12, (0, -0.04, 0), IRON, seg=8, kind='metal')
lathe('couronne', [(0.0001, -0.07), (0.05, -0.07), (0.058, -0.09), (0.05, -0.13), (0.04, -0.145), (0.0001, -0.145)], (0, 0, 0), BRASS_D, seg=20, kind='metal')
torus('anse', 0.035, 0.012, (0, -0.06, 0), BRASS_D, rot=(PI2, 0, 0), seg=14, minor=6, kind='metal')
# la cloche : profil extérieur du haut vers la lèvre, puis l'intérieur qui remonte (elle est creuse)
B0 = -0.64
OUT = [(0.0, 0.0), (0.05, 0.02), (0.1, 0.07), (0.13, 0.15), (0.15, 0.25), (0.18, 0.34), (0.23, 0.41), (0.27, 0.45), (0.285, 0.475), (0.275, 0.49)]
INN = [(0.25, 0.485), (0.235, 0.45), (0.2, 0.4), (0.16, 0.33), (0.13, 0.24), (0.11, 0.15), (0.08, 0.09), (0.0001, 0.06)]
prof = [(max(r, 0.0001), B0 + 0.5 - y) for r, y in OUT + INN]
prof = list(reversed(prof))
lathe('cloche', prof, (0, 0, 0), BRASS, seg=40, kind='metal')
for y, r in ((0.2, 0.142), (0.39, 0.222)):
    torus('filet', r, 0.008, (0, B0 + 0.5 - y, 0), BRASS_D, seg=40, minor=6, kind='metal')
# la longe : une tresse qui pend sous la lèvre, une pomme de touline, une houppe
tube('longe', [(0, B0 + 0.08, 0), (0.004, B0 - 0.2, 0.004), (0, B0 - 0.42, 0)], 0.013, ROPE, seg=8, kind='knit')
for k in range(6):
    torus('tresse', 0.014, 0.004, (0, B0 - 0.05 - k * 0.06, 0), ROPE_D, rot=(0.3, 0, 0), seg=10, minor=4, kind='knit')
ell('pomme', (0.042, 0.048, 0.042), (0, B0 - 0.46, 0), ROPE_D, seg=12, kind='knit')
torus('pomme_t', 0.04, 0.008, (0, B0 - 0.46, 0), ROPE, seg=14, minor=5, kind='knit')
lathe('houppe', [(0.0001, B0 - 0.6), (0.03, B0 - 0.59), (0.04, B0 - 0.55), (0.022, B0 - 0.5), (0.0001, B0 - 0.49)], (0, 0, 0), RED, seg=12, kind='fabric')
save('bell', bake=256, normal=0.4, pattern=0.25, bake_ao=0.35)
