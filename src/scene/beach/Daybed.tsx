import { Color } from 'three'
import { blob, box, ell } from '../blob'
import { Batch, Part, SPH, cyl, rbox, type Item } from '../parts'
import { B } from './materials'
import { pillow, soft, stripes, turned } from './soft'

// Le lit de jour : un cadre de rotin aux pieds tournés, un matelas de lin capitonné (huit creux de boutons), trois gros
// coussins dodus (lin, rayé corail, turquoise), un plaid de verre de mer qui retombe sur le côté avec ses franges.
const LINEN = 0xf7f1e6, CORAL = 0xf08a76, CREAM = 0xf6efe4, TURQ = 0x3fb8b0, SEAG = 0xa8dccb, BUTTER = 0xf6d071

// Le pied : un fût tourné entre deux renflements, sur une bague de laiton clair.
const LEG = turned([[0.001, 0], [0.04, 0], [0.05, 0.015], [0.04, 0.03], [0.028, 0.06], [0.038, 0.1], [0.045, 0.14], [0.034, 0.175], [0.04, 0.2], [0.001, 0.2]], 14)

// Le matelas : un bloc rond, ses boutons de capitonnage creusés sur le dessus (2 × 5), le dessous plus foncé.
const MATTRESS = blob(
  [
    box([0, 0, 0], [0.4, 0.08, 1.0], 0.07, { color: LINEN }),
    ell([0, 0.01, 0], [0.36, 0.085, 0.96], { color: LINEN, k: 0.06 }),
    ...[-1, 1].flatMap((sx) => [-0.76, -0.38, 0, 0.38, 0.76].map((z) => ell([sx * 0.17, 0.095, z], [0.022, 0.02, 0.022], { op: 'sub', k: 0.03 }))),
  ],
  { h: 0.028, k: 0.05, paint: (p, c) => c.lerp(new Color(0xd9ccb6), Math.max(0, Math.min(1, (-0.03 - p.y) / 0.05)) * 0.5) },
)

const stripe = stripes('y', 0.075, CORAL, CREAM)
const CUSHION_A = pillow(0.24, 0.5, 0.62, LINEN)
const CUSHION_B = pillow(0.24, 0.48, 0.6, CREAM, { paint: stripe })
const CUSHION_C = pillow(0.24, 0.46, 0.58, TURQ)
const BOLSTER = pillow(0.14, 0.3, 0.34, BUTTER)

// Le plaid : le dessus plat sur le matelas, le pan qui retombe sur le côté ; deux liserés clairs aux bords.
const PLAID = blob(
  [
    box([0, 0, 0], [0.41, 0.022, 0.23], 0.02, { color: SEAG }),
    box([0.4, -0.15, 0], [0.022, 0.17, 0.23], 0.02, { color: SEAG, k: 0.05 }),
  ],
  { h: 0.016, k: 0.04, paint: (p, c) => (Math.abs(Math.abs(p.z) - 0.19) < 0.012 ? c.set(0xfff4e6) : c) },
)
const FRINGE: Item[] = Array.from({ length: 9 }, (_, i) => ({ p: [0.402, -0.345, -0.2 + i * 0.05], s: [0.008, 0.07, 0.008], c: LINEN }))
// Les barreaux d'osier du flanc, serrés sous le rebord.
const SLATS: Item[] = Array.from({ length: 16 }, (_, i) => ({ p: [0.462, 0.285, -0.99 + i * 0.132], s: [0.03, 0.14, 0.05], c: i % 2 ? 0xe3bd8a : 0xf0cf9c }))

/**
 * Lit de jour en rotin contre le mur : un matelas de lin, de gros coussins (lin, rayé corail, turquoise), un plaid de
 * verre de mer jeté au pied. Le chat y fait la sieste.
 */
export function Daybed() {
  return (
    <group position={[-2.5, 0, -0.3]}>
      {/* cadre : pieds tournés, ceinture, dossier bas et accotoirs en rotin */}
      {[[-0.38, -1.0], [0.38, -1.0], [-0.38, 1.0], [0.38, 1.0]].map(([x, z]) => (
        <Part key={`${x}${z}`} geo={LEG} m={B.wood} p={[x, 0, z]} />
      ))}
      <Part geo={rbox(0.92, 0.2, 2.16, 0.07)} m={B.rattan} p={[0, 0.27, 0]} />
      {/* les barreaux du flanc (côté pièce), un cordon de cane qui court dessous */}
      <Batch geo={rbox(1, 1, 1, 0.3)} m={B.cane} items={SLATS} />
      <Part geo={cyl(0.025, 0.025, 2.1, 10)} m={B.cane} p={[0.465, 0.2, 0]} rotation-x={Math.PI / 2} castShadow={false} />
      <Part geo={rbox(0.14, 0.5, 2.16, 0.06)} m={B.rattan} p={[-0.44, 0.58, 0]} />
      {/* le haut du dossier roulé, avec un bouton à chaque bout */}
      <Part geo={cyl(0.07, 0.07, 2.2, 14)} m={B.cane} p={[-0.44, 0.84, 0]} rotation-x={Math.PI / 2} />
      {[-1.1, 1.1].map((z) => (
        <Part key={z} geo={SPH} m={B.cane} scale={0.08} p={[-0.44, 0.84, z]} castShadow={false} />
      ))}
      {[-1.06, 1.06].map((z) => (
        <group key={z}>
          <Part geo={rbox(0.92, 0.42, 0.12, 0.06)} m={B.rattan} p={[0, 0.54, z]} />
          <Part geo={cyl(0.06, 0.06, 0.94, 14)} m={B.cane} p={[0, 0.77, z]} rotation-z={Math.PI / 2} />
        </group>
      ))}
      {/* le matelas et les coussins */}
      <Part geo={MATTRESS} m={soft} p={[0.04, 0.45, 0]} />
      <Part geo={CUSHION_A} m={soft} p={[-0.27, 0.74, -0.62]} rotation-z={-0.18} castShadow={false} />
      <Part geo={CUSHION_B} m={soft} p={[-0.27, 0.73, 0.02]} rotation-z={-0.2} castShadow={false} />
      <Part geo={CUSHION_C} m={soft} p={[-0.27, 0.72, 0.64]} rotation-z={-0.18} castShadow={false} />
      <Part geo={BOLSTER} m={soft} p={[-0.1, 0.66, 0.38]} rotation={[0.2, 0.3, -0.25]} castShadow={false} />
      {/* le plaid au pied, qui retombe sur le côté, avec ses franges */}
      <group position={[0.06, 0.55, 0.72]} rotation-z={-0.01}>
        <Part geo={PLAID} m={soft} castShadow={false} />
        <Batch geo={rbox(1, 1, 1, 0.4)} m={B.linen} items={FRINGE} />
      </group>
      {/* un livre ouvert retourné sur le matelas */}
      <group position={[0.18, 0.56, -0.15]} rotation-y={0.4}>
        {[-1, 1].map((s) => (
          <Part key={s} geo={rbox(0.12, 0.022, 0.17, 0.01)} m={B.coral} p={[s * 0.055, 0, 0]} rotation-z={-s * 0.3} castShadow={false} />
        ))}
      </group>
    </group>
  )
}
