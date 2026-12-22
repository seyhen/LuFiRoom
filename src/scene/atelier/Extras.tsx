import { BoxGeometry } from 'three'
import { Part, SPH } from '../parts'
import { A } from './materials'
import { useAtelierModel } from './models'
import { useShape } from './shape'

// Ce qui habille l'atelier sans être un objet qu'on touche : des plinthes à talon, un meuble à plans devant (jarre de pinceaux, boîte
// d'aquarelle, dessins roulés), et un lustre de rotin accroché à la poutre du fond, devant la verrière.

const BOX = new BoxGeometry(1, 1, 1)
/** Plinthes à talon (une planche haute, un cordon dessus) le long des murs du fond et de gauche, par-dessus la plinthe plate de la coque. */
export function Baseboards() {
  return (
    <>
      <Part geo={BOX} m={A.white} scale={[0.065, 0.22, 6.08]} p={[-2.9625, 0.11, 0.05]} castShadow={false} />
      <Part geo={BOX} m={A.white} scale={[0.085, 0.032, 6.08]} p={[-2.9525, 0.236, 0.05]} castShadow={false} />
      <Part geo={BOX} m={A.white} scale={[6.2, 0.22, 0.065]} p={[0.1, 0.11, -2.9625]} castShadow={false} />
      <Part geo={BOX} m={A.white} scale={[6.2, 0.032, 0.085]} p={[0.1, 0.236, -2.9525]} castShadow={false} />
    </>
  )
}

/**
 * Le meuble à plans : cinq tiroirs de chêne à poignées de laiton, et dessus la jarre de pinceaux, le bloc de papier, la boîte d'aquarelle,
 * un verre d'eau trouble et trois dessins roulés. Un modèle de Blender (scripts/blender/atelier/planchest.py). Face à +z.
 */
export function PlanChest() {
  const model = useAtelierModel('planchest')
  return (
    <group position={[1.3, 0, 2.62]} rotation-y={0.08}>
      <Part geo={model.geo} m={model.m} />
    </group>
  )
}

/** Un lustre de rotin tressé accroché à la sablière du fond (Blender : pendant.py) ; il luit de l'intérieur le soir (`PropGlow`). */
export function Pendant() {
  return (
    <group position={[0.85, 3.03, -2.76]}>
      <Part geo={useShape('pendant')} m={A.rattan} />
      <Part geo={SPH} m={A.bulb} scale={[0.06, 0.075, 0.06]} p={[0, 0.0, 0]} castShadow={false} />
    </group>
  )
}
