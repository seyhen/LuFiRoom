"""Les bateaux du large (repère : y = 0 à la ligne de flottaison, proue vers +x) : `sailboat`, un petit cotre (coque blanche à liston
marine, rouf crème à hublots, mât et bôme, grand-voile crème à lattes, foc rouge, safran) ; `trawler`, le chalutier (coque bleue à liston
rouge et ligne de flottaison sombre, passavant, timonerie blanche à vitres et toit rouge, cheminée, mât et mât de charge, tambour à
filets, bouées et pneus le long du bord)."""
from _lib import *
reset()
# ——— le cotre
lathe('coque', [(0.0001, -0.06), (0.1, -0.05), (0.18, 0.04), (0.21, 0.16), (0.2, 0.2), (0.0001, 0.2)], (0, 0, 0), CREAM, seg=24, kind=None)
for o in gummy._objs[-1:]:
    o.scale = (3.0, 1.0, 1.0)  # la coque : un fuseau allongé en x
torus('liston', 0.205, 0.018, (0, 0.18, 0), NAVY, seg=28, minor=6)
gummy._objs[-1].scale = (3.0, 1.0, 1.0)
rbox('rouf', (0.3, 0.1, 0.18), (-0.06, 0.25, 0), 0xf0e6cc, r=0.04, seg=3)
for x in (-0.14, -0.02):
    ell('hublot', (0.022, 0.018, 0.008), (x, 0.26, 0.092), NAVY_D, seg=8)
cyl('mat', 0.016, 1.55, (0.08, 0.95, 0), OAK_D, seg=8, kind='wood')
cyl('bome', 0.013, 0.6, (-0.22, 0.4, 0), OAK_D, rot=(0, 0, PI2), seg=8, kind='wood')
prism('grandvoile', [(0.06, 0.43), (0.06, 1.68), (-0.2, 0.9), (-0.5, 0.43)], 0.014, (0, 0, 0), 0xf4ecd6, r=0.005, kind='fabric')
for y in (0.7, 0.95, 1.2):
    rbox('latte', (0.18, 0.012, 0.02), (-0.05 - (y - 0.7) * 0.0, y, 0), 0xd8cdb4, r=0.004, seg=1)
prism('foc', [(0.1, 0.36), (0.1, 1.5), (0.6, 0.28)], 0.012, (0, 0, 0), RED, r=0.005, kind='fabric')
prism('safran', [(-0.58, 0.12), (-0.62, -0.12), (-0.52, -0.12), (-0.5, 0.12)], 0.025, (0, 0, 0), NAVY_D, r=0.008)
save('sailboat', bake=128, normal=0.4, pattern=0.25, bake_ao=0.4)

reset()
HULL, HULL_D, WHITE = 0x2f6f8c, 0x1f4a5e, 0xf4f0e8
lathe('coque', [(0.0001, -0.1), (0.18, -0.08), (0.3, 0.05), (0.32, 0.22), (0.3, 0.3), (0.0001, 0.3)], (0, 0, 0), HULL, seg=28, kind='metal')
gummy._objs[-1].scale = (2.9, 1.0, 1.0)
torus('liston', 0.318, 0.026, (0, 0.27, 0), RED, seg=32, minor=6)
gummy._objs[-1].scale = (2.9, 1.0, 1.0)
torus('flottaison', 0.31, 0.02, (0, 0.04, 0), HULL_D, seg=32, minor=6)
gummy._objs[-1].scale = (2.9, 1.0, 1.0)
rbox('pont', (1.6, 0.04, 0.56), (0, 0.3, 0), 0xb89a74, r=0.02, seg=2, kind='wood')
rbox('timonerie', (0.48, 0.34, 0.42), (-0.32, 0.48, 0), WHITE, r=0.06, seg=3)
for z in (-0.212, 0.212):
    for x in (-0.44, -0.3, -0.18):
        rbox('vitre', (0.09, 0.1, 0.01), (x, 0.55, z), NAVY_D, r=0.012, seg=2)
rbox('vitre_av', (0.01, 0.1, 0.3), (-0.078, 0.55, 0), NAVY_D, r=0.012, seg=2)
rbox('toit', (0.56, 0.05, 0.48), (-0.32, 0.67, 0), RED, r=0.02, seg=2)
cyl('cheminee', 0.05, 0.22, (-0.46, 0.79, 0), 0x2a2e36, r_top=0.045, seg=12, bevel=0.012, kind='metal')
torus('bande', 0.05, 0.012, (-0.46, 0.83, 0), RED, seg=12, minor=4)
cyl('mat', 0.025, 0.8, (0.3, 0.7, 0), IRON, r_top=0.018, seg=8, kind='metal')
tube('chargement', [(0.3, 0.55, 0), (0.6, 0.48, 0), (0.85, 0.42, 0)], 0.014, IRON, seg=6, kind='metal')
tube('hauban', [(0.3, 1.08, 0), (0.85, 0.42, 0)], 0.005, IRON_L, seg=4, kind='metal')
cyl('tambour', 0.1, 0.3, (0.1, 0.42, 0), 0x5c6a50, rot=(PI2, 0, 0), seg=16, bevel=0.02, kind='knit')
for z in (-0.17, 0.17):
    cyl('joue', 0.12, 0.02, (0.1, 0.42, z), RED, rot=(PI2, 0, 0), seg=16, bevel=0.006)
for k, x in enumerate((-0.6, -0.1, 0.45)):
    ell('bouee', (0.05, 0.05, 0.05), (x, 0.38, 0.3), (RED, 0xf2c24c, RED)[k], seg=10)
for x in (-0.35, 0.2):
    torus('pneu', 0.06, 0.025, (x, 0.18, 0.31), 0x2a2e36, rot=(PI2, 0, 0), seg=14, minor=6, kind='leather')
save('trawler', bake=128, normal=0.4, pattern=0.25, bake_ao=0.4)
