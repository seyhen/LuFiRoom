"""Le tapis tressé : onze nattes de 15 cm du bord au centre. Chaque natte est une nappe bombée dont le relief et la teinte dessinent la tresse (deux torons
en chevrons), sans un maillon à part : 11 000 triangles au lieu de 59 000. Rayon 1,75, épaisseur 5 cm, posé à plat, centre à l'origine."""
from _lib import *
reset()
R, W = 1.75, (22 / 512) * 3.5
COLS = [0xb84f63, 0xf4e4cf, 0x86b294, 0xf4e4cf, 0xdc8593, 0xf4e4cf, 0xc95a6e, 0xf4e4cf, 0x86b294, 0xf4e4cf, 0xdc8593]
lathe('fond', [(0.001, 0.0), (R - 0.01, 0.0), (R - 0.01, 0.01), (0.001, 0.01)], (0, 0, 0), 0x9c5561, seg=64)
for i, col in enumerate(COLS):
    mid = R - (i + 0.5) * W
    n = max(5, round(TAU * mid / 0.135))                             # le nombre de mailles sur le tour
    hi, lo = mixc(col, 0xffffff, 0.2), mixc(col, 0x5a2f3a, 0.24)
    ph = i * 0.37

    def f(u, v, mid=mid, n=n, ph=ph):
        s = (v - 0.5) * 2
        k = (u * n + ph + abs(s) * 0.55) % 1.0
        puff = math.sin(k * PI) ** 0.6
        r = mid + s * W * 0.5
        a = u * TAU
        return (math.cos(a) * r, 0.006 + (0.022 + 0.022 * puff) * (1 - s * s) ** 0.5 * (1 - 0.35 * (1 - abs(s)) ** 6), math.sin(a) * r)

    def c(u, v, n=n, ph=ph, hi=hi, lo=lo):
        k = (u * n + ph + abs(v - 0.5) * 1.1) % 1.0
        return mixc(lo, hi, math.sin(k * PI) ** 0.7)
    grid('natte', f, n * 3, 4, c, close_u=True)
ell('coeur', (0.1, 0.045, 0.1), (0, 0.012, 0), 0xb84f63, seg=14)
save('rug', polish=True, maxlen=0, ao=0.3, ao_rays=8, ao_dist=0.05, edge=0.0, vary=0.03)
