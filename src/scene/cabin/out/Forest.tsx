import { useMemo } from 'react'
import { seeded } from '../../../math'
import { Batch, type Item } from '../../parts'
import { useVC } from '../models'
import { O } from './materials'
import { snowY } from './ground'

// La forêt : trois sapins modelés dans Blender (scripts/blender/cabin/firs.py, hauts de 1, rayon 0,36), jupes à festons sous une neige épaisse, posés en
// trois séries instanciées. Les couleurs (vert, neige, tronc) viennent des sommets : un tracé par série.

interface Fir { x: number; z: number; h: number; w?: number }
/** Un rideau de grands sapins derrière les murs, des bosquets sur les côtés. */
const TALL: Fir[] = [
  // derrière le mur du fond
  { x: -2.6, z: -5.0, h: 4.6 }, { x: -0.4, z: -5.6, h: 5.4, w: 0.95 }, { x: 1.8, z: -5.0, h: 4.2 }, { x: 3.6, z: -5.9, h: 4.8 }, { x: 0.9, z: -7.4, h: 4.0 }, { x: -2.0, z: -7.6, h: 4.4 },
  // derrière le mur de gauche
  { x: -5.0, z: -2.2, h: 5.0 }, { x: -5.7, z: 0.4, h: 4.3 }, { x: -7.2, z: -0.9, h: 4.6 }, { x: -6.8, z: -3.8, h: 5.2, w: 0.9 },
]
/** Les plus petits : à droite derrière l'abri et la mare, devant à gauche près de la barrière, devant à droite au bout du sentier (à l'écart du hibou, qu'il cachait). */
const SMALL: Fir[] = [
  { x: -5.1, z: 2.6, h: 3.6 }, { x: -4.7, z: -4.9, h: 3.4 }, { x: 9.0, z: -2.4, h: 3.2 }, { x: 6.0, z: -7.8, h: 3.4 }, { x: -2.5, z: 8.9, h: 1.6, w: 1.1 }, { x: -8.2, z: 3.4, h: 2.8 },
  { x: 10.2, z: 3.4, h: 2.4 }, { x: 4.0, z: 8.8, h: 1.8, w: 1.05 },
]

/**
 * La forêt lointaine, pour les grands écrans : un arc de sapins à 11 à 16 du centre (derrière et sur les côtés, pas devant),
 * bas et pâles, au fondu large. Posés sur les collines de `snowY`.
 */
function farForest(): Fir[] {
  const r = seeded(77), out: Fir[] = []
  for (let i = 0; i < 17; i++) {
    const deg = 135 + (i / 17) * 205 + (r() - 0.5) * 8, a = (deg * Math.PI) / 180, d = 11.2 + (i % 3) * 1.9 + r() * 1.2
    out.push({ x: Math.cos(a) * d, z: Math.sin(a) * d, h: 2.5 + r() * 1.3, w: 0.95 + r() * 0.25 })
  }
  // deux petits sapins devant à gauche, dans le coin bas du dehors qui restait de la neige nue
  out.push({ x: -4.9, z: 12.1, h: 2.1 }, { x: -2.2, z: 13.6, h: 1.7 })
  return out
}

const items = (list: Fir[], seed: number): Item[] => {
  const r = seeded(seed)
  return list.map(({ x, z, h, w = 1 }) => ({ p: [x, snowY(x, z) - 0.05, z], s: [h * w, h, h * w], r: [(r() - 0.5) * 0.05, r() * 6.28, (r() - 0.5) * 0.05] }))
}

export function Forest() {
  const [tall, small, far] = useMemo(() => [items(TALL, 4), items(SMALL, 7), items(farForest(), 9)], [])
  return (
    <>
      <Batch geo={useVC('fir_a')} m={O.vc} items={tall} />
      <Batch geo={useVC('fir_b')} m={O.vc} items={small} />
      <Batch geo={useVC('fir_far')} m={O.vcFar} items={far} />
    </>
  )
}
