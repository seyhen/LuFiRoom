"""Le mur du fond, en un seul modèle (repère de la pièce ; mur à z = -3) : la couronne, le calendrier de l'Avent à poches gonflées (les numéros sont un plan
peint, dans CabinExtras.tsx), les deux rideaux courts de la fenêtre et leur cantonnière à festons."""
from _lib import *
reset()
# ---- la couronne
with at((-0.5, 2.82, -2.95)):
    R = 0.33
    GR = [0x3f9474, 0x58a886, 0x4a9d7c, 0x6db492]
    torus('ame', R, 0.075, (0, 0, 0.03), 0x2f7d63, rot=(PI2, 0, 0), seg=30, minor=8)
    for i in range(40):
        a = i / 40 * TAU
        k = i % 3
        rr = R + (-0.06, 0.06, 0.0)[k]
        out = (-0.75, 0.75, 0.1)[k]
        d = Vector((-math.sin(a) + math.cos(a) * out, math.cos(a) + math.sin(a) * out, 0.15 + 0.2 * (k == 2)))
        sprig((math.cos(a) * rr, math.sin(a) * rr, 0.06 + 0.04 * (k == 2)), d, 0.17, GR[i % 4], n=4, seg=5, up=(0, 0, 1), w=0.33)
    for i, a in enumerate((0.45, 1.2, 1.95, 2.75, 3.5, 5.9)):
        for j in range(3):
            b = j * 2.1 + i
            ell('baie', (0.03, 0.03, 0.03), (math.cos(a) * R + math.cos(b) * 0.034, math.sin(a) * R + math.sin(b) * 0.034, 0.15), 0xd9506a if i % 2 else 0xf4c75a, seg=8)
    for a in (0.85, 2.35, 3.95):
        pinecone((math.cos(a) * R, math.sin(a) * R, 0.145), 0.13, (1.0, 0, a))
    for a in (1.58, 5.45):
        with at((math.cos(a) * R, math.sin(a) * R, 0.15), (PI2, 0, 0)):
            cyl('orange', 0.065, 0.024, (0, 0, 0), 0xf2a04a, seg=14, bevel=0.006); cyl('pulpe', 0.05, 0.03, (0, 0, 0), 0xf9c06a, seg=12)
    bow((0, -R - 0.01, 0.17), 0.3, 0xd25c72, 0xb8475d)
    rbox('ruban', (0.075, 0.46, 0.03), (0, R + 0.2, 0.0), 0xd25c72, r=0.012, seg=2)
    ell('crochet', (0.035, 0.035, 0.035), (0, R + 0.42, 0.02), 0xe9b948, seg=10)
