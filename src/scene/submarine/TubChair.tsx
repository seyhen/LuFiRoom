import { Part } from '../parts'
import { useBaked, LEATHER } from './baked'

/**
 * Le fauteuil du capitaine, en cuir lie-de-vin (scripts/blender/submarine/tubchair.py) : un fauteuil crapaud, la coque en demi-baquet
 * (dossier et accoudoirs d'un seul tenant, l'intérieur creusé), l'assise et son coussin, une plinthe sombre cloutée de laiton, quatre
 * pieds tournés. Posé à son pied, il regarde vers +z (la rotation est dans Seating).
 */
export function TubChair() {
  const { geo, m } = useBaked('tubchair', LEATHER)
  return <Part geo={geo} m={m} />
}
