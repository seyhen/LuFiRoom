"""Le chalet derrière la voie et la cabane du cantonnier (couleurs de sommets, sans texture : ils défilent loin et prennent la neige) :
socle de pierres, madriers croisés aux angles, toit à deux pans débordant en bardeaux, sablières, cheminée et son chapeau, balcon
à balustres découpés et jardinières de géraniums, tas de bois, banc ; la façade peinte (fenêtres qui s'allument) reste un plan dans le TSX.
Repère : le pied au sol, la façade peinte vers +z."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

STONE, STONE_D, WOOD, WOOD_D, ROOF, ROOF_D = 0xb8b0a8, 0x9a928a, 0xb07a4c, 0x8a5a36, 0x7a4a3a, 0x63392c
GERA, LEAFY, TRUNK = 0xd9536a, 0x4f8a5a, 0x6a4632


def house(W, D, H, base, roof_h, over, chimney, balcony, door):
    r = rng(int(W * 100))
    rbox('socle', (W + 0.1, base, D + 0.1), (0, base / 2, 0), STONE, r=0.06, seg=3)
    # quelques pierres en relief sur le socle (côtés +x et +z)
    for k in range(int(W * 4)):
        x = -W / 2 + 0.15 + r() * (W - 0.3)
        ell('pierre', (0.09 + r() * 0.05, 0.05 + r() * 0.03, 0.02), (x, 0.08 + r() * (base - 0.16), D / 2 + 0.055), STONE_D, seg=8)
    for k in range(int(D * 3)):
        z = -D / 2 + 0.15 + r() * (D - 0.3)
        ell('pierre', (0.02, 0.05 + r() * 0.03, 0.09 + r() * 0.05), (W / 2 + 0.055, 0.08 + r() * (base - 0.16), z), STONE_D, seg=8)
    # les murs de madriers : un cœur, et des rondins horizontaux sur le côté +x et l'arrière ; les angles croisés dépassent
    rbox('mur', (W, H, D), (0, base + H / 2, 0), WOOD, r=0.05, seg=3)
    n = int(H / 0.16)
    for i in range(n):
        y = base + 0.08 + i * (H / n)
        cyl('madrier', 0.065, D + 0.24, (W / 2 + 0.01, y, 0), WOOD if i % 2 else WOOD_D, rot=(PI2, 0, 0), seg=10)
        for s in (-1, 1):
            cyl('angle', 0.06, 0.24, (s * W / 2, y + 0.04, D / 2 + 0.04), WOOD_D, rot=(0, 0, PI2), seg=8)
    # le toit : deux pans débordants en bardeaux (rangées décalées), une planche de rive, le faîtage
    half = D / 2 + over
    slope = math.atan2(roof_h, half)
    ln = math.hypot(half, roof_h)
    yt = base + H
    for s in (-1, 1):
        cz = s * half / 2
        rbox('pan', (W + 2 * over, 0.1, ln + 0.05), (0, yt + roof_h / 2 + 0.03, cz), ROOF, r=0.04, rot=(s * slope, 0, 0), seg=3)
        for k in range(5):
            t = (k + 0.5) / 5
            zz, yy = s * half * t, yt + roof_h * (1 - t) + 0.1
            rbox('bardeaux', (W + 2 * over - 0.02, 0.035, ln / 5 - 0.03), (0, yy, zz), ROOF_D if k % 2 else ROOF, r=0.015, rot=(s * slope, 0, 0), seg=2)
    cyl('faitage', 0.07, W + 2 * over + 0.02, (0, yt + roof_h + 0.1, 0), ROOF_D, rot=(0, 0, PI2), seg=10)
    # les pignons (triangles de planches) côté ±x
    for s in (-1, 1):
        prism('pignon', [(-D / 2, 0), (D / 2, 0), (0, roof_h)], 0.08, WOOD, pos=(s * (W / 2 - 0.02), yt, 0), rot=(0, PI2, 0), r=0.02, seg=2)
        for k in range(4):
            rbox('pignon_planche', (0.09, roof_h * (1 - abs(k - 1.5) / 2.2) - 0.06, 0.04), (s * (W / 2 + 0.03), yt + 0.05 + (roof_h * (1 - abs(k - 1.5) / 2.2)) / 2 - 0.05, -D / 2 + 0.25 + k * (D - 0.5) / 3), WOOD_D, r=0.015, rot=(0, PI2, 0), seg=2)
    # la cheminée et son chapeau
    cx, cz, ch = chimney
    rbox('cheminee', (0.28, ch, 0.28), (cx, yt + roof_h * 0.6 + ch / 2 - 0.2, cz), STONE, r=0.04, seg=3)
    rbox('cheminee_chapeau', (0.4, 0.06, 0.4), (cx, yt + roof_h * 0.6 + ch - 0.1, cz), ROOF_D, r=0.025, seg=2)
    for s in (-1, 1):
        rbox('cheminee_pied', (0.05, 0.1, 0.05), (cx + s * 0.1, yt + roof_h * 0.6 + ch - 0.17, cz + 0.1), ROOF_D, r=0.015, seg=1)
    if balcony:
        by = base + 0.55
        rbox('balcon', (W + 0.2, 0.07, 0.42), (0, by, D / 2 + 0.2), WOOD_D, r=0.025, seg=2)
        for i in range(12):
            x = -W / 2 - 0.05 + i * ((W + 0.1) / 11)
            prism('balustre', [(-0.035, 0), (0.035, 0), (0.045, 0.1), (0.02, 0.18), (0.045, 0.26), (0.035, 0.36), (-0.035, 0.36), (-0.045, 0.26), (-0.02, 0.18), (-0.045, 0.1)],
                  0.03, WOOD, pos=(x, by + 0.03, D / 2 + 0.39), r=0.008, seg=1)
        rbox('main_courante', (W + 0.24, 0.06, 0.08), (0, by + 0.42, D / 2 + 0.39), WOOD_D, r=0.025, seg=2)
        for s in (-1, 1):
            rbox('jardiniere', (0.6, 0.12, 0.14), (s * W * 0.25, by + 0.5, D / 2 + 0.44), WOOD_D, r=0.03, seg=2)
            for k in range(6):
                ell('geranium', (0.06, 0.05, 0.06), (s * W * 0.25 - 0.25 + k * 0.1, by + 0.6 + (k % 2) * 0.02, D / 2 + 0.44 + (k % 2 - 0.5) * 0.05), GERA if k % 3 else LEAFY, seg=8)
            for k in range(4):
                ell('feuilles', (0.07, 0.04, 0.05), (s * W * 0.25 - 0.2 + k * 0.13, by + 0.57, D / 2 + 0.47), LEAFY, seg=8)
    dx, dw = door
    # le tas de bois contre le mur +x, sous un petit appentis
    for i in range(9):
        cyl('buche', 0.07, 0.48, (W / 2 + 0.17, base + 0.08 + (i // 3) * 0.13, -0.3 + (i % 3) * 0.15), TRUNK if i % 2 else 0x7a5640, rot=(0, 0, PI2), seg=9)
        cyl('buche_coeur', 0.05, 0.005, (W / 2 + 0.412, base + 0.08 + (i // 3) * 0.13, -0.3 + (i % 3) * 0.15), 0xd9b48a, rot=(0, 0, PI2), seg=9)
    # un banc contre la façade
    rbox('banc', (0.7, 0.05, 0.2), (dx, base + 0.3, D / 2 + 0.16), WOOD_D, r=0.02, seg=2)
    for s in (-1, 1):
        rbox('banc_pied', (0.05, 0.3, 0.16), (dx + s * 0.28, base + 0.15, D / 2 + 0.16), WOOD_D, r=0.015, seg=2)


reset()
house(2.2, 1.8, 1.5, 0.5, 0.75, 0.25, (0.55, -0.35, 0.8), True, (0.55, 0.4))
save('chalet', 0, decimate=0.55)
reset()
house(1.7, 1.3, 1.1, 0.22, 0.55, 0.2, (-0.5, -0.2, 0.65), False, (-0.1, 0.4))
save('keeper', 0, decimate=0.55)
