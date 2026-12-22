"""Le télégraphe de machines (repère de Telegraph.tsx : pied au sol, le cadran vers +z) : socle de fonte moulé à huit boulons, fût de
laiton à bagues et cannelures, le boîtier du cadran en tambour avec sa lunette, ses vis et ses deux joues, le petit timbre sur le
dessus, une étiquette d'inventaire et un chiffon oublié noué au fût. La face émaillée, la vitre, la poignée d'ordre et l'aiguille de
réponse (elles bougent) restent dans le TSX."""
from _lib import *

reset()
HEAD = 1.38
lathe('socle', [(0.0, 0), (0.34, 0), (0.355, 0.02), (0.35, 0.04), (0.3, 0.08), (0.22, 0.11), (0.0, 0.11)], (0, 0, 0), HULL_D, seg=36, kind='metal')
for k in range(8):
    a = k / 8 * PI * 2 + 0.2
    cyl('boulon', 0.022, 0.03, (math.cos(a) * 0.29, 0.07, math.sin(a) * 0.29), BRASS_D, seg=6, kind='metal')
SHAFT = [(0.24, 0.1), (0.27, 0.14), (0.2, 0.2), (0.13, 0.25), (0.088, 0.3), (0.092, 0.42), (0.114, 0.45), (0.114, 0.48), (0.092, 0.51), (0.082, 0.7), (0.1, 0.93), (0.118, 0.96), (0.118, 0.99), (0.09, 1.02), (0.07, 1.1), (0.075, 1.18), (0.0, 1.18)]
lathe('fut', SHAFT, (0, 0, 0), BRASS, seg=28, kind='metal')
for k in range(8):
    a = k / 8 * PI * 2
    ell('cannelure', (0.014, 0.1, 0.014), (math.cos(a) * 0.084, 0.61, math.sin(a) * 0.084), BRASS_D, seg=8, kind='metal')
# le col qui porte le tambour
cyl('col', 0.09, 0.1, (0, HEAD - 0.36, 0), BRASS_D, r_top=0.06, seg=20, kind='metal')
# le tambour du cadran : une lentille épaisse, deux bourrelets, la lunette et ses vis
cyl('tambour', 0.41, 0.2, (0, HEAD, 0), BRASS, rot=(PI2, 0, 0), seg=48, bevel=0.03, kind='metal')
torus('lunette', 0.39, 0.032, (0, HEAD, 0.1), BRASS_D, rot=(PI2, 0, 0), seg=48, minor=10, kind='metal')
torus('dos_bourrelet', 0.4, 0.025, (0, HEAD, -0.1), BRASS_D, rot=(PI2, 0, 0), seg=48, minor=8, kind='metal')
for k in range(12):
    a = k / 12 * PI * 2
    ell('vis', (0.014, 0.014, 0.01), (math.cos(a) * 0.39, HEAD + math.sin(a) * 0.39, 0.13), BRASS, seg=8, kind='metal')
# les deux joues de part et d'autre (des boîtiers de câble)
for s in (-1, 1):
    ell('joue', (0.05, 0.09, 0.07), (s * 0.43, HEAD, 0), BRASS_D, seg=16, kind='metal')
    ell('joue_bouton', (0.02, 0.025, 0.025), (s * 0.48, HEAD, 0), BRASS, seg=10, kind='metal')
# le petit timbre sur le dessus
cyl('timbre_tige', 0.014, 0.1, (0, HEAD + 0.45, 0), BRASS_D, seg=8, kind='metal')
lathe('timbre', [(0.0, 0), (0.08, 0), (0.085, 0.01), (0.07, 0.04), (0.04, 0.065), (0.0, 0.07)], (0, HEAD + 0.48, 0), BRASS, seg=24, kind='metal')
ell('timbre_bouton', (0.016, 0.016, 0.016), (0, HEAD + 0.555, 0), BRASS_D, seg=10, kind='metal')
# un chiffon de coton noué au fût (trace d'usage : on astique le laiton) et une étiquette d'inventaire
torus('chiffon', 0.1, 0.022, (0, 0.82, 0), 0xe6d2b0, rot=(0.08, 0, 0.05), seg=24, minor=8, kind='fabric')
limb('chiffon_pan', (0.06, 0.8, 0.08), (0.11, 0.62, 0.13), 0.028, 0xe6d2b0, r1=0.012, seg=10, kind='fabric')
limb('chiffon_pan2', (0.02, 0.8, 0.1), (0.02, 0.66, 0.15), 0.022, 0xd8c09a, r1=0.01, seg=10, kind='fabric')
rbox('etiquette', (0.1, 0.06, 0.01), (0, 0.3, 0.098), PAPER, r=0.004, seg=1, rot=(0.12, 0, 0))
rbox('etiquette_txt', (0.07, 0.01, 0.003), (0, 0.305, 0.104), IRON, r=0.002, seg=1, rot=(0.12, 0, 0))
finish('telegraph', 256)
