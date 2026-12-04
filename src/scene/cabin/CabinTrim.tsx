import { Batch, Part, SPH, cyl, rbox, type Item } from '../parts'
import { WIN } from '../parts'
import { C } from './materials'

// Les rondins : le mur du fond a sa face à z = -3,0, celui de gauche à x = -2,995. La neige coiffe les murs à y = 4,3.
// Ce qui dépasse d'un mur dépasse de 1 à 6 cm : rien à fleur.

// Le bout des rondins sur la tranche des deux murs, côté caméra : un rondin sur deux sort un peu plus, comme dans un angle à encoches.
const ROWS = Array.from({ length: 9 }, (_, i) => 0.24 + i * 0.45)
const ENDS_L: Item[] = ROWS.map((y, i) => ({ p: [-3.17, y, 3.2 + 0.015 + (i % 2) * 0.02], s: [0.155, 0.07 + (i % 2) * 0.04, 0.155], r: [Math.PI / 2, 0, 0] }))
const ENDS_B: Item[] = ROWS.map((y, i) => ({ p: [3.26 + 0.015 + (i % 2) * 0.02, y, -3.16], s: [0.155, 0.07 + (i % 2) * 0.04, 0.155], r: [0, 0, Math.PI / 2] }))
const CAPS: Item[] = [
  ...ENDS_L.map((e): Item => ({ ...e, p: [e.p[0], e.p[1], e.p[2] + (e.s as number[])[1] / 2 + 0.003], s: [0.15, 0.006, 0.15] })),
  ...ENDS_B.map((e): Item => ({ ...e, p: [e.p[0] + (e.s as number[])[1] / 2 + 0.003, e.p[1], e.p[2]], s: [0.15, 0.006, 0.15] })),
]

/**
 * Les rondins de la cabane qui manquaient : une lisse de pied sur chaque mur, le bout des rondins sur la tranche des murs,
 * un linteau de rondin au-dessus de la fenêtre et deux consoles sous l'appui.
 */
export function CabinTrim() {
  return (
    <>
      {/* lisse de pied : un demi-rondin posé au pied des murs, ses bouts ronds */}
      <Part geo={cyl(0.085, 0.085, 6.1, 12)} m={C.log} p={[0.1, 0.085, -2.93]} rotation-z={Math.PI / 2} castShadow={false} />
      <Part geo={cyl(0.085, 0.085, 6.1, 12)} m={C.log} p={[-2.93, 0.085, 0.1]} rotation-x={Math.PI / 2} castShadow={false} />
      <Part geo={SPH} m={C.log} scale={[0.085, 0.085, 0.085]} p={[3.15, 0.085, -2.93]} castShadow={false} />
      <Part geo={SPH} m={C.log} scale={[0.085, 0.085, 0.085]} p={[-2.93, 0.085, 3.15]} castShadow={false} />
      {/* rondins qui dépassent sur la tranche : le côté bois, puis le rond clair qui montre les cernes */}
      <Batch geo={cyl(1, 1, 1, 14)} m={C.log} items={[...ENDS_L, ...ENDS_B]} />
      <Batch geo={cyl(1, 1, 1, 14)} m={C.rings} items={CAPS} />
      {/* linteau : un rondin au-dessus de la fenêtre, en retrait de la neige ; deux consoles de bois sous l'appui */}
      <Part geo={cyl(0.085, 0.085, WIN.x1 - WIN.x0 + 0.5, 14)} m={C.log} p={[(WIN.x0 + WIN.x1) / 2, WIN.y1 + 0.17, -2.93]} rotation-z={Math.PI / 2} castShadow={false} />
      {[WIN.x0 + 0.3, WIN.x1 - 0.3].map((x) => (
        <group key={x}>
          <Part geo={rbox(0.09, 0.22, 0.24, 0.03)} m={C.beam} p={[x, WIN.y0 - 0.17, -2.87]} />
          <Part geo={rbox(0.09, 0.06, 0.1, 0.02)} m={C.beam} p={[x, WIN.y0 - 0.32, -2.93]} castShadow={false} />
        </group>
      ))}
    </>
  )
}
