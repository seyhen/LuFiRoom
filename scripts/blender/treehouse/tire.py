"""La balançoire-pneu (repère du point d'attache, d'après out/Surroundings.tsx `TireSwing`) : la corde, son nœud coulant sur le pneu,
le pneu bombé aux sculptures en relief, un coussin de laine dedans."""
from _lib import *
reset()
rod('corde', (0, 0.05, 0), (0, -1.5, 0), 0.016, ROPE, seg=7, kind='knit')
for k in range(3):
    torus('noeud', 0.03, 0.014, (0, -0.02 - k * 0.025, 0), ROPE, seg=12, minor=5, kind='knit')
ell('noeud_bas', (0.04, 0.06, 0.04), (0, -1.5, 0), ROPE, seg=10, kind='knit')
g = Grp((0, -1.72, 0), rx=-0.1)
torus('pneu', 0.28, 0.105, g.p((0, 0, 0)), 0x3a3634, rot=g.r(), seg=36, minor=14, kind='leather')
for k in range(24):
    a = k / 24 * math.tau
    rbox('sculpture', (0.04, 0.15, 0.03), g.p((math.cos(a) * 0.375, 0, math.sin(a) * 0.375)), 0x2e2a28, r=0.012, seg=2, rot=g.r((0, -a, 0)), kind='leather')
for a in (0.5, 2.6, 4.7):
    rod('patte', (0, -1.5, 0), g.p((math.cos(a) * 0.28, 0.1, math.sin(a) * 0.28)), 0.011, ROPE, seg=6, kind='knit')
    ell('patte_noeud', (0.03, 0.035, 0.03), g.p((math.cos(a) * 0.28, 0.105, math.sin(a) * 0.28)), ROPE, seg=8)
ell('coussin', (0.17, 0.05, 0.17), g.p((0, -0.03, 0)), MUSTARD, rot=g.r(), seg=16, kind='knit')
finish('tire', 128)
