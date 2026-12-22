import { preloadGlb } from '../glb'
import { Part } from '../parts'
import { B } from './materials'
import { SOFT, useBaked, useVerts } from './baked'

// La chaise de bureau, modelée dans Blender (scripts/blender/bedroom/chair.py, repère : le pied de la chaise) : l'assise galette et le
// dossier cœur, roses, les accoudoirs boudins, un coussin beurre, un cardigan lilas en grosse maille jeté sur l'épaule et le tapis crocheté
// sous la chaise (chair) ; le piètement en étoile prune laqué, le vérin et les roulettes (chairbase).
// La personne qui s'y assoit regarde le bureau (-z) : la caméra voit le dos du dossier et le côté droit.
preloadGlb('bedroom', ['chair', 'chairbase'])

/** Chaise de bureau à roulettes : assise et dossier rembourrés, accoudoirs, coussin, cardigan, piètement en étoile. */
export function Chair() {
  const seat = useBaked('chair', SOFT, true)
  const base = useVerts('chairbase')
  return (
    <group position={[1.55, 0, -1.6]}>
      <Part geo={seat.geo} m={seat.m} />
      <Part geo={base} m={B.vinyl} />
    </group>
  )
}
