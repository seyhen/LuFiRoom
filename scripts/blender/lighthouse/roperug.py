"""Le tapis rond de cordage cousu en spirale, au milieu de la pièce : des tours de manille bombés, deux tons de chanvre, une couronne
marine et un filet rouge près du bord, des points de couture marine qui traversent les tours, le bout de la corde qui finit en
épissure au bord. Origine : le centre du tapis au sol
(RUG de RopeRug.tsx : rayon 1,5)."""
from _lib import *
reset()
RR, TUBE, STEP = 1.5, 0.046, 0.082
# le fond : une galette basse sous les tours, pour qu'on ne voie pas le plancher entre eux
lathe('fond', [(0.0001, 0.004), (RR - 0.05, 0.004), (RR - 0.03, 0.014), (0.0001, 0.016)], (0, 0, 0), ROPE_D, seg=72, kind='knit')
r, i = 0.14, 0
while r <= RR - TUBE + 0.001:
    edge = round((RR - TUBE - r) / STEP)
    col = NAVY if edge in (0, 1) else RED if edge == 4 else (ROPE_D if i % 2 else ROPE)
    # un tour : un demi-boudin (profil arrondi) entre r - STEP/2 et r + STEP/2
    prof = [(r - STEP / 2 + 0.003, 0.012)]
    for k in range(1, 8):
        t = k / 8
        prof.append((r - STEP / 2 + 0.003 + t * (STEP - 0.006), 0.012 + math.sin(t * PI) * 0.034))
    prof.append((r + STEP / 2 - 0.003, 0.012))
    lathe('tour', prof, (0, 0, 0), col, seg=max(28, int(r * 64)), kind='knit')
    r += STEP
    i += 1
ell('coeur', (0.11, 0.04, 0.11), (0, 0.02, 0), NAVY, seg=20, kind='knit')
torus('coeur_n', 0.06, 0.014, (0, 0.05, 0), NAVY_D, seg=16, minor=6, kind='knit')
# les points de couture : des brides marine qui traversent les tours, sur huit rayons
for k in range(8):
    a = k / 8 * TAU + 0.2
    for j in range(5):
        rr = 0.35 + j * 0.24
        rbox('point', (0.016, 0.012, 0.07), (math.cos(a) * rr, 0.047, math.sin(a) * rr), NAVY_D, r=0.005, seg=2, rot=(0, -a + PI2, 0), kind='fabric')
# le bout de la corde : une queue qui sort du dernier tour, finie par une épissure et une surliure rouge
a0 = 2.5
P = [(math.cos(a0 - t * 0.3) * (RR - TUBE + t * 0.18), 0.03, math.sin(a0 - t * 0.3) * (RR - TUBE + t * 0.18)) for t in (0, 0.33, 0.66, 1)]
tube('queue', P, 0.04, NAVY, seg=10, kind='knit')
ex, _, ez = P[-1]
ell('epissure', (0.06, 0.04, 0.05), (ex, 0.03, ez), NAVY_D, rot=(0, -a0, 0), seg=12, kind='knit')
torus('surliure', 0.04, 0.012, (P[2][0], 0.03, P[2][2]), RED, rot=eul(0, -a0 + 0.3, PI2), seg=14, minor=6, kind='fabric')
save('roperug', bake=256, normal=0.5, pattern=0.35, bake_ao=0.45)
