"""Le réverbère du coin de rue (out/Surroundings.tsx, StreetLamp) : le socle cannelé, le fût de fonte vert sombre et sa bague, la boule
du haut, la crosse en volute, le chapeau et le fond de la lanterne. Repère : le pied, la crosse vers +x. La lanterne qui s'allume (ses
vitres) reste dans le TSX."""
from _kit import *

IRON_C, IRON_L = 0x2a3236, 0x3a464c
reset()
F = Frame()
F.cyl('socle', 0.17, 0.12, (0, 0.06, 0), IRON_C, seg=20, bevel=0.03)
F.cyl('base', 0.13, 0.36, (0, 0.28, 0), IRON_C, seg=20, r_top=0.1, bevel=0.02)
for k in range(8):
    a = k / 8 * math.tau
    F.box('cannelure', (0.03, 0.3, 0.03), (math.cos(a) * 0.115, 0.26, math.sin(a) * 0.115), IRON_L, r=0.012, seg=2, R3=R(0, -a, 0))
F.torus('bague', 0.1, 0.022, (0, 0.47, 0), IRON_L, seg=20, minor=8)
F.cyl('fut', 0.065, 3.1, (0, 2.0, 0), IRON_C, seg=14, r_top=0.055, kind='metal')
F.torus('bague2', 0.065, 0.02, (0, 2.4, 0), IRON_L, seg=18, minor=8)
F.ell('boule', (0.085, 0.085, 0.085), (0, 3.6, 0), IRON_C, seg=14)
F.ell('pointe', (0.03, 0.06, 0.03), (0, 3.7, 0), IRON_L, seg=10)
# la crosse : un bras qui sort du fût et se termine en volute, la lanterne pend au bout
F.sweep('crosse', [(0.0, 3.45, 0), (0.15, 3.58, 0), (0.33, 3.6, 0), (0.45, 3.55, 0)], 0.03, IRON_C, seg=10)
F.sweep('volute', [(0.04, 3.4, 0), (0.12, 3.36, 0), (0.18, 3.42, 0), (0.14, 3.49, 0), (0.08, 3.46, 0)], 0.016, IRON_C, seg=8)
F.cyl('chapeau', 0.21, 0.14, (0.45, 3.57, 0), IRON_C, seg=4, r_top=0.06, bevel=0.02, R3=R(0, math.pi / 4, 0))
F.ell('fleuron', (0.03, 0.04, 0.03), (0.45, 3.67, 0), IRON_L, seg=10)
F.cyl('fond', 0.12, 0.06, (0.45, 3.17, 0), IRON_C, seg=4, r_top=0.15, bevel=0.012, R3=R(0, math.pi / 4, 0))
for x, z in ((0.315, -0.135), (0.585, -0.135), (0.315, 0.135), (0.585, 0.135)):
    F.cyl('montant', 0.008, 0.3, (x, 3.35, z), IRON_C, seg=6)
n = export(os.path.join(OUT, 'lamppost.glb'), bake=BAKE and 128, bake_ao=0.3, normal=0.3, pattern=0.3)
print('lamppost', n)
