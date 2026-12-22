"""Le pothos suspendu (repère monde du crochet : la potence sort du mur en +x) : la potence de bois tournée, un porte-pot de macramé à perles, le
pot crème à liseré turquoise, et les lianes panachées qui retombent. Couleurs de sommets."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _kit import *

ROPE, ROPE_D, WOOD, CREAM, TURQ = 0xe6d5b0, 0xc4a878, 0xb98a5e, 0xfbf4e6, 0x3fb8b0
G0, G1, VAR = 0x3f9a6a, 0x7cc78a, 0xe6eeb0
reset()
CX = 0.32
rbox('platine', (0.03, 0.2, 0.08), (-0.025, -0.04, 0), WOOD, r=0.012, seg=3)
bar('bras', (-0.02, 0.02, 0), (CX + 0.05, 0.02, 0), 0.018, WOOD, seg=10)
tube('console', [(-0.015, -0.1, 0), (0.08, -0.06, 0), (0.17, 0.012, 0)], 0.013, WOOD, seg=8, steps=4)
ell('boule', (0.026, 0.026, 0.026), (CX + 0.06, 0.02, 0), WOOD, seg=14)
torus('anneau', 0.026, 0.008, (CX, -0.025, 0), 0xe6b95a, rot=(PI2, 0, 0), seg=18, minor=7)
Y = -0.62
lathe('pot', [(0.001, -0.1), (0.07, -0.1), (0.1, -0.085), (0.128, -0.04), (0.136, 0.01), (0.128, 0.055), (0.134, 0.075), (0.128, 0.088), (0.116, 0.078), (0.114, 0.05), (0.001, 0.05)], (CX, Y, 0), CREAM, seg=32)
torus('lisere', 0.1375, 0.009, (CX, Y - 0.005, 0), TURQ, seg=32, minor=7)
for k in range(10):
    a = math.tau * k / 10
    ell('pastille', (0.013, 0.013, 0.013), (CX + math.cos(a) * 0.126, Y + 0.036, math.sin(a) * 0.126), 0xf08a76, seg=8)
for k in range(4):
    a = math.tau * k / 4 + 0.4
    c, s = math.cos(a), math.sin(a)
    rope('corde', [(CX, -0.05, 0), (CX + c * 0.05, -0.2, s * 0.05), (CX + c * 0.142, Y + 0.09, s * 0.142), (CX + c * 0.148, Y, s * 0.148), (CX + c * 0.09, Y - 0.1, s * 0.09), (CX, Y - 0.14, 0)], 0.0085, ROPE, ROPE_D, pitch=0.035)
    ell('perle', (0.02, 0.018, 0.02), (CX + c * 0.057, -0.22, s * 0.057), [0xf08a76, TURQ][k % 2], seg=12)
tassel('gland', (CX, Y - 0.12, 0), 0.2, 0.036, ROPE, 0xf08a76)
R = rnd(8)


def heart(V, F, C, p, d, s, var):
    """Une feuille en coeur, épaisse, qui pend vers `d` ; une moitié parfois panachée de crème."""
    d = Vector(d).normalized()
    out = Vector((p[0] - CX, 0.02, p[2]))
    out = (out - d * out.dot(d)).normalized() if out.length > 0.01 else Vector((1, 0, 0))
    side = d.cross(out).normalized()
    st = len(V)
    prof = [(-0.12, 0.2), (0.0, 0.42), (0.18, 0.5), (0.42, 0.42), (0.7, 0.24), (1.0, 0.03)]
    P = Vector(p)
    for t, w in prof:
        c = P + d * (t * s) + out * (0.16 * math.sin(math.pi * max(0, t)) * s)
        for u, h in ((-1, -0.03), (-0.5, 0.03), (0, 0.0), (0.5, 0.03), (1, -0.03), (0, -0.09)):
            V.append(tuple(c + side * (u * w * s) + out * (h * s)))
            col = mix(G0, G1, 0.35 + 0.4 * t)
            if (u < 0) == var[1] and u != 0 and var[0]:
                col = mix(col, VAR, 0.75)
            C.append(col)
    for i in range(len(prof) - 1):
        for j in range(6):
            a, b = st + i * 6 + j, st + i * 6 + (j + 1) % 6
            F.append((a, b, b + 6, a + 6))
    F.append(tuple(st + j for j in range(5, -1, -1)))
    F.append(tuple(st + (len(prof) - 1) * 6 + j for j in range(6)))


V, F, C = [], [], []
for k, (a, L) in enumerate(((0.3, 0.72), (1.2, 0.5), (2.2, 0.62), (-0.7, 0.86), (3.4, 0.42), (-1.7, 0.6), (4.0, 0.7))):
    c, s = math.cos(a), math.sin(a)
    pts = [(CX + c * 0.06, Y + 0.06, s * 0.06), (CX + c * 0.15, Y + 0.115, s * 0.15), (CX + c * 0.19, Y + 0.02, s * 0.19)]
    n = int(L / 0.09)
    for i in range(1, n + 1):
        pts.append((CX + c * (0.19 + 0.012 * math.sin(i * 1.4 + k)), Y + 0.02 - i * 0.085, s * 0.19 + 0.022 * math.sin(i * 1.1 + k * 2)))
    tube('liane', pts, 0.0065, 0x6aa860, seg=5, steps=2)
    for i in range(1, len(pts)):
        q = pts[i]
        side = (1 if i % 2 else -1)
        size = (0.098 - 0.0035 * i) * (0.9 + 0.2 * R.random())
        d = (-s * side * 0.8 + c * 0.3, -0.75, c * side * 0.8 + s * 0.3)
        heart(V, F, C, q, d, size, (R.random() < 0.5, R.random() < 0.5))
for k in range(9):  # la touffe du dessus
    a = k * 0.72
    heart(V, F, C, (CX + math.cos(a) * 0.055, Y + 0.09 + 0.02 * (k % 3), math.sin(a) * 0.055), (math.cos(a), 0.28, math.sin(a)), 0.1, (k % 2 == 0, k % 4 < 2))
raw('feuilles', V, F, C)
vc('pothos', ao=0.3, ao_dist=0.1, edge=0.1, decimate=0.8)
