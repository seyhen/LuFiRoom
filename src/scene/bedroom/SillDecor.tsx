import { preloadGlb } from '../glb'
import { Part } from '../parts'
import { useVerts } from './baked'
import { B } from './materials'

// Sur le rebord de la fenêtre (dessus à y = 2,12), modelé dans Blender (scripts/blender/bedroom/wallbits.py, `sill`) : un cactus fleuri dans
// son pot endormi, un arrosoir lilas, un chat de céramique, deux livres et une succulente. Rien ne bouge : c'est le décor qui se regarde de près.
preloadGlb('bedroom', ['sill'])

/** Le rebord de la fenêtre : cactus, arrosoir, chat de céramique, livres et succulente. */
export function SillDecor() {
  return <Part geo={useVerts('sill')} m={B.plush} castShadow={false} />
}
