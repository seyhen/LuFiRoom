"""Un massif de corail du dehors (premier modèle) : trois coraux branchus rose, orange et menthe, un corail cerveau à sillons, quatre
éponges en tubes mauves, une étoile de mer, des galets. Repère : le centre du massif au sol à l'origine (voir out/Seabed.tsx)."""
from _reef import *

reset()
branch_coral('corail1', (0, -0.1, 0), 0xf08a9a, 0xffb0c0, 3, 1.6)
branch_coral('corail2', (0.7, -0.1, 0.35), 0xffa86a, 0xffd09a, 5, 1.3)
branch_coral('corail3', (-0.55, -0.1, 0.45), 0x8ad8c0, 0xc0f0e0, 8, 1.1, 5)
brain((0.75, -0.06, -0.45), 1.0, 0xc8804a, 0xf0b47a)
sponges((-0.6, -0.1, -0.45), 0xb07ad0, 0x6a3a8a, 2)
star((0.2, 0.0, 0.9), 0.4, 0xf08a3c)
pebbles((0, 0, 0), 11)
finish('reefa', 256)
