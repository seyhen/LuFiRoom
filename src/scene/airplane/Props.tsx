import { Part, rbox, type V3 } from '../parts'
import { Static } from '../Static'
import { useBaked } from './baked'
import { A } from './materials'

const SEAT_TOP = 0.512

/**
 * Sur le siège du couloir de la rangée 1 : les sachets de plastique de l'oreiller et du plaid de la compagnie (l'oreiller et le plaid
 * eux-mêmes sont dans le modèle `belongings`). Le plastique transparent reste ici. `position` : le centre du siège, au sol.
 */
export function PillowBag({ position }: { position: V3 }) {
  return (
    <group position={position}>
      <Part geo={rbox(0.38, 0.1, 0.32, 0.04)} m={A.pillowBag} p={[-0.02, SEAT_TOP + 0.045, 0.0]} rotation-y={0.1} castShadow={false} />
      <Part geo={rbox(0.34, 0.095, 0.28, 0.04)} m={A.pillowBag} p={[0.0, SEAT_TOP + 0.135, 0.02]} rotation-y={-0.15} castShadow={false} />
    </group>
  )
}

/**
 * Les bagages de l'allée et de la porte : un modèle Blender en coordonnées du monde (scripts/blender/airplane/luggage.py) : la valise
 * corail, la valise menthe, le sac de sport bleu et sa bandoulière, le sac du duty free, le magazine de bord tombé.
 */
export function Luggage() {
  const [geo, m] = useBaked('luggage', { roughness: 0.4, clearcoat: 0.6 })
  return (
    <Static>
      <Part geo={geo} m={m} />
    </Static>
  )
}
