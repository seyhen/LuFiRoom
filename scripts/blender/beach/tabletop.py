"""Ce qui est posé sur la table basse (repère de la table, son dessus à y = 0,4) : le bol turquoise plein de coquillages sur son lit de sable, le
livre ouvert à l'envers, les lunettes de soleil, deux dessous de verre tressés, un demi-citron et sa rondelle sur une petite planche. Couleurs de
sommets ; les verres et la bougie, transparents ou animés, restent dans CoffeeTable.tsx."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _kit import *

TURQ, TURQ_D, SAND, NAVY, CREAM, CORAL, INK, BUTTER, WOOD = 0x3fb8b0, 0x2d948f, 0xf0dbb4, 0x2f4a6b, 0xfbf4e6, 0xf08a76, 0x3a3340, 0xf9dc6e, 0xc99c6c
reset()
Y = 0.4
# le bol : ouvert, épais, un filet plus foncé au bord, des côtes au dehors
st = mark()
lathe('bol', [(0.001, 0.0), (0.07, 0.0), (0.075, 0.012), (0.12, 0.03), (0.158, 0.062), (0.176, 0.1), (0.18, 0.112), (0.173, 0.12), (0.163, 0.112), (0.146, 0.07), (0.11, 0.042), (0.001, 0.036)], (0, 0, 0), TURQ, seg=36)
torus('filet', 0.1745, 0.0085, (0, 0.114, 0), 0xf7f1e6, seg=36, minor=8)
torus('pied', 0.076, 0.01, (0, 0.008, 0), TURQ_D, seg=28, minor=8)
o = lathe('sable', [(0.001, 0.05), (0.138, 0.05), (0.15, 0.078), (0.1, 0.09), (0.001, 0.096)], (0, 0, 0), SAND, seg=28)
scallop((-0.07, 0.093, 0.02), 0.062, rot=(0.3, 0.6, 0.15))
scallop((0.065, 0.092, 0.055), 0.054, 0xf7c3b4, 0xe9806c, rot=(0.25, -0.7, -0.1))
whelk((0.03, 0.085, -0.065), 0.055, rot=(0, 0.6, 0.12))
star((-0.03, 0.105, 0.09), 0.055, CORAL, rot=(0.35, 0.3, 0), nseg=40, nr=5)
whelk((-0.09, 0.085, -0.07), 0.038, 0xf3c9ae, 0xc97b62, rot=(0, 2.4, 0.1))
ell('perle', (0.02, 0.02, 0.02), (0.1, 0.1, -0.02), 0xfff8ee, seg=14)
xf(st, (-0.18, Y, -0.05))
# le livre, posé ouvert sur le ventre : deux plats en toit, la tranche des pages dessous, un signet corail
st = mark()
for s in (-1, 1):
    rbox('plat', (0.135, 0.012, 0.2), (s * 0.064, 0.024, 0), NAVY, r=0.005, rot=(0, 0, -s * 0.2), seg=2)
    rbox('pages', (0.122, 0.014, 0.184), (s * 0.062, 0.011, 0), CREAM, r=0.004, rot=(0, 0, -s * 0.17), seg=2)
    rbox('titre', (0.06, 0.004, 0.018), (s * 0.066, 0.0315, -0.04 * s), BUTTER, r=0.0015, rot=(0, 0, -s * 0.2), seg=1)
cyl('dos', 0.0125, 0.2, (0, 0.034, 0), 0x3a5a80, rot=(PI2, 0, 0), seg=12, bevel=0.004)
rbox('signet', (0.014, 0.004, 0.07), (0.02, 0.008, 0.125), CORAL, r=0.0015, seg=1)
# les lunettes posées sur le dos du livre
st2 = mark()
for s in (-1, 1):
    torus('monture', 0.04, 0.0085, (s * 0.05, 0, 0), CORAL, rot=(0, 0, 0), seg=26, minor=8)
    ell('verre', (0.037, 0.005, 0.037), (s * 0.05, 0.001, 0), INK, seg=20)
    ell('reflet', (0.012, 0.003, 0.006), (s * 0.05 + 0.012, 0.0055, -0.014), 0x8f8aa8, rot=(0, 0.7, 0), seg=10)
    tube('branche', [(s * 0.092, 0.0, -0.004), (s * 0.095, 0.012, -0.03), (s * 0.05, 0.016, -0.055), (-s * 0.02, 0.014, -0.06)], 0.0055, mix(CORAL, 0xffffff, 0.15), seg=6, steps=4)
tube('pont', [(-0.014, 0.003, -0.008), (0, 0.009, -0.014), (0.014, 0.003, -0.008)], 0.006, CORAL, seg=6, steps=3)
xf(st2, (0.01, 0.055, 0.0), (0.12, 0.25, 0))
xf(st, (0.0, Y, 0.17), (0, 0.4, 0))
# les dessous de verre, tressés en spirale
for (x, z) in ((0.2, -0.13), (0.33, 0.06)):
    for i, R in enumerate((0.012, 0.026, 0.04, 0.054, 0.068)):
        torus('dessous', R, 0.0085, (x, Y + 0.007, z), 0xe8cf9c if i % 2 else 0xf08a76, seg=20, minor=6)
# la petite planche au citron : demi-citron, rondelle, couteau à manche rond
st = mark()
rbox('planche', (0.2, 0.018, 0.12), (0, 0.01, 0), WOOD, r=0.008, seg=3)
torus('trou', 0.011, 0.005, (0.115, 0.01, 0), WOOD, seg=14, minor=6)
ell('citron', (0.036, 0.03, 0.03), (-0.045, 0.046, -0.015), BUTTER, seg=18)
ell('teton', (0.012, 0.009, 0.009), (-0.082, 0.047, -0.015), 0xe9c24c, seg=10)
cyl('rondelle', 0.032, 0.01, (0.03, 0.0265, 0.02), BUTTER, seg=22, bevel=0.003)
cyl('pulpe', 0.027, 0.004, (0.03, 0.032, 0.02), 0xfdf0b0, seg=22)
for k in range(6):
    a = math.tau * k / 6
    ell('quartier', (0.0095, 0.002, 0.0065), (0.03 + math.cos(a) * 0.0145, 0.0345, 0.02 + math.sin(a) * 0.0145), 0xf7d35a, rot=(0, -a, 0), seg=8)
xf(st, (0.13, Y - 0.01, -0.29), (0, 0.5, 0))
vc('tabletop', ao=0.4, ao_dist=0.08, decimate=0.65)
