"""Le guéridon de lecture du café, passe 3 : plateau de marbre veiné (matière « marble » cuite en texture) au chant en doucine ;
jupe de fonte moulurée à pendentifs de laiton ; colonne tournée à perles, bagues et feuilles d'acanthe ; trois pieds à volute et
patins de laiton ; livre au cuir cuit ; tasse, soucoupe et théière de porcelaine à perles. Repère : le pied de la table à l'origine."""
from deco import *

IRON, BRASS, MARBLE = 0x1f1a22, 0xe0a93c, 0xf1e9dc
CREAM, TEAL, WINE, MUSTARD, STEEL = 0xfff1d8, 0x1fa6bd, 0x9a2a3a, 0xe0a52e, 0xe3e9ee
TAU = math.tau

# ---------------- le plateau (512 px : pièce maîtresse)
reset()
lathe('plateau', [(0.0001, 0.73), (0.40, 0.73), (0.43, 0.733), (0.445, 0.742), (0.458, 0.74), (0.478, 0.752), (0.489, 0.772), (0.486, 0.788), (0.47, 0.8), (0.45, 0.805), (0.0001, 0.805)],
      (0, 0, 0), MARBLE, seg=64, kind='marble')
torus('jonc', 0.436, 0.009, (0, 0.8056, 0), BRASS, seg=64, minor=6, kind='metal')
lathe('rond', [(0.038, 0.8052), (0.038, 0.809), (0.054, 0.809), (0.054, 0.8052)], (-0.3, 0, 0.29), 0xc9b29a, seg=24)
print('plateau', save('gueridon_top', bake=256, pattern=0.5))

# ---------------- le pied (128 px) : une colonne en balustre sur trois pattes en S, boules de laiton aux pieds
reset()
lathe('jupe', [(0.0001, 0.60), (0.17, 0.60), (0.25, 0.615), (0.30, 0.64), (0.322, 0.665), (0.335, 0.69), (0.338, 0.735), (0.0001, 0.738)], (0, 0, 0), IRON, seg=40)
torus('galon', 0.322, 0.022, (0, 0.662, 0), BRASS, seg=48, minor=10)
for i in range(8):
    a = i / 8 * TAU
    ell('pendentif', (0.036, 0.055, 0.036), (math.cos(a) * 0.29, 0.585, math.sin(a) * 0.29), BRASS, seg=10)
lathe('colonne', [(0.0001, 0.12), (0.12, 0.12), (0.125, 0.2), (0.1, 0.26), (0.062, 0.31), (0.06, 0.36), (0.11, 0.43), (0.125, 0.48), (0.11, 0.53), (0.06, 0.58), (0.058, 0.63),
                  (0.1, 0.66), (0.19, 0.69), (0.0001, 0.74)], (0, 0, 0), IRON, seg=32)
for y, R, r in ((0.31, 0.07, 0.024), (0.585, 0.07, 0.024), (0.205, 0.125, 0.022)):
    torus('bague', R, r, (0, y, 0), BRASS, seg=28, minor=10)
for i in range(3):
    a = i / 3 * TAU + 0.5
    P = lambda x, y, z=0: rot_y((x, y, z), a)
    tube('pied%d' % i, [P(0.09, 0.3), P(0.2, 0.3), P(0.3, 0.22), P(0.36, 0.12), P(0.38, 0.075)], 0.052, IRON, seg=12, r_end=0.044)
    ell('epaule%d' % i, (0.07, 0.07, 0.07), P(0.11, 0.29), IRON, seg=12)
    ell('boule%d' % i, (0.07, 0.07, 0.07), P(0.385, 0.07), BRASS, seg=12)
print('pied', save('gueridon_base', bake=128))

# ---------------- le livre (cuir cuit)
reset()
rbox('couverture', (0.48, 0.02, 0.32), (0, 0.01, 0), WINE, r=0.01, kind='leather')
for s in (-1, 1):
    rbox('pages%d' % s, (0.215, 0.034, 0.295), (s * 0.115, 0.034, 0), CREAM, r=0.012, rot=(0, 0, -s * 0.07))
    rbox('tranche%d' % s, (0.01, 0.024, 0.28), (s * 0.2275, 0.0245, 0), MUSTARD, r=0.004, rot=(0, 0, -s * 0.07), seg=2, kind='metal')
rbox('dos', (0.02, 0.04, 0.3), (0, 0.034, 0), WINE, r=0.009, kind='leather')
for sx in (-1, 1):
    for sz in (-1, 1):
        ell('coin', (0.03, 0.011, 0.03), (sx * 0.232, 0.016, sz * 0.147), MUSTARD, seg=8, kind='metal')
