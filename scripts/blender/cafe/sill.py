"""L'appui de fenêtre du café : un pot de terre cuite de bruyère des Highlands (soucoupe, terre, seize brins à trois fleurs) et une pile de
trois livres (dos vers nous, tranches en pages, signet). La bougie reste Candle dans Sill.tsx. Repère : le pied du pot / de la pile à l'origine."""
from deco import *

TERRA, TERRA_D, SOIL, STEM, THISTLE, THISTLE_L = 0xe0773f, 0xb2552e, 0x3f2f26, 0x2f8a4a, 0x8a4fd0, 0xc08ae8
PAGES, GREEN, MUSTARD, WINE, BRASS, NAVY = 0xfff1d8, 0x1f6a52, 0xe0a52e, 0x9a2a3a, 0xe0a93c, 0x1d2f63
reset()
lathe('soucoupe', [(0.0001, 0.0), (0.098, 0.0), (0.118, 0.008), (0.126, 0.02), (0.12, 0.022), (0.108, 0.012), (0.0001, 0.011)], (0, 0, 0), TERRA_D, seg=24)
pot = lathe('pot', [(0.0001, 0.012), (0.072, 0.012), (0.082, 0.024), (0.098, 0.11), (0.106, 0.124), (0.11, 0.138), (0.1, 0.145), (0.093, 0.138),
                    (0.092, 0.128), (0.05, 0.14), (0.0001, 0.144)], (0, 0, 0), TERRA, seg=24)
recolor(pot, lambda r, y, nr, ny: SOIL if (r < 0.098 and y > 0.125) else None)
torus('cordon', 0.1075, 0.014, (0, 0.126, 0), TERRA, seg=24, minor=6)
# la bruyère : seize brins, chacun penche vers l'extérieur, trois bouquets de fleurs en haut
for i in range(11):
    k = (i % 4) / 4 + 0.4
    x, z = math.cos(i * 2.4) * 0.075 * k, math.sin(i * 2.4) * 0.065 * k
    h = 0.12 + (i % 5) * 0.025
    lean = 0.3 * h
    ox, oz = math.cos(i * 2.4) * lean, math.sin(i * 2.4) * lean
    base = 0.138
    tube('brin', [(x, base, z), (x + ox * 0.6, base + h * 0.6, z + oz * 0.6), (x + ox, base + h, z + oz)], 0.011, STEM, seg=6, steps=2)
    for j, (f, r) in enumerate(((1.0, 0.026), (0.74, 0.021))):
        ell('fleur', (r, r * 2.1, r), (x + ox * f, base + h * f, z + oz * f), THISTLE if (i + j) % 2 else THISTLE_L, seg=6)
kinds(soucoupe='stone', pot='stone', cordon='stone')
print(save('heather', bake=128))

def book(y, w, h, d, rot, cover, band=BRASS, off=(0, 0)):
    ang = rot
    def at(dx, dy, dz):
        px, _, pz = rot_y((dx, 0, dz), ang)
        return (off[0] + px, y + dy, off[1] + pz)
    pl = 0.008
    rbox('plat_bas', (w, pl, d), at(0, pl / 2, 0), cover, r=0.005, rot=(0, ang, 0), seg=3)
    rbox('plat_haut', (w, pl, d), at(0, h - pl / 2, 0), cover, r=0.005, rot=(0, ang, 0), seg=3)
    rbox('pages', (w - 0.016, h - 2 * pl + 0.003, d - 0.02), at(-0.003, h / 2, -0.0035 - 0.001), PAGES, r=0.006, rot=(0, ang, 0), seg=3)
    rbox('dos', (w, h, 0.012), at(0, h / 2, d / 2 - 0.006), cover, r=0.008, rot=(0, ang, 0), seg=3)
    for bx in (-w * 0.28, w * 0.28):
        rbox('nerf', (0.018, h + 0.004, 0.02), at(bx, h / 2, d / 2 - 0.005), band, r=0.008, rot=(0, ang, 0), seg=3)
reset()
book(0.0, 0.26, 0.045, 0.18, 0.15, GREEN)
book(0.045, 0.255, 0.035, 0.175, -0.15, MUSTARD, band=WINE)
book(0.08, 0.2, 0.028, 0.14, 0.38, WINE, band=BRASS, off=(0.015, -0.005))
# le signet : un ruban crème qui dépasse du livre du milieu
rbox('signet', (0.012, 0.002, 0.06), (0.15, 0.05, 0.02), 0xf6ead6, r=0.0008, seg=1, rot=(0, -0.15, 0))
kinds(plat='leather', dos='leather', nerf='metal')
print(save('sillbooks', bake=128))
