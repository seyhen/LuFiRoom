"""Le husky roulé en boule qui dort sur la peau de renne (repère de `Husky`, Husky.tsx : le chien à l'origine, avant sa rotation) :
un boudin lisse pour le corps roulé le long d'un arc de 220° (la selle gris foncé sur le dos, les flancs gris, le ventre
et le poitrail blancs), la hanche ronde et la patte arrière repliée, la collerette blanche gonflée, le cou, les pattes avant tendues sous le
menton, la queue en panache enroulée devant (grise dessus, blanche dessous et au bout), et la tête posée sur les pattes (la calotte grise et
sa raie claire, les taches au-dessus des yeux, le masque blanc, les joues ébouriffées, le museau). Les yeux fermés, la truffe, les oreilles
qui frémissent, le collier et la médaille restent en TSX (le corps respire : ils suivent son groupe). La gamelle et l'os : `huskybowl`."""
import os, math
from _lib import *
BAKE = int(os.environ.get('BAKE', '512'))
GREY, DARK, WHITE = 0x747e8a, 0x535d69, 0xf4f5f7
reset()

R_, Y_, A0, A1 = 0.24, 0.105, 160, 380
F = Vector((-0.7, 0, 0.71)).normalized()
H = Vector((0.06, 0.15, 0.3))
HEAD_RY = math.atan2(-F.z, F.x)
HEAD_RZ = -0.1
HM = Matrix.Translation(H) @ eul(0, HEAD_RY, 0).to_4x4() @ Matrix.Rotation(HEAD_RZ, 4, 'Z')
HMi = HM.inverted()
def tp(p):
    return tuple(HM @ Vector(p))


