import { LatheGeometry, Vector2 } from 'three'
import { M } from '../materials'
import { preloadGlb } from '../glb'
import { Part, cyl } from '../parts'
import { B } from './materials'
import { WOOD, useBaked } from './baked'

preloadGlb('bedroom', ['nightstand'])

// Sur le plateau (dessus à y = 0,77), à gauche de la lampe : un verre d'eau sur son petit napperon (le réveil est dans le modèle).
const GLASS = new LatheGeometry([[0.001, 0], [0.04, 0], [0.043, 0.01], [0.05, 0.1], [0.052, 0.11], [0.047, 0.11], [0.045, 0.02], [0.001, 0.012]].map(([r, y]) => new Vector2(r, y)), 24)
GLASS.computeVertexNormals()

/** Table de chevet rose (modelée dans Blender, scripts/blender/bedroom/nightstand.py) : deux tiroirs à boutons, deux livres, un réveil. La lampe est posée dessus (voir BedroomScene). */
export function Nightstand() {
  const stand = useBaked('nightstand', WOOD)
  return (
    <>
      {/* pieds, corps, plateau, tiroirs, livres, réveil et chouchou viennent de Blender */}
      <Part geo={stand.geo} m={stand.m} />
      <Part geo={cyl(0.085, 0.085, 0.008, 24)} m={M.cream} p={[-2.6, 0.774, -2.28]} castShadow={false} />
      <Part geo={GLASS} m={B.rainGlass} p={[-2.6, 0.778, -2.28]} castShadow={false} />
    </>
  )
}
