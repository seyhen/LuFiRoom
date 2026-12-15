"""Les deux chaussettes de Noël, pendues à leurs crochets dorés sous le manteau. Origine : celle de la cheminée (repère du groupe Fireplace) ;
la canneberge à gauche (pied vers -x), la verte à droite (pied vers +x)."""
from _lib import *
reset()
def sock(x0, s, col, stripe, tilt):
    c, sn = math.cos(tilt), math.sin(tilt)
    P = lambda px, py, pz=0.0: (x0 + s * px * c - py * sn, 1.66 + py * c + s * px * sn, 0.45 + pz)
    tube('jambe', [P(0, -0.09), P(0, -0.3), P(0, -0.42)], [0.085, 0.082, 0.078], col, seg=14, kind='knit')
    ell('cheville', (0.08, 0.08, 0.08), P(0, -0.43), col, seg=14, kind='knit')
    tube('pied', [P(0.0, -0.45), P(0.08, -0.5), P(0.19, -0.52)], [0.078, 0.075, 0.062], col, seg=14, kind='knit')
    ell('talon', (0.075, 0.085, 0.078), P(-0.01, -0.5), 0xfff3dc, seg=14, kind='knit')
    ell('bout', (0.068, 0.066, 0.066), P(0.2, -0.52), 0xfff3dc, seg=14, kind='knit')
    for y in (-0.2, -0.28):
        torus('bande', 0.083, 0.013, P(0, y), stripe, seg=18, minor=6, kind='knit')
    cyl('revers', 0.108, 0.12, P(0, -0.07), 0xfffaf3, seg=20, bevel=0.03, kind='knit')
    torus('revers_c', 0.108, 0.02, P(0, -0.012), 0xfffaf3, seg=20, minor=6, kind='knit')
    ell('crochet', (0.036, 0.036, 0.036), P(0, -0.01, -0.02), GOLD, seg=12)
    torus('boucle', 0.034, 0.007, P(0, -0.05), 0xfff7ef, rot=(PI2, 0, 0), seg=12, minor=5)
sock(-0.86, -1, 0xd25c72, 0xfff3dc, -0.05)
sock(0.88, 1, 0x6db492, 0xd25c72, 0.05)
save('stockings', bake=128, normal=0.6, pattern=0.5)
