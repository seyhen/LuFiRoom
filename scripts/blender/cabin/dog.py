"""Le golden qui dort (repère du chien : museau vers +x, flanc visible en +z, sol à y = 0) : une seule peau fondue (corps, cuisses, pattes, tête, babines,
oreilles tombantes, panache de la queue, mèches du poitrail), puis les détails nets : paupières, truffe, sourire, coussinets, collier et sa médaille.
Dog.tsx lui donne son souffle (échelle du groupe au rythme de state/snore.ts), ses « z » et son rebond."""
from _lib import *
reset()
H, HD, CR, TA, EA, INK = 0xe0ae6c, 0xcf9550, 0xf8e8c8, 0xc48a4a, 0xb0702f, 0x3b2a30
with fused(0.0165, 4):
    ell('corps', (0.37, 0.155, 0.205), (0, 0.155, 0), H, seg=28)
    ell('croupe', (0.23, 0.15, 0.2), (-0.2, 0.155, 0.0), H, seg=22)
    ell('ventre', (0.2, 0.09, 0.09), (0.04, 0.085, 0.17), H, seg=16)
    ell('poitrail', (0.18, 0.14, 0.185), (0.24, 0.135, 0), H, seg=22)
    ell('epaule', (0.12, 0.11, 0.07), (0.2, 0.14, 0.15), H, seg=16)
    ell('hanche', (0.17, 0.11, 0.1), (-0.17, 0.11, -0.14), H, seg=20)
    turn(ell('cuisse', (0.19, 0.135, 0.12), (-0.17, 0.13, 0.155), HD, seg=22), eul(0, 0.15, 0))
    link('pied_ar', (-0.12, 0.055, 0.25), (0.12, 0.048, 0.28), 0.055, CR, 0.052, seg=14)
    for s in (-1, 1):
        link('patte', (0.2, 0.08, s * 0.14), (0.58, 0.05, s * 0.155), 0.068, H, 0.055, seg=14)
        ell('main', (0.075, 0.05, 0.062), (0.6, 0.05, s * 0.157), CR, seg=14)
        for k in (-1, 0, 1):
            ell('doigt', (0.036, 0.034, 0.024), (0.66 - abs(k) * 0.01, 0.04, s * 0.157 + k * 0.036), CR, seg=10)
        # l'oreille : un grand lobe qui tombe et s'étale au sol
        turn(ell('oreille', (0.085, 0.13, 0.04), (0.4, 0.125, s * 0.165), EA, seg=16), eul(-s * 0.7, 0, 0.25))
        ell('oreille_b', (0.09, 0.045, 0.07), (0.375, 0.052, s * 0.225), EA, seg=12)
        ell('joue', (0.085, 0.065, 0.055), (0.52, 0.09, s * 0.075), H, seg=14)
        ell('babine', (0.055, 0.045, 0.042), (0.645, 0.068, s * 0.035), CR, seg=12)
        turn(ell('sourcil', (0.045, 0.026, 0.036), (0.53, 0.182, s * 0.062), HD, seg=10), eul(0, 0, 0.1))
    for k in (-1, 0, 1):
        ell('doigt_ar', (0.036, 0.034, 0.025), (0.165 - abs(k) * 0.01, 0.042, 0.283 + k * 0.036), CR, seg=10)
    ell('tete', (0.155, 0.115, 0.13), (0.465, 0.125, 0), H, seg=24)
    ell('museau', (0.115, 0.06, 0.07), (0.6, 0.095, 0), CR, seg=18)
    ell('raie', (0.1, 0.03, 0.026), (0.53, 0.185, 0), CR, seg=12)
    for i, (x, z) in enumerate(((0.34, 0.12), (0.33, -0.12), (0.38, 0.05), (0.3, 0.16))):
        ell('meche', (0.055, 0.05, 0.035), (x, 0.07, z), CR, seg=10)
    # la queue en panache, enroulée devant la cuisse
    tube('queue', curve([(-0.32, 0.1, -0.02), (-0.44, 0.09, 0.07), (-0.44, 0.075, 0.22), (-0.32, 0.065, 0.33), (-0.16, 0.055, 0.37)], 4), [0.045, 0.05, 0.053, 0.056, 0.059, 0.062, 0.064, 0.066, 0.067, 0.067, 0.066, 0.064, 0.061, 0.056, 0.05, 0.042, 0.03], H, seg=12)
    for (x, y, z) in ((-0.47, 0.05, 0.15), (-0.45, 0.045, 0.27), (-0.36, 0.04, 0.36), (-0.24, 0.04, 0.4)):
        ell('plumet', (0.055, 0.04, 0.05), (x, y, z), CR, seg=10)
soften(gummy._objs[-1], 3)
# la truffe, les paupières closes, le sourire
ell('truffe', (0.034, 0.028, 0.04), (0.708, 0.122, 0), INK, seg=14)
ell('truffe_r', (0.01, 0.006, 0.014), (0.72, 0.146, 0.008), 0x8d7a86, seg=7)
for s in (-1, 1):
    c = Vector((0.555, 0.158, s * 0.092))
    P = []
    for i in range(9):
        t = -1 + i / 4
        P.append((c.x + 0.03 * t + 0.004, c.y - 0.018 * (1 - t * t) + 0.004, c.z + s * (0.012 - 0.03 * t * abs(t) * 0.3 - 0.012 * t)))
    tube('oeil', P, 0.0085, INK, seg=7)
    tube('babine_l', curve([(0.71, 0.092, s * 0.004), (0.695, 0.07, s * 0.03), (0.655, 0.066, s * 0.07), (0.62, 0.08, s * 0.08)], 3), 0.0065, 0x6d4a44, seg=6)
    for k in range(3):
        ell('moustache', (0.006, 0.006, 0.006), (0.665 - k * 0.018, 0.083 + (k % 2) * 0.012, s * (0.072 + k * 0.002)), 0xa87c58, seg=5)
# le collier de feutre, sa boucle et sa médaille en os
P = []
for i in range(25):
    a = i / 24 * TAU
    P.append((0.328 - 0.02 * math.sin(a), 0.128 + 0.152 * math.sin(a), 0.168 * math.cos(a)))
tube('collier', P, 0.021, 0xc9475f, seg=8, cap=False)
with at((0.348, 0.075, 0.178), (0.25, 0.35, 0)):
    turn(cyl('medaille', 0.042, 0.016, (0, -0.025, 0.01), 0xf1c75a, seg=16), eul(PI2, 0, 0))
    turn(torus('med_b', 0.042, 0.006, (0, -0.025, 0.014), 0xffe09a, seg=16, minor=5), eul(PI2, 0, 0))
    ell('med_c', (0.012, 0.014, 0.006), (0, -0.025, 0.021), 0xc9475f, seg=7)
save('dog', polish=True, maxlen=0, ao=0.35, ao_rays=16, ao_dist=0.1, edge=0.1, vary=0.035)
