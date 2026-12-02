import { useMemo } from 'react'
import { Color } from 'three'
import { M, skin } from '../materials'
import { Batch, Part, SPH_LO, type Item, type V3 } from '../parts'
import { blob, box, ell } from '../blob'
import { L } from './materials'
import { lathe } from './turned'

// Le fauteuil club du gardien, d'une seule peau de cuir : une assise moulée, un dossier capitonné de boutons de laiton, deux accoudoirs
// roulés aux volutes sombres, un ourlet de passepoil devant ; une couverture rayée jetée sur l'accoudoir droit. Il regarde vers +z.
const COGNAC = 0xb8663f, DARK = 0x84472c, DEEP = 0x6a3722
const NAVY = 0x2b4a6f, CREAM = 0xf0e6cc, RED = 0xc4483f

// le dossier penche de 0,12 rad vers l'arrière : la face avant à la hauteur y se trouve à z = backZ(y)
const backZ = (y: number) => -0.38 - 0.12 * (y - 0.86) + 0.118

// les trous du capitonnage : trois rangs en quinconce, creusés dans le cuir ; un bouton de laiton au fond de chacun
const TUFTS: V3[] = [[-0.26, 1.08], [0, 1.08], [0.26, 1.08], [-0.13, 0.93], [0.13, 0.93], [-0.26, 0.78], [0, 0.78], [0.26, 0.78]].map(([x, y]) => [x, y, backZ(y)])

const SEAT = blob(
  [
    // le cadre bas, sombre, et l'assise bombée par-dessus
    box([0, 0.36, 0.02], [0.47, 0.14, 0.42], 0.1, { color: DEEP }),
    box([0, 0.55, 0.07], [0.37, 0.09, 0.36], 0.08, { color: COGNAC, k: 0.05 }),
    ell([0, 0.62, 0.05], [0.33, 0.045, 0.3], { color: COGNAC, k: 0.06 }),
    // l'ourlet de devant : un boudin de passepoil
    ell([0, 0.5, 0.43], [0.38, 0.07, 0.06], { color: DARK, k: 0.05 }),
    // le dossier bombé, incliné, et son rouleau de tête
    box([0, 0.86, -0.38], [0.5, 0.46, 0.12], 0.1, { rot: [-0.12, 0, 0], color: COGNAC, k: 0.05 }),
    ell([0, 1.3, -0.43], [0.5, 0.075, 0.1], { color: DARK, k: 0.07 }),
    // les accoudoirs : un corps, un rouleau dessus, une volute devant
    ...[-1, 1].flatMap((s) => [
      box([s * 0.47, 0.6, 0.02], [0.1, 0.14, 0.4], 0.09, { color: COGNAC, k: 0.05 }),
      ell([s * 0.47, 0.76, 0.02], [0.115, 0.075, 0.42], { color: COGNAC, k: 0.06 }),
      ell([s * 0.47, 0.66, 0.43], [0.105, 0.115, 0.07], { color: DARK, k: 0.05 }),
    ]),
    // les creux du capitonnage
    ...TUFTS.map(([x, y, z]) => ell([x, y, z + 0.012], 0.03, { op: 'sub', k: 0.025 })),
  ],
  { h: 0.025, k: 0.045 },
)

// la couverture : posée sur l'assise (à gauche), elle monte sur l'accoudoir droit et retombe à l'extérieur ; des rayures marine et
// crème peintes sur les sommets, une bordure rouge aux deux bouts
const c1 = new Color(NAVY), c2 = new Color(CREAM), c3 = new Color(RED)
const THROW = blob(
  [
    box([0, 0, 0.1], [0.35, 0.02, 0.3], 0.018, { color: CREAM }),
    box([0.35, 0.09, 0.1], [0.016, 0.1, 0.3], 0.015, { color: CREAM }),
    box([0.48, 0.175, 0.1], [0.14, 0.02, 0.3], 0.018, { color: CREAM }),
    box([0.615, 0, 0.1], [0.018, 0.17, 0.3], 0.015, { color: CREAM }),
  ],
  {
    h: 0.014,
    k: 0.03,
    // des rayures marine et crème qui courent le long du bord, et une frange rouge aux deux extrémités
    paint: (p, base) => {
      const z = p.z - 0.1
      if (Math.abs(z) > 0.272) return base.copy(c3)
      return base.copy(Math.floor((z + 0.3) / 0.075) % 2 ? c2 : c1)
    },
  },
)

// quatre pieds tournés : une boule aplatie, un fuseau, un collier
const LEG = lathe([[0.03, 0], [0.045, 0.02], [0.05, 0.05], [0.036, 0.09], [0.034, 0.15], [0.042, 0.19], [0.04, 0.22]], 14)
const leather = skin({ roughness: 0.5, clearcoat: 0.55, clearcoatRoughness: 0.28, sheen: 0.15 })
const wool = skin({ roughness: 0.92, clearcoat: 0.02, sheen: 0.5 })

// les clous de tapissier le long du bas de l'assise, des accoudoirs et du pied du dossier
const NAILS: Item[] = [
  ...Array.from({ length: 9 }, (_, i): Item => ({ p: [-0.34 + i * 0.085, 0.5, 0.488], s: 0.016, c: 0xd9b45a })),
  ...Array.from({ length: 6 }, (_, i): Item => ({ p: [0.581, 0.62, -0.28 + i * 0.12], s: 0.016, c: 0xd9b45a })),
  ...Array.from({ length: 6 }, (_, i): Item => ({ p: [-0.581, 0.62, -0.28 + i * 0.12], s: 0.016, c: 0xd9b45a })),
]

/** Le fauteuil club en cuir cognac et sa couverture rayée : il est posé à (0,55 ; 0,65) en tournant de 0,55 rad (voir Reading). */
export function ClubChair() {
  const buttons = useMemo<Item[]>(() => TUFTS.map(([x, y, z]) => ({ p: [x, y, z + 0.004], s: [0.019, 0.019, 0.012], c: 0xd9b45a })), [])
  return (
    <>
      <Part geo={SEAT} m={leather} />
      <Part geo={THROW} m={wool} p={[0, 0.69, 0]} />
      {[[-0.4, -0.36], [0.4, -0.36], [-0.4, 0.36], [0.4, 0.36]].map(([x, z]) => (
        <Part key={`${x}${z}`} geo={LEG} m={L.oakDark} p={[x, 0, z]} />
      ))}
      <Batch geo={SPH_LO} m={M.brass} items={buttons} />
      <Batch geo={SPH_LO} m={M.brass} items={NAILS} />
    </>
  )
}
