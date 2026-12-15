import { Part, rbox } from '../parts'
import { T } from './materials'
import { useTrain } from './models'

/**
 * Le fauteuil club et son pouf, modélisés dans Blender (scripts/blender/train/clubchair.py) : velours bleu canard bien rembourré, dossier
 * capitonné de boutons de laiton, accoudoirs roulés à volute, pieds tournés, coussin bordeaux et plaid plié sur l'assise.
 * Repère du fauteuil : son pied ; le dos est vers -z, l'assise regarde +z. Le journal posé sur l'accoudoir reste dans le TSX.
 */
export function ClubChair() {
  const [chair, chairM] = useTrain('clubchair')
  const [pouf, poufM] = useTrain('pouf')
  return (
    <>
      <group position={[2.55, 0, -1.75]} rotation-y={-1.15}>
        <Part geo={chair} m={chairM} />
        <Part geo={rbox(0.24, 0.02, 0.32, 0.008)} m={T.cream} p={[0.4, 0.768, 0.08]} rotation-y={0.1} castShadow={false} />
      </group>
      <group position={[1.05, 0, -0.75]}>
        <Part geo={pouf} m={poufM} />
      </group>
    </>
  )
}
