import { blob, box, ell } from '../blob'
import { Part, cyl, rbox } from '../parts'
import { Static } from '../Static'
import { A } from './materials'
import { S } from './skins'
import { ROW_X, SEAT_Z } from './layout'

// Un siège d'avion d'une seule peau molle (refonte 2026-12-02) : l'assise (un coussin bombé, ses deux bourrelets de côté, la chute
// arrondie du devant), le dossier (un panneau rembourré à quatre bourrelets matelassés, un bombé lombaire, la coque sombre derrière),
// l'appuie-tête et ses deux ailes qui se rabattent, avec sa housse blanche. Trois maillages partagés par les dix sièges.
const NAVY = 0x3f4a7c, NAVY_D = 0x2e3760, NAVY_L = 0x56639a, COVER = 0xf6f1e4
const cushion = blob(
  [
    box([0, 0, 0], [0.31, 0.075, 0.39], 0.07, { color: NAVY }),
    ell([-0.01, 0.035, 0], [0.26, 0.045, 0.3], { color: NAVY_L, k: 0.09 }),
    ell([0.285, -0.015, 0], [0.06, 0.07, 0.36], { color: NAVY, k: 0.06 }),
    ...[-1, 1].map((s) => box([-0.01, 0.045, s * 0.355], [0.29, 0.07, 0.04], 0.035, { color: NAVY_D, k: 0.04 })),
    box([-0.02, -0.075, 0], [0.26, 0.025, 0.34], 0.02, { color: NAVY_D }),
  ],
  { h: 0.04, k: 0.06 },
)
const back = blob(
  [
    box([-0.07, 0.43, 0], [0.085, 0.43, 0.385], 0.075, { color: NAVY }),
    box([-0.16, 0.4, 0], [0.04, 0.4, 0.35], 0.03, { color: NAVY_D, k: 0.03 }),
    ...[0.2, 0.4, 0.6, 0.78].map((y) => ell([0.022, y, 0], [0.05, 0.075, 0.32], { color: NAVY_L, k: 0.06 })),
    ell([0.0, 0.14, 0], [0.09, 0.12, 0.34], { color: NAVY, k: 0.07 }),
    // l'appuie-tête : un coussin, sa housse blanche, deux ailes
    box([-0.12, 1.04, 0], [0.07, 0.15, 0.25], 0.06, { color: NAVY, k: 0.04 }),
    ell([-0.06, 1.04, 0], [0.05, 0.14, 0.2], { color: COVER, k: 0.04 }),
    ...[-1, 1].map((s) => ell([-0.045, 1.03, s * 0.285], [0.05, 0.13, 0.065], { color: NAVY_L, k: 0.05, rot: [0, s * 0.5, 0] })),
  ],
  { h: 0.045, k: 0.06 },
)
const arm = blob([box([0, 0, 0], [0.25, 0.034, 0.046], 0.032, { color: NAVY_D }), ell([0.22, 0.0, 0], [0.04, 0.034, 0.046], { color: NAVY_L, k: 0.03 })], { h: 0.02, k: 0.03 })

/**
 * Un siège de cabine, vu de face (il regarde +x) : deux pieds et leurs platines d'aluminium, l'assise et son dossier d'une seule peau
 * molle (voir plus haut), les accoudoirs, deux sangles de ceinture posées en travers avec leur boucle. `recline` incline le dossier.
 * `leftArm` : l'accoudoir côté hublot. `position` : le sol sous le centre de l'assise.
 */
export function Seat({ position, recline = 0, leftArm = false, belt = true }: { position: [number, number, number]; recline?: number; leftArm?: boolean; belt?: boolean }) {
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
      <Part geo={cushion} m={S.fabric} p={[0, 0.43, 0]} />
      {/* le dossier et l'appuie-tête basculent autour du bas du dossier */}
      <group position={[-0.24, 0.46, 0]} rotation-z={0.13 + recline}>
        <Part geo={back} m={S.fabric} />
      </group>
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
  return (
    <Static>
      {SEATS.map(({ row, id, p }) => (
        <Seat key={`${row}${id}`} position={p} leftArm={id === 'A' || id === 'D'} belt />
      ))}
    </Static>
  )
}
