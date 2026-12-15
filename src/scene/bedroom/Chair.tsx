import { LatheGeometry, Vector2 } from 'three'
import { preloadGlb } from '../glb'
import { Part } from '../parts'
import { B } from './materials'
import { LACQUER, SOFT, useBaked } from './baked'

// La chaise de bureau, modelée dans Blender (scripts/blender/bedroom/chair.py, repère : le pied de la chaise) : l'assise et le dossier
// rembourrés, roses, les manchettes, un coussin beurre et un cardigan lilas jeté sur le dossier (chair) ; le piètement en étoile prune
// laqué, le vérin, les tiges d'accoudoirs et les roulettes (chairbase).
// La personne qui s'y assoit regarde le bureau (-z) : la caméra voit le dos du dossier et le côté droit.
preloadGlb('bedroom', ['chair', 'chairbase'])

// Le tapis rond sous la chaise : un disque de laine rose pâle au bord épais, qui protège le parquet des roulettes.
const MAT = new LatheGeometry([[0.001, 0.006], [0.62, 0.006], [0.68, 0.022], [0.7, 0.04], [0.66, 0.05], [0.6, 0.04], [0.001, 0.034]].map(([r, y]) => new Vector2(r, y)), 40)
MAT.computeVertexNormals()

/** Chaise de bureau à roulettes : assise et dossier rembourrés, accoudoirs, coussin, cardigan, piètement en étoile. */
export function Chair() {
  const seat = useBaked('chair', SOFT, true)
  const base = useBaked('chairbase', LACQUER)
  return (
    <group position={[1.55, 0, -1.6]}>
      <Part geo={MAT} m={B.blush} p={[0, 0.0, 0.05]} castShadow={false} />
      <Part geo={seat.geo} m={seat.m} />
      <Part geo={base.geo} m={base.m} />
    </group>
  )
}
