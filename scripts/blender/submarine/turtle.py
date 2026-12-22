"""La tortue verte qui nage derrière la pièce (repère de out/Reef.tsx, Turtle : le centre de la carapace à l'origine, la tête vers +x) :
une carapace bombée à écailles en relief (une rangée centrale, deux rangées de côté, un bord), le plastron crème, la tête au bec court
et ses yeux, les grandes nageoires avant en ailes, les petites nageoires arrière, la queue ; d'une seule peau (fondue)."""
from _lib import *

reset()
SHELL, SCUTE, RIM, BELLY, SKIN, SPOT, DARK = 0x6a7a3c, 0x7c8c46, 0x56622e, 0xe8dca8, 0x8ea05c, 0xc8d090, 0x1a2a20
ell('carapace', (0.58, 0.22, 0.44), (0, 0.06, 0), SHELL, seg=40)
ell('plastron', (0.52, 0.12, 0.4), (0, -0.1, 0), BELLY, seg=32)
torus('bord', 0.5, 0.035, (0, 0.0, 0), RIM, seg=48, minor=8)
# les écailles : des plaques bombées un peu plus claires, posées sur la carapace
for x in (-0.36, -0.12, 0.12, 0.34):
    q = 1 - (x / 0.58) ** 2
    ell('ecaille', (0.135, 0.022, 0.12), (x, 0.06 + 0.22 * math.sqrt(q) - 0.012, 0), SCUTE, seg=14)
    for s in (-1, 1):
        z = s * 0.22
        q2 = 1 - (x / 0.58) ** 2 - (z / 0.44) ** 2
        if q2 > 0.05:
            ell('ecaille_cote', (0.125, 0.02, 0.1), (x * 0.95, 0.06 + 0.22 * math.sqrt(q2) - 0.014, z), SCUTE, rot=(-s * 0.5, 0, 0), seg=14)
# la tête, le cou, le bec, les yeux
limb('cou', (0.42, -0.01, 0), (0.62, 0.0, 0), 0.1, SKIN, seg=16)
ell('tete', (0.19, 0.12, 0.13), (0.68, 0.01, 0), SKIN, seg=24)
ell('bec', (0.07, 0.05, 0.07), (0.84, -0.02, 0), 0x6a7a40, seg=14)
for s in (-1, 1):
    ell('oeil', (0.032, 0.032, 0.024), (0.76, 0.05, s * 0.09), DARK, seg=12)
    ell('oeil_reflet', (0.01, 0.01, 0.01), (0.775, 0.062, s * 0.108), 0xf0f0e0, seg=6)
    # les grandes nageoires avant, en ailes, et les petites arrière
    limb('nageoire_av', (0.28, -0.03, s * 0.32), (0.48, -0.1, s * 0.92), 0.09, SKIN, r1=0.04, seg=16)
    ell('nageoire_av_tache', (0.05, 0.03, 0.04), (0.4, -0.04, s * 0.62), SPOT, seg=10)
    limb('nageoire_ar', (-0.32, -0.04, s * 0.26), (-0.55, -0.06, s * 0.48), 0.065, SKIN, r1=0.03, seg=14)
    ell('tete_tache', (0.04, 0.025, 0.03), (0.68, 0.1, s * 0.06), SPOT, seg=10)
limb('queue', (-0.55, -0.01, 0), (-0.78, -0.04, 0), 0.06, SKIN, r1=0.02, seg=12)
finish('turtle', 256, blend=0.018)
