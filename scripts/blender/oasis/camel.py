"""Le dromadaire accroupi au bord du campement (dehors, devant à droite), sa partie immobile : le corps d'une seule peau (couché, la bosse, le cou en
S, la tête au museau tombant, la lèvre fendue, les yeux, les oreilles, les pattes repliées et leurs callosités, la queue), la couverture rayée drapée sur
la bosse (terre cuite, crème, indigo, ourlet indigo), les deux sacoches de cuir à rabat indigo, le collier tressé à pompons, le
licol et la longe qui traîne sur le sable. Les cloches (elles se balancent au tintement) restent dans le TSX. Repère du dromadaire : x vers la tête,
y en haut, z sur le côté ; il est posé tourné et réduit à 0,8 (`KneelingCamel`)."""
from _lib import *

TAN, TAN_D, BELLY, LIP, EYE, CALLUS, HOOF = 0xc9a070, 0xb08a58, 0xdcbc8e, 0xb87a6a, 0x22150c, 0x8a6a46, 0x7a5a3a
ROPE, SADDLE, INDIGO, RED, CREAM, BLUE = 0xd8c69a, 0x6a3e22, 0x2a417d, 0xb5532c, 0xe8d6a8, 0x2a417d


def pair(fn):
    fn(1)
    fn(-1)


reset()
# ===== le corps, une seule peau (comme le blob qu'il remplace)
i0 = begin()
ell('corps', (0.92, 0.4, 0.42), (0, 0.52, 0), TAN, seg=32)
ell('corps', (0.34, 0.38, 0.37), (-0.78, 0.52, 0), TAN, seg=24)
ell('ventre', (0.85, 0.26, 0.4), (0.0, 0.3, 0), BELLY, seg=28)
ell('bosse', (0.38, 0.3, 0.28), (-0.04, 0.98, 0), TAN_D, seg=24)
ell('poitrail', (0.34, 0.44, 0.34), (0.76, 0.66, 0), TAN, seg=24)
capsule('cou', (0.86, 0.78, 0), (1.12, 1.18, 0), 0.23, 0.16, TAN)
capsule('cou', (1.12, 1.18, 0), (1.28, 1.5, 0), 0.16, 0.125, TAN)
capsule('cou', (1.28, 1.5, 0), (1.48, 1.66, 0), 0.125, 0.115, TAN)
o = ell('tete', (0.2, 0.125, 0.105), (1.62, 1.68, 0), TAN, seg=20)
turn(o, (0, 0, -0.32))
o = ell('museau', (0.13, 0.09, 0.085), (1.8, 1.6, 0), TAN, seg=18)
turn(o, (0, 0, -0.4))
ell('levre', (0.095, 0.045, 0.072), (1.86, 1.52, 0), LIP, seg=16)
pair(lambda s: capsule('oreille', (1.5, 1.76, s * 0.07), (1.44, 1.87, s * 0.09), 0.036, 0.024, TAN_D, seg=10))
pair(lambda s: capsule('avant_bras', (0.55, 0.14, s * 0.3), (1.12, 0.13, s * 0.28), 0.11, 0.085, TAN_D))
pair(lambda s: capsule('jarret', (-0.6, 0.17, s * 0.3), (-0.05, 0.14, s * 0.3), 0.15, 0.1, TAN_D))
ell('callosite', (0.18, 0.07, 0.24), (0.85, 0.1, 0), CALLUS, seg=18)
pair(lambda s: ell('genou', (0.09, 0.07, 0.07), (1.12, 0.13, s * 0.29), CALLUS, seg=14))
capsule('queue', (-1.08, 0.7, 0), (-1.2, 0.22, 0.02), 0.05, 0.03, TAN_D, seg=10)
fuse(i0, 0.028)
# les yeux (paupière lourde), les naseaux, la fente de la lèvre : posés sur la peau
pair(lambda s: ell('oeil', (0.034, 0.03, 0.02), (1.64, 1.745, s * 0.1), EYE, seg=12))
pair(lambda s: ell('paupiere', (0.042, 0.016, 0.026), (1.64, 1.772, s * 0.098), TAN_D, seg=12))
pair(lambda s: ell('naseau', (0.02, 0.01, 0.012), (1.9, 1.6, s * 0.045), 0x5a3a2a, seg=8))
ell('fente', (0.012, 0.03, 0.03), (1.95, 1.52, 0), 0x6a3a30, seg=8)
ell('houppe', (0.09, 0.05, 0.08), (-0.05, 1.27, 0), TAN_D, seg=14)  # le poil plus long au sommet de la bosse

# ===== la couverture drapée sur le bât (port de `drape()` de Camel.tsx)
BACK_E = [(0, 0.52, 0.92, 0.4, 0.42), (-0.78, 0.52, 0.34, 0.38, 0.37), (-0.04, 0.98, 0.38, 0.3, 0.28)]
COVER = 0.085


