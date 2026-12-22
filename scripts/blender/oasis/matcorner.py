"""Ce qui est posé sur la natte de jonc du devant à gauche, en un seul modèle : le narguilé (pied de laiton, vase de verre émaillé turquoise à
frise dorée, col et bagues, tige à nœuds, plateau à cendres, bol de terre et ses braises, valve, flexible de cuir qui serpente sur la natte et son
embout), la darbouka debout (corps de laiton gravé de losanges de nacre, frises de cuivre, peau crème, cercle d'acier et tendeurs), la tawla
ouverte (caisse de bois aux bords relevés, charnières de laiton, pions crème et terre cuite en piles, deux dés). Origine : le centre de la natte,
au sol de la natte ; le damier peint de la tawla et la natte restent dans le TSX."""
from _lib import *

GLAZE, GLAZE_D, BRASS, BRASS_D, COPPER, CLAY_D, COAL, EMBER, LEATHER_D, WOOD_D = 0x2a8f94, 0x1f6f74, 0xd9a84a, 0xb98a38, 0xc0663a, 0x8a4a28, 0x2a2420, 0xe0602a, 0x7a3e1c, 0x4f2f1a
SKIN, SILVER, PEARL, WOOD, SUGAR, CLAY = 0xe6cf9c, 0xc8c6bc, 0xf2ead8, 0x8a5a30, 0xf6f0e2, 0x8a4a28

reset()
# ===== le narguilé (dans son repère, puis posé à -0,7 / -0,15, tourné de 0,5, agrandi de 1,15)
i0 = begin()
lathe('hk_pied', [(0.0001, 0.0), (0.075, 0.0), (0.078, 0.01), (0.06, 0.02), (0.0001, 0.022)], (0, 0, 0), BRASS_D, seg=32)
lathe('hk_vase', [(0.0001, 0.018), (0.062, 0.018), (0.09, 0.04), (0.108, 0.09), (0.104, 0.13), (0.08, 0.17), (0.05, 0.205), (0.034, 0.232), (0.036, 0.25), (0.0001, 0.25)],
      (0, 0, 0), GLAZE, seg=36)
recolor(last(), lambda r, y, nr, ny: GLAZE_D if y < 0.05 else (BRASS if 0.115 < y < 0.128 else None))
for k in range(10):  # la frise dorée de la panse : des gouttes en relief
    t = k / 10 * math.tau
    ell('hk_goutte', (0.012, 0.022, 0.01), (math.cos(t) * 0.103, 0.1, math.sin(t) * 0.103), BRASS, rot=(0, -t, 0), seg=8)
for y, r in ((0.04, 0.09), (0.15, 0.094)):
    torus('hk_bague', r, 0.006, (0, y, 0), BRASS, seg=32, minor=5)
torus('hk_col', 0.035, 0.009, (0, 0.25, 0), BRASS, seg=18, minor=6)
lathe('hk_tige', [(0.0001, 0.24), (0.024, 0.24), (0.02, 0.27), (0.034, 0.3), (0.018, 0.33), (0.015, 0.35), (0.03, 0.37), (0.015, 0.39), (0.016, 0.42),
                  (0.032, 0.44), (0.02, 0.47), (0.016, 0.52), (0.0001, 0.52)], (0, 0, 0), BRASS, seg=16)
lathe('hk_plateau', [(0.0001, 0.0), (0.1, 0.0), (0.108, 0.012), (0.1, 0.014), (0.03, 0.006), (0.0001, 0.006)], (0, 0.425, 0), BRASS_D, seg=36)
lathe('hk_bol', [(0.0001, 0.0), (0.02, 0.0), (0.034, 0.03), (0.052, 0.07), (0.058, 0.08), (0.05, 0.082), (0.03, 0.05), (0.0001, 0.046)], (0, 0.52, 0), CLAY_D, seg=24)
cyl('hk_alu', 0.05, 0.006, (0, 0.598, 0), SILVER, seg=24)
for k, (x, z) in enumerate([(0.015, 0.0), (-0.02, 0.012), (0.0, -0.022)]):
    rock(f'hk_braise{k}', (x, 0.612, z), (0.019, 0.013, 0.017), EMBER if k == 0 else COAL, seed=k + 2, bump=0.2)
# la valve et le départ du flexible
cyl('hk_valve', 0.009, 0.07, (0.05, 0.4, 0), BRASS, rot=(0, 0, math.pi / 2), seg=8)
ell('hk_valve_b', (0.014, 0.014, 0.014), (0.088, 0.4, 0), BRASS, seg=8)
tube('hk_flexible', [(0.03, 0.41, 0), (0.13, 0.41, 0.05), (0.22, 0.26, 0.11), (0.27, 0.07, 0.15), (0.34, 0.022, 0.25), (0.3, 0.022, 0.37), (0.18, 0.022, 0.4), (0.1, 0.022, 0.31)],
     0.015, LEATHER_D, seg=8, steps=5)
