import type { V3 } from '../parts'
import { Part } from '../parts'
import { V, useBeachGeo } from './models'

// Les plantes vertes du bungalow, modèles Blender en couleurs de sommets (scripts/blender/beach/kentia.py, monstera.py, pothos.py) : feuilles
// épaisses, paniers tressés brin à brin. Une seule matière, donc un seul tracé pour les trois.

/** Un palmier kentia dans son panier : des palmes longues qui montent puis retombent. */
export function Kentia({ position }: { position: V3 }) {
  return <Part geo={useBeachGeo('kentia')} m={V.leaf} p={position} />
}

/** Un monstera dans son panier, de grandes feuilles fendues sur des tiges arquées. */
export function Monstera({ position }: { position: V3 }) {
  return <Part geo={useBeachGeo('monstera')} m={V.leaf} p={position} rotation-y={0.4} />
}

/** Un pothos panaché dans une suspension de corde, accrochée à une potence du mur. */
export function HangingPothos({ position }: { position: V3 }) {
  return <Part geo={useBeachGeo('pothos')} m={V.leaf} p={position} castShadow={false} />
}
