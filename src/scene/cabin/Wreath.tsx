import { Part } from '../parts'
import { useBaked } from './models'

// Sur le mur du fond, entre le conduit de la cheminée et la fenêtre. Couronne de Noël modelée dans Blender (scripts/blender/cabin/wreath.py) : anneau de sapin
// en rameaux couchés sur deux rangs, baies, pommes de pin, gros nœud canneberge et ses queues, ruban d'accroche et crochet doré.
const POS = [-0.47, 2.8, -2.97] as const

/** Couronne de Noël : sapin, baies, nœud rouge, pendue à un ruban. */
export function Wreath() {
  const [geo, m] = useBaked('wreath', { roughness: 0.55, clearcoat: 0.3 })
  return <Part geo={geo} m={m} p={POS as unknown as [number, number, number]} />
}
