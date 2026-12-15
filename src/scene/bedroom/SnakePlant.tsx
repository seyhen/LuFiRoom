import { preloadGlb } from '../glb'
import { Part, type V3 } from '../parts'
import { LEAFY, useBaked } from './baked'

// La sansevière, modelée dans Blender (scripts/blender/bedroom/snakeplant.py, repère : le pied du pot) : de vraies lames, épaisses
// comme des feuilles grasses, larges au tiers et arrondies au bout, vert sombre barré de vagues plus claires et bordées d'un liseré
// beurre, qui se dressent en éventail depuis la terre d'un pot menthe ouvert à lèvre crème (on voit la terre et les galets).
preloadGlb('bedroom', ['snakeplant'])

/** Sansevière dans un pot menthe, au bout du bureau. */
export function SnakePlant({ position = [3.0, 0, -1.7] }: { position?: V3 }) {
  const { geo, m } = useBaked('snakeplant', LEAFY)
  return <Part geo={geo} m={m} p={position} />
}
