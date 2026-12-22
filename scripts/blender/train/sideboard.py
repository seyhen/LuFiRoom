"""Le coin de la commode, contre la paroi de gauche (une seule texture) : la commode d'acajou à deux portes à plates-bandes, marqueterie
et pieds en boule ; le napperon sous le vase ; le bouquet de lilas et de marguerites (le vase de cristal et son eau restent dans le TSX) ;
le cadre doré de l'affiche (l'affiche peinte reste dans le TSX) ; la patère, le trench camel, l'écharpe et le chapeau ; le porte-parapluies
de laiton, ses deux parapluies roulés, la canne, et le plaid plié au sol.
Repère : le pied de la commode (x = -2,58, z = 1,6 dans la pièce) ; la paroi est en x = -0,415, la commode regarde +x."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

CAMEL, CAMEL_D, TWEED = 0xc9a06a, 0xa47c4c, 0x2f6b6b
reset()
# --- la commode ---
rbox('caisse', (0.78, 0.6, 1.28), (0, 0.42, 0), MAHO, r=0.04, seg=5, kind='wood')
rbox('plateau', (0.86, 0.05, 1.36), (0.01, 0.74, 0), MAHO_D, r=0.022, seg=4, kind='wood')
rbox('plateau_jonc', (0.82, 0.02, 1.32), (0.01, 0.709, 0), MAHO_L, r=0.01, seg=3, kind='wood')
rbox('socle', (0.82, 0.09, 1.32), (0, 0.135, 0), MAHO_D, r=0.03, seg=4, kind='wood')
for x in (-0.3, 0.3):
    for z in (-0.56, 0.56):
        ell('pied', (0.055, 0.05, 0.055), (x, 0.05, z), MAHO_D, seg=14, kind='wood')
# deux portes à plates-bandes, leurs boutons, une entrée de serrure, et un tiroir au-dessus
for z in (-0.31, 0.31):
    panel('porte', 0.56, 0.4, (0.39, 0.39, z), MAHO_D, face='x', frame=MAHO_L)
    knob('bouton', 0.43, 0.42, z - math.copysign(0.2, z), BR, r=0.022, axis='x')
panel('tiroir', 1.18, 0.1, (0.39, 0.64, 0), MAHO_D, face='x', frame=MAHO)
for z in (-0.3, 0.3):
    rbox('poignee', (0.03, 0.025, 0.14), (0.43, 0.64, z), BR, r=0.01, seg=3, kind='metal')
rbox('entree', (0.012, 0.05, 0.03), (0.425, 0.48, 0.0), BR, r=0.006, seg=2, kind='metal')
# marqueterie : une étoile de bois clair au milieu de chaque porte (une rosace de losanges)
for z in (-0.31, 0.31):
    for k in range(4):
        rbox('marqueterie', (0.006, 0.1, 0.03), (0.428, 0.36, z), 0xe0b07a, r=0.004, rot=(k * math.pi / 4, 0, 0), seg=1, kind='wood')
# le napperon au crochet sous le vase (ronds festonnés)
vx, vz = -0.02, 0.45
cyl('napperon', 0.15, 0.006, (vx, 0.768, vz), SHEET_W, seg=26, kind='knit')
for k in range(14):
    a = k * math.tau / 14
    ell('napperon_feston', (0.028, 0.004, 0.028), (vx + math.cos(a) * 0.15, 0.768, vz + math.sin(a) * 0.15), SHEET_W, seg=8, kind='knit')

# --- le bouquet (le vase est à y = 0,766 ; les tiges partent de son col) ---
by = 0.766
r = rng(5)
for i in range(11):
    a = i * 2.3
    rr = 0.03 + (i % 3) * 0.04
    tx, tz = math.cos(a) * rr, math.sin(a) * rr
    ty = 0.42 + (i % 2) * 0.05 + r() * 0.03
    tube('tige', [(vx + tx * 0.2, by + 0.16, vz + tz * 0.2), (vx + tx * 0.6, by + 0.3, vz + tz * 0.6), (vx + tx, by + ty - 0.04, vz + tz)], 0.0045, LEAF_G, seg=5)
    if i % 3 != 0:
        # une grappe de lilas : une pointe de fleurons serrés, plus larges en bas
        for k in range(16):
            h = k / 15
            ang = k * 2.4
            rad = 0.026 * (1 - h) + 0.005
            ell('lilas', (0.013 * (1 - h * 0.35),) * 3, (vx + tx + math.cos(ang) * rad, by + ty - 0.06 + h * 0.15, vz + tz + math.sin(ang) * rad),
                LILAC if (k + i) % 4 else 0xa58cc8, seg=6, kind='fabric')
    else:
        # une marguerite : huit pétales autour d'un cœur jaune, un peu tournée vers la pièce
        for k in range(9):
            q = k * math.tau / 9
            ell('marguerite', (0.024, 0.005, 0.01), (vx + tx + math.cos(q) * 0.026, by + ty, vz + tz + math.sin(q) * 0.026), 0xfbf6ea, rot=(0, -q, 0), seg=8, kind='fabric')
        ell('coeur', (0.013, 0.009, 0.013), (vx + tx, by + ty + 0.004, vz + tz), MUST, seg=8, kind='fabric')
    if i % 2 == 0:
        ell('feuille', (0.012, 0.004, 0.05), (vx + tx * 0.7, by + 0.26, vz + tz * 0.7 + 0.02), LEAF_G, rot=(0, -a, 0), seg=8)

# --- le cadre doré de l'affiche (paroi, face +x) : moulure à deux marches, une coquille en haut ---
fx, fy, fz = -0.37, 2.25, -0.05
for s in (-1, 1):
    rbox('cadre_v', (0.045, 1.08, 0.07), (fx, fy, fz + s * 0.39), GOLD, r=0.018, seg=3, kind='metal')
    rbox('cadre_h', (0.045, 0.07, 0.85), (fx, fy + s * 0.53, fz), GOLD, r=0.018, seg=3, kind='metal')
    rbox('cadre_lev_v', (0.03, 0.98, 0.02), (fx + 0.02, fy, fz + s * 0.355), 0xb8893a, r=0.008, seg=2, kind='metal')
    rbox('cadre_lev_h', (0.03, 0.02, 0.73), (fx + 0.02, fy + s * 0.495, fz), 0xb8893a, r=0.008, seg=2, kind='metal')
for k in range(5):
    a = (k - 2) * 0.45
    ell('coquille', (0.02, 0.05, 0.016), (fx + 0.02, fy + 0.57 + math.cos(a) * 0.03, fz + math.sin(a) * 0.04), GOLD, rot=(-a, 0, 0), seg=8, kind='metal')

# --- la patère, le trench camel, l'écharpe bordeaux, le chapeau ---
hx, hy, hz = -0.37, 2.0, 1.15
rbox('patere_platine', (0.02, 0.14, 0.06), (hx, hy + 0.32, hz), MAHO_D, r=0.01, seg=2, kind='wood')
tube('patere', [(hx, hy + 0.32, hz), (hx + 0.08, hy + 0.33, hz), (hx + 0.12, hy + 0.37, hz)], 0.014, BR, seg=8)
ell('patere_bout', (0.02, 0.02, 0.02), (hx + 0.12, hy + 0.38, hz), BR, seg=8, kind='metal')
cx = hx + 0.1
# le trench : épaules arrondies, corps qui s'évase, revers, col relevé, ceinture nouée, boutons, poches, ourlet
ell('epaules', (0.07, 0.07, 0.22), (cx, hy + 0.24, hz), CAMEL, seg=18, kind='fabric')
rbox('corps', (0.11, 0.72, 0.4), (cx, hy - 0.12, hz), CAMEL, r=0.05, seg=4, scale_xz=None, kind='fabric')
rbox('pan_bas', (0.12, 0.26, 0.46), (cx + 0.005, hy - 0.55, hz), CAMEL, r=0.05, seg=4, kind='fabric')
rbox('col', (0.06, 0.1, 0.2), (cx + 0.04, hy + 0.27, hz), CAMEL_D, r=0.03, seg=3, kind='fabric')
for s in (-1, 1):
    rbox('revers', (0.02, 0.24, 0.07), (cx + 0.06, hy + 0.12, hz + s * 0.05), CAMEL_D, r=0.01, rot=(s * 0.25, 0, 0), seg=2, kind='fabric')
    rbox('manche', (0.08, 0.58, 0.09), (cx - 0.005, hy - 0.08, hz + s * 0.2), CAMEL_D, r=0.035, rot=(s * 0.06, 0, 0), seg=3, kind='fabric')
    rbox('poche', (0.02, 0.1, 0.11), (cx + 0.06, hy - 0.4, hz + s * 0.12), CAMEL_D, r=0.008, seg=2, kind='fabric')
rbox('ceinture', (0.125, 0.05, 0.42), (cx + 0.003, hy - 0.3, hz), CAMEL_D, r=0.015, seg=3, kind='fabric')
ell('noeud', (0.03, 0.035, 0.035), (cx + 0.07, hy - 0.3, hz + 0.05), CAMEL_D, seg=10, kind='fabric')
rbox('pan_ceinture', (0.02, 0.16, 0.035), (cx + 0.075, hy - 0.39, hz + 0.07), CAMEL_D, r=0.01, rot=(0.15, 0, 0), seg=2, kind='fabric')
for y in (0.06, -0.06, -0.46, -0.58):
    for s in (-1, 1):
        cyl('bouton_m', 0.013, 0.01, (cx + 0.06, hy + y, hz + s * 0.07), LEATH_D, rot=(0, 0, PI2), seg=10, kind='leather')
# l'écharpe bordeaux à franges épaisses (glands) qui pend du même crochet, devant le trench
rbox('echarpe', (0.016, 0.72, 0.07), (cx + 0.075, hy - 0.06, hz - 0.12), VEL, r=0.008, rot=(0.04, 0, 0), seg=2, kind='knit')
for k in range(3):
    rbox('echarpe_raie', (0.018, 0.025, 0.072), (cx + 0.076, hy - 0.3 - k * 0.05, hz - 0.11), CREAM_W, r=0.006, seg=2, kind='knit')
for k in range(3):
    ell('gland', (0.012, 0.03, 0.012), (cx + 0.075, hy - 0.45, hz - 0.145 + k * 0.025), VEL_D, seg=8, kind='knit')
# le chapeau feutre, accroché au bout de la patère : bord, calotte pincée, ruban
hc = (hx + 0.2, hy + 0.47, hz)
cyl('chapeau_bord', 0.17, 0.016, hc, IRON, rot=(0, 0, -0.3), seg=26, kind='fabric')
lathe('chapeau_calotte', [(0.11, 0), (0.105, 0.06), (0.09, 0.1), (0.04, 0.11), (0.001, 0.095)], hc, 0x34303a, rot=(0, 0, -0.3), seg=22, kind='fabric')
lathe('chapeau_ruban', [(0.113, 0), (0.111, 0.028), (0.108, 0.03), (0.108, 0.0)], hc, VEL, rot=(0, 0, -0.3), seg=22, kind='fabric')

# --- le porte-parapluies (x = -2,62, z = 2,82 dans la pièce) ---
ux, uz = -0.04, 1.22
lathe('porte_parapluies', [(0.001, 0.0), (0.1, 0.0), (0.112, 0.02), (0.1, 0.06), (0.104, 0.4), (0.118, 0.44), (0.118, 0.46), (0.096, 0.46), (0.09, 0.05), (0.001, 0.05)],
      (ux, 0, uz), BR, seg=24, kind='metal')
torus('pp_jonc', 0.106, 0.01, (ux, 0.24, uz), GOLD, seg=24, minor=6, kind='metal')
# parapluie bordeaux roulé : manche, toile serrée en fuseau, sangle, crosse de cuir
pa = (ux + 0.03, 0.05, uz + 0.02)
tube('pb_manche', [(pa[0], 0.06, pa[2]), (pa[0] - 0.05, 0.9, pa[2] + 0.03), (pa[0] - 0.07, 1.12, pa[2] + 0.04)], 0.009, MAHO_D, seg=6)
lathe('pb_toile', [(0.001, 0.0), (0.03, 0.04), (0.038, 0.18), (0.03, 0.38), (0.012, 0.47), (0.001, 0.48)], (pa[0] - 0.012, 0.42, pa[2] + 0.006), 0x6a1f2a, rot=(0, 0, 0.065), seg=14, kind='fabric')
for k in range(4):
    a = k * math.tau / 4
    ell('pb_pli', (0.008, 0.18, 0.008), (pa[0] - 0.02 + math.cos(a) * 0.03, 0.62, pa[2] + 0.01 + math.sin(a) * 0.03), 0x7a2632, rot=(0, 0, 0.065), seg=6, kind='fabric')
rbox('pb_sangle', (0.08, 0.03, 0.08), (pa[0] - 0.02, 0.58, pa[2] + 0.01), LEATH_D, r=0.03, seg=3, kind='leather')
torus('pb_crosse', 0.04, 0.011, (pa[0] - 0.115, 1.12, pa[2] + 0.04), LEATH_D, rot=(PI2, 0, 0), seg=14, minor=6, kind='leather')
# parapluie bleu nuit, pommeau de laiton
pb = (ux - 0.04, uz - 0.03)
lathe('pn_toile', [(0.001, 0.0), (0.026, 0.04), (0.034, 0.16), (0.026, 0.36), (0.01, 0.44), (0.001, 0.45)], (pb[0] + 0.01, 0.42, pb[1]), NAVY_B, rot=(0, 0, -0.05), seg=14, kind='fabric')
cyl('pn_tige', 0.008, 0.36, (pb[0] + 0.04, 1.02, pb[1]), BR, rot=(0, 0, -0.05), seg=6, kind='metal')
ell('pn_pommeau', (0.024, 0.032, 0.024), (pb[0] + 0.05, 1.21, pb[1]), BR, seg=10, kind='metal')
# la canne d'acajou à pommeau de laiton
cyl('canne', 0.011, 1.12, (ux + 0.0, 0.58, uz + 0.08), MAHO, rot=(0.12, 0, 0), seg=8, kind='wood')
ell('canne_pommeau', (0.03, 0.036, 0.03), (ux, 1.15, uz + 0.146), BR, seg=12, kind='metal')
# le plaid de tweed plié au sol, une raie crème, deux glands
px, pz = ux + 0.3, uz - 0.18
rbox('plaid', (0.28, 0.06, 0.2), (px, 0.03, pz), TWEED, r=0.025, rot=(0, 0.4, 0), seg=4, kind='knit')
rbox('plaid_pli', (0.29, 0.03, 0.19), (px + 0.005, 0.075, pz), TWEED, r=0.014, rot=(0, 0.4, 0), seg=3, kind='knit')
for k in (-1, 1):
    rbox('plaid_raie', (0.03, 0.095, 0.205), (px + k * 0.06 * math.cos(0.4), 0.05, pz - k * 0.06 * math.sin(0.4)), CREAM_W, r=0.012, rot=(0, 0.4, 0), seg=2, kind='knit')
save('sideboard', 512, decimate=0.5)
