"""Un massif de corail du dehors (second modèle) : coraux branchus lilas, jaune et corail, un corail cerveau vert d'eau, trois éponges
en tubes orange, deux étoiles de mer, des galets. Repère : le centre du massif au sol à l'origine (voir out/Seabed.tsx)."""
from _reef import *

reset()
branch_coral('corail1', (0, -0.1, 0), 0xd8a0f0, 0xf0d0ff, 13, 1.5)
branch_coral('corail2', (-0.65, -0.1, 0.3), 0xf4d06a, 0xfff0a8, 17, 1.2)
branch_coral('corail3', (0.6, -0.1, 0.5), 0xff9a6a, 0xffc8a0, 19, 1.0, 5)
brain((-0.7, -0.06, -0.4), 0.9, 0x5a9a80, 0xa8e0c0)
sponges((0.55, -0.1, -0.5), 0xe8a86a, 0x8a4a2a, 7, 3)
star((-0.1, 0.0, 0.85), 1.4, 0xf08a3c)
star((0.95, 0.0, 0.0), 2.6, 0xe86a7a)
pebbles((0, 0, 0), 23)
finish('reefb', 256)
