"""La bordure du bassin (repère du monde de la pièce : origine au centre du socle) : les rochers posés bord à bord en suivant l'ellipse,
gros et moussus au fond, bas devant, la marche plate pour entrer, deux pierres à demi immergées, les galets entre les rochers de devant,
les coussins de mousse, et le plateau de saké qui flotte. Même tirage que l'ancien `RIM` de Pool.tsx (seeded(44)) : la disposition ne
change pas. L'eau, les rides, la vapeur et les feuilles qui flottent restent dans le TSX."""
from _lib import *

reset()
STONES = [0x9c968c, 0x868b92, 0x9a8676, 0x6a6662]
PEBBLES = [0xb8b2a6, 0x9fa3a6, 0xc4b8a8, 0x8c8682, 0xd2ccc0]
CX, CZ, RX, RZ, Y = 0.75, -0.75, 1.55, 1.3, 0.05
ENTRY, SPOUT_A = 2.85, -1.31


def near(a, b):
    return abs(math.atan2(math.sin(a - b), math.cos(a - b)))


def edge(a, out):
    nx, nz = math.cos(a) / RX, math.sin(a) / RZ
    l = math.hypot(nx, nz)
    return (CX + math.cos(a) * RX + nx / l * out, 0.0, CZ + math.sin(a) * RZ + nz / l * out)


r = seeded(44)
rocks, pebbles, tufts = [], [], []
shape = lambda: int(r() * 6)
tone = lambda w: int(r() * 4) if w < 0.24 else int(r() * 3)
a = 0.35
while a < 0.35 + math.pi * 2 - 0.2:
    front = (math.cos(a) + math.sin(a)) / math.sqrt(2)
    back = max(0.0, -front)
    entry, spout = near(a, ENTRY) < 0.32, near(a, SPOUT_A) < 0.22
    w = 0.2 + r() * 0.13 + back * (0.07 + r() * 0.1)
    h = w * (0.75 + r() * 0.3 + back * (0.45 + r() * 0.35))
    if front > 0.3:
        h *= 0.75
    if spout:
        w *= 0.75
        h = w * 0.6
    if entry:
        rocks.append(dict(v=6, p=edge(a, 0.05), s=(0.36, 0.1, 0.3), ry=a, m=0, moss=0))
        a += 0.5
        continue
    p = edge(a, w * 0.32)
    v = shape()
    sz = w * (0.8 + r() * 0.25)
    ry = r() * math.pi * 2
    m = tone(w)
    moss = (1 if r() < 0.8 else 2) if back > 0.35 else (2 if r() < 0.3 else 0)
    rocks.append(dict(v=v, p=p, s=(w, h, sz), ry=ry, m=m, moss=moss))
    if back > 0.45 and r() < 0.65:
        w2 = w * (0.8 + r() * 0.4)
        v = shape()
        p2 = edge(a + 0.12, w * 0.9 + w2 * 0.5)
        hh = min(0.62, h * (1.0 + r() * 0.25))
        ry = r() * 6
        m = tone(w2)
        moss = 1 if r() < 0.7 else 0
        rocks.append(dict(v=v, p=p2, s=(w2, hh, w2 * 0.9), ry=ry, m=m, moss=moss))
        tufts.append(edge(a - 0.1, w * 1.4))
    if front > 0 and r() < 0.55:
        w3 = 0.09 + r() * 0.07
        v = shape()
        p3 = edge(a + (w * 0.7) / 1.4, w3 * 0.2)
        ry = r() * 6
        m = int(r() * 4)
        rocks.append(dict(v=v, p=p3, s=(w3, w3 * 0.8, w3 * 0.9), ry=ry, m=m, moss=0))
    if front > -0.2:
        k = 0
        while k < 3 + r() * 3:
            e = edge(a + (r() - 0.5) * 0.35, w * (1.05 + r() * 0.5))
            ps = 0.035 + r() * 0.04
            s = (ps, ps * (0.45 + r() * 0.3), ps * (0.7 + r() * 0.3))
            ry = r() * 6
            c = PEBBLES[int(r() * len(PEBBLES))]
            pebbles.append((e, s, ry, c))
            k += 1
    a += (w * 1.3 + 0.03) / math.hypot(RX * math.sin(a), RZ * math.cos(a))
for ang, w in ((0.95, 0.17), (3.9, 0.14)):
    e = edge(ang, -0.28)
    rocks.append(dict(v=shape(), p=(e[0], -0.06, e[2]), s=(w, w * 0.85, w * 0.8), ry=ang * 3, m=1, moss=0))

for i, k in enumerate(rocks):
    mc = None if not k['moss'] else (MOSS if k['moss'] == 1 else MOSS_D)
    # les gros rochers un peu plus fins (ico 3), les petits en ico 2
    rock('rocher', k['p'], k['s'], STONES[k['m']], ry=k['ry'], seed=k['v'] % 8, flat=k['v'] in (6, 7), moss=mc, sub=3 if k['s'][0] > 0.26 else 2)
for i, (e, s, ry, c) in enumerate(pebbles):
    rock('galet', (e[0], -0.004, e[2]), (s[0] * 1.15, s[1] * 1.25, s[2] * 1.15), c, ry=ry, seed=5 + i % 3, sub=1)
for i, (x, _, z) in enumerate(tufts):
    ell('touffe', (0.16, 0.05, 0.12), (x, 0.012, z), MOSS if i % 2 else MOSS_D, rot=(0, i, 0), seg=14, kind='fabric')
    ell('touffe2', (0.08, 0.04, 0.07), (x + 0.1, 0.02, z + 0.06), MOSS_D if i % 2 else MOSS, seg=10, kind='fabric')

# le plateau de saké qui flotte : plateau laqué à bord relevé, tokkuri à ruban indigo, deux ochoko
g = Grp((1.0, Y + 0.02, -0.45), ry=0.4)
lathe('plateau', [(0.0001, 0), (0.2, 0), (0.225, 0.012), (0.232, 0.03), (0.222, 0.034), (0.205, 0.02), (0.0001, 0.016)], g.p((0, 0, 0)), DECK, seg=32, kind='wood')
lathe('tokkuri', [(0.0001, 0), (0.034, 0), (0.05, 0.02), (0.056, 0.07), (0.046, 0.12), (0.028, 0.16), (0.021, 0.2), (0.021, 0.23), (0.03, 0.245), (0.026, 0.25), (0.0001, 0.248)],
      g.p((-0.07, 0.016, -0.02)), CERAMIC, seg=22)
torus('ruban', 0.05, 0.005, g.p((-0.07, 0.15 - 0.075, -0.02)), INDIGO, seg=20, minor=6)
for x, z in ((0.09, -0.07), (0.11, 0.08)):
    lathe('ochoko', [(0.0001, 0), (0.02, 0), (0.024, 0.008), (0.036, 0.022), (0.04, 0.04), (0.037, 0.04), (0.033, 0.024), (0.0001, 0.014)], g.p((x, 0.016, z)), CELADON, seg=18)
print(len(rocks), 'rochers', len(pebbles), 'galets', len(tufts), 'touffes')
save('poolrim', bake=512)
