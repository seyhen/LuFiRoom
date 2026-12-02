import { M, skin } from '../materials'
import { Batch, Part, type Item } from '../parts'
import { blob, box, ell } from '../blob'
import { DOT, S } from './materials'
import { lathe } from './turned'

// Le fauteuil du capitaine, en cuir lie-de-vin : un fauteuil crapaud d'une seule peau, la coque en demi-baquet (dossier et accoudoirs
// d'un seul tenant, l'intérieur creusé), l'assise et son coussin à part, une plinthe sombre cloutée de laiton, quatre pieds tournés.
// Il regarde vers +z (la rotation est dans Seating).
const WINE = 0x8a3038, WINE_DEEP = 0x5e1f27, WINE_LIGHT = 0xa8444c, CREAM = 0xf0e6c8, TEAL = 0x1f6a70

const SHELL = blob(
  [
    // la plinthe sombre, le corps du baquet, le rouleau du bord
    box([0, 0.32, 0], [0.47, 0.13, 0.43], 0.1, { color: WINE_DEEP }),
    ell([0, 0.64, -0.02], [0.51, 0.4, 0.47], { color: WINE, k: 0.08 }),
    ell([0, 0.98, -0.2], [0.45, 0.1, 0.3], { color: WINE_LIGHT, k: 0.07 }),
    // creuser l'intérieur du baquet, et l'ouverture devant au-dessus de l'assise
    ell([0, 0.9, 0.14], [0.4, 0.42, 0.4], { op: 'sub', k: 0.05 }),
    box([0, 0.84, 0.62], [0.7, 0.3, 0.34], 0.12, { op: 'sub', k: 0.06 }),
  ],
  { h: 0.042, k: 0.06 },
)
const CUSHION = blob([box([0, 0, 0], [0.33, 0.07, 0.3], 0.065, { color: WINE_DEEP }), ell([0, 0.025, 0], [0.31, 0.06, 0.28], { color: WINE_LIGHT, k: 0.05 }), ell([0, 0.075, 0], 0.025, { color: WINE_DEEP, op: 'sub', k: 0.03 })], { h: 0.032, k: 0.05 })
const PILLOW = blob([box([0, 0, 0], [0.2, 0.15, 0.05], 0.045, { color: CREAM }), ell([0, 0, 0.012], [0.18, 0.13, 0.055], { color: CREAM, k: 0.04 }), ell([0, 0, 0.065], 0.02, { color: TEAL, op: 'sub', k: 0.02 })], { h: 0.028, k: 0.045 })
const leather = skin({ roughness: 0.5, clearcoat: 0.5, clearcoatRoughness: 0.28, sheen: 0.15 })
const pillowMat = skin({ roughness: 0.85, clearcoat: 0.03, sheen: 0.5 })
// un pied : une boule de laiton, un fuseau, une bague
const FOOT = lathe([[0.03, 0], [0.04, 0.02], [0.045, 0.045], [0.032, 0.09], [0.028, 0.14], [0.036, 0.18], [0.034, 0.21]], 12)
// les clous de laiton de la plinthe
const STUDS: Item[] = Array.from({ length: 9 }, (_, i): Item => ({ p: [-0.36 + i * 0.09, 0.3, 0.462], s: 0.02, c: 0xd9b45a }))

/** Le fauteuil crapaud lie-de-vin du sous-marin : posé à son pied (le groupe parent le tourne vers la pièce). */
export function TubChair() {
  return (
    <>
      <Part geo={SHELL} m={leather} />
      <Part geo={CUSHION} m={leather} p={[0, 0.55, 0.1]} castShadow={false} />
      <Part geo={PILLOW} m={pillowMat} p={[0.04, 0.86, -0.22]} rotation={[-0.3, 0.12, 0.08]} castShadow={false} />
      {[[-0.36, -0.34], [0.36, -0.34], [-0.36, 0.34], [0.36, 0.34]].map(([x, z]) => (
        <Part key={`${x}${z}`} geo={FOOT} m={S.brass} p={[x, 0, z]} />
      ))}
      <Batch geo={DOT} m={M.brass} items={STUDS} />
    </>
  )
}
