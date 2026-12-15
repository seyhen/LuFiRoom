"""Le tapis tressé : onze nattes en spirale de 15 cm (du bord au centre), chacune faite d'un bourrelet rond et de maillons obliques en chevrons (le tressage).
Couleurs de la palette de la cabane. Posé à plat, centre à l'origine ; rayon 1,75, hauteur 5 cm."""
from _lib import *
reset()
R, W = 1.75, (22 / 512) * 3.5
COLS = [0xb84f63, 0xf4e4cf, 0x86b294, 0xf4e4cf, 0xdc8593, 0xf4e4cf, 0xc95a6e, 0xf4e4cf, 0x86b294, 0xf4e4cf, 0xdc8593]
lathe('fond', [(0.001, 0.0), (R, 0.0), (R, 0.012), (0.001, 0.012)], (0, 0, 0), 0xb84f63, seg=96)
for i in range(11):
    mid = R - (i + 0.5) * W
    col = COLS[i]
    hw = W / 2
    lathe('natte', [(mid - hw, 0.004), (mid - hw * 0.85, 0.026), (mid - hw * 0.4, 0.04), (mid, 0.044), (mid + hw * 0.4, 0.04), (mid + hw * 0.85, 0.026), (mid + hw, 0.004)], (0, 0, 0), col, seg=max(24, int(mid * 40)))
    n = max(6, round(TAU * mid / 0.1))
    lt = 0xffffff if col != 0xf4e4cf else 0xe0cdb0
    for k in range(n):
        a = k / n * TAU + (i % 2) * 0.5 / n
        tilt = 0.7 if (i + k) % 2 == 0 else -0.7
        ell('maillon', (0.055, 0.02, 0.07), (math.cos(a) * mid, 0.032, math.sin(a) * mid), col, rot=(0, -(a + PI2) + tilt * 0.8, 0), seg=6)
ell('coeur', (0.1, 0.05, 0.1), (0, 0.02, 0), 0xb84f63, seg=12)
save('rug', bake=0)
