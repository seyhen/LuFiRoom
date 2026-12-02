import { blob, box, cone, ell } from '../blob'
import { Part, SPH, SPH_MID, rbox, type V3 } from '../parts'
import { Static } from '../Static'
import { A } from './materials'
import { S } from './skins'
import { BIN, IN, ROW_X, SEAT_Z } from './layout'

const SEAT_TOP = 0.512

// Les affaires des passagers, d'une seule peau (refonte 2026-12-02) : le sac à dos, la veste roulée, le coussin de nuque en U, le plaid
// en tas, la basket (semelle, tige, bout rond, languette, ouverture creusée).
const BACKPACK = blob(
  [
    box([0, 0, 0], [0.21, 0.23, 0.13], 0.09, { color: 0xf08a78 }),
    ell([0, -0.06, 0.12], [0.15, 0.1, 0.06], { color: 0xe67a68, k: 0.05 }),
    ell([0, 0.2, 0], [0.09, 0.04, 0.05], { color: 0xd86a58, k: 0.04 }),
  ],
  { h: 0.024, k: 0.04 },
)
const JACKET = blob(
  [
    cone([-0.24, 0, 0], [0.24, 0, 0], 0.13, 0.13, { color: 0xb4a4dc }),
    ell([0.245, 0, 0], [0.06, 0.125, 0.125], { color: 0xa494cc, k: 0.04 }),
    cone([0.34, 0.0, 0.1], [0.36, -0.42, 0.1], 0.06, 0.05, { color: 0xb4a4dc, k: 0.05 }),
    ell([0.36, -0.435, 0.1], [0.05, 0.03, 0.05], { color: 0xf0ecdf, k: 0.02 }),
  ],
  { h: 0.022, k: 0.05 },
)
const NECK = blob(
  Array.from({ length: 9 }, (_, i) => {
    const a0 = 0.35 + (i / 9) * Math.PI * 1.4, a1 = 0.35 + ((i + 1) / 9) * Math.PI * 1.4, R = 0.125
    return cone([Math.cos(a0) * R, 0, Math.sin(a0) * R], [Math.cos(a1) * R, 0, Math.sin(a1) * R], 0.055, 0.055, { color: i < 1 || i > 7 ? 0x84c9b0 : 0x9fdcc6, k: 0.03 })
  }),
  { h: 0.02, k: 0.03 },
)
const COVERLET = blob(
  [
    box([0, 0, 0], [0.25, 0.028, 0.3], 0.026, { color: 0xb4a4dc }),
    box([-0.04, 0.05, 0.05], [0.17, 0.04, 0.22], 0.035, { color: 0xb4a4dc, k: 0.05, rot: [0, -0.3, 0.06] }),
    ell([-0.04, 0.062, 0.05], [0.18, 0.045, 0.035], { color: 0xf0ecdf, k: 0.04, rot: [0, -0.3, 0.06] }),
    // le rouleau sur l'arête de l'assise et le pan qui retombe, ourlet roulé
    cone([0.3, 0.0, -0.27], [0.3, 0.0, 0.33], 0.05, 0.05, { color: 0xb4a4dc, k: 0.05 }),
    box([0.37, -0.13, 0.03], [0.026, 0.13, 0.25], 0.024, { color: 0xb4a4dc, k: 0.05, rot: [0, 0, 0.36] }),
    cone([0.42, -0.25, -0.2], [0.42, -0.25, 0.27], 0.036, 0.036, { color: 0xaa9ad2, k: 0.04 }),
  ],
  { h: 0.024, k: 0.05 },
)
const SNEAKER = blob(
  [
    box([0, 0.02, 0], [0.15, 0.022, 0.056], 0.02, { color: 0xf4f1ea }),
    ell([-0.04, 0.08, 0], [0.105, 0.06, 0.05], { color: 0x7a63c0, k: 0.04 }),
    ell([0.07, 0.05, 0], [0.085, 0.04, 0.052], { color: 0x7a63c0, k: 0.04 }),
    ell([0.12, 0.045, 0], [0.04, 0.03, 0.054], { color: 0xf4f1ea, k: 0.03 }),
    ell([-0.115, 0.075, 0], [0.04, 0.065, 0.048], { color: 0x5f4aa6, k: 0.03 }),
    ell([-0.03, 0.12, 0], [0.04, 0.03, 0.03], { color: 0xf0e6d8, k: 0.03 }),
    ell([-0.075, 0.13, 0], [0.045, 0.04, 0.034], { op: 'sub', k: 0.015 }),
  ],
  { h: 0.015, k: 0.03 },
)
/** Le plan de la face des coffres (on pose l'ouverture juste devant). */
const FACE = IN + BIN.depth + 0.008

