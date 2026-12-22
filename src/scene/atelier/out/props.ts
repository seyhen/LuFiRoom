import { far } from '../../materials'
import { skyFade } from '../../outdoor'
import { snowTop } from '../../snowTop'

// Les matériaux des modèles Blender du dehors (scripts/blender/atelier/roofs.py et beings.py), en couleurs de sommets : tout ce qui est posé sur les
// toits voisins partage `prop` (un tracé), le décor lointain `farProp` (son fondu plus large, sa teinte pâle), le ballon et les nuages `sky`.
const paint = (color = 0xffffff, roughness = 0.55) => far(color, { vertexColors: true, roughness })

export const O = {
  prop: skyFade(snowTop(paint(), 0.9, 0.42, 0.82), { c: [0, 0], r0: 7.5, r1: 12.5, below: -4.6 }),
  farProp: skyFade(snowTop(paint(0xeef2ff, 0.7), 0.9, 0.42, 0.82), { c: [0, 0], r0: 9.5, r1: 17.5, below: -4.6 }),
  bird: skyFade(paint(0xffffff, 0.75), { c: [0, 0], r0: 10, r1: 18 }),
  balloon: skyFade(paint(), { c: [0, 0], r0: 11, r1: 22 }),
  cloud: skyFade(paint(0xffffff, 1), { c: [0, 0], r0: 16, r1: 34 }),
}
