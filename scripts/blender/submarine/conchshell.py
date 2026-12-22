"""La grande conque (repère de Conch.tsx : le dessous du coquillage à y = 0, la bouche vers +z ; le TSX la pose sur le coussin et
l'agrandit de 1,6) : le dernier tour bombé, la spire qui s'effile en marches vers la gauche, le canal du siphon, la lèvre évasée
rose, la bouche nacrée, une couronne d'épines arrondies sur l'épaule, des stries fauves en zigzag sur le dos ; d'une seule peau
(fondue). Le fond nacré de la bouche, qui rougeoie quand elle chante, reste dans le TSX."""
from _lib import *

reset()
SHELL, SPINE, LIP, MOUTH, BANDC = 0xf3dccb, 0xe9c9ad, 0xf8cfc6, 0xf4a3b2, 0xc99a78
ell('tour', (0.2, 0.14, 0.15), (0, 0.15, 0), SHELL, seg=36)
for x, y, r in ((-0.19, 0.19, 0.105), (-0.27, 0.215, 0.072), (-0.33, 0.235, 0.05), (-0.37, 0.245, 0.034)):
    ell('spire', (r, r * 0.92, r), (x, y, 0), SHELL, seg=24)
    torus('spire_marche', r * 0.92, r * 0.16, (x + r * 0.05, y + r * 0.35, 0), SPINE, rot=(0, 0, -0.25), seg=24, minor=8)
limb('pointe', (-0.37, 0.245, 0), (-0.42, 0.262, 0), 0.02, LIP, r1=0.014, seg=12)
limb('siphon', (0.12, 0.11, 0.02), (0.34, 0.09, 0.03), 0.06, SHELL, r1=0.028, seg=16)
ell('levre', (0.21, 0.14, 0.036), (0.04, 0.16, 0.135), LIP, rot=(0.25, 0, -0.12), seg=32)
ell('aile', (0.08, 0.06, 0.032), (0.13, 0.25, 0.1), LIP, rot=(0.3, 0, -0.6), seg=20)
ell('bouche', (0.15, 0.07, 0.03), (0.05, 0.14, 0.15), MOUTH, rot=(0.25, 0, -0.12), seg=28)
for i, (x, l) in enumerate(((-0.16, 0.06), (-0.09, 0.085), (-0.02, 0.1), (0.05, 0.08), (0.11, 0.055))):
    limb('epine', (x, 0.25, -0.03), (x + 0.01, 0.25 + l, -0.06 - (i % 2) * 0.02), 0.03, SPINE, r1=0.016, seg=12)
# des stries fauves en zigzag sur le dessus et le dos du dernier tour (pas sur la lèvre ni dans la bouche), posées sur la surface
for k in range(8):
    x = -0.14 + k * 0.04
    q = math.sqrt(max(0.0, 1 - (x / 0.2) ** 2))
    for j in range(4):
        th = 0.15 + j * 0.38 + (k % 2) * 0.12
        y = 0.15 + 0.14 * q * math.cos(th)
        z = -0.15 * q * math.sin(th)
        ell('strie', (0.011, 0.012, 0.026), (x, y, z), BANDC, rot=(-th, 0, 0.5 if (k + j) % 2 else -0.5), seg=8)
finish('conchshell', 256, blend=0.008)
