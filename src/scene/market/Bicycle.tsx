import { Part, type V3 } from '../parts'
import { useBaked } from './baked'

/**
 * Un vélo de ville qui dort contre le mur de l'izakaya (modèle Blender `bicycle`) : cadre en losange sarcelle, deux roues à rayons et garde-boue,
 * selle de cuir, pédalier, lampe et sonnette de laiton, porte-bagages à sangle rouge, et à l'avant un panier de fil d'où dépassent un sac kraft,
 * une baguette et deux poireaux. Un parapluie rouge, plié, pend au guidon.
 */
export function Bicycle({ position }: { position: V3 }) {
  const [geo, m] = useBaked('bicycle')
  return (
    <group position={position} rotation-z={-0.1}>
      <Part geo={geo} m={m} />
    </group>
  )
}