/**
 * Le coffre ouvert au-dessus de la rangée 2 (la porte de x = 0 à 1,2) : l'ouverture sombre et son cadre, la porte relevée, un sac à dos
 * corail qui dépasse, une veste lilas roulée dont une manche pend, la sangle du sac qui retombe.
 */
function OpenBin() {
  const y0 = BIN.y0 + 0.17, y1 = BIN.y1 - 0.17, cx = 0.6, w = 1.12
  return (
    <group>
      <mesh material={A.binIn} position={[cx, (y0 + y1) / 2, FACE]}>
        <planeGeometry args={[w, y1 - y0]} />
      </mesh>
      {/* le cadre de l'ouverture */}
      {[y0 - 0.015, y1 + 0.015].map((y) => <Part key={y} geo={rbox(w + 0.06, 0.035, 0.03, 0.012)} m={A.binPlain} p={[cx, y, FACE + 0.01]} castShadow={false} />)}
      {[-1, 1].map((s) => <Part key={s} geo={rbox(0.035, y1 - y0 + 0.06, 0.03, 0.012)} m={A.binPlain} p={[cx + s * (w / 2 + 0.015), (y0 + y1) / 2, FACE + 0.01]} castShadow={false} />)}
      {/* la porte, relevée autour de sa charnière du haut, sa poignée creuse */}
      <group position={[cx, BIN.y1 - 0.15, FACE + 0.01]} rotation-x={-2.0}>
        <Part geo={rbox(1.14, 0.68, 0.035, 0.015)} m={A.binPlain} p={[0, -0.34, 0.02]} castShadow={false} />
        <Part geo={rbox(0.42, 0.06, 0.012, 0.005)} m={A.binDark} p={[0, -0.6, 0.04]} castShadow={false} />
      </group>
      {/* le sac à dos : un corps, une poche, une poignée, la sangle qui pend hors du coffre et sa boucle */}
      <Part geo={BACKPACK} m={S.vinyl} p={[cx - 0.24, y0 + 0.24, FACE - 0.03]} castShadow={false} />
      <Part geo={rbox(0.26, 0.01, 0.012, 0.004)} m={A.binDark} p={[cx - 0.24, y0 + 0.26, FACE + 0.156]} castShadow={false} />
      <Part m={A.strap} p={[cx - 0.24, y0 + 0.47, FACE + 0.02]} castShadow={false}>
        <torusGeometry args={[0.06, 0.012, 6, 12, Math.PI]} />
      </Part>
      <Part geo={rbox(0.05, 0.5, 0.014, 0.006)} m={A.strap} p={[cx - 0.4, y0 - 0.2, FACE + 0.05]} rotation-z={0.06} castShadow={false} />
      <Part geo={rbox(0.065, 0.04, 0.02, 0.008)} m={A.steel} p={[cx - 0.41, y0 - 0.33, FACE + 0.06]} castShadow={false} />
      {/* la veste roulée, sa manche qui retombe par-dessus le bord */}
      <Part geo={JACKET} m={S.fabric} p={[cx + 0.24, y0 + 0.14, FACE - 0.02]} castShadow={false} />
    </group>
  )
}