rbox('signet', (0.02, 0.007, 0.12), (0.02, 0.005, 0.21), MUSTARD, r=0.003, rot=(0, 0.15, 0), seg=2)
ell('gland', (0.012, 0.008, 0.02), (0.0295, 0.005, 0.282), MUSTARD, seg=8)
print('livre', save('book', bake=128))

# ---------------- la vaisselle : perles dorées, filets, bandeaux
SAUCER = [(0.0001, 0), (0.04, 0), (0.062, 0.007), (0.08, 0.018), (0.084, 0.026), (0.078, 0.029), (0.072, 0.018), (0.052, 0.0105), (0.0001, 0.0095)]
def dots(n, R, y, r, col):
    for i in range(n):
        a = i / n * TAU
        ell('perle', (r, r, r), (math.cos(a) * R, y, math.sin(a) * R), col, seg=6)
reset()
lathe('soucoupe', SAUCER, (0, 0, 0), CREAM, seg=32)
torus('liseré', 0.074, 0.004, (0, 0.0175, 0), TEAL, seg=32, minor=5)
dots(16, 0.0825, 0.027, 0.004, MUSTARD)
print('soucoupe', save('saucer', bake=128))

reset()
lathe('soucoupe', SAUCER, (0, 0, 0), CREAM, seg=32)
torus('liseré', 0.074, 0.004, (0, 0.0175, 0), TEAL, seg=32, minor=5)
dots(16, 0.0825, 0.027, 0.004, MUSTARD)
cup = lathe('tasse', [(0.0001, 0.0115), (0.026, 0.0115), (0.032, 0.0108), (0.038, 0.0135), (0.045, 0.035), (0.0505, 0.065), (0.0525, 0.0795), (0.049, 0.082),
                      (0.0452, 0.0795), (0.0435, 0.0795), (0.0405, 0.065), (0.036, 0.035), (0.0335, 0.0205), (0.0001, 0.0205)], (0, 0, 0), TEAL, seg=32)
recolor(cup, lambda r, y, nr, ny: CREAM if (nr < -0.2 or (ny > 0.3 and y < 0.03)) else None)
tube('anse', [(0.045, 0.07, 0), (0.075, 0.078, 0), (0.095, 0.056, 0), (0.08, 0.036, 0), (0.044, 0.035, 0)], 0.0115, TEAL, seg=8)
torus('filet', 0.0515, 0.004, (0, 0.074, 0), MUSTARD, seg=32, minor=5)
torus('filet2', 0.046, 0.004, (0, 0.042, 0), CREAM, seg=32, minor=5)
dots(14, 0.0483, 0.058, 0.0045, MUSTARD)
ell('cuilleron', (0.016, 0.005, 0.011), (-0.03, 0.0195, 0.062), STEEL, rot=(0, 0.35, 0), seg=10, kind='metal')
tube('manche', [(-0.017, 0.0205, 0.064), (0.02, 0.0225, 0.059), (0.06, 0.0225, 0.047), (0.078, 0.0245, 0.039)], 0.0045, STEEL, seg=6, r_end=0.006, kind='metal')
print('tasse', save('teacup', bake=128))

reset()
tp = lathe('ventre', [(0.0001, 0), (0.04, 0), (0.06, 0.018), (0.076, 0.055), (0.072, 0.09), (0.054, 0.115), (0.046, 0.123), (0.05, 0.128),
                      (0.043, 0.134), (0.032, 0.142), (0.013, 0.15), (0.0001, 0.152)], (0, 0, 0), TEAL, seg=32)
recolor(tp, lambda r, y, nr, ny: CREAM if 0.124 < y < 0.136 else None)
torus('bandeau', 0.0765, 0.006, (0, 0.055, 0), CREAM, seg=32, minor=6)
torus('bandeau2', 0.071, 0.005, (0, 0.092, 0), MUSTARD, seg=32, minor=5)
torus('pied', 0.044, 0.008, (0, 0.007, 0), CREAM, seg=24, minor=6)
dots(16, 0.0755, 0.075, 0.0055, CREAM)
ell('bouton', (0.02, 0.019, 0.02), (0, 0.157, 0), BRASS, seg=10, kind='metal')
tube('bec', [(0.058, 0.035, 0), (0.095, 0.055, 0), (0.12, 0.09, 0), (0.14, 0.138, 0)], 0.026, TEAL, seg=10, r_end=0.012)
tube('anse', [(-0.062, 0.103, 0), (-0.1, 0.11, 0), (-0.118, 0.072, 0), (-0.098, 0.038, 0), (-0.066, 0.03, 0)], 0.0125, TEAL, seg=8)
print('théière', save('teapot', bake=128))
