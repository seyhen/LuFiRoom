import { preloadGlb } from '../glb'
import { Part } from '../parts'
import { SOFT, useBaked } from './baked'

// Le lit, modelé dans Blender (scripts/blender/bedroom/bed.py, repère du monde) :
// - bed : cadre en bois clair avec son tiroir, pieds, matelas passepoilé, tête de lit nuage, couette matelassée (4 x 5 carrés gonflés,
//   étoiles crème, dessus à y = 0,92 : le chat s'y couche), pans qui retombent, revers roulé rose ;
// - bedding : deux oreillers debout (lilas, rose), deux couchés, un masque de sommeil, le plaid tricoté et ses franges, le croissant
//   de lune en peluche, un livre ouvert.
preloadGlb('bedroom', ['bed', 'bedding'])

/** Lit : cadre en bois clair, matelas passepoilé, tête de lit nuage, couette matelassée qui retombe, oreillers gonflés, plaid tricoté et lune en peluche. */
export function Bed() {
  const bed = useBaked('bed', { roughness: 0.7, clearcoat: 0.12 })
  const bedding = useBaked('bedding', SOFT, true)
  return (
    <>
      <Part geo={bed.geo} m={bed.m} />
      {/* sans ombre portée : la couette et le nuage la font déjà, et leur peau fine coûterait cher dans la passe des ombres */}
      <Part geo={bedding.geo} m={bedding.m} castShadow={false} />
    </>
  )
}
