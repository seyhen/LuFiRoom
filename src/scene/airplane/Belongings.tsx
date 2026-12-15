import { useBaked } from './baked'
import { Part, rbox } from '../parts'
import { Static } from '../Static'
import { A } from './materials'
import { BIN, IN } from './layout'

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
    </group>
  )
}

/**
 * Les affaires des passagers qui dorment : le coffre ouvert de la rangée 2, le coussin de nuque et le masque sur le siège D de la rangée 2,
 * le plaid en tas sur le siège D de la rangée 1, les baskets enlevées sur la moquette devant la rangée 2 (l'une couchée). Décor immobile.
 */
export function Belongings() {
  // le sac à dos, la veste, le coussin de nuque, le masque, le plaid et les baskets : un modèle Blender en coordonnées du monde (belongings.py)
  const [geo, m] = useBaked('belongings', { roughness: 0.9, clearcoat: 0.05, sheen: 0.4, sheenRoughness: 0.6 })
  return (
    <Static>
      <OpenBin />
      <Part geo={geo} m={m} castShadow={false} />
    </Static>
  )
}
