"""La monture de la lanterne de laiton (origine = le crochet de la poutre, comme le TSX) : crochet et chaîne de fer, toit en deux étages à festons de perles,
bouton, huit baguettes, corolle et goutte du socle. Le corps ajouré (matière lumineuse) reste dans le TSX."""
from _lib import *

BRASS, DULL, IRON = 0xd9a84a, 0xb98a38, 0x3a3836
BODY_Y = -0.62

reset()
torus('crochet', 0.04, 0.009, (0, 0, 0), IRON, seg=20, minor=6, rot=(0, math.pi / 2, 0))
for i in range(5):
    if i % 2:
        squash(torus('maillon', 0.022, 0.0065, (0, -0.05 - i * 0.045, 0), IRON, seg=14, minor=5, rot=(0, 0, math.pi / 2)), 1.5, 1, 1)
    else:
        squash(torus('maillon', 0.022, 0.0065, (0, -0.05 - i * 0.045, 0), IRON, seg=14, minor=5, rot=(math.pi / 2, 0, 0)), 1, 1.5, 1)
# toit : octogone en deux étages
lathe('toit', [(0.0001, -0.42), (0.155, -0.42), (0.15, -0.405), (0.12, -0.37), (0.075, -0.335), (0.03, -0.31), (0.0001, -0.295)], (0, 0, 0), BRASS, seg=8, rot=(0, math.pi / 8, 0))
lathe('toit2', [(0.0001, -0.34), (0.1, -0.34), (0.06, -0.3), (0.0001, -0.285)], (0, 0, 0), BRASS, seg=8, rot=(0, math.pi / 8, 0))
torus('bague_toit', 0.125, 0.014, (0, -0.4375, 0), DULL, seg=8, minor=8)
ell('bouton', (0.032, 0.04, 0.032), (0, -0.29, 0), BRASS, seg=12)
for k in range(8):
    a = math.tau * k / 8
    ell('perle', (0.016, 0.016, 0.016), (0.157 * math.sin(a), -0.425, 0.157 * math.cos(a)), 0xf0c860, seg=8)
    cyl('baguette', 0.009, 0.36, (0.117 * math.sin(a), BODY_Y, 0.117 * math.cos(a)), BRASS, seg=6)
    ell('perle', (0.014, 0.014, 0.014), (0.13 * math.sin(a), -0.81, 0.13 * math.cos(a)), 0xf0c860, seg=8)
torus('bague_bas', 0.105, 0.016, (0, -0.8, 0), DULL, seg=8, minor=8)
lathe('corolle', [(0.0001, -0.83), (0.11, -0.83), (0.118, -0.815), (0.1, -0.8), (0.0001, -0.8)], (0, 0, 0), DULL, seg=8)
lathe('goutte', [(0.0001, -0.96), (0.012, -0.95), (0.05, -0.9), (0.07, -0.86), (0.0001, -0.83)], (0, 0, 0), BRASS, seg=16)
ell('bouton_bas', (0.026, 0.026, 0.026), (0, -0.965, 0), BRASS, seg=10)
kinds(crochet='metal', maillon='metal', toit='metal', bague='metal', bouton='metal', perle='metal', baguette='metal', corolle='metal', goutte='metal')
print(save('lantern', bake=BK(256)))
