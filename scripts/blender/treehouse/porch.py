"""Le coin de l'échelle (repère du groupe des bottes dans TreehouseScene : pied à l'origine, avant l'échelle 1,3) : les bottes de
caoutchouc vert, l'une debout avec sa chaussette de laine, l'autre couchée, la boue sèche sur les semelles crantées ; le paillasson
de coco à rayures de laine au pied de l'échelle ; une paire de sabots de bois posés au bord du paillasson."""
from _lib import *
reset()
G, CAP, SOLE, MUD = 0x5f8f4a, 0x4f7a3c, 0xefe0b4, 0x6b5136
s0 = 1.0


def boot(g, sock=False):
    P = lambda v: g.p(v)
    rod('jambe', P((0, 0.13, 0)), P((0, 0.36, 0)), 0.058, G, seg=24, r2=0.064)
    ell('cheville', (0.07, 0.072, 0.066), P((0.0, 0.12, 0)), G, rot=g.r(), seg=20)
    ell('pied', (0.13, 0.055, 0.062), P((0.07, 0.065, 0)), G, rot=g.r(), seg=20)
    ell('bout', (0.07, 0.048, 0.058), P((0.15, 0.052, 0)), CAP, rot=g.r(), seg=18)
    ell('talon', (0.05, 0.05, 0.056), P((-0.045, 0.05, 0)), G, rot=g.r(), seg=16)
    # le revers : un bourrelet plus sombre, ouvert (on voit dedans)
    torus('revers', 0.064, 0.012, P((0, 0.362, 0)), CAP, rot=g.r(), seg=28, minor=8)
    cyl('dedans', 0.054, 0.01, P((0, 0.335, 0)), 0x2e3a28, rot=g.r(), seg=20)
    # la semelle crème crantée, la boue dessous
    ell('semelle', (0.175, 0.022, 0.072), P((0.04, 0.02, 0)), SOLE, rot=g.r(), seg=24)
    for k in range(6):
        rbox('cran', (0.012, 0.01, 0.11), P((-0.08 + k * 0.045, 0.004, 0)), MUD, r=0.004, rot=g.r(), seg=1)
    ell('boue', (0.05, 0.008, 0.04), P((0.1, 0.03, 0.05)), MUD, rot=g.r(), seg=10)
    # la tirette du talon, la languette d'élastique
    rbox('tirette', (0.014, 0.05, 0.03), P((-0.063, 0.34, 0)), CAP, r=0.006, rot=g.r(), seg=2)
    if sock:
        torus('chaussette', 0.047, 0.018, P((0, 0.385, 0)), MUSTARD, rot=g.r(), seg=24, minor=8, )
        ell('chaussette_bout', (0.04, 0.032, 0.035), P((0.012, 0.405, 0.004)), MUSTARD, rot=g.r(), seg=14, )
        for k in range(10):
            a = k / 10 * math.tau
            rod('cote', P((math.cos(a) * 0.064, 0.372, math.sin(a) * 0.064)), P((math.cos(a) * 0.062, 0.4, math.sin(a) * 0.062)), 0.004, MUSTARD_D, seg=4)


boot(Grp((0, 0, 0), ry=-0.6), sock=True)
# la botte couchée : la même, tournée de -0,6 puis posée sur le flanc
c, s = math.cos(-0.6), math.sin(-0.6)
pos = (0.1 * c + 0.34 * s, 0.066, -0.1 * s + 0.34 * c)
g = Grp(pos, ry=-0.6)
M = Euler((0, -0.6, 0), 'XYZ').to_matrix() @ Euler((0, 0, 0), 'XYZ').to_matrix()
# rotation de three [π/2, 0, 0.5] dans le repère tourné de -0,6
class G2:
    def __init__(self, pos, R):
        self.pos, self.M = Vector(pos), R
    def p(self, v):
        return tuple(self.pos + self.M @ Vector(v))
    def r(self, rot=(0, 0, 0)):
        e = (self.M @ Euler(rot, 'XYZ').to_matrix()).to_euler('XYZ')
        return (e.x, e.y, e.z)
R = Euler((0, -0.6, 0), 'XYZ').to_matrix() @ Euler(e3(PI2, 0, 0.5), 'XYZ').to_matrix()
boot(G2(pos, R))
for o in gummy._objs:
    if o.name.startswith(('jambe', 'cheville', 'pied', 'bout', 'talon', 'revers', 'tirette')):
        set_kind(o, 'leather')

# le paillasson de coco : en repère de la pièce, il est en (2,5 ; 1,05) ; le groupe des bottes est en (2,2 ; 2,1) à l'échelle 1,3
mp = ((2.5 - 2.2) / 1.3, 0, (1.05 - 2.1) / 1.3)
k = 1 / 1.3
rbox('paillasson', (0.7 * k, 0.022 * k, 0.96 * k), (mp[0], 0.011 * k, mp[2]), TWINE, r=0.008 * k, kind='fabric')
rbox('coco', (0.62 * k, 0.014 * k, 0.88 * k), (mp[0], 0.02 * k, mp[2]), 0xc8a874, r=0.006 * k, kind='knit')
for i, z in enumerate((-0.28, 0, 0.28)):
    rbox('rayure', (0.52 * k, 0.008 * k, 0.05 * k), (mp[0], 0.027 * k, mp[2] + z * k), TERRA if i == 1 else GREEN, r=0.003 * k, kind='knit')
# les sabots de bois, au bord du paillasson
for j, dz in enumerate((-0.08, 0.06)):
    g = Grp((mp[0] + 0.15, 0, mp[2] + 0.2 + dz), ry=0.3 + j * 0.15)
    lathe('sabot_semelle', [(0.0001, 0.0), (0.05, 0.0), (0.052, 0.02), (0.0001, 0.02)], g.p((0, 0, 0)), CHEST_L, seg=16, kind='wood')
    ell('sabot', (0.11 * k * 1.3 / 1.3, 0.05 * k, 0.048 * k), g.p((0.02, 0.04 * k, 0)), PLANK, rot=g.r(), seg=18, kind='wood')
    cyl('sabot_ouverture', 0.034 * k, 0.01, g.p((-0.025 * k, 0.088 * k, 0)), 0x5a3622, seg=14)
    ell('sabot_fleur', (0.012 * k, 0.012 * k, 0.003), g.p((0.06 * k, 0.07 * k, 0.03 * k)), TERRA, rot=g.r((0.6, 0, 0)), seg=8)
for o in gummy._objs:
    if o.name == 'sabot_semelle':
        o.scale = (1.9 * k, 0.9 * k, 0.9)
finish('porch', 256)
