"""La hulotte du coin du toit (repère de Creatures.tsx `Owl`, avant l'échelle 1,5 : x vers l'avant, pieds à l'origine). Deux modèles :
`owl` (corps fauve moucheté, plastron clair strié, ailes repliées à rangs de plumes, queue, pattes emplumées et serres) et `owlhead`
(la tête qui tourne : disque facial clair bordé de brun, raie sombre, grands yeux noirs brillants, bec crochu, aigrettes)."""
from _lib import *
TAWNY, TAWNY_D, FAWN, PALE = 0xa07a52, 0x6a4c34, 0xf0dcb4, 0xf4e8d0
r = rng(4)
reset()
ell('corps', (0.11, 0.15, 0.11), (0, 0.15, 0), TAWNY, seg=28, kind='knit')
ell('plastron', (0.07, 0.11, 0.08), (0.05, 0.14, 0), FAWN, seg=22, kind='knit')
for i in range(12):
    y = 0.07 + (i % 6) * 0.03
    z = (-0.035 + (i // 6) * 0.07) + (r() - 0.5) * 0.02
    ell('strie', (0.006, 0.014, 0.006), (0.117 - abs(y - 0.15) * 0.25, y, z), TAWNY_D, seg=6)
for s in (1, -1):
    # l'aile repliée : un corps et trois rangs de plumes arrondies, le bout des rémiges qui dépasse derrière
    ell('aile', (0.1, 0.13, 0.03), (-0.015, 0.16, 0.09 * s), TAWNY_D, rot=(0.1 * s, 0, 0.1), seg=18, kind='knit')
    for row in range(3):
        for k in range(4):
            ell('plume', (0.03, 0.02, 0.012), (0.04 - k * 0.035, 0.22 - row * 0.05, (0.112 + 0.004 * row) * s), TAWNY if (row + k) % 2 else 0x8a6644, rot=(0, 0, 0.3), seg=8)
    ell('remige', (0.06, 0.02, 0.02), (-0.1, 0.06, 0.06 * s), TAWNY_D, rot=(0, 0.2 * s, 0.5), seg=10)
    # la patte emplumée, trois serres
    ell('patte', (0.032, 0.02, 0.024), (0.07, 0.012, 0.04 * s), PALE, seg=10, kind='knit')
    for k in range(3):
        rod('serre', (0.09, 0.012, (0.04 + (k - 1) * 0.012) * s), (0.112, 0.002, (0.04 + (k - 1) * 0.016) * s), 0.0045, 0x3a3028, seg=5, r2=0.002)
ell('queue', (0.04, 0.03, 0.05), (-0.1, 0.035, 0), TAWNY_D, rot=(0, 0, -0.4), seg=12)
# des mouchetures sur le dos et le haut des ailes
for i in range(16):
    a = r() * PI + PI2
    y = 0.08 + r() * 0.16
    ell('moucheture', (0.008, 0.006, 0.008), (math.cos(a) * 0.106, y, math.sin(a) * 0.106 * (1 if i % 2 else -1)), PALE if i % 3 else TAWNY_D, seg=6)
finish('owl', 128)

reset()
ell('tete', (0.098, 0.088, 0.104), (0, 0, 0), TAWNY, seg=26, kind='knit')
ell('raie', (0.08, 0.03, 0.02), (0.01, 0.07, 0), TAWNY_D, seg=12)
for s in (1, -1):
    # chaque moitié du disque facial : une coupe claire autour de l'œil, bordée de brun
    ell('disque_bord', (0.03, 0.068, 0.058), (0.062, -0.006, 0.036 * s), TAWNY_D, seg=18)
    ell('disque', (0.03, 0.06, 0.05), (0.07, -0.006, 0.034 * s), FAWN, seg=18, kind='knit')
    ell('oeil', (0.016, 0.022, 0.022), (0.094, 0.012, 0.036 * s), 0x1c1612, seg=14)
    ell('reflet', (0.004, 0.006, 0.006), (0.107, 0.02, 0.032 * s), 0xffffff, seg=6)
    ell('paupiere', (0.012, 0.008, 0.024), (0.094, 0.034, 0.036 * s), TAWNY, seg=10)
    rod('aigrette', (0.0, 0.07, 0.06 * s), (-0.025, 0.11, 0.075 * s), 0.016, TAWNY_D, seg=8, r2=0.006)
rod('bec', (0.1, -0.01, 0), (0.118, -0.038, 0), 0.012, 0xc8b070, seg=8, r2=0.004)
ell('bec_base', (0.012, 0.014, 0.012), (0.1, -0.008, 0), 0xc8b070, seg=8)
finish('owlhead', 128)
