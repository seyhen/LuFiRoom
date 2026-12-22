import { noRay } from '../../parts'
import { Part } from '../../parts'
import { R, car } from './materials'
import { BOGIES } from '../TrainShell'
import { Bogie } from '../Bogie'
import { far } from '../../materials'
import { sharedMat, useVcGlb } from '../models'

/** La voiture suivante, accrochée derrière le compartiment (vers -x) : son centre en x, sa longueur. */
const CAR = { x: -7.25, len: 6.86 }

/**
 * La voiture-lits suivante, derrière le mur de gauche (nextcar.py) : même livrée bleu nuit et même filet doré que la nôtre, un toit gris
 * bombé à gouttières, ses aérateurs et sa passerelle, le soufflet à plis qui la relie au compartiment, le châssis et le marchepied. Le flanc
 * à cinq fenêtres aux rideaux à demi tirés (elles s'allument le soir) est un plan peint ; les bogies sont ceux du compartiment.
 */
export function NextCar() {
  const { x, len } = CAR
  const geo = useVcGlb('train', 'nextcar')
  const m = sharedMat('train-nextcar', () => car(far(0xffffff, { vertexColors: true, roughness: 0.4, clearcoat: 0.6 })))
  return (
    <group>
      <Part geo={geo} m={m} p={[x, 0, -0.07]} />
      <mesh position={[x, 1.86, 3.37]} material={R.carSide} receiveShadow raycast={noRay}>
        <planeGeometry args={[len - 0.3, (len - 0.3) / 2]} />
      </mesh>
      {BOGIES.map((bx) => <Bogie key={bx} x={x + bx} outside />)}
    </group>
  )
}
