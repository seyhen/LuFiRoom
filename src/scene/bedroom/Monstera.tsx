import { preloadGlb } from '../glb'
import { Part, type V3 } from '../parts'
import { LEAFY, useBaked } from './baked'

// La monstera, modelée dans Blender (scripts/blender/bedroom/monstera.py, repère : le pied du pot) : un pot crème galbé à bande rose
// sur sa soucoupe, la terre et ses galets, sept tiges, sept feuilles en cœur percées de trous dont la face regarde le ciel, et une
// jeune feuille encore roulée.
preloadGlb('bedroom', ['monstera'])

/** Monstera dans un pot crème galbé à bande rose, sur sa soucoupe, dans le coin. */
export function Monstera({ position = [-2.5, 0, 2.45] }: { position?: V3 }) {
  const { geo, m } = useBaked('monstera', LEAFY, true)
  return <Part geo={geo} m={m} p={position} />
}
