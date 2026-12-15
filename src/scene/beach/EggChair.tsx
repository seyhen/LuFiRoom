import { Part } from '../parts'
import { WICKER, preloadBeach, useBeachModel } from './models'

preloadBeach(['egg'])

/**
 * Fauteuil-œuf en rotin suspendu à son pied courbe, un gros coussin et un plaid : on s'y love face à la mer. Le modèle vient de Blender
 * (scripts/blender/beach/egg.py : coque nervurée à cordon de bord, arc de bois, cordes, coussins rayés, plaid à glands).
 */
export function EggChair() {
  const [geo, mat] = useBeachModel('egg', WICKER)
  return (
    <group position={[2.35, 0, 2.3]} rotation-y={0.6}>
      <Part geo={geo} m={mat} />
    </group>
  )
}
