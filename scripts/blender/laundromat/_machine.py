"""La caisse d'une machine de laverie (lave-linge ou sèche-linge), façade vers +x : l'émail blanc, le dessus à rebord, la façade d'inox
(vis de coin, avis collé), la plinthe, le cadre sombre du bandeau, le bouton, le tiroir à lessive. Cotes de Machines.tsx : D 0,74 (x),
W 0,82 (z). Le hublot, le linge, les inscriptions (bandeau peint) et la coulure restent dans le TSX."""
import math
from _lib import *

PI2 = math.pi / 2
ENAMEL, STEEL, PLASTIC, RUBBER, CHROME, INK = 0xf3f6f4, 0xc3ced4, 0xd9e0e3, 0x2b3237, 0xeef3f6, 0x2b3a44
D, W = 0.74, 0.82
FRONT = D / 2 + 0.02


def machine(H):
    reset()
    # la caisse (sous le rebord du dessus) et le dessus qui dépasse d'un centimètre, avec son congé
    rbox('caisse', (D, H - 0.02, W), (0, (H - 0.02) / 2, 0), ENAMEL, r=0.06, seg=5)
    rbox('dessus', (D + 0.02, 0.035, W + 0.02), (0, H - 0.0175, 0), ENAMEL, r=0.016, seg=4)
    # la façade d'inox brossé
    rbox('facade', (0.03, H - 0.06, W - 0.05), (D / 2 + 0.005, H / 2, 0), STEEL, r=0.02, seg=4, kind='metal')
    # la plinthe de caoutchouc
    rbox('plinthe', (0.02, 0.06, W - 0.1), (FRONT, 0.045, 0), RUBBER, r=0.01, seg=3)
    # le cadre sombre du bandeau (la face reste en retrait du plan peint, posé par le TSX à FRONT + 0,009)
    rbox('cadre', (0.012, 0.15, W - 0.1), (FRONT - 0.002, H - 0.095, 0), 0x3a4850, r=0.012, seg=3)
    # le bouton : un tronc de cône, sa jupe, son capuchon
    cyl('jupe', 0.044, 0.014, (FRONT + 0.008, H - 0.105, -0.088), 0xb8c2c8, rot=(0, 0, PI2), seg=22, bevel=0.004)
    cyl('bouton', 0.034, 0.03, (FRONT + 0.02, H - 0.105, -0.088), PLASTIC, rot=(0, 0, PI2), seg=22, bevel=0.006, r_top=0.038)
    # le tiroir à lessive et sa poignée, un liseré clair
    rbox('tiroir', (0.03, 0.075, 0.2), (FRONT + 0.01, H - 0.215, 0.27), PLASTIC, r=0.015, seg=4)
    rbox('prise', (0.01, 0.02, 0.09), (FRONT + 0.028, H - 0.2, 0.27), RUBBER, r=0.006, seg=3)
    rbox('liseret', (0.006, 0.008, 0.16), (FRONT + 0.026, H - 0.24, 0.27), 0x8fd6bd, r=0.003, seg=2)
    # quatre vis de coin sur la façade
    for z in (-0.36, 0.36):
        for y in (0.085, H - 0.26):
            ell('vis', (0.01, 0.012, 0.012), (FRONT + 0.001, y, z), CHROME, seg=10)
    # un avis jauni collé sur l'inox, côté poignée, et la trace d'un coup de chiffon sur le dessus (lessive séchée)
    rbox('avis', (0.006, 0.13, 0.08), (FRONT + 0.003, 0.52, -0.337), 0xf1e6c4, r=0.002, seg=2, rot=(0.02, 0, 0.03))
    rbox('avis_ligne', (0.004, 0.012, 0.05), (FRONT + 0.007, 0.56, -0.337), 0x7a8a94, r=0.001, seg=1)
    ell('tache', (0.06, 0.004, 0.04), (-0.17, H, 0.02), 0xaec8e8, rot=(0, 0.5, 0), seg=14)
    # le flanc vu de la caméra (+z) : un panneau d'émail en léger relief, trois fentes d'aération en bas, un liseré menthe
    for sz in (-1, 1):
        rbox('flanc', (0.5, H - 0.36, 0.012), (-0.02, H * 0.5 + 0.04, sz * (W / 2 + 0.004)), 0xe6ece9, r=0.02, seg=3)
        for k in range(3):
            rbox('fente', (0.26, 0.014, 0.01), (-0.02, 0.11 + k * 0.03, sz * (W / 2 + 0.001)), 0x6f7d85, r=0.005, seg=2)
        rbox('lis', (0.5, 0.012, 0.014), (-0.02, H - 0.14, sz * (W / 2 + 0.008)), 0x8fd6bd, r=0.005, seg=2)
    # des pieds réglables, noirs, qui dépassent d'un doigt sous la caisse
    for x in (-0.3, 0.3):
        for z in (-0.34, 0.34):
            cyl('pied', 0.03, 0.02, (x, 0.01, z), RUBBER, seg=12, bevel=0.003)
