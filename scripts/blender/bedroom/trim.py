"""Les boiseries de la chambre (repère du monde), en couleurs de sommets, posées avec B.plush : corniche en dentelle de nuage, lisse et
plinthe rebondies, pilastre de l'angle, encadrement de la fenêtre, appui épais sur ses consoles ; et le galon du tapis avec ses pompons
(repère du groupe de Rug.tsx, à plat : x, y en haut, z). Les murs et le parquet restent dans le TSX (textures peintes)."""
from _lib import *
import math


def trim():
    reset()
    C, CP, LL = 0xfff8f0, 0xfbe6e9, 0xe6dcf6
    # (longueur le long du mur du fond, puis du mur de gauche)
    def rail(y, h, d, c, r, seg=3):
        rbox('fond', (6.2, h, d), (0.1, y, -3.0 + d / 2 + 0.002), c, r=r, seg=seg)
        rbox('gauche', (d, h, 6.2), (-3.0 + d / 2 + 0.002, y, 0.1), c, r=r, seg=seg)
    # plinthe : un pied épais, un jonc rond
    rail(0.10, 0.20, 0.075, C, 0.03)
    rail(0.215, 0.05, 0.10, CP, 0.024)
    # lisse : un boudin entre deux filets
    rail(1.045, 0.115, 0.085, C, 0.04, 4)
    rail(0.965, 0.04, 0.055, CP, 0.018)
    rail(1.118, 0.03, 0.055, LL, 0.013)
    # corniche : deux marches rondes
    rail(4.235, 0.13, 0.13, C, 0.05, 4)
    rail(4.150, 0.055, 0.095, CP, 0.025)
    # la dentelle de nuage sous la corniche
    n = 24
    for i in range(n):
        t = -2.86 + (i + 0.5) * 6.02 / n
        for w in (0, 1):
            r = 0.125 if i % 2 else 0.108
            p = (t, 4.135, -2.985) if w == 0 else (-2.985, 4.135, t)
            ell('dentelle', (r, 0.085, 0.035) if w == 0 else (0.035, 0.085, r), p, C, seg=12)
    # pilastre d'angle, une étoile à mi-hauteur
    rbox('pilastre', (0.15, 4.12, 0.15), (-2.93, 2.10, -2.93), C, r=0.065, seg=4)
    # l'encadrement de la fenêtre (ouverture de 0,2 à 2,6 et de 2,1 à 3,85)
    for x in (0.135, 2.665):
        rbox('cadre', (0.12, 1.86, 0.07), (x, 2.99, -2.965), C, r=0.032, seg=3)
    rbox('cadre', (2.65, 0.12, 0.07), (1.4, 3.905, -2.966), C, r=0.032, seg=3)
    # l'appui, sa gorge, deux consoles en volute
    rbox('appui', (2.74, 0.10, 0.34), (1.4, 2.069, -2.86), C, r=0.047, seg=5)
    rbox('appui_g', (2.56, 0.06, 0.20), (1.4, 1.995, -2.92), CP, r=0.028, seg=3)
    for x in (0.32, 2.48):
        limb('console', (x, 1.93, -2.955), (x, 1.97, -2.82), 0.05, C, seg=14)
        ell('console_b', (0.05, 0.062, 0.035), (x, 1.86, -2.975), C, seg=14)
        ell('console_p', (0.028, 0.028, 0.028), (x, 1.80, -2.978), BUTTER, seg=10)
    finish_v('trim', ao=0.2, ao_dist=0.08)


def rug():
    reset()
    A, B_ = 1.95, 1.45      # RUG et rugR de src/scene/bedroom/textures.ts
    N = 160

    def P(t, k, y):
        r = (1 + 0.07 * math.sin(3 * t + 0.6) + 0.045 * math.sin(5 * t + 2.1) + 0.03 * math.sin(2 * t + 1.3)) * k
        return (math.cos(t) * A * r, y, -math.sin(t) * B_ * r)
    # deux boudins cousus côte à côte, le plus gros dehors
    pts = [P(math.tau * i / N, 0.985, 0.036) for i in range(N)]
    tube('galon', pts + pts[:2], 0.046, LILAC, seg=9, cap=False)
    pts = [P(math.tau * i / N, 0.935, 0.036) for i in range(N)]
    tube('galon2', pts + pts[:2], 0.022, 0xfff0e2, seg=7, cap=False)
    # les pompons, espacés de 0,26 le long du bord, trois couleurs
    acc, last, k = 0.0, None, 0
    for i in range(1200):
        t = math.tau * i / 1200
        p = P(t, 1.045, 0.045)
        if last:
            acc += math.dist(p, last)
        last = p
        if acc >= 0.268 or i == 0:
            acc = 0.0
            ell('pompon', (0.058, 0.050, 0.058), p, (0xf6b4c9, 0xfff0e2, MINT_L, BUTTER)[k % 4], seg=11)
            k += 1
    finish_v('rug', ao=0.2)


for f in (trim, rug):
    if os.environ.get('WHICH', f.__name__) == f.__name__:
        f()
