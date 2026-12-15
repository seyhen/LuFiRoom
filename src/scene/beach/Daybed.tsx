import { Part } from '../parts'
import { WICKER, preloadBeach, useBeachModel } from './models'

preloadBeach(['daybed'])

/**
 * Lit de jour en rotin contre le mur : un matelas de lin capitonné, de gros coussins (lin, rayé corail, turquoise), un traversin beurre,
 * un plaid de verre de mer jeté au pied, un livre ouvert. Le chat y fait la sieste. Tout est une forme fixe : le modèle vient de Blender
 * (scripts/blender/beach/daybed.py : pieds tournés, barreaux d'osier, dossier roulé, passepoil, boutons, franges).
 */
export function Daybed() {
  const [geo, mat] = useBeachModel('daybed', WICKER)
  return (
    <group position={[-2.5, 0, -0.3]}>
      <Part geo={geo} m={mat} />
    </group>
  )
}
