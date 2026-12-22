"""Le rouge-gorge du nichoir (repère de Creatures.tsx `robinGeo` : x vers l'avant, pattes sur le perchoir à l'origine). Corps brun, le
plastron orange qui couvre le devant de la tête et la poitrine, ventre crème, ailes repliées à liseré clair, queue, bec fin, pattes,
yeux noirs brillants."""
from _lib import *
BROWN, ORANGE, BELLY, BILL = 0x6e5440, 0xe0763a, 0xf0e2cc, 0x3a3028
reset()
ell('corps', (0.078, 0.062, 0.056), (0, 0.07, 0), BROWN, rot=(0, 0, 0.18), seg=22, kind='knit')
ell('ventre', (0.05, 0.035, 0.045), (0.02, 0.04, 0), BELLY, seg=16, kind='knit')
ell('plastron', (0.045, 0.05, 0.046), (0.05, 0.085, 0), ORANGE, seg=18, kind='knit')
ell('tete', (0.046, 0.046, 0.046), (0.055, 0.13, 0), BROWN, seg=20, kind='knit')
ell('face', (0.03, 0.036, 0.04), (0.078, 0.124, 0), ORANGE, seg=16, kind='knit')
rod('bec', (0.095, 0.132, 0), (0.128, 0.128, 0), 0.0075, BILL, seg=8, r2=0.002)
for s in (1, -1):
    ell('oeil', (0.008, 0.009, 0.006), (0.083, 0.142, 0.03 * s), 0x1c1612, seg=10)
    ell('reflet', (0.0025, 0.0025, 0.002), (0.088, 0.146, 0.034 * s), 0xffffff, seg=6)
    ell('aile', (0.062, 0.036, 0.016), (-0.01, 0.08, 0.046 * s), 0x5a4434, rot=(0, 0, 0.25), seg=14, kind='knit')
    ell('liseré', (0.03, 0.008, 0.008), (0.0, 0.075, 0.06 * s), 0xb8a080, rot=(0, 0, 0.25), seg=8)
    rod('patte', (0.005, 0.03, 0.016 * s), (0.012, -0.004, 0.016 * s), 0.0045, BILL, seg=6)
    for k in (-1, 0, 1):
        rod('doigt', (0.012, -0.004, 0.016 * s), (0.028, -0.008, (0.016 + k * 0.008) * s), 0.0025, BILL, seg=5)
rod('queue', (-0.06, 0.075, 0), (-0.135, 0.1, 0), 0.03, BROWN, seg=10, r2=0.018)
finish('robin', 128)
