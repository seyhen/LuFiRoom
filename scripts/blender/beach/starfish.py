"""Une étoile de mer du sable (bras de 1), claire : TSX la teinte et en pose plusieurs (un seul tracé)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _kit import *
reset()
star((0, 0, 0), 1.0, 0xf6e4de, 0xffffff, nseg=40, nr=5)
vc('starfish', ao=0.3, ao_dist=0.5, vary=0)
