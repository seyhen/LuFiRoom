import { LatheGeometry, Vector2 } from 'three'
import { Part, cyl } from '../parts'
import { blob, box, ell } from '../blob'
import { A } from './materials'

// Le fauteuil de lecture, sculpté d'une seule peau (blob) : velours ocre, assise creusée sous un gros coussin, dossier en coquille
// qui enveloppe les épaules, accoudoirs ronds, plaid de laine jeté sur l'accoudoir gauche. Repère : le pied du fauteuil, dos à -z.
const OCHRE = 0xd9a441, OCHRE_DEEP = 0xc08d2e, OCHRE_LIGHT = 0xe6b95a, CREAM = 0xf6ead6, TERRA = 0xc7703e, NAVY = 0x2c4a6e, NAVY_LIGHT = 0x3b5f88

const CHAIR = blob(
  [
    box([0, 0.3, 0], [0.4, 0.13, 0.37], 0.11, { color: OCHRE_DEEP }),
    box([0, 0.46, 0.06], [0.27, 0.075, 0.3], 0.07, { color: OCHRE_LIGHT, k: 0.05 }),
    ell([0, 0.49, 0.07], [0.26, 0.055, 0.28], { color: OCHRE_LIGHT, k: 0.05 }),
    // la coquille du dossier : une grande lentille qui se referme sur les épaules
    box([0, 0.72, -0.3], [0.4, 0.34, 0.1], 0.1, { rot: [-0.14, 0, 0], color: OCHRE }),
    ell([0, 0.78, -0.27], [0.36, 0.3, 0.08], { rot: [-0.14, 0, 0], color: OCHRE_LIGHT, k: 0.07 }),
    ...[1, -1].flatMap((s) => [
      ell([s * 0.37, 0.62, -0.2], [0.09, 0.28, 0.12], { rot: [-0.14, 0, 0], color: OCHRE, k: 0.07 }),
      // l'accoudoir : un massif et un dessus rond qui avance au-delà de l'assise
      box([s * 0.4, 0.46, 0.04], [0.085, 0.16, 0.34], 0.08, { color: OCHRE }),
      ell([s * 0.4, 0.62, 0.05], [0.105, 0.06, 0.36], { color: OCHRE_LIGHT, k: 0.05 }),
    ]),
  ],
  { h: 0.019, k: 0.04 },
)

// le coussin de velours bleu de Prusse, calé dans le dossier
const SQUAB = blob([box([0, 0, 0], [0.19, 0.17, 0.05], 0.045, { color: NAVY }), ell([0, 0, 0.012], [0.18, 0.16, 0.055], { color: NAVY_LIGHT, k: 0.04 })], { h: 0.015 })

// le plaid : le dessus de l'assise, la remontée contre l'accoudoir, le dessus, la chute dehors ; les raies de terre cuite en bordure
const PLAID = blob(
  [
    box([-0.09, 0.545, 0.12], [0.17, 0.018, 0.21], 0.018, { color: CREAM }),
    box([-0.255, 0.585, 0.12], [0.017, 0.07, 0.21], 0.017, { color: CREAM, k: 0.04 }),
    box([-0.36, 0.675, 0.12], [0.115, 0.018, 0.21], 0.018, { color: CREAM, k: 0.04 }),
    box([-0.472, 0.53, 0.12], [0.017, 0.14, 0.21], 0.017, { color: CREAM, k: 0.04 }),
  ],
  { h: 0.013, paint: (p, c) => (Math.abs(Math.abs(p.z - 0.12) - 0.12) < 0.02 || Math.abs(Math.abs(p.z - 0.12) - 0.17) < 0.006 ? c.setHex(TERRA) : c) },
)

const LEG = new LatheGeometry([[0.001, 0], [0.026, 0.004], [0.032, 0.02], [0.022, 0.06], [0.018, 0.1], [0.03, 0.14], [0.034, 0.165], [0.001, 0.165]].map(([x, y]) => new Vector2(x, y)), 14)

/** Le fauteuil de lecture : velours ocre moulé, coussin bleu, plaid de laine frangé, pieds tournés. */
export function Armchair() {
  return (
    <>
      <Part geo={CHAIR} m={A.plush} />
      {[[-0.3, -0.28], [0.3, -0.28], [-0.3, 0.28], [0.3, 0.28]].map(([x, z]) => (
        <Part key={`${x}${z}`} geo={LEG} m={A.oakDark} p={[x, 0, z]} rotation={[-z * 0.35, 0, x * 0.35]} />
      ))}
      {/* un liseré de clous de laiton sous l'assise, sur l'avant */}
      {[-0.3, -0.18, -0.06, 0.06, 0.18, 0.3].map((x) => (
        <Part key={x} geo={cyl(0.009, 0.009, 0.01, 8)} m={A.brass} p={[x, 0.22, 0.375]} rotation-x={Math.PI / 2} castShadow={false} />
      ))}
      <Part geo={SQUAB} m={A.plush} p={[0.1, 0.66, -0.17]} rotation={[-0.2, 0.1, 0.15]} castShadow={false} />
      <Part geo={PLAID} m={A.plush} castShadow={false} />
    </>
  )
}
