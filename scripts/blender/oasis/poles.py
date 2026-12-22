"""Les deux perches de l'auvent de l'oasis, en un seul modèle (repère de la pièce) : perches de bois brut à nœuds, ligatures de corde et coiffes
de fer sous la poutre, pierres de calage au pied, le hauban de la perche de devant, sa planchette de tension et son piquet, et la gourde de peau de
chèvre pendue à la poutre (sac bosselé, quatre moignons noués, col ficelé, bouchon, corde). La toile, sa poutre et sa ralingue restent dans le TSX
(elles bougent avec le vent)."""
from _lib import *

POLE, POLE_D, ROPE, IRON, STONE, STONE_D = 0x7c5230, 0x4f3320, 0xd8c69a, 0x3a3836, 0xc2a37a, 0x9a7a56
SKIN, SKIN_D, LEATHER_D = 0xe6cf9c, 0xc4a46c, 0x7a3e1c
BX, BY = -2.97 + 2.5 * 0.92 * math.cos(-0.18), 2.2 + 2.5 * 0.92 * math.sin(-0.18)
TOP = BY - 0.05

reset()
for z in (-0.5, -2.9):
    o = cyl('perche', 0.052, TOP, (BX, TOP / 2, z), POLE, seg=14, r_top=0.042, kind='wood_v')
    paint_obj(o, lambda x, y, zz: POLE_D if int((y + 2) / 0.37) % 3 == 0 and abs(((y + 2) % 0.37) - 0.18) < 0.02 else None)
    for k, y in enumerate((0.55, 1.15)):  # deux nœuds du bois
        ell('noeud', (0.022, 0.03, 0.016), (BX + 0.045 * (1 if k else -0.6), y, z + 0.03 * (1 if k else 1)), POLE_D, seg=10)
    for k in range(3):  # la ligature de corde, trois tours
        torus('ligature', 0.05, 0.012, (BX, TOP - 0.13 - k * 0.025, z), ROPE, seg=18, minor=6, kind='knit')
    lathe('coiffe', [(0.0001, -0.03), (0.05, -0.03), (0.055, 0.0), (0.05, 0.03), (0.0001, 0.032)], (BX, TOP, z), IRON, seg=16, kind='metal')
    for k in range(3):
        a = k * 2.1 + z
        rock(f'cale{k}', (BX + math.cos(a) * 0.12, 0.035, z + math.sin(a) * 0.12), (0.09, 0.045, 0.07), STONE if k % 2 else STONE_D, seed=k + int(z * 3) + 9, bump=0.14, floor=0.0, rot=(0, k * 1.1, 0))
# le hauban : la corde tendue, la planchette de tension, le piquet planté
A = Vector((BX, TOP, -0.5))
P = Vector((BX + 0.8, 0.0, -0.5 + 0.95))
d = P - A
tube('hauban', [tuple(A + d * t) for t in (0.0, 0.5, 1.0)], 0.012, ROPE, seg=6, steps=2, kind='knit')
T = A + d * 0.6
o = rbox('planchette', (0.12, 0.04, 0.05), tuple(T), POLE, r=0.015, seg=3, kind='wood')
ang = math.atan2(-d.z, d.x)
turn(o, (0, ang, math.atan2(d.y, math.hypot(d.x, d.z))))
o = cyl('piquet', 0.027, 0.3, (P.x + 0.04, 0.11, P.z + 0.03), POLE_D, seg=8, r_top=0.02, kind='wood')
turn(o, (0.3, 0, 0.5))
ell('piquet_tete', (0.03, 0.02, 0.03), (P.x + 0.04 - 0.07, 0.245, P.z + 0.075), POLE_D, seg=8)
torus('piquet_noeud', 0.03, 0.01, (P.x + 0.01, 0.06, P.z + 0.01), ROPE, seg=12, minor=5)
# la gourde de peau de chèvre, sous la poutre, à 0,3 de la perche arrière
i0 = begin()
cyl('corde', 0.007, 0.36, (0, 0.0, 0), ROPE, seg=6, kind='knit')
rock('outre', (0, -0.36, 0), (0.12, 0.17, 0.09), SKIN, seed=6, bump=0.06, seg=22, kind='leather')
rock('outre_ventre', (0, -0.42, 0.01), (0.11, 0.1, 0.085), SKIN, seed=2, bump=0.05, seg=18, kind='leather')
ell('outre_couture', (0.006, 0.15, 0.006), (0, -0.34, 0.083), SKIN_D, seg=6)
for x, y, zz, rz in ((-0.07, -0.2, -0.04, 0.6), (0.07, -0.2, 0.04, -0.6), (-0.07, -0.47, 0.03, 2.4), (0.07, -0.47, -0.03, -2.4)):
    o = lathe('moignon', [(0.0001, 0.0), (0.03, 0.0), (0.028, 0.04), (0.02, 0.07), (0.022, 0.08), (0.0001, 0.085)], (x, y, zz), SKIN_D, seg=10, kind='leather')
    turn(o, (0, 0, rz))
    torus('moignon_lien', 0.02, 0.005, (x + math.sin(-rz) * 0.06, y + math.cos(rz) * 0.06, zz), ROPE, seg=10, minor=4)
    turn(last(), (0, 0, rz))
lathe('col', [(0.0001, 0.0), (0.04, 0.0), (0.03, 0.03), (0.028, 0.05), (0.0001, 0.05)], (0, -0.2, 0), LEATHER_D, seg=12, kind='leather')
torus('col_lien', 0.03, 0.007, (0, -0.175, 0), ROPE, seg=12, minor=5)
end(i0, (BX + 0.1, BY - 0.18, -2.6))
kinds(perche='wood_v', noeud='wood', coiffe='metal', cale='stone', hauban='knit', outre='leather', moignon='leather', col='leather')
print(save('poles', bake=BK(256)))