o = cyl('hk_embout', 0.014, 0.11, (0.075, 0.025, 0.28), WOOD_D, seg=10, r_top=0.009)
turn(o, (math.pi / 2, 0, 0.7))
o = cyl('hk_embout_b', 0.019, 0.022, (0.1, 0.025, 0.31), BRASS, seg=10)
turn(o, (math.pi / 2, 0, 0.7))
end(i0, (-0.7, 0, -0.15), (0, 0.5, 0), 1.15)
# ===== la darbouka debout
i0 = begin()
lathe('db_corps', [(0.0001, 0.0), (0.06, 0.0), (0.063, 0.012), (0.042, 0.03), (0.03, 0.09), (0.034, 0.15), (0.06, 0.22), (0.105, 0.28), (0.119, 0.3), (0.12, 0.314), (0.0001, 0.314)],
      (0, 0, 0), BRASS_D, seg=36)
recolor(last(), lambda r, y, nr, ny: COPPER if 0.07 < y < 0.08 else None)  # une bande gravée au col
# les losanges de nacre sur la coupe
for k in range(12):
    t = k / 12 * math.tau
    for j, (y, rr) in enumerate(((0.235, 0.075), (0.27, 0.102))):
        o = rbox('db_nacre', (0.022, 0.022, 0.006), (math.cos(t + j * 0.26) * (rr + 0.004), y, math.sin(t + j * 0.26) * (rr + 0.004)), PEARL, r=0.003, seg=2)
        turn(o, (0, -(t + j * 0.26) + math.pi / 2, math.pi / 4))
for y, r in ((0.115, 0.034), (0.2, 0.058)):
    torus('db_frise', r + 0.004, 0.008, (0, y, 0), COPPER, seg=28, minor=6)
cyl('db_peau', 0.117, 0.01, (0, 0.322, 0), SKIN, seg=36)
torus('db_cercle', 0.122, 0.009, (0, 0.322, 0), SILVER, seg=36, minor=6)
for k in range(6):
    a = k / 6 * math.tau + 0.3
    cyl('db_tendeur', 0.008, 0.06, (math.cos(a) * 0.124, 0.29, math.sin(a) * 0.124), SILVER, seg=6)
    ell('db_ecrou', (0.012, 0.01, 0.012), (math.cos(a) * 0.124, 0.262, math.sin(a) * 0.124), SILVER, seg=8)
end(i0, (0.2, 0, 0.07), (0, 0.4, 0), 1.25)
# ===== la tawla ouverte
i0 = begin()
rbox('tw_fond', (0.5, 0.03, 0.32), (0, 0.015, 0), WOOD, r=0.012, seg=3)
for s in (-1, 1):
    rbox('tw_bord', (0.5, 0.026, 0.024), (0, 0.04, s * 0.148), WOOD_D, r=0.01, seg=3)
    rbox('tw_bord', (0.024, 0.026, 0.3), (s * 0.238, 0.04, 0), WOOD_D, r=0.01, seg=3)
rbox('tw_barre', (0.028, 0.024, 0.3), (0, 0.04, 0), WOOD_D, r=0.01, seg=3)
for z in (-0.1, 0.1):
    rbox('tw_charniere', (0.034, 0.014, 0.04), (0, 0.055, z), BRASS, r=0.006, seg=2)
# les pions : des piles crème et terre cuite, à rebord bombé
def stack(x, z, n, col):
    for i in range(n):
        lathe('tw_pion', [(0.0001, 0.0), (0.02, 0.0), (0.022, 0.005), (0.02, 0.011), (0.008, 0.012), (0.0001, 0.011)], (x, 0.036 + i * 0.0118, z), col, seg=16)
stack(-0.2, -0.105, 4, SUGAR)
stack(0.09, 0.105, 3, SUGAR)
stack(0.2, -0.105, 4, CLAY)
stack(-0.12, 0.105, 3, CLAY)
stack(-0.045, 0.0, 1, SUGAR)
for k, (x, z, r) in enumerate([(0.07, -0.02, 0.4), (0.1, 0.03, -0.3)]):
    rbox('tw_de', (0.02, 0.02, 0.02), (x, 0.046, z), SUGAR, r=0.005, seg=2, rot=(0, r, 0))
    for dy, dx, dz in ((0.0101, 0.0, 0.0), (0.0, 0.0101, 0.004), (0.0, 0.0101, -0.004)):
        ell('tw_point', (0.0028, 0.0028, 0.0028), (x + dx * math.cos(r), 0.046 + dy, z - dx * math.sin(r) + dz * math.cos(r)), 0x2a2420, seg=6)
end(i0, (0.75, 0, 0.0), (0, 0.12, 0))
kinds(hk_pied='metal', hk_bague='metal', hk_col='metal', hk_tige='metal', hk_plateau='metal', hk_valve='metal', hk_flexible='leather', hk_embout='wood',
      db_corps='metal', db_frise='metal', db_cercle='metal', db_tendeur='metal', db_peau='leather', tw_fond='wood', tw_bord='wood', tw_barre='wood', tw_charniere='metal')
print(save('matcorner', bake=BK(256)))
