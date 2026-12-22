import { useMemo } from 'react'
import { seeded } from '../../../math'
import { Batch, type Item } from '../../parts'
import { useVC } from '../models'
import { O } from './materials'
import { snowY } from './ground'

// Des bouleaux nus pris dans l'hiver (scripts/blender/cabin/yard.py, `birch`, haut de 1) : tronc clair à lenticelles, branches qui montent, neige sur les
// fourches. Ils cassent la masse verte des sapins avec une silhouette claire et aérée.

/** [x, z, hauteur] */
const BIRCHES: [number, number, number][] = [
  [-6.3, -6.3, 3.4], [-3.5, -7.2, 2.9], [-9.0, 1.7, 3.1], [4.9, -7.5, 3.0], [8.4, -7.0, 3.4], [-8.4, -4.9, 2.7], [10.6, 0.6, 2.8],
]

export function Birches() {
  const geo = useVC('birch')
  const items = useMemo(() => {
    const r = seeded(33)
    return BIRCHES.map(([x, z, h]): Item => ({ p: [x, snowY(x, z) - 0.05, z], s: [h * 1.1, h, h * 1.1], r: [(r() - 0.5) * 0.08, r() * 6.28, (r() - 0.5) * 0.08] }))
  }, [])
  return <Batch geo={geo} m={O.vc} items={items} />
}
