import { smooth } from '../../math'
import { mood, reduceMotion } from '../anim'
import { useBeat } from '../objects/useBeat'
import { Part, type V3 } from '../parts'
import { Static } from '../Static'
import { nightGlow, useBaked } from './baked'

/**
 * Le casque, objet « radio » de la cabine : un casque à réduction de bruit lilas et crème, debout sur la tablette, le serre-tête en
 * arche et les deux coques dressées sur leur tranche, face à la caméra ; un modèle Blender (scripts/blender/airplane/headphones.py :
 * coques, coussins, bagues d'acier, fourches et coulisses crantées, coussin de tête piqué, diode, cordon jusqu'à la tablette tactile).
 * Sur le kick le casque s'illumine (son émission s'ajoute à la lueur de nuit) et des notes s'envolent. `position` : le point où les coques
 * touchent la tablette.
 */
export function Headphones({ position, ry = Math.PI / 4 }: { position: V3; ry?: number }) {
  const [geo, m] = useBaked('headphones', { roughness: 0.38, clearcoat: 0.7 }, 1, false)
  const { g, notes } = useBeat([position[0], position[1] + 0.2, position[2]], 0.34, (on, _t, pulse) => {
    m.emissiveIntensity = nightGlow(smooth(mood.night)) + (on && !reduceMotion ? pulse * 0.32 : 0)
  }, 0.03, { vy: 0.35 })
  return (
    <>
      <group ref={g} userData={{ id: 'radio' }} position={position} rotation-y={ry}>
        <Static>
          <Part geo={geo} m={m} />
        </Static>
      </group>
      <group ref={notes.group} />
    </>
  )
}
