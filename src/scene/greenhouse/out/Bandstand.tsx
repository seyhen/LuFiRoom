import type { BufferGeometry } from 'three'
import { Part, rbox } from '../../parts'
import { M } from './mats'

// Le kiosque à musique du parc : un socle octogonal à trois marches, huit colonnes fines, une balustrade ajourée (ouverte côté marches), un
// entablement blanc et un toit pointu de cuivre vert-de-grisé, bouton doré au sommet, lanterne suspendue dedans. Posé dans le coin du
// fond à droite, assez loin de la serre pour ne pas la cacher.

/** `at` : le centre du socle, au sol ; `geo` : le kiosque (modèle Blender `park_bandstand`, couleurs de sommets). L'entrée (sans balustrade,
 * avec les marches) est sur la diagonale de la caméra (+x, +z). La lanterne suspendue reste ici : elle s'allume le soir. */
export function Bandstand({ at, geo }: { at: [number, number, number]; geo: BufferGeometry }) {
  return (
    <group position={at}>
      <Part geo={geo} m={M.crown} castShadow={false} />
      <Part geo={rbox(0.2, 0.26, 0.2, 0.05)} m={M.lantern} p={[0, BANDSTAND_LAMP_Y, 0]} castShadow={false} />
    </group>
  )
}

/** La hauteur de la lanterne suspendue, au-dessus du pied du kiosque (pour son halo). */
export const BANDSTAND_LAMP_Y = 0.4 + 1.9 - 0.58
