"""Le capybara du baquet de yuzus : deux modèles, le corps (capy_body) et la tête (capy_head), qui respirent séparément dans Capybara.tsx.
Repère : celui du capybara dans le TSX, avant l'échelle SIZE (1,45) : museau vers +x, pied du baquet à l'origine, l'eau à y = 0,248.
Le corps fond en une seule peau (dos rond, épaules, cou, deux pattes avant posées sur le bord du baquet) ; la tête garde ses volumes
(crâne, long museau carré, truffe et narines, lèvre, paupières fermées, joues, petites oreilles creusées). Le yuzu sur la tête reste dans le TSX."""
import math, os
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
FUR, FUR_L, FUR_D, BELLY = 0xa8743f, 0xb98650, 0x7a5030, 0xc29a6a
NOSE, LID, PINK, CLAW = 0x3e2c22, 0x4a3426, 0xc98a6a, 0x5a4232

# ---- le corps : une peau fondue
reset()
ell('croupe', (0.27, 0.24, 0.235), (-0.1, 0.29, 0), FUR, seg=28, kind='fabric')
ell('dos', (0.22, 0.13, 0.19), (-0.1, 0.42, 0), 0x9c6a3a, seg=24, kind='fabric')
ell('epaules', (0.21, 0.2, 0.215), (0.08, 0.37, 0), FUR, seg=28, kind='fabric')
ell('cou', (0.14, 0.13, 0.15), (0.13, 0.5, 0), FUR, seg=24, kind='fabric')
ell('poitrail', (0.12, 0.14, 0.15), (0.22, 0.3, 0), BELLY, seg=20, kind='fabric')
# les pattes avant : bras qui vont poser les mains sur le bord du baquet (rayon 0,43, haut 0,347), devant de chaque côté du museau
for s in (-1, 1):
    a = s * 0.62
    hx, hz = math.cos(a) * 0.41, math.sin(a) * 0.41
    link('bras', (0.16, 0.34, s * 0.13), (hx - 0.02, 0.35, hz), 0.055, FUR, r1=0.045, seg=14, kind='fabric')
    ell('main', (0.06, 0.035, 0.05), (hx + 0.01, 0.36, hz), FUR_L, rot=(0, -a, 0), seg=16, kind='fabric')
n = export(os.path.join(OUT, 'capy_body.glb'), bake=BAKE, blend=0.022, bake_ao=0.35, normal=0.5, pattern=0.3)
print('capy_body', n, 'faces')

# ---- la tête : volumes posés, détails nets
reset()
ell('crane', (0.17, 0.14, 0.14), (0.12, 0.62, 0), FUR, rot=(0, 0, -0.15), seg=28, kind='fabric')
ell('museau', (0.2, 0.13, 0.125), (0.3, 0.575, 0), FUR, rot=(0, 0, -0.06), seg=28, kind='fabric')
rbox('chanfrein', (0.2, 0.17, 0.21), (0.38, 0.565, 0), FUR, r=0.075, seg=6, rot=(0, 0, -0.08), kind='fabric')
# la truffe large et ses deux narines en virgule, la lèvre fendue, le menton
rbox('truffe', (0.05, 0.11, 0.15), (0.47, 0.585, 0), NOSE, r=0.024, seg=5, rot=(0, 0, -0.12))
for s in (-1, 1):
    ell('narine', (0.012, 0.03, 0.014), (0.496, 0.598, s * 0.036), 0x241a14, rot=(s * 0.4, 0, -0.1), seg=10)
    ell('joue', (0.1, 0.085, 0.055), (0.22, 0.56, s * 0.095), FUR, seg=20, kind='fabric')
    ell('rose', (0.032, 0.02, 0.01), (0.24, 0.56, s * 0.146), PINK, rot=(0, s * 0.35, 0), seg=12)
    # les yeux fermés : un bourrelet de paupière à peine plus clair, la fente sombre en arc (un œil qui sourit)
    ell('orbite', (0.06, 0.035, 0.03), (0.17, 0.685, s * 0.108), FUR_L, rot=(0, s * 0.25, -0.15), seg=16)
    sweep('cil', [(0.135, 0.684, s * 0.131), (0.17, 0.697, s * 0.134), (0.205, 0.684, s * 0.128)], 0.0085, LID, seg=8, sub=5)
    # les petites oreilles rondes, plaquées en arrière, creusées d'une conque plus sombre
    ell('oreille', (0.045, 0.042, 0.026), (0.0, 0.74, s * 0.1), FUR_D, rot=(s * 0.3, 0, 0.3), seg=16)
    ell('conque', (0.028, 0.026, 0.01), (0.012, 0.742, s * 0.118), 0x5a3a24, rot=(s * 0.3, 0, 0.3), seg=12)
ell('levre', (0.075, 0.03, 0.085), (0.41, 0.49, 0), FUR_L, seg=18, kind='fabric')
link('fente', (0.468, 0.52, 0), (0.47, 0.475, 0), 0.006, LID, seg=6)
ell('menton', (0.08, 0.045, 0.08), (0.33, 0.475, 0), BELLY, seg=18, kind='fabric')
n = export(os.path.join(OUT, 'capy_head.glb'), bake=BAKE, bake_ao=0.3, normal=0.4, pattern=0.25)
print('capy_head', n, 'faces')
