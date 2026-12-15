import { preloadGlb } from '../glb'
import { Part } from '../parts'
import { SOFT, useBaked } from './baked'

// Une paire de chaussons roses duveteux sur le tapis, la pile de livres au pied du lit, et le panier d'osier avec sa couverture :
// tout ce qui traîne par terre est un seul modèle Blender (scripts/blender/bedroom/floor.py, repère du monde, une seule texture).
preloadGlb('bedroom', ['floor'])

/** Chaussons, pile de livres, panier d'osier avec sa couverture tricotée et ses pelotes de laine. */
export function Slippers() {
  const { geo, m } = useBaked('floor', { ...SOFT, roughness: 0.85 }, true)
  return <Part geo={geo} m={m} />
}
