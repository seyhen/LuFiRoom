"""Le diffuseur d'huiles (repère de Diffuser.tsx, avant son échelle de 1,45 : le pied) : un pot de céramique lilas à godrons, son socle de
bois à trois patins, un couvercle nuage menthe à buse, un visage qui dort, et le flacon d'huile à côté. L'anneau de lumière et la brume
restent dans le TSX. Couleurs de sommets, posé avec B.vinyl."""
from _lib import *

reset()
L, LD = LILAC, 0xa996e4
lathe('socle', [(0.001, 0), (0.098, 0), (0.112, 0.008), (0.110, 0.022), (0.09, 0.030), (0.001, 0.030)], (0, 0, 0), 0xf0cfa6, seg=36)
P = [(0.070, 0.026), (0.100, 0.045), (0.124, 0.080), (0.130, 0.112), (0.122, 0.150), (0.102, 0.180), (0.080, 0.198)]


def pot(u, v):
    f = v * (len(P) - 1)
    k = min(int(f), len(P) - 2)
    f -= k
    r, y = P[k][0] * (1 - f) + P[k + 1][0] * f, P[k][1] * (1 - f) + P[k + 1][1] * f
    r *= 1 + 0.035 * abs(math.cos(u * math.tau * 7)) * math.sin(v * PI)
    a = -u * math.tau
    return (r * math.cos(a), y, r * math.sin(a))


sheet('pot', pot, 70, 12, colorfn=lambda u, v: mix(LD, mix(L, 0xe6dcfa, max(0, v - 0.5)), 0.35 + v * 0.8 + 0.3 * abs(math.cos(u * math.tau * 7))), close_u=True)
torus('col', 0.083, 0.012, (0, 0.200, 0), BUTTER, seg=36, minor=8)
lathe('couvercle', [(0.090, 0.200), (0.096, 0.212), (0.086, 0.226), (0.001, 0.230)], (0, 0, 0), 0x9fe0d0, seg=36)
for x, z, r in ((0, 0, 0.056), (0.05, 0.022, 0.036), (-0.046, 0.026, 0.036), (0.012, -0.05, 0.036), (0.012, 0.055, 0.034), (-0.045, -0.026, 0.032), (0.052, -0.026, 0.030)):
    ell('nuage', (r, r * 0.80, r), (x, 0.228 + r * 0.2, z), 0xbdece0, seg=16)
cyl('buse', 0.017, 0.022, (0, 0.283, 0), PLUM, r_top=0.013, seg=16, bevel=0.003)
g = Grp((0, 0, 0), PI / 4)
for s in (-1, 1):
    tube('oeil', [g.p((s * 0.036 + 0.014 * math.cos(t), 0.122 + 0.011 * math.sin(t), 0.1300)) for t in [PI + PI * i / 6 for i in range(7)]], 0.0040, PLUM, seg=5)
    ell('joue', (0.014, 0.009, 0.006), g.p((s * 0.063, 0.100, 0.1145)), 0xf08fae, rot=g.r((0, s * 0.5, 0)), seg=8)
finish_v('diffuser', ao=0.2, ao_dist=0.05)
