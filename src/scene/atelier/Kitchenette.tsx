import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group, Material } from 'three'
import { isActive, useStore } from '../../state/store'
import { Part, SPH, cyl, rbox, type V3 } from '../parts'
import { Vessel } from '../igloo/Vessel'
import { useSquash } from '../anim'
import { Steam } from '../objects/Steam'
import { A } from './materials'
import { useAtelierModel } from './models'

const X = -2.68, Z = 1.25, TOP = 0.9

/** La bouilloire émaillée crème : elle fume quand on l'écoute chauffer. */
function Kettle() {
  const g = useRef<Group>(null!), steam = useRef<Group>(null!)
  useSquash('kettle', g)
  useFrame(() => void (steam.current.visible = isActive(useStore.getState(), 'kettle')))
  return (
    <group ref={g} userData={{ id: 'kettle' }} position={[X + 0.05, TOP, Z - 0.3]}>
      <Part geo={cyl(0.1, 0.1, 0.03, 20)} m={A.steel} p={[0, 0.015, 0]} />
      <Part geo={SPH} m={A.cream} scale={[0.13, 0.12, 0.13]} p={[0, 0.13, 0]} />
      <Part geo={cyl(0.05, 0.07, 0.04, 16)} m={A.cream} p={[0, 0.25, 0]} castShadow={false} />
      <Part geo={SPH} m={A.prussian} scale={0.025} p={[0, 0.28, 0]} castShadow={false} />
      <Part m={A.prussian} p={[0, 0.27, 0]} rotation-y={Math.PI / 2} castShadow={false}>
        <torusGeometry args={[0.08, 0.012, 6, 14, Math.PI]} />
      </Part>
      <Part geo={cyl(0.015, 0.03, 0.14, 8)} m={A.cream} p={[0.13, 0.17, 0]} rotation-z={-0.9} castShadow={false} />
      <group ref={steam}>
        <Steam at={[0.2, 0.25, 0]} every={0.35} />
      </group>
    </group>
  )
}

/** Une tasse ouverte (on voit le thé dedans), son anse vers la pièce, et sa soucoupe si on veut. `p` : le pied. */
export function Cup({ p, m, ry = 0, saucer = false }: { p: V3; m: Material; ry?: number; saucer?: boolean }) {
  const y0 = saucer ? 0.012 : 0
  return (
    <group position={p} rotation-y={ry}>
      {saucer && <Part geo={cyl(0.065, 0.05, 0.012, 20)} m={A.white} p={[0, 0.006, 0]} castShadow={false} />}
      <Vessel p={[0, y0, 0]} rt={0.042} rb={0.032} h={0.075} m={m} inner={A.glazeIn} t={0.005} />
      <Part geo={cyl(0.034, 0.034, 0.006, 16)} m={A.tea} p={[0, y0 + 0.058, 0]} castShadow={false} />
      <Part m={m} p={[0.04, y0 + 0.04, 0]} rotation-z={-Math.PI * 0.55} castShadow={false}>
        <torusGeometry args={[0.02, 0.006, 6, 12, Math.PI * 1.1]} />
      </Part>
    </group>
  )
}

/** Le petit coin cuisine contre le mur : un buffet, la bouilloire, la théière, les tasses, une baguette dans son sac. */
export function Kitchenette() {
  const model = useAtelierModel('kitchen')
  return (
    <>
      {/* le buffet sauge, la théière, les deux tasses sur leurs soucoupes, la boîte à biscuits, le torchon, la baguette : un modèle de Blender */}
      <group position={[X, 0, Z]}>
        <Part geo={model.geo} m={model.m} />
      </group>
      <Kettle />
      {/* l'étagère de tasses au-dessus */}
      <group position={[-2.84, 1.65, Z]}>
        <Part geo={rbox(0.28, 0.04, 1.2, 0.015)} m={A.oak} />
        {[-0.4, -0.2, 0, 0.2].map((z, i) => (
          <Cup key={z} p={[0.02, 0.02, z]} m={[A.terracotta, A.cream, A.sage, A.blush][i]} ry={0.3} />
        ))}
        <Part geo={cyl(0.05, 0.05, 0.18, 14)} m={A.glass} p={[0.02, 0.11, 0.42]} castShadow={false} />
        <Part geo={cyl(0.045, 0.045, 0.1, 14)} m={A.ochre} p={[0.02, 0.07, 0.42]} castShadow={false} />
      </group>
    </>
  )
}
