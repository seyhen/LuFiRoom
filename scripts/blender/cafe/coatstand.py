"""Le portemanteau de noyer du café : un moyeu évasé sur quatre pieds croisés (bouts de laiton), un fût tourné à bagues de laiton, une
tête à quatre crochets à boule, un chapeau de pommeau. L'écharpe, la casquette et le duffle-coat (DripCoat.tsx) restent à part.
Repère : le pied du fût à l'origine."""
from deco import *

WALNUT, WALNUT_D, BRASS = 0x7a4228, 0x55291a, 0xe0a93c
TAU = math.tau
reset()
for i in range(4):
    rbox('pied', (0.4, 0.07, 0.1), (0, 0.04, 0), WALNUT, r=0.032, rot=(0, i / 4 * math.pi, 0), seg=4)
    for s in (-1, 1):
        a = i / 4 * math.pi
        ell('sabot', (0.045, 0.045, 0.045), (math.cos(a) * s * 0.2, 0.04, -math.sin(a) * s * 0.2), BRASS, seg=8)
lathe('moyeu', [(0.0001, 0.0), (0.13, 0.0), (0.14, 0.04), (0.11, 0.09), (0.07, 0.15), (0.058, 0.22), (0.0001, 0.22)], (0, 0, 0), WALNUT_D, seg=20)
lathe('fut', [(0.0001, 0.05), (0.06, 0.05), (0.055, 0.2), (0.048, 0.5), (0.062, 0.56), (0.048, 0.62), (0.044, 1.0), (0.04, 1.5), (0.04, 1.74), (0.068, 1.8),
              (0.075, 1.86), (0.068, 1.93), (0.044, 1.98), (0.04, 2.0), (0.0001, 2.0)], (0, 0, 0), WALNUT, seg=16)
for y, R in ((0.34, 0.056), (1.5, 0.046), (1.74, 0.05)):
    torus('bague', R, 0.014, (0, y, 0), BRASS, seg=20, minor=6)
torus('collier', 0.075, 0.012, (0, 1.805, 0), BRASS, seg=20, minor=6)
ell('pommeau', (0.07, 0.075, 0.07), (0, 2.04, 0), WALNUT, seg=12)
for i in range(4):
    a = i / 4 * TAU + 0.4
    d = (math.sin(0.9 * math.cos(a)), math.cos(0.9 * math.cos(a)) * math.cos(0.9 * math.sin(a)), math.cos(0.9 * math.cos(a)) * math.sin(0.9 * math.sin(a)))
    c = (math.cos(a) * 0.07, 1.88, math.sin(a) * 0.07)
    p0 = tuple(c[k] - 0.1 * d[k] for k in range(3))
    p1 = tuple(c[k] + 0.0 * d[k] for k in range(3))
    p2 = tuple(c[k] + 0.1 * d[k] for k in range(3))
    tube('crochet', [p0, p1, p2], 0.024, BRASS, seg=10, r_end=0.024, steps=2)
    ell('boule', (0.036, 0.036, 0.036), tuple(p2[k] + 0.006 * d[k] for k in range(3)), BRASS, seg=8)
kinds(pied='wood', moyeu='wood', fut='wood', pommeau='wood', sabot='metal', bague='metal', collier='metal', crochet='metal', boule='metal')
print(save('coatstand', bake=128))
