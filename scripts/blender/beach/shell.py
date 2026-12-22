"""Une coquille Saint-Jacques du sable (demi-largeur 1), blanche : TSX la teinte et la sème par dizaines (un seul tracé)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _kit import *
reset()
scallop((0, 0, 0), 1.0, 0xffffff, 0xe8c4b8, ribs=5)
vc('shell', ao=0.25, ao_dist=0.6, vary=0)
