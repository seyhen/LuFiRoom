"""Le poulpe en peluche de la banquette (repère de Creatures.tsx : assis au pied de l'origine, il regarde vers +z). Grand manteau rond
penché en arrière, joues roses, arcades pour les yeux, huit tentacules dodues qui s'enroulent, bouts clairs et petites ventouses.
Les grands yeux brillants (blanc, pupille, reflet) et le petit sourire."""
from _lib import *

RED_, TIP, DARK, CHEEK = 0xd8404a, 0xf0707a, 0xb02e3c, 0xff9aa8
reset()
F = 'fabric'
ell('base', (0.12, 0.06, 0.12), (0, 0.075, 0), RED_, seg=24, kind=F)
ell('manteau', (0.115, 0.135, 0.115), (0, 0.2, -0.015), RED_, rot=(-0.15, 0, 0), seg=28, kind=F)
ell('taches', (0.06, 0.04, 0.06), (0, 0.3, -0.04), DARK, seg=16, kind=F)
for dx, dz in ((-0.05, -0.06), (0.05, -0.05), (0.0, -0.1)):
    ell('tache_p', (0.02, 0.012, 0.02), (dx, 0.322, dz), DARK, seg=10, kind=F)
for s in (-1, 1):
    ell('arcade', (0.048, 0.05, 0.036), (s * 0.062, 0.195, 0.085), RED_, seg=18, kind=F)
    ell('joue', (0.028, 0.024, 0.024), (s * 0.075, 0.15, 0.08), CHEEK, seg=14, kind=F)
for i in range(8):
    a = i / 8 * PI * 2 + 0.2
    side = 1 if i % 2 else -1
    front = (math.sin(a) + 1) / 2
    ln = 0.19 - front * 0.04 + (i % 3) * 0.015
    c, s = math.cos(a), math.sin(a)
    tx, tz = -s, c
    up = 0.05 if i % 3 == 0 else 0.0
    P = [(c * 0.07, 0.05, s * 0.07),
         (c * (0.07 + ln * 0.55) + tx * side * 0.025, 0.04, s * (0.07 + ln * 0.55) + tz * side * 0.025),
         (c * (0.07 + ln) + tx * side * 0.075, 0.045 + up, s * (0.07 + ln) + tz * side * 0.075),
         (c * (0.07 + ln * 0.92) + tx * side * 0.1, 0.07 + up * 2 + 0.02, s * (0.07 + ln * 0.92) + tz * side * 0.1)]
    limb('bras1', P[0], P[1], 0.04, RED_, seg=14, kind=F)
    limb('bras2', P[1], P[2], 0.03, RED_, seg=12, kind=F)
    limb('bras3', P[2], P[3], 0.022, TIP, seg=12, kind=F)
    # une ventouse claire sous le bout enroulé
    ell('vent', (0.012, 0.012, 0.012), (P[2][0] * 0.5 + P[3][0] * 0.5, P[3][1] - 0.012, P[2][2] * 0.5 + P[3][2] * 0.5), CHEEK, seg=8)
for s_ in (-1, 1):
    ell('oeil', (0.036, 0.04, 0.02), (s_ * 0.062, 0.2, 0.115), CREAM, seg=16)
    ell('pupille', (0.024, 0.028, 0.016), (s_ * 0.062, 0.198, 0.127), IRON, seg=14)
    ell('reflet', (0.008, 0.008, 0.006), (s_ * 0.062 + 0.008, 0.21, 0.141), 0xfaf6ee, seg=8)
tube('sourire', [(math.cos(t) * 0.018, 0.135 - math.sin(t) * 0.014, 0.118 + math.sin(t) * 0.004) for t in [PI * k / 8 for k in range(9)]], 0.0045, IRON, seg=6)
finish('octopus', 256)
