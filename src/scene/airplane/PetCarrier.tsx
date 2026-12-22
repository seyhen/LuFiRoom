import { gummy } from '../materials'
import { Cat } from '../objects/Cat'
import { Part, type V3 } from '../parts'
import { Static } from '../Static'
import { useBaked } from './baked'

// Le chaton roux tigré (le `Cat` partagé), roulé en boule sur la polaire du sac.
const KITTEN = {
  fur: gummy(0xe8a868, { roughness: 0.8 }),
  light: gummy(0xfdf0e0, { roughness: 0.8 }),
  dark: gummy(0xb8743e, { roughness: 0.8 }),
}

/**
 * Le sac de transport d'un passager, posé sur le siège du couloir de la rangée 1, et le chaton qui y dort : le ronron (objet `cat`,
 * son `purr`, celui du chat de la chambre, repris à la demande du propriétaire). Le chaton est le chat partagé (`objects/Cat.tsx`,
 * il respire et ses cœurs montent quand il ronronne), à 0,55 de sa taille. Autour : les parois basses du sac (le filet côté caméra),
 * le rabat ouvert replié en arrière, deux poignées, la fermeture éclair et sa tirette, un plaid au fond, une souris de feutre dans
 * un coin. `position` : le dessous du sac (le dessus de l'assise).
 */
export function PetCarrier({ position, ry = 0 }: { position: V3; ry?: number }) {
  const [geo, m] = useBaked('carrier', { roughness: 0.8, clearcoat: 0.08, sheen: 0.3, sheenRoughness: 0.6 })
  return (
    <group position={position} rotation-y={ry}>
      {/* le sac, ses parois et son filet, la polaire, le rabat ouvert, les poignées, la souris de feutre : un modèle Blender (carrier.py) */}
      <Static>
        <Part geo={geo} m={m} castShadow={false} />
      </Static>
      {/* le chaton, roulé sur le plaid */}
      <group position={[0.02, 0.085, 0.0]} scale={0.55}>
        <Cat position={[0, 0, 0]} rotation={0.2} coat={KITTEN} pattern="tabby" />
      </group>
    </group>
  )
}
