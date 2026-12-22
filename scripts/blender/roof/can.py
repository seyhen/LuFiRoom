"""L'arrosoir de zinc (il s'incline, c'est WateringCan.tsx qui le tourne) : corps cerclé, ouvert, l'eau dedans, demi-couvercle, anse et poignée,
bec long renforcé d'une entretoise, pomme de laiton tournée vers l'avant. Pied à l'origine, le bec vers +x ; le bout de la pomme est à (0,6 ; 0,4)."""
from _toy import *
reset()
lathe('corps', [(0.001, 0), (0.13, 0), (0.142, 0.012), (0.142, 0.03), (0.134, 0.04), (0.13, 0.12), (0.14, 0.13), (0.14, 0.145), (0.13, 0.155), (0.128, 0.25), (0.137, 0.262), (0.13, 0.275), (0.116, 0.262), (0.114, 0.2)], (0, 0, 0), ZINC, seg=26)
cyl('eau', 0.117, 0.012, (0, 0.2, 0), 0x8cc4d8, seg=20)
# le demi-couvercle, côté dos
bm = [(math.cos(a) * 0.122, math.sin(a) * 0.122) for a in [PI2 + i / 10 * PI for i in range(11)]]
for i in range(10):
    (x0, z0), (x1, z1) = bm[i], bm[i + 1]
    link('dessus', (x0 * 0.5, 0.268, z0 * 0.5), (x1 * 0.96, 0.268, z1 * 0.96), 0.014, ZINC_L, seg=5)
rbox('dessus_b', (0.03, 0.022, 0.236), (-0.005, 0.27, 0), ZINC_L, r=0.009, seg=1)
sweep('anse', [(0.1, 0.27, 0), (0.07, 0.38, 0), (-0.03, 0.42, 0), (-0.13, 0.37, 0), (-0.21, 0.24, 0), (-0.13, 0.1, 0)], 0.018, ZINC_D, seg=9, sub=5)
sweep('manche', [(0.04, 0.4, 0), (-0.03, 0.42, 0), (-0.09, 0.4, 0)], 0.026, TEAK_L, seg=9, sub=4)
sweep('bec', [(0.11, 0.06, 0), (0.2, 0.1, 0), (0.36, 0.24, 0), (0.545, 0.36, 0)], 0.036, ZINC, r1=0.02, seg=10, sub=5)
link('entretoise', (0.12, 0.24, 0), (0.35, 0.235, 0), 0.011, ZINC_D, seg=6)
RP = rot_to((0.86, 0.5, 0))
place(cyl('pomme', 0.026, 0.05, (0, 0, 0), BRASS, seg=16, r_top=0.064), (0.565, 0.373, 0), RP)
place(ell('pomme_f', (0.064, 0.018, 0.064), (0, 0, 0), BRASS_D, seg=16), Vector((0.565, 0.373, 0)) + RP @ Vector((0, 0.026, 0)), RP)
for k in range(7):
    a = k / 6 * math.tau
    q = 0 if k == 6 else 0.036
    place(ell('trou', (0.007, 0.004, 0.007), (0, 0, 0), STEEL, seg=6), Vector((0.565, 0.373, 0)) + RP @ Vector((math.cos(a) * q, 0.042 - 0.008 * (q > 0), math.sin(a) * q)), RP)
rbox('etiquette', (0.012, 0.07, 0.09), (0.0, 0.08, 0.0), CREAM, r=0.004, seg=1)
toy('can', ao=0.45, ao_dist=0.08, edge=0.35)
