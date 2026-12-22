"""La longue-vue du naturaliste (repère de Telescope.tsx `Telescope` : pied du trépied à l'origine, avant la rotation ry).
Trépied de bois à trois pieds évasés, embouts de laiton, chaîne d'écartement, tablette et rotule ; le tube de laiton levé vers la forêt
(vers -x), sa gaine de cuir cousue, le pare-soleil, l'oculaire, la molette ; le capuchon de cuir pendu à sa ficelle."""
from _lib import *
reset()
H, T = 0.95, 0.22
for a in (0, 2.09, 4.19):
    top = Vector((math.cos(a) * 0.035, H, math.sin(a) * 0.035))
    foot = Vector((math.cos(a) * math.tan(T) * H, 0.02, math.sin(a) * math.tan(T) * H))
    rod('pied', tuple(top), tuple(foot), 0.02, CHEST_L, seg=10, kind='wood_v', r2=0.017)
    # le collier de réglage à mi-hauteur, et l'embout de laiton
    mid = top + (foot - top) * 0.5
    rod('collier', tuple(top + (foot - top) * 0.47), tuple(top + (foot - top) * 0.53), 0.025, BRASS, seg=10, kind='metal')
    ell('vis', (0.01, 0.01, 0.01), tuple(mid + Vector((0, 0.0, 0)) + (foot - top).normalized().cross(Vector((0, 1, 0))).normalized() * 0.026), BRASS, seg=8)
    rod('embout', tuple(foot + (top - foot) * 0.04), tuple(foot - Vector((0, 0.018, 0))), 0.02, BRASS, seg=10, kind='metal')
# la chaîne d'écartement : une cordelette qui relie les trois pieds
pts = []
for a in (0, 2.09, 4.19, 6.28):
    pts.append((math.cos(a) * math.tan(T) * H * 0.5 * 0.97, H * 0.5, math.sin(a) * math.tan(T) * H * 0.5 * 0.97))
tube('chainette', pts, 0.006, IRON, seg=5)
cyl('tablette', 0.065, 0.04, (0, H + 0.01, 0), WALNUT, seg=24, bevel=0.01, kind='wood')
ell('rotule', (0.04, 0.04, 0.04), (0, H + 0.05, 0), BRASS, seg=16, kind='metal')
rod('molette_axe', (0, H + 0.05, 0), (0, H + 0.05, 0.07), 0.008, BRASS, seg=8)
cyl('molette', 0.022, 0.016, (0, H + 0.05, 0.075), WALNUT, rot=(PI2, 0, 0), seg=14, bevel=0.004)
# le tube, levé vers la forêt : un groupe tourné de π/2 + 0,22 autour de z (son axe y pointe vers -x et monte)
g = Grp((0, H + 0.09, 0), rz=PI2 + 0.22)
lathe('tube', [(0.0001, -0.25), (0.046, -0.25), (0.048, 0.0), (0.05, 0.36), (0.0001, 0.36)], g.p((0, 0, 0)), BRASS, rot=g.r(), seg=24, kind='metal')
cyl('gaine', 0.054, 0.2, g.p((0, 0.0, 0)), LEATHER, rot=g.r(), seg=24, bevel=0.006, kind='leather')
for y in (-0.09, 0.09):
    torus('couture', 0.054, 0.004, g.p((0, y, 0)), 0xe6d7b4, rot=g.r(), seg=24, minor=4)
for y in (0.13, 0.26):
    torus('bague', 0.051, 0.007, g.p((0, y, 0)), 0xb8883a, rot=g.r(), seg=24, minor=6)
lathe('pare_soleil', [(0.05, 0.36), (0.058, 0.36), (0.064, 0.49), (0.054, 0.49), (0.0001, 0.475)], g.p((0, 0, 0)), BRASS, rot=g.r(), seg=24, kind='metal')
cyl('lentille', 0.05, 0.004, g.p((0, 0.474, 0)), 0x8fb6c8, rot=g.r(), seg=24)
cyl('oculaire', 0.028, 0.12, g.p((0, -0.3, 0)), IRON, rot=g.r(), seg=16, r_top=0.03, kind='metal')
cyl('oeilleton', 0.036, 0.025, g.p((0, -0.36, 0)), 0x2e2a28, rot=g.r(), seg=16, bevel=0.008)
# le capuchon de cuir qui pend sous le tube, à sa ficelle
tube('capuchon_ficelle', [g.p((0, 0.42, -0.05)), (-0.33, H + 0.06, 0.04), (-0.32, H + 0.0, 0.035)], 0.005, TWINE, seg=5)
cyl('capuchon', 0.06, 0.045, (-0.32, H - 0.03, 0.035), LEATHER, rot=(0.15, 0, 0.1), seg=20, bevel=0.01, kind='leather')
# au pied : une boîte de rangement de la longue-vue, couchée, son couvercle entrouvert
rbox('etui', (0.34, 0.1, 0.12), (0.16, 0.05, 0.22), LEATHER, r=0.03, rot=(0, -0.4, 0), kind='leather')
rbox('etui_sangle', (0.03, 0.105, 0.125), (0.13, 0.05, 0.21), 0x5a3622, r=0.012, rot=(0, -0.4, 0))
ell('etui_boucle', (0.012, 0.016, 0.006), (0.15, 0.06, 0.27), BRASS, rot=(0, -0.4, 0), seg=8)
finish('telescope', 256)
