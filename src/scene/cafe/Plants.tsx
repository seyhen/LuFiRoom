import { TAU } from '../../math'
import { Part, cyl } from '../parts'
import { Leaf } from '../nature/Leaf'
import { turned } from './soft'
import { K } from './materials'

// Grandes feuilles de figuier lyre : [hauteur, angle autour du tronc, inclinaison]. Serrées sur le tronc, plus petites en haut.
const LEAVES = Array.from({ length: 20 }, (_, i) => [0.72 + i * 0.066, i * 2.4, 0.45 + (i % 3) * 0.2] as const)
// Deux branches qui partent du tronc, chacune avec son bouquet de feuilles au bout : [hauteur du départ, angle, longueur, pente].
// (vers la pièce, jamais vers le mur du fond ni hors du plancher)
const BRANCHES = [[1.15, 0.3, 0.36, 0.75], [1.45, -0.9, 0.3, 0.7]] as const
// Le cache-pot de laiton, tourné d'une pièce : un pied à gradin, un ventre, une bague moulurée au col, le bord roulé, puis la paroi dedans.
const POT_SHELL = turned([[0.001, 0], [0.17, 0], [0.19, 0.015], [0.2, 0.05], [0.235, 0.12], [0.258, 0.28], [0.262, 0.4], [0.288, 0.43], [0.292, 0.47], [0.272, 0.5], [0.252, 0.485], [0.248, 0.44], [0.225, 0.2], [0.2, 0.06], [0.001, 0.055]], 32)
const SOIL_R = 0.246

/** Un grand figuier lyre au feuillage dense, deux branches, dans un cache-pot de laiton ouvert (on voit la terre), près de la fenêtre. */
export function FigTree() {
  return (
    <group position={[2.82, 0, -2.78]}>
      <Part geo={POT_SHELL} m={K.brass} />
      {/* deux bagues moulurées autour du ventre, et deux anneaux de laiton */}
      {[[0.15, 0.232], [0.3, 0.262]].map(([y, r]) => (
        <Part key={y} m={K.brass} p={[0, y, 0]} rotation-x={Math.PI / 2} castShadow={false}>
          <torusGeometry args={[r, 0.011, 6, 32]} />
        </Part>
      ))}
      {[-1, 1].map((sd) => (
        <Part key={sd} m={K.brass} p={[sd * 0.305, 0.36, 0]} castShadow={false}>
          <torusGeometry args={[0.045, 0.011, 6, 14]} />
        </Part>
      ))}
      <Part geo={cyl(SOIL_R, SOIL_R, 0.02, 24)} m={K.soil} p={[0, 0.435, 0]} castShadow={false} />
      <Part geo={cyl(0.025, 0.04, 1.6, 8)} m={K.walnut} p={[0, 1.24, 0]} />
      {LEAVES.map(([y, a, tilt], i) => {
        const small = i > 14
        return (
          <group key={i} position={[0, y, 0]} rotation={[0, a % TAU, 0]}>
            <Part geo={cyl(0.008, 0.01, 0.06, 5)} m={K.walnut} p={[0, 0.01, 0.025]} rotation-x={1.2} castShadow={false} />
            <Leaf kind="round" p={[0, 0.02, 0.05]} r={[-tilt * 0.8, 0, (i % 2 ? 1 : -1) * 0.15]} w={small ? 0.085 : 0.11} l={small ? 0.22 : 0.3} m={i % 3 ? K.fig : K.leafVDark} shadow={i % 2 === 0} />
          </group>
        )
      })}
      {BRANCHES.map(([y, a, len, up], b) => {
        const dx = Math.sin(a) * Math.sin(up) * len, dz = Math.cos(a) * Math.sin(up) * len, dy = Math.cos(up) * len
        return (
          <group key={b}>
            <group position={[0, y, 0]} rotation={[0, a, 0]}>
              <Part geo={cyl(0.012, 0.02, len, 6)} m={K.walnut} p={[0, (Math.cos(up) * len) / 2, (Math.sin(up) * len) / 2]} rotation-x={up} />
            </group>
            {Array.from({ length: 6 }, (_, i) => (
              <group key={i} position={[dx, y + dy - 0.06 + i * 0.03, dz]} rotation={[0, a + i * 1.1, 0]}>
                <Leaf kind="round" p={[0, 0.02, 0.04]} r={[-0.5 - (i % 3) * 0.2, 0, (i % 2 ? 1 : -1) * 0.2]} w={0.095} l={0.25} m={i % 2 ? K.fig : K.leafVDark} shadow={i % 3 === 0} />
              </group>
            ))}
          </group>
        )
      })}
    </group>
  )
}
