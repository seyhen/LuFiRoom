import { blob, box, ell } from '../blob'
import type { BufferGeometry, Material } from 'three'
import { useBaked } from './baked'
import { Part, cyl, rbox } from '../parts'
import { Static } from '../Static'
import { A } from './materials'
import { S } from './skins'
import { ROW_X, SEAT_Z } from './layout'

// Un siège d'avion d'une seule peau molle (refonte 2026-12-02) : l'assise (un coussin bombé, ses deux bourrelets de côté, la chute
// arrondie du devant), le dossier (un panneau rembourré à quatre bourrelets matelassés, un bombé lombaire, la coque sombre derrière),
// l'appuie-tête et ses deux ailes qui se rabattent, avec sa housse blanche. Trois maillages partagés par les dix sièges.
const NAVY_D = 0x2e3760, NAVY_L = 0x56639a
const arm = blob([box([0, 0, 0], [0.25, 0.034, 0.046], 0.032, { color: NAVY_D }), ell([0.22, 0.0, 0], [0.04, 0.034, 0.046], { color: NAVY_L, k: 0.03 })], { h: 0.02, k: 0.03 })

/**
 * Un siège de cabine, vu de face (il regarde +x) : deux pieds et leurs platines d'aluminium, l'assise et son dossier d'une seule peau
 * molle (voir plus haut), les accoudoirs, deux sangles de ceinture posées en travers avec leur boucle. Le dossier est incliné dans le modèle.
 * `leftArm` : l'accoudoir côté hublot. `position` : le sol sous le centre de l'assise.
 */
export function Seat({ position, leftArm = false, belt = true, body }: { body: readonly [BufferGeometry, Material]; position: [number, number, number]; leftArm?: boolean; belt?: boolean }) {
  return (
    <group position={position}>
      {/* les pieds et la traverse */}
      {[-1, 1].map((s) => (
        <group key={s}>
          <Part geo={cyl(0.028, 0.028, 0.34, 10)} m={A.aluminium} p={[-0.06, 0.2, s * 0.26]} castShadow={false} />
          <Part geo={rbox(0.34, 0.02, 0.09, 0.008)} m={A.aluminium} p={[-0.02, 0.013, s * 0.26]} castShadow={false} />
        </group>
      ))}
      <Part geo={cyl(0.02, 0.02, 0.56, 8)} m={A.aluminium} p={[-0.06, 0.34, 0]} rotation-x={Math.PI / 2} castShadow={false} />
      {/* l'assise, le dossier incliné et l'appuie-tête : un modèle Blender (seat.py) */}
      <Part geo={body[0]} m={body[1]} />
      {/* les accoudoirs : un dessus moulé, un montant, une pastille d'aluminium au bout */}
      {(leftArm ? [-1, 1] : [1]).map((s) => (
        <group key={s}>
          <Part geo={arm} m={S.vinyl} p={[-0.04, 0.775, s * 0.445]} />
          <Part geo={rbox(0.1, 0.3, 0.06, 0.02)} m={A.seatDark} p={[-0.2, 0.6, s * 0.445]} castShadow={false} />
          <Part geo={rbox(0.05, 0.02, 0.06, 0.008)} m={A.aluminium} p={[0.22, 0.77, s * 0.445]} castShadow={false} />
        </group>
      ))}
      {/* la ceinture : deux sangles en travers de l'assise, la boucle au milieu (on la voit de loin) */}
      {belt && (
        <>
          <Part geo={rbox(0.07, 0.012, 0.3, 0.004)} m={A.belt} p={[0.04, 0.524, -0.18]} castShadow={false} />
          <Part geo={rbox(0.07, 0.012, 0.3, 0.004)} m={A.belt} p={[0.04, 0.524, 0.18]} castShadow={false} />
          <Part geo={rbox(0.09, 0.02, 0.07, 0.008)} m={A.buckle} p={[0.04, 0.534, 0.0]} castShadow={false} />
        </>
      )}
    </group>
  )
}

/** Les sièges de la cabine (hors ceux qui portent un objet, qui prennent la même `Seat` dans leur fichier). */
export const SEATS: { row: number; id: keyof typeof SEAT_Z; p: [number, number, number] }[] = ROW_X.flatMap((x, row) =>
  (Object.keys(SEAT_Z) as (keyof typeof SEAT_Z)[]).map((id) => ({ row, id, p: [x, 0, SEAT_Z[id]] as [number, number, number] })),
)

export function Seats() {
  // un seul matériau pour les dix sièges : <Static> les fusionne en un tracé
  const body = useBaked('seat', { roughness: 0.92, clearcoat: 0, sheen: 0.45, sheenRoughness: 0.6 })
  return (
    <Static>
      {SEATS.map(({ row, id, p }) => (
        <Seat body={body} key={`${row}${id}`} position={p} leftArm={id === 'A' || id === 'D'} belt />
      ))}
    </Static>
  )
}
