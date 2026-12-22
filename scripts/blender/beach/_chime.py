"""La forme commune des tubes du carillon."""
from _kit import *


def chime(name, tube_c, ring, bead):
    reset()
    bar('fil', (0, 0.01, 0), (0, -0.14, 0), 0.0045, 0xd8c49c, seg=5)
    ell('perle', (0.016, 0.014, 0.016), (0, -0.09, 0), bead, seg=12)
    lathe('tube', [(0.001, -0.62), (0.016, -0.62), (0.02, -0.612), (0.02, -0.142), (0.016, -0.134), (0.001, -0.134)], (0, 0, 0), tube_c, seg=14)
    for y in (-0.17, -0.19, -0.58):
        torus('bague', 0.0205, 0.0045, (0, y, 0), ring, seg=16, minor=6)
    bar('fil2', (0, -0.61, 0), (0, -0.68, 0), 0.004, 0xd8c49c, seg=5)
    scallop((0, -0.70, -0.006), 0.034, 0xfff0e4, 0xf7a993, rot=(PI2, 0, 0), ribs=5)
    vc(name, ao=0.3, ao_dist=0.06)
