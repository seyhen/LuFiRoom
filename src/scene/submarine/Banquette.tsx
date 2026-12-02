import { M, skin } from '../materials'
import { Batch, Part, rbox, type Item } from '../parts'
import { blob, box, ell } from '../blob'
import { DOT, S } from './materials'

// La banquette sous le hublot : trois coussins d'assise capitonnés et trois dossiers boutonnés, en cuir lie-de-vin, chacun d'une seule
// peau, sur un coffre d'acajou ; deux coussins sarcelle à passepoil. Les coussins sont séparés par un joint de 7 cm pour qu'on les lise.
const WINE_DEEP = 0x5e1f27, WINE_LIGHT = 0xa8444c, TEAL = 0x1f6a70, TEAL_LIGHT = 0x2c8890

const SEAT = blob(
  [
    box([0, 0, 0], [0.355, 0.07, 0.31], 0.065, { color: WINE_DEEP }),
    ell([0, 0.028, 0], [0.33, 0.055, 0.285], { color: WINE_LIGHT, k: 0.05 }),
    // le bouton du capitonnage et ses quatre plis en croix
    ell([0, 0.078, 0], 0.025, { op: 'sub', k: 0.03 }),
    ...[[-0.18, 0.0], [0.18, 0.0], [0, -0.16], [0, 0.16]].map(([x, z]) => ell([x, 0.085, z], [0.03, 0.02, 0.03], { op: 'sub', k: 0.03 })),
  ],
  { h: 0.04, k: 0.05 },
)
const BACK = blob(
  [
    box([0, 0, 0], [0.355, 0.16, 0.075], 0.065, { color: WINE_DEEP }),
    ell([0, 0.01, 0.012], [0.33, 0.14, 0.065], { color: WINE_LIGHT, k: 0.05 }),
    ...[[-0.17, 0.05], [0.17, 0.05], [0, -0.06]].map(([x, y]) => ell([x, y, 0.082], 0.024, { op: 'sub', k: 0.025 })),
  ],
  { h: 0.038, k: 0.05 },
)
const PILLOW = blob([box([0, 0, 0], [0.21, 0.16, 0.055], 0.05, { color: TEAL }), ell([0, 0, 0.012], [0.19, 0.14, 0.06], { color: TEAL_LIGHT, k: 0.04 }), ell([0, 0, 0.07], 0.02, { op: 'sub', k: 0.02 })], { h: 0.032, k: 0.045 })
const leather = skin({ roughness: 0.5, clearcoat: 0.5, clearcoatRoughness: 0.28, sheen: 0.15 })
const fabric = skin({ roughness: 0.85, clearcoat: 0.03, sheen: 0.5 })

const XS = [-0.77, 0, 0.77]
// les boutons de laiton au creux des dossiers, et un rang de clous le long du coffre
const BUTTONS: Item[] = XS.flatMap((x) => [
  ...[[-0.17, 0.05], [0.17, 0.05], [0, -0.06]].map(([dx, dy]): Item => ({ p: [x + dx, 0.8 + dy * 0.993, -0.168 - dy * 0.12], s: [0.02, 0.02, 0.012], c: 0xd9b45a })),
  { p: [x, 0.612, 0.03], s: [0.022, 0.012, 0.022], c: 0xd9b45a },
])
const STUDS: Item[] = Array.from({ length: 12 }, (_, i): Item => ({ p: [-1.05 + (2.1 * i) / 11, 0.5, 0.352], s: 0.018, c: 0xd9b45a }))

/** Le contenu du groupe de la banquette (voir Seating : le groupe est posé en (PORT.x, 0, -2,58), le coffre en 2,3 × 0,7). */
export function Banquette() {
  return (
    <>
      <Part geo={rbox(2.3, 0.44, 0.7, 0.07)} m={S.wood} p={[0, 0.25, 0]} />
      <Part geo={rbox(2.36, 0.07, 0.74, 0.03)} m={S.woodDark} p={[0, 0.035, 0.0]} castShadow={false} />
      {XS.map((x) => (
        <group key={x}>
          <Part geo={SEAT} m={leather} p={[x, 0.545, 0.03]} castShadow={false} />
          <Part geo={BACK} m={leather} p={[x, 0.79, -0.25]} rotation-x={-0.12} castShadow={false} />
        </group>
      ))}
      <Batch geo={DOT} m={M.brass} items={STUDS} />
      <Batch geo={DOT} m={M.brass} items={BUTTONS} />
      {[-0.88, 0.45].map((x, i) => (
        <Part key={x} geo={PILLOW} m={fabric} p={[x, 0.82, -0.11]} rotation={[-0.2, i ? -0.2 : 0.15, i ? 0.06 : -0.08]} castShadow={false} />
      ))}
    </>
  )
}
