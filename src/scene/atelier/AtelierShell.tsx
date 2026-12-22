import { Part, rbox } from '../parts'
import { holedWall } from '../walls'
import { A } from './materials'
import { useShape } from './shape'

/** La verrière d'atelier : une grande baie à petits carreaux d'acier noir. */
export const BAY = { x0: -1.3, x1: 2.9, y0: 0.55, y1: 4.0 }

/** Socle de pierre de taille (le haut d'un immeuble parisien) et sa corniche de zinc, parquet, murs enduits, la verrière. */
export function AtelierShell() {
  const { x0, x1, y0, y1 } = BAY, bay = useShape('bay')
  return (
    <>
      <Part geo={rbox(6.86, 0.55, 6.86, 0.2)} m={A.stone} p={[-0.07, -0.44, -0.07]} />
      <Part geo={rbox(6.98, 0.1, 6.98, 0.04)} m={A.zinc} p={[-0.07, -0.19, -0.07]} castShadow={false} />
      <Part geo={rbox(6.54, 0.24, 6.54, 0.08)} m={A.slab} p={[-0.07, -0.12, -0.07]} />
      <mesh material={A.floor} position={[-0.07, 0.003, -0.07]} rotation-x={-Math.PI / 2} receiveShadow>
        <planeGeometry args={[6.4, 6.4]} />
      </mesh>
      <Part geo={holedWall([{ ...BAY, r: 0.05 }])} m={A.wall} p={[0, 0, -3.26]} />
      <Part geo={rbox(0.34, 4.35, 6.54, 0.08)} m={A.white} p={[-3.17, 2.125, -0.07]} />
      <mesh material={A.plaster} position={[-2.995, 2.125, -0.07]} rotation-y={Math.PI / 2} receiveShadow>
        <planeGeometry args={[6.44, 4.25]} />
      </mesh>
      {/* la verrière : la vitre ; les fers, le tableau de chêne et ce qu'on y a posé, les suspensions sont un modèle de Blender (bay.py) */}
      <mesh material={A.glass} position={[(x0 + x1) / 2, (y0 + y1) / 2, -3.09]}>
        <planeGeometry args={[x1 - x0, y1 - y0]} />
      </mesh>
      <Part geo={bay} m={A.prop} />
      {/* les plinthes */}
      <Part geo={rbox(0.05, 0.14, 6.3, 0.02)} m={A.white} p={[-2.97, 0.07, -0.07]} castShadow={false} />
      <Part geo={rbox(6.3, 0.14, 0.05, 0.02)} m={A.white} p={[-0.07, 0.07, -2.97]} castShadow={false} />
    </>
  )
}