def backY(x, z):
    m = -1
    for cx, cy, rx, ry, rz in BACK_E:
        q = 1 - ((x - cx) / rx) ** 2 - (z / rz) ** 2
        if q > 0:
            m = max(m, cy + ry * math.sqrt(q))
    return m


def backZ(x, y):
    m = 0
    for cx, cy, rx, ry, rz in BACK_E:
        q = 1 - ((x - cx) / rx) ** 2 - ((y - cy) / ry) ** 2
        if q > 0:
            m = max(m, rz * math.sqrt(q))
    return m


BANDS = [INDIGO, CREAM, RED, RED, RED, CREAM, INDIGO, CREAM, RED, RED, RED, CREAM]
NX, NV, X0, X1, HEM = 36, 36, -0.6, 0.42, 0.6
verts, faces = [], []
for iy in range(NV + 1):
    for ix in range(NX + 1):
        verts.append(None)
for ix in range(NX + 1):
    u = ix / NX
    x = X0 + (X1 - X0) * u
    ze = 0
    while ze < 0.6 and backY(x, ze + 0.005) + COVER >= 0.78:
        ze += 0.005
    ye = backY(x, ze) + COVER
    hem = min(HEM + 0.26 * (abs(u - 0.5) * 2) ** 2, ye - 0.06)
    for iy in range(NV + 1):
        v = iy / NV
        side = -1 if v < 0.5 else 1
        t = abs(v - 0.5) * 2
        if t < 0.7:
            z = side * ze * (t / 0.7)
            y = backY(x, z) + COVER
            if y < 0:
                y = ye
        else:
            k = (t - 0.7) / 0.3
            y = ye + (hem - ye) * k
            z = side * max(ze, backZ(x, y) + COVER + 0.01) + side * 0.012 * math.sin(u * 40 + k * 3)
        verts[iy * (NX + 1) + ix] = (x, y, z)
for iy in range(NV):
    for ix in range(NX):
        a = iy * (NX + 1) + ix
        faces.append((a, a + 1, a + NX + 2, a + NX + 1))
drape = raw('couverture', verts, faces, CREAM, kind='fabric')
paint_obj(drape, lambda x, y, z: INDIGO if (y < 0.66 or abs(z) > 0.5) else BANDS[min(len(BANDS) - 1, int((x - X0) / (X1 - X0) * len(BANDS)))])
sol = drape.modifiers.new('epais', 'SOLIDIFY')
sol.thickness = 0.014
sol.offset = 1.0
# des glands au coin de la couverture
for x in (X0 + 0.02, X1 - 0.02):
    for s in (-1, 1):
        ell('gland', (0.03, 0.045, 0.03), (x, 0.56 + 0.2 * abs((x - X0) / (X1 - X0) - 0.5) * 2, s * 0.46), RED, seg=10, kind='fabric')
# les sacoches de chaque côté, leurs rabats et leurs boucles
for s in (-1, 1):
    i1 = begin()
    softbox('sacoche', (0.34, 0.3, 0.11), (0, 0, 0), SADDLE, 0.045, n=10)
    rbox('rabat', (0.32, 0.08, 0.118), (0, 0.1, 0), INDIGO, r=0.025, seg=3, kind='fabric')
    rbox('boucle', (0.05, 0.05, 0.014), (0, 0.04, s * 0.06), ROPE, r=0.01, seg=2)
    for k in range(3):
        ell('pompon', (0.022, 0.022, 0.022), (-0.1 + k * 0.1, 0.055, s * 0.064), (RED, CREAM, RED)[k], seg=8)
    end(i1, (-0.1, 0.5, s * 0.5), (s * 0.1, 0, 0))
# le collier de cuir tressé autour du cou et ses pompons rouges et indigo
i1 = begin()
torus('collier', 0.215, 0.03, (0, 0, 0), SADDLE, seg=28, minor=8, kind='leather')
for k in range(7):
    a = k / 7 * math.tau + 0.3
    rock(f'pompon_c{k}', (math.cos(a) * 0.235, 0, math.sin(a) * 0.235), (0.05, 0.05, 0.05), BLUE if k % 2 else RED, seed=k + 3, bump=0.12, kind='fabric')
end(i1, (0.96, 0.94, 0), (0, 0, -0.58))
# le licol (deux brides autour du museau) et la longe qui traîne sur le sable
i1 = begin()
torus('licol', 0.105, 0.012, (0, 0, 0), SADDLE, seg=24, minor=6, kind='leather')
end(i1, (1.8, 1.58, 0), (0, 0, math.pi / 2 - 0.4))
tube('longe', [(1.9, 1.55, 0.03), (1.97, 0.9, 0.07), (2.02, 0.2, 0.16), (1.95, 0.025, 0.36), (1.7, 0.025, 0.5), (1.55, 0.025, 0.58)], 0.014, ROPE, seg=6, steps=5, kind='knit')
ell('longe_noeud', (0.035, 0.03, 0.035), (1.55, 0.03, 0.58), ROPE, seg=10)
print(save('camel', bake=BK(512)))
