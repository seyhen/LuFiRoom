import { useBaked } from './baked'
import { Part } from '../parts'
import { Static } from '../Static'
import { ROW_X, SEAT_Z } from './layout'

/**
 * Les sièges de la cabine : deux blocs par rangée, un de trois places contre le flanc (A, B, C) et un de deux de l'autre côté de l'allée
 * (D, E), chacun d'une seule pièce Blender (scripts/blender/airplane/_seat.py : assises, dossiers matelassés inclinés, appuie-tête à housse,
 * ceintures, pochettes de gilet, accoudoirs, châssis et pieds). Les places sont à leur z du monde dans le modèle ; le bloc se pose au
 * sol, au x de sa rangée. Un matériau par bloc : <Static> fusionne les deux rangées en un tracé.
 */
export function Seats() {
  const b3 = useBaked('bench3', { roughness: 0.9, clearcoat: 0.04, sheen: 0.4, sheenRoughness: 0.6 })
  const b2 = useBaked('bench2', { roughness: 0.9, clearcoat: 0.04, sheen: 0.4, sheenRoughness: 0.6 })
  return (
    <Static>
      {ROW_X.map((x) => (
        <group key={x} position={[x, 0, 0]}>
          <Part geo={b3[0]} m={b3[1]} />
          <Part geo={b2[0]} m={b2[1]} />
        </group>
      ))}
    </Static>
  )
}

/** Les z des cadres de pieds des blocs (les rails du plancher passent dessous ; `legs` de _seat.py). */
export const LEG_Z = [SEAT_Z.A + 0.3, SEAT_Z.C - 0.3, SEAT_Z.D + 0.1, SEAT_Z.E - 0.1]