def ss(a, b, x):
    t = min(1.0, max(0.0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


def lerp_c(a, b, t):
    return mix(a, b, t)


TAIL_PTS = [(-0.17, 0.12, -0.02), (-0.235, 0.11, 0.085), (-0.34, 0.085, 0.24), (-0.37, 0.07, 0.4), (-0.29, 0.065, 0.53), (-0.18, 0.062, 0.59)]
TAIL = curve(TAIL_PTS, 6)


def paint_body(p):
    ang = (math.degrees(math.atan2(p.z, p.x)) + 360) % 360
    open_ = ss(22, 48, ang) * (1 - ss(130, 158, ang))
    torso = 1 - open_
    c = WHITE
    if torso > 0:
        rr = math.hypot(p.x, p.z) - R_
        yy = p.y - Y_
        t = rr * 0.6 + yy * 0.9
        back, saddle = ss(-0.09, -0.03, t), ss(0.07, 0.125, t)
        cc = mix(mix(WHITE, GREY, back), DARK, saddle * 0.8)
        aC = ang if ang < 90 else ang - 360
        cc = mix(cc, WHITE, ss(-20, 18, aC) * 0.9)
        c = mix(WHITE, cc, torso)
    return c


def paint_tail(p):
    best, bu, bp = 1e9, 0, None
    n = len(TAIL)
    for i, q in enumerate(TAIL):
        u = i / (n - 1)
        d = (p - q).length - (0.042 + 0.046 * math.sin(math.pi * u ** 0.75))
        if d < best:
            best, bu, bp = d, u, q
    under = 1 - ss(-0.02, 0.025, p.y - bp.y)
    w = max(under * 0.95, ss(0.8, 0.92, bu))
    return mix(mix(GREY, DARK, ss(0.2, 0.6, bu) * (1 - w) * 0.5), WHITE, w)


def paint_head(p):
    # p dans le repère de la tête
    s = p.y - 0.5 * p.x + 0.035
    g = ss(-0.004, 0.03, s)
    g *= 1 - (1 - ss(0.008, 0.045, abs(p.z))) * ss(-0.02, 0.06, p.x)
    sp = max(0.0, 1 - math.sqrt((p.x - 0.07) ** 2 + (p.y - 0.062) ** 2 + (abs(p.z) - 0.07) ** 2) / 0.045)
    g *= 1 - 0.75 * ss(0, 1, sp)
    return mix(WHITE, GREY, g)


def world(o):
    """Les sommets d'une pièce dans le repère du chien (la pièce est créée à l'origine puis placée)."""
    M = T2B.inverted().to_4x4() @ o.matrix_basis @ T2B.to_4x4()
    return M


def paint(o, fn, head=False):
    M = None
    def f(p, c):
        nonlocal M
        if M is None:
            M = world(o)
        q = M @ Vector(p)
        return fn(HMi @ q) if head else fn(q)
    repaint(o, f)


# le corps roulé : un seul boudin lisse le long de l'arc (plus de perles de sphères), un peu plus gros au milieu
ARC = []
for i in range(13):
    t = i / 12
    a = math.radians(A0 + (A1 - A0) * t)
    across = 0.127 + 0.025 * math.sin(math.pi * t) + 0.012 * t
    ARC.append((math.cos(a) * R_, across * 0.93 + 0.006, math.sin(a) * R_))
def body_r(u):
    return 0.127 + 0.025 * math.sin(math.pi * u) + 0.012 * u
body = [puff('torse', ARC, body_r, GREY, up=0.93, down=0.93, n=72, radial=32, kind='fabric')]
body.append(ell('hanche', (0.125, 0.12, 0.125), (-0.21, 0.125, 0.05), GREY, seg=32, kind='fabric'))
body.append(link('cuisse', (-0.19, 0.1, 0.09), (-0.13, 0.05, 0.19), 0.075, GREY, r1=0.05, seg=24))
body.append(ell('pied_ar', (0.065, 0.04, 0.1), (-0.12, 0.044, 0.215), WHITE, rot=(0, 0.4, 0), seg=16, kind='fabric'))
for (pos, rad) in (((0.19, 0.125, 0.2), (0.13, 0.115, 0.115)), ((0.12, 0.095, 0.255), (0.1, 0.085, 0.09)), ((0.26, 0.105, 0.165), (0.09, 0.085, 0.085))):
    body.append(ell('collerette', rad, pos, WHITE, seg=20, kind='fabric'))
body.append(link('cou', (0.17, 0.125, 0.2), tp((-0.055, -0.025, 0)), 0.105, WHITE, r1=0.095, seg=28))
for i in range(2):
    sx, sz = 0.17 + i * 0.053, 0.2 + i * 0.0525
    ex, ez = sx + F.x * 0.27, sz + F.z * 0.27
    link('patte', (sx, 0.07, sz), (ex, 0.046, ez), 0.052, WHITE, r1=0.042, seg=24)
    ell('patte_bout', (0.062, 0.04, 0.052), (ex + F.x * 0.01, 0.045, ez + F.z * 0.01), WHITE, rot=(0, HEAD_RY, 0), seg=14, kind='fabric')
for o in body:
    paint(o, paint_body)
tail = puff('queue', TAIL_PTS, lambda u: 0.042 + 0.046 * math.sin(math.pi * u ** 0.75), GREY, n=40, radial=18, kind='fabric')
repaint(tail, lambda p, c: paint_tail(Vector(p)))

# la tête, dans son repère (HM), puis le cou qui s'enfonce dans la collerette
def hp(o, loc, R=None):
    M3 = HM.to_3x3()
    return place(o, tuple(HM @ Vector(loc)), M3 @ (R if R is not None else eul()))
head = []
head.append(hp(ell('crane', (0.12, 0.108, 0.112), (0, 0, 0), GREY, seg=28, kind='fabric'), (0, 0, 0)))
head.append(hp(ell('nuque', (0.1, 0.098, 0.105), (0, 0, 0), GREY, seg=24, kind='fabric'), (-0.035, 0.015, 0)))
for s in (-1, 1):
    head.append(hp(ell('joue', (0.08, 0.07, 0.05), (0, 0, 0), WHITE, seg=18, kind='fabric'), (0.03, -0.05, s * 0.082)))
    head.append(hp(ell('touffe', (0.055, 0.04, 0.036), (0, 0, 0), WHITE, seg=14, kind='fabric'), (-0.03, -0.066, s * 0.1), eul(0, s * 0.3, 0.2)))
    head.append(hp(ell('touffe', (0.045, 0.035, 0.032), (0, 0, 0), WHITE, seg=14, kind='fabric'), (-0.07, -0.03, s * 0.09), eul(0, s * 0.5, 0.1)))
head.append(hp(ell('museau', (0.085, 0.055, 0.062), (0, 0, 0), WHITE, seg=20, kind='fabric'), (0.125, -0.04, 0)))
head.append(hp(ell('bout', (0.05, 0.044, 0.046), (0, 0, 0), WHITE, seg=16, kind='fabric'), (0.19, -0.04, 0)))
head.append(hp(ell('menton', (0.07, 0.03, 0.045), (0, 0, 0), WHITE, seg=16, kind='fabric'), (0.12, -0.078, 0)))
for o in head:
    paint(o, paint_head, head=True)
n = export(os.path.join(OUT, 'husky.glb'), bake=BAKE, bake_ao=0.3, normal=0.4, pattern=0.25)
print('husky', n)
