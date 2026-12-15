"""Le panier à tricot (à l'échelle 1 : le TSX l'agrandit ×1,5) : coque d'osier ouverte (on voit dedans), tricot plié au fond, deux pelotes, l'écharpe
commencée qui passe le bord et pend dehors, ses franges. La pelote qui se dévide et les aiguilles bougent : elles restent dans KnittingBasket.tsx."""
from _lib import *
reset()
WICKER, WICKER_D, WICKER_L = 0xc98a52, 0x7a4a2a, 0xe8b070
RT, RB, H, T, FOLD = 0.2, 0.16, 0.22, 0.012, 0.12
lathe('coque', [(0.001, 0), (RB, 0), (RT, H), (RT + 0.012, H + 0.012), (RT, H + 0.022), (RT - T, H + 0.008), (RB - T, 0.02), (0.001, 0.02)], (0, 0, 0), WICKER, seg=30, kind='knit')
for i in range(14):
    a = TAU * i / 14
    rbox('tige', (0.024, 0.1, 0.034), (0.19 * math.cos(a), 0.12, 0.19 * math.sin(a)), WICKER_L if i % 2 else WICKER_D, r=0.009, rot=(0, -a, 0), seg=1, kind='wood_v')
torus('rang', 0.178, 0.013, (0, 0.06, 0), WICKER_D, seg=28, minor=6, kind='knit')
torus('jonc', RT, 0.016, (0, H + 0.004, 0), LOG, seg=30, minor=6, kind='leather')
cyl('tricot', 0.17, 0.034, (0, FOLD - 0.017, 0), 0xf4e4cf, seg=24, bevel=0.01, r_top=0.19, kind='knit')
cyl('tricot2', 0.15, 0.03, (0, FOLD + 0.012, 0), 0xdc8593, seg=24, bevel=0.01, kind='knit')
for x, z, c in ((0.075, -0.085, WOOL), (-0.075, -0.08, PINE_L)):
    ell('pelote', (0.068, 0.065, 0.068), (x, FOLD + 0.085, z), c, seg=18, kind='knit')
    torus('fil', 0.068, 0.007, (x, FOLD + 0.085, z), 0xd25c72, rot=(0.9, 0, 0.4), seg=20, minor=5, kind='knit')
# l'écharpe
a = 0.35
out = lambda r, y: (math.cos(a) * r, y, math.sin(a) * r)
pts = [out(0.06, FOLD + 0.02), out(0.12, 0.18), out(0.17, 0.236), out(0.205, 0.255), out(0.228, 0.22), out(0.22, 0.17), out(0.21, 0.11), out(0.206, 0.07)]
side = (-math.sin(a), 0, math.cos(a))
strip('écharpe', pts, side, 0.1, 0.018, 0xe9d6bc, bevel=0.005, kind='knit')
strip('rayure1', [out(0.205, 0.255), out(0.228, 0.22)], side, 0.102, 0.02, 0xd25c72, bevel=0.004, kind='knit')
strip('rayure2', [out(0.222, 0.19), out(0.215, 0.14)], side, 0.102, 0.02, 0xd25c72, bevel=0.004, kind='knit')
for i in (-2, -1, 0, 1, 2):
    q = (out(0.206, 0.07)[0] + side[0] * i * 0.02, 0.048, out(0.206, 0.07)[2] + side[2] * i * 0.02)
    cyl('frange', 0.007, 0.045, q, 0xd25c72, seg=6)
save('knitbasket', bake=256, normal=0.4, pattern=0.15, bake_ao=0.3)
