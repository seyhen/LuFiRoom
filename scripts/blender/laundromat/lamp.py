"""Le pied de la lampe du comptoir (Counter.tsx, Lamp) : le socle tourné, la panse de céramique menthe et ses deux filets, la tige de
laiton, la douille, l'interrupteur à tirette, le fil. Repère : le pied de la lampe. L'abat-jour plissé (il luit la nuit), l'ampoule, la
lumière et le halo restent dans le TSX."""
from _kit import *

reset()
F = Frame()
F.lathe('socle', [(0.0001, 0), (0.088, 0), (0.092, 0.012), (0.082, 0.026), (0.0001, 0.026)], (0, 0, 0), BRASS, seg=28, kind='metal')
F.lathe('panse', [(0.0001, 0.024), (0.05, 0.024), (0.075, 0.07), (0.072, 0.13), (0.04, 0.185), (0.022, 0.2), (0.0001, 0.2)], (0, 0, 0), LAMP_B, seg=28)
for y in (0.08, 0.12):
    F.torus('filet', 0.075 - (y - 0.08) * 0.1, 0.004, (0, y, 0), WHITE, seg=28, minor=5)
F.cyl('tige', 0.012, 0.14, (0, 0.265, 0), BRASS, seg=12, kind='metal')
F.cyl('bague', 0.02, 0.016, (0, 0.205, 0), BRASS, seg=14, bevel=0.004, kind='metal')
F.cyl('douille', 0.022, 0.034, (0, 0.335, 0), BRASS, seg=14, bevel=0.005, kind='metal')
# la tirette sous l'abat-jour et sa perle
F.cyl('chainette', 0.003, 0.08, (0.05, 0.25, 0.03), BRASS, seg=6)
F.ell('perle', (0.012, 0.014, 0.012), (0.05, 0.205, 0.03), BRASS, seg=10)
# le fil qui sort du socle par l'arrière et tombe du comptoir
F.sweep('fil', [(-0.07, 0.012, 0), (-0.12, 0.008, 0.02), (-0.2, 0.006, 0.05), (-0.27, 0.006, 0.02)], 0.006, 0x3d4a52, seg=6)

n = export(os.path.join(OUT, 'lamp.glb'), bake=BAKE and 128, bake_ao=0.3, normal=0.3, pattern=0.3)
print('lamp', n)
