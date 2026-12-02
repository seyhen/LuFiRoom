import { SPH, Part, rbox } from '../parts'
import { blob, box, ell } from '../blob'
import { LatheGeometry, Vector2 } from 'three'
import { T } from './materials'

// Le fauteuil club et son pouf, sculptés d'une seule peau (blob) : velours bleu canard bien rembourré, accoudoirs roulés, dossier
// capitonné de boutons de laiton, pieds tournés. Repère du fauteuil : son pied ; le dos est vers -z, l'assise regarde +z.
const TEAL = 0x2f6b6b, TEAL_LIGHT = 0x3b8080, TEAL_DEEP = 0x275a5a, BURGUNDY = 0x8e2f3a, BURGUNDY_LIGHT = 0xa43f4b
const WOOL = 0xe8dcc6

const CHAIR = blob(
  [
    // le caisson de l'assise, puis le coussin bombé
    box([0, 0.3, 0.02], [0.43, 0.13, 0.4], 0.1, { color: TEAL_DEEP }),
    box([0, 0.47, 0.07], [0.29, 0.07, 0.31], 0.06, { color: TEAL_LIGHT, k: 0.05 }),
    ell([0, 0.5, 0.08], [0.28, 0.05, 0.3], { color: TEAL_LIGHT, k: 0.05 }),
    // le dossier haut, légèrement renversé, et son bourrelet de tête
    box([0, 0.66, -0.31], [0.43, 0.3, 0.1], 0.09, { rot: [-0.1, 0, 0], color: TEAL }),
    ell([0, 0.96, -0.34], [0.4, 0.075, 0.115], { rot: [-0.1, 0, 0], color: TEAL_LIGHT, k: 0.06 }),
    // les accoudoirs : un massif et un rouleau dessus, qui dépasse un peu devant et derrière
    ...[1, -1].flatMap((s) => [
      box([s * 0.38, 0.46, 0.0], [0.09, 0.19, 0.4], 0.08, { color: TEAL }),
      ell([s * 0.385, 0.66, 0.0], [0.115, 0.075, 0.43], { color: TEAL_LIGHT, k: 0.05 }),
    ]),
  ],
  { h: 0.022, k: 0.04 },
)

// pieds tournés : une boule, un fuseau, un petit galet
const LEG = new LatheGeometry([[0.001, 0], [0.028, 0.004], [0.036, 0.02], [0.026, 0.05], [0.02, 0.08], [0.03, 0.115], [0.034, 0.14], [0.001, 0.14]].map(([x, y]) => new Vector2(x, y)), 14)

// le plaid de laine plié sur l'assise, et le coussin du fond
const THROW = blob(
  [
    box([0, 0, 0], [0.17, 0.028, 0.16], 0.028, { color: WOOL }),
    box([0, 0.036, 0.005], [0.15, 0.025, 0.14], 0.025, { color: 0xd8c9ae, k: 0.03 }),
  ],
  { h: 0.014, paint: (p, c) => (Math.abs(p.z) % 0.07 < 0.012 && p.y > 0.03 ? c.setHex(0xd9a441) : c) },
)
const SQUAB = blob([box([0, 0, 0], [0.2, 0.19, 0.055], 0.05, { color: BURGUNDY }), ell([0, 0, 0.012], [0.19, 0.18, 0.06], { color: BURGUNDY_LIGHT, k: 0.04 })], { h: 0.016 })
const POUF = blob(
  [
    box([0, 0.15, 0], [0.25, 0.14, 0.25], 0.12, { color: BURGUNDY }),
    ell([0, 0.27, 0], [0.22, 0.055, 0.22], { color: BURGUNDY_LIGHT, k: 0.06 }),
    // le creux autour du bouton
    ell([0, 0.325, 0], [0.04, 0.02, 0.04], { op: 'sub', k: 0.03 }),
  ],
  { h: 0.022, k: 0.04 },
)

const TUFTS: [number, number][] = [[-0.22, 0.52], [0, 0.52], [0.22, 0.52], [-0.11, 0.68], [0.11, 0.68], [-0.22, 0.84], [0, 0.84], [0.22, 0.84]]

/** Fauteuil club de velours bleu canard : assise et dossier capitonnés, accoudoirs roulés, pieds tournés, un plaid, un journal, un coussin. */
export function ClubChair() {
  return (
    <>
      <group position={[2.55, 0, -1.75]} rotation-y={-1.15}>
        <Part geo={CHAIR} m={T.plush} />
        {[[-0.32, -0.28], [0.32, -0.28], [-0.32, 0.28], [0.32, 0.28]].map(([x, z]) => (
          <Part key={`${x}${z}`} geo={LEG} m={T.mahoganyDark} p={[x, 0, z]} />
        ))}
        {/* les boutons de laiton du capitonnage, enfoncés dans le velours du dossier */}
        {TUFTS.map(([x, y]) => (
          <Part key={`${x}${y}`} geo={SPH} m={T.brass} scale={0.014} p={[x, y, -0.2 - (y - 0.52) * 0.1]} castShadow={false} />
        ))}
        {/* un liseré de laiton sur le bas du caisson, et les clous de la tapisserie */}
        {[-0.3, -0.15, 0, 0.15, 0.3].map((x) => (
          <Part key={x} geo={SPH} m={T.brass} scale={0.01} p={[x, 0.2, 0.42]} castShadow={false} />
        ))}
        <Part geo={SQUAB} m={T.plush} p={[0.02, 0.7, -0.14]} rotation={[-0.1, 0.12, 0.08]} castShadow={false} />
        <Part geo={rbox(0.24, 0.02, 0.32, 0.008)} m={T.cream} p={[0.4, 0.745, 0.08]} rotation-y={0.1} castShadow={false} />
        <Part geo={THROW} m={T.plush} p={[-0.02, 0.58, 0.14]} rotation-y={0.4} castShadow={false} />
      </group>
      {/* le pouf rond, boutonné, sur ses pieds */}
      <group position={[1.05, 0, -0.75]}>
        <Part geo={POUF} m={T.plush} p={[0, 0.03, 0]} />
        {[0, 1, 2].map((i) => (
          <Part key={i} geo={LEG} m={T.mahoganyDark} p={[Math.cos(i * 2.094 + 0.5) * 0.17, 0, Math.sin(i * 2.094 + 0.5) * 0.17]} scale={[0.7, 0.3, 0.7]} />
        ))}
        <Part geo={SPH} m={T.gold} scale={0.022} p={[0, 0.335, 0]} castShadow={false} />
        <Part m={T.gold} p={[0, 0.2, 0]} rotation-x={Math.PI / 2} castShadow={false}>
          <torusGeometry args={[0.258, 0.007, 6, 28]} />
        </Part>
      </group>
    </>
  )
}
