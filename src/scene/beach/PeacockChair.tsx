import { Part } from '../parts'
import { WICKER, preloadBeach, useBeachModel } from './models'

preloadBeach(['peacock'])

/**
 * Fauteuil « paon » en rotin dans le coin : pied en sablier tressé, assise de lin, bandeau d'accoudoirs, grand dossier en éventail
 * cerclé et perlé, un coussin rayé corail. Le modèle vient de Blender (scripts/blender/beach/peacock.py).
 */
export function PeacockChair() {
  const [geo, mat] = useBeachModel('peacock', WICKER)
  return (
    <group position={[-2.2, 0, -2.2]} rotation-y={Math.PI / 4}>
      <Part geo={geo} m={mat} />
    </group>
  )
}
