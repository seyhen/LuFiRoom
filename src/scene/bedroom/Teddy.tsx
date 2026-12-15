import { preloadGlb } from '../glb'
import { Part } from '../parts'
import { SOFT, useBaked } from './baked'

// Un gros ours en peluche assis dans le coin de devant, à droite : caramel, ventre et museau crème, nœud papillon rose, une pièce
// lilas cousue sur la cuisse, une oreille un peu affaissée. Modelé dans Blender (scripts/blender/bedroom/teddy.py, textures cuites),
// il regarde vers la caméra (la face +x, +z). Pas interactif : c'est le coin qui n'avait rien.
preloadGlb('bedroom', ['teddy'])

/** L'ours en peluche du coin de devant. */
export function Teddy() {
  const { geo, m } = useBaked('teddy', SOFT, true)
  return <Part geo={geo} m={m} p={[2.4, 0, 2.25]} rotation-y={Math.PI / 4} scale={1.2} />
}