/** Un coussin de nuque en U (menthe, sa pression), un masque de nuit corail à élastique, sur un siège. `position` : le dessus de l'assise. */
function NeckPillow({ position }: { position: V3 }) {
  return (
    <group position={position}>
      <Part geo={NECK} m={S.fabric} p={[-0.04, 0.052, -0.08]} rotation-y={0.5} castShadow={false} />
      {/* la pression qui ferme le U : un bouton crème sur la bride */}
      <Part geo={SPH} m={A.plainWhite} scale={0.017} p={[-0.04 + Math.cos(0.85) * 0.125 * 0.98, 0.105, -0.08 - Math.sin(0.85) * 0.125 * 0.98]} castShadow={false} />
      {/* le masque : un bandeau aux deux coques, le pont du nez, l'élastique en deux brins qui partent sur les côtés */}
      <group position={[0.06, 0.012, 0.2]} rotation-y={0.4}>
        <Part geo={rbox(0.1, 0.018, 0.22, 0.009)} m={A.sock} p={[0, 0.009, 0]} castShadow={false} />
        {[-1, 1].map((s) => <Part key={s} geo={SPH_MID} m={A.sock} scale={[0.05, 0.016, 0.055]} p={[0, 0.016, s * 0.055]} castShadow={false} />)}
        {[-1, 1].map((s) => <Part key={`b${s}`} geo={rbox(0.012, 0.006, 0.07, 0.003)} m={A.cream} p={[-0.02, 0.004, s * 0.14]} rotation-y={s * 0.3} castShadow={false} />)}
      </group>
    </group>
  )
}

/** Le plaid de la compagnie, lilas à bande ivoire, en tas sur l'assise ; un pan retombe devant. `position` : le dessus de l'assise. */
function Blanket({ position }: { position: V3 }) {
  return (
    <group position={position}>
      <Part geo={COVERLET} m={S.fabric} p={[0, 0.03, 0]} rotation-y={0.08} castShadow={false} />
    </group>
  )
}

/** Une basket : semelle blanche, tige violette, bout rond, ouverture sombre, lacets crème, languette. `position` : le sol. */
function Sneaker({ position, ry = 0, side = false }: { position: V3; ry?: number; side?: boolean }) {
  return (
    // couchée sur le flanc, la semelle tournée vers le fond (-z) : on en voit la tranche, la tige et ses lacets regardent la caméra
    <group position={position} rotation-y={ry} rotation-x={side ? Math.PI / 2 - 0.1 : 0}>
      <group position={[0, side ? -0.055 : 0, 0]}>
        <Part geo={SNEAKER} m={S.vinyl} castShadow={false} />
        {[0, 1, 2].map((i) => <Part key={i} geo={rbox(0.012, 0.008, 0.07, 0.003)} m={A.cream} p={[0.0 + i * 0.03, 0.12 - i * 0.017 + 0.012, 0]} rotation-z={-0.5} castShadow={false} />)}
      </group>
    </group>
  )
}

/**
 * Les affaires des passagers qui dorment : le coffre ouvert de la rangée 2, le coussin de nuque et le masque sur le siège D de la rangée 2,
 * le plaid en tas sur le siège D de la rangée 1, les baskets enlevées sur la moquette devant la rangée 2 (l'une couchée). Décor immobile.
 */
export function Belongings() {
  const [r1, r2] = ROW_X
  return (
    <Static>
      <OpenBin />
      <NeckPillow position={[r2, SEAT_TOP, SEAT_Z.D]} />
      <Blanket position={[r1, SEAT_TOP, SEAT_Z.D]} />
      <group position={[1.78, 0, 1.42]} scale={1.6}>
        <Sneaker position={[0, 0, 0]} ry={0.5} />
        <Sneaker position={[0.06, 0, 0.16]} ry={-0.3} side />
      </group>
    </Static>
  )
}
