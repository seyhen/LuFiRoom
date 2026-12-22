"""La baleine qui passe au loin (repère de out/Life.tsx, Whale : le centre du corps à l'origine, la tête vers +x) : un grand corps
fuselé gris-bleu, la tête, le ventre clair à sillons, les deux longues pectorales, la nageoire du dos, le pédoncule et la caudale
en deux lobes, l'œil et son reflet, la commissure de la bouche, l'évent et quelques balanes ; d'une seule peau (fondue)."""
from _lib import *

reset()
BODY, BELLY, FIN, DARK, GROOVE = 0x4a6e8a, 0xa8bccb, 0x3e5e78, 0x1a2430, 0x9aaebc
ell('corps', (1.4, 0.55, 0.6), (0, 0, 0), BODY, seg=40)
ell('tete', (0.78, 0.47, 0.53), (1.1, -0.04, 0), BODY, seg=36)
ell('ventre', (1.35, 0.22, 0.45), (0.55, -0.32, 0), BELLY, seg=36)
# les sillons du ventre : des rainures claires qui courent de la gorge vers le nombril
for k in range(-3, 4):
    z = k * 0.1
    pts = [(x, -0.5 + abs(z) * 0.55 + (x - 0.6) ** 2 * 0.06, z * (1 - (x - 0.6) ** 2 * 0.15)) for x in (1.4, 1.1, 0.8, 0.5, 0.2, -0.1)]
    tube('sillon', pts, 0.022, GROOVE, seg=6)
ell('pedoncule', (0.75, 0.29, 0.31), (-1.4, 0.05, 0), BODY, seg=32)
ell('pedoncule2', (0.42, 0.15, 0.19), (-2.0, 0.1, 0), BODY, seg=24)
for s in (-1, 1):
    ell('caudale', (0.32, 0.06, 0.32), (-2.36, 0.12, s * 0.32), FIN, rot=(0, s * 0.45, 0), seg=26)
    ell('pectorale', (0.5, 0.07, 0.2), (0.6, -0.36, s * 0.66), FIN, rot=(s * 0.3, s * 0.55, -0.15), seg=26)
    ell('pectorale_bord', (0.42, 0.05, 0.06), (0.62, -0.34, s * 0.78), BELLY, rot=(s * 0.3, s * 0.55, -0.15), seg=18)
    ell('oeil', (0.07, 0.065, 0.05), (1.42, 0.06, s * 0.44), DARK, seg=14)
    ell('reflet', (0.016, 0.016, 0.016), (1.45, 0.085, s * 0.475), 0xeef4f6, seg=8)
    tube('bouche', [(1.86, -0.17, s * 0.1), (1.7, -0.2, s * 0.3), (1.45, -0.2, s * 0.43), (1.32, -0.15, s * 0.46)], 0.016, DARK, seg=6)
limb('dorsale', (0.45, 0.48, 0), (0.15, 0.66, 0), 0.08, FIN, r1=0.035, seg=16)
ell('event', (0.06, 0.02, 0.04), (1.35, 0.41, 0), DARK, seg=12)
for x, y, z in ((1.6, 0.25, 0.25), (1.7, 0.18, -0.3), (1.25, 0.38, 0.12), (0.9, 0.48, -0.15)):
    ell('balane', (0.04, 0.03, 0.04), (x, y, z), 0xc8d0d0, seg=10)
finish('whale', 256, blend=0.04)
