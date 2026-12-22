import { preloadGlb } from '../glb'
import { Part } from '../parts'
import { SOFT, useBaked } from './baked'

// Le lit, modelé dans Blender (scripts/blender/bedroom/bed.py, repère du monde) :
// - bed : cadre rebondi, tiroirs à étoile, pieds boules, matelas passepoilé, tête de lit nuage d'une seule peau, couette en patchwork
//   gonflé (dessus à y = 0,92 : le chat s'y couche) qui retombe en plis ;
// - bedding : revers, oreillers aux coins pincés, coussin cœur, plaid à torsades et pompons, lune en peluche, masque, livre ouvert.
preloadGlb('bedroom', ['bed', 'bedding'])

/** Lit : cadre en bois clair, matelas passepoilé, tête de lit nuage, couette en patchwork qui retombe, oreillers gonflés, plaid à torsades et lune en peluche. */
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
