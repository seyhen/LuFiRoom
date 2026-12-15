"""La fougère de la cabane dans son pot de terre cuite (repère de Props.tsx `FernPot` : le pied de la soucoupe à l'origine).
Soucoupe, pot galbé à lèvre roulée et liseré moutarde, terre, mousse, galets ; onze frondes arquées, découpées en lobes (pennes), nervure claire."""
from _lib import *
reset()

lathe('soucoupe', [(0.001, 0), (0.19, 0), (0.235, 0.008), (0.27, 0.026), (0.262, 0.032), (0.22, 0.02), (0.001, 0.016)], (0, 0, 0), POT, seg=40, bevel=0.004)
lathe('pot', [(0.001, 0), (0.15, 0), (0.165, 0.012), (0.19, 0.08), (0.2, 0.15), (0.185, 0.225), (0.2, 0.245), (0.238, 0.262), (0.244, 0.285), (0.232, 0.302), (0.21, 0.296), (0.2, 0.27), (0.001, 0.27)], (0, 0.026, 0), POT, seg=40)
torus('pot_lisere', 0.19, 0.009, (0, 0.248, 0), MUSTARD, seg=40, minor=8)
torus('pot_lisere2', 0.2, 0.006, (0, 0.2, 0), 0xe8a070, seg=40, minor=6)
cyl('terre', 0.205, 0.022, (0, 0.3, 0), SOIL, seg=32, kind='stone')
for x, z, sx, sz in ((0.07, 0.06, 0.1, 0.08), (-0.1, -0.04, 0.07, 0.06), (0.0, -0.12, 0.06, 0.05)):
    ell('mousse', (sx, 0.03, sz), (x, 0.312, z), MOSS, seg=14, kind='knit')
for x, z, r in ((0.13, -0.1, 0.4), (-0.15, 0.1, 1.0), (0.06, 0.15, 2.0)):
    ell('galet', (0.03, 0.018, 0.024), (x, 0.318, z), 0xc9c3b2, rot=(0, r, 0), seg=10)


def frond(L, lobes, w0, color, light):
    """Contour d'une fronde (x en travers, y le long) : ovale allongé dont chaque bord est découpé en `lobes` pennes arrondies."""
    pts = []
    n = lobes * 6
    for side in (1, -1):
        rng_i = range(0, n + 1) if side == 1 else range(n, -1, -1)
        for i in rng_i:
            t = i / n
            env = math.sin(math.pi * min(1, t ** 0.75)) * (1 - 0.35 * t)
            lobe = 0.3 + 0.7 * abs(math.cos(math.pi * lobes * t)) ** 0.7
            w = max(0.0035, w0 * env * lobe)
            pts.append((side * w, t * L))
    # dédoublonne les bouts (base et pointe) pour que le contour reste un anneau simple
    out = []
    for p in pts:
        if not out or abs(out[-1][0] - p[0]) + abs(out[-1][1] - p[1]) > 1e-4:
            out.append(p)
    if abs(out[0][0] - out[-1][0]) + abs(out[0][1] - out[-1][1]) < 1e-4:
        out.pop()
    return out


R = rng(11)
N = 11
for k in range(N):
    phi = k / N * math.tau + 0.2 * R()
    th = 0.55 + 0.55 * R()          # inclinaison depuis la verticale
    L = 0.5 + 0.2 * R()
    d = (math.sin(th) * math.cos(phi), math.cos(th), math.sin(th) * math.sin(phi))
    base = (0.05 * math.cos(phi), 0.31, 0.05 * math.sin(phi))
    col = (FERN, 0x4f8040, 0x6fa14f)[k % 3]
    pts = frond(L, 8, 0.09, col, FERN_L)
    flat_shape('fronde', pts, [], 0.006, col, pos=base, rot=basis_euler(d, up=(0, 1, 0)), bevel=0.0015, kind='leather', cuts=1,
               bend=lambda x, y, L=L: -0.55 * (y / L) ** 2 * L - abs(x) * 0.5,
               paint=lambda x, y, z, col=col, L=L: 0xa4c868 if abs(x) < 0.0035 else (col if y / L < 0.8 else 0x7fb259))
# deux jeunes crosses encore enroulées au centre
for a in (0.6, 3.4):
    tube('crosse', [(0.03 * math.cos(a), 0.31, 0.03 * math.sin(a)), (0.05 * math.cos(a), 0.42, 0.05 * math.sin(a)), (0.08 * math.cos(a), 0.5, 0.08 * math.sin(a)), (0.11 * math.cos(a), 0.52, 0.11 * math.sin(a))], 0.008, 0x9cc060, seg=6)
    ell('crosse_tete', (0.016, 0.016, 0.016), (0.12 * math.cos(a), 0.51, 0.12 * math.sin(a)), 0x9cc060, seg=8)
finish('fernpot', 256)
