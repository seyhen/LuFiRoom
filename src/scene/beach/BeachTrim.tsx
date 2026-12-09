import { Part, cyl, rbox } from '../parts'
import { DOOR } from './BeachShell'
import { B } from './materials'

// Les murs : lambris nus sur toute la hauteur. Ici leurs moulures de bois blanchi : corniche à deux marches, pilastre d'angle,
// plinthe à talon, lisse à mi-hauteur, et le dessus de la grande porte avec ses consoles. Le mur du fond a sa face à z = -3,0,
// celui de gauche à x = -2,995 : chaque moulure dépasse de 1 à 6 cm, jamais à fleur.
const BACK_L: [number, number] = [-2.93, DOOR.x0 - 0.13]
const BACK_R: [number, number] = [DOOR.x1 + 0.13, 3.18]
const mid = ([a, b]: [number, number]) => (a + b) / 2
const len = ([a, b]: [number, number]) => b - a

export function BeachTrim() {
  const { x0, x1, y1 } = DOOR
  return (
    <>
      {/* corniche en deux marches, le long des deux murs */}
      <Part geo={rbox(6.13, 0.15, 0.08, 0.035)} m={B.trim} p={[0.12, 4.19, -2.945]} castShadow={false} receiveShadow={false} />
      <Part geo={rbox(0.08, 0.15, 6.2, 0.035)} m={B.trim} p={[-2.945, 4.19, 0.1]} castShadow={false} receiveShadow={false} />
      {/* pilastre dans l'angle du fond */}
      <Part geo={rbox(0.13, 4.1, 0.13, 0.05)} m={B.trim} p={[-2.935, 2.05, -2.935]} />
      {/* plinthe à talon : une planche, un talon, un filet */}
      {[BACK_L, BACK_R].map((s, i) => (
        <group key={i}>
          <Part geo={rbox(len(s), 0.2, 0.05, 0.02)} m={B.trim} p={[mid(s), 0.1, -2.975]} castShadow={false} receiveShadow={false} />
          <Part geo={rbox(len(s), 0.04, 0.075, 0.015)} m={B.trim} p={[mid(s), 0.22, -2.962]} castShadow={false} receiveShadow={false} />
        </group>
      ))}
      <Part geo={rbox(0.075, 0.04, 6.3, 0.015)} m={B.trim} p={[-2.962, 0.17, -0.07]} castShadow={false} receiveShadow={false} />
      {/* la lisse à mi-hauteur, en bois flotté, qui reprend la teinte de la planche et du banc */}
      {[BACK_L, BACK_R].map((s, i) => (
        <Part key={i} geo={rbox(len(s), 0.07, 0.05, 0.02)} m={B.driftwood} p={[mid(s), 1.05, -2.975]} castShadow={false} receiveShadow={false} />
      ))}
      <Part geo={rbox(0.05, 0.07, 6.2, 0.02)} m={B.driftwood} p={[-2.975, 1.05, 0.1]} castShadow={false} receiveShadow={false} />
      {/* le dessus de la porte : une corniche qui déborde, deux consoles sous le linteau, un chapeau */}
      <Part geo={rbox(x1 - x0 + 0.58, 0.07, 0.5, 0.03)} m={B.trim} p={[(x0 + x1) / 2, y1 + 0.2, -3.1]} />
      <Part geo={rbox(x1 - x0 + 0.4, 0.05, 0.46, 0.02)} m={B.trim} p={[(x0 + x1) / 2, y1 + 0.25, -3.1]} castShadow={false} receiveShadow={false} />
      {[x0 - 0.2, x1 + 0.2].map((x) => (
        <group key={x}>
          <Part geo={rbox(0.1, 0.2, 0.3, 0.03)} m={B.driftwood} p={[x, y1 - 0.08, -3.08]} />
          <Part geo={cyl(0.03, 0.03, 0.1, 10)} m={B.wood} p={[x, y1 - 0.2, -2.9]} rotation-x={Math.PI / 2} castShadow={false} receiveShadow={false} />
        </group>
      ))}
    </>
  )
}