# ---- le calendrier de l'Avent : 24 poches (mêmes places que les numéros peints : la toile fait 256 x 384 sur 0,57 x 0,81)
with at((0.96, 1.52, -2.965)):
    rbox('toile', (0.62, 0.86, 0.045), (0, 0, 0), 0xb8475d, r=0.02, seg=2, kind='fabric')
    for y in (0.44, -0.44):
        link('baguette', (-0.37, y, 0.03), (0.37, y, 0.03), 0.022, 0xb9794f, seg=8, kind='wood')
        for x in (-0.375, 0.375):
            ell('boule', (0.03, 0.03, 0.03), (x, y, 0.03), 0xe9b948, seg=8)
    C4 = [0x3a9080, 0xf4c75a, 0xfff1dc, 0x6aa5c9]
    for n in range(24):
        px, py = 22 + (n % 4) * 56 + 23, 24 + (n // 4) * 58 + 22
        x, y = (px / 256 - 0.5) * 0.57, (0.5 - py / 384) * 0.81
        c = C4[(n + n // 4) % 4]
        rbox('poche', (0.106, 0.092, 0.04), (x, y, 0.028), c, r=0.018, seg=2, kind='fabric')
        rbox('revers', (0.11, 0.016, 0.046), (x, y + 0.041, 0.028), mixc(c, 0xffffff, 0.45), r=0.006, seg=1)
        k = n % 6
        if k == 0:
            link('canne', (x - 0.02, y + 0.03, 0.03), (x - 0.02, y + 0.085, 0.03), 0.009, 0xd9506a, seg=5)
            ell('canne_b', (0.017, 0.011, 0.01), (x - 0.01, y + 0.087, 0.03), 0xfff7ef, seg=6)
        elif k == 2:
            rbox('paquet', (0.045, 0.04, 0.02), (x + 0.012, y + 0.058, 0.026), 0xf3a3b8, r=0.006, seg=1)
        elif k == 5:
            ell('ours', (0.02, 0.02, 0.014), (x, y + 0.058, 0.03), 0xb9794f, seg=7)
            for sg in (-1, 1):
                ell('ours_o', (0.008, 0.008, 0.007), (x + sg * 0.014, y + 0.074, 0.03), 0xb9794f, seg=5)
    for sg in (-1, 1):
        link('ganse', (sg * 0.3, 0.45, 0.03), (0, 0.68, 0.03), 0.01, WOOL, seg=5)
    ell('clou', (0.02, 0.02, 0.02), (0, 0.69, 0.035), 0xe9b948, seg=7)
# ---- les rideaux de la fenêtre (0,2 à 2,6 ; 2,1 à 3,85), sous le rondin du linteau (y = 4,02 ; z = -2,93)
CU, CU_D, CU_L = 0xd05f74, 0xb04a60, 0xf7e6d2
def curtain(x0, sg):
    H0, H1 = 3.95, 2.22
    def f(u, v):
        y = H0 + (H1 - H0) * v
        pinch = math.exp(-((v - 0.62) / 0.2) ** 2)
        w = 0.42 * (1 - 0.5 * pinch) * (1 - 0.12 * (v > 0.62) * 0)
        x = x0 + sg * (w * u + 0.0)
        z = -2.9 + 0.03 * math.sin(u * TAU * 3.0 + 0.6) * (0.55 + 0.45 * v) * (1 - 0.5 * pinch) + 0.03 * pinch
        return (x, y, z)
    def c(u, v):
        if v > 0.93:
            return CU_L
        return mixc(CU_D, CU, 0.5 + 0.5 * math.sin(u * TAU * 3.0 + 0.6))
    grid('rideau', f, 24, 14, c, th=0.018, kind='fabric')
    turn(torus('embrasse', 0.13, 0.026, (x0 + sg * 0.12, H0 + (H1 - H0) * 0.62, -2.87), 0xf4c75a, seg=16, minor=6), eul(0.25, 0, 0))
    bow((x0 + sg * 0.16, H0 + (H1 - H0) * 0.62, -2.74), 0.11, 0xf4c75a, 0xd9a53c)
curtain(-0.02, 1)
curtain(2.84, -1)
def val(u, v):
    x = -0.04 + u * 2.92
    s = abs(math.sin(u * PI * 9))
    y = 4.0 - v * (0.2 + 0.09 * s ** 0.6)
    return (x, y, -2.845 + 0.018 * math.sin(u * TAU * 18))
grid('cantonniere', val, 72, 5, lambda u, v: CU_L if v > 0.75 else CU if int(u * 9) % 2 else mixc(CU, 0xffffff, 0.12), th=0.018, kind='fabric')
for i in range(10):
    ell('pompon', (0.03, 0.034, 0.03), (-0.04 + i / 9 * 2.92, 3.775, -2.845), CU_L, seg=8, kind='knit')
link('tringle', (-0.12, 3.99, -2.86), (2.96, 3.99, -2.86), 0.022, 0xe9b948, seg=8)
for x in (-0.13, 2.97):
    ell('embout', (0.042, 0.042, 0.042), (x, 3.99, -2.86), 0xe9b948, seg=10)
save('backwall', bake=512, normal=0.35, pattern=0.2, bake_ao=0.35)
