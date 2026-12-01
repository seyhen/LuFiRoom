import { M } from '../materials'
import { Batch, Part, SPH, rbox, type Item } from '../parts'
import { B } from './materials'

// Deux livres empilés, de travers, dans le coin de devant, hors de l'ombre du chapeau de la lampe (rayon 0,335 autour de
// x = -2,68, z = -2,72) : couverture rose et menthe ; les pages dépassent un peu sur la tranche.
const book = (y: number, w: number, d: number, r: number, c: number): Item[] => [
  { p: [-2.25, y, -2.25], s: [w, 0.08, d], r: [0, r, 0], c },
  { p: [-2.25, y, -2.25], s: [w - 0.03, 0.06, d + 0.012], r: [0, r, 0], c: 0xfff5e6 },
]
const BOOKS: Item[] = [...book(0.8, 0.34, 0.25, 0.2, 0xf3afc6), ...book(0.88, 0.3, 0.22, -0.15, 0x8fd8c6)]

/** Table de chevet rose : deux tiroirs à boutons et deux livres. La lampe est posée dessus (voir BedroomScene). */
export function Nightstand() {
  return (
    <>
      {/* quatre pieds en boule aplatie */}
      {[[-2.86, -2.86], [-2.14, -2.86], [-2.86, -2.18], [-2.14, -2.18]].map(([x, z]) => (
        <Part key={`${x}${z}`} geo={SPH} m={M.woodLeg} scale={[0.075, 0.06, 0.075]} p={[x, 0.07, z]} />
      ))}
      <Part geo={rbox(0.95, 0.6, 0.9, 0.12)} m={B.blush} p={[-2.5, 0.4, -2.52]} />
      {/* le plateau déborde, son chant est rond */}
      <Part geo={rbox(1.04, 0.07, 0.98, 0.035)} m={M.cream} p={[-2.5, 0.735, -2.52]} />
      {/* deux tiroirs bombés qui dépassent de la façade, chacun avec son bouton à collerette */}
      {[0.55, 0.26].map((y) => (
        <group key={y}>
          <Part geo={rbox(0.06, 0.22, 0.74, 0.05)} m={B.blushDeep} p={[-2.02, y - 0.05, -2.52]} />
          <Part m={M.butterDeep} p={[-1.985, y - 0.05, -2.52]} rotation-y={Math.PI / 2} castShadow={false}>
            <torusGeometry args={[0.032, 0.01, 8, 18]} />
          </Part>
          <Part geo={SPH} m={M.butter} scale={[0.03, 0.04, 0.04]} p={[-1.985, y - 0.05, -2.52]} />
        </group>
      ))}
      <Batch geo={rbox(1, 1, 1, 0.1)} m={B.trim} items={BOOKS} shadow />
    </>
  )
}
