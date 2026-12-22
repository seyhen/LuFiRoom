import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group } from 'three'
import { isActive, useStore } from '../../state/store'
import { Part } from '../parts'
import { useSquash } from '../anim'
import { Steam } from '../objects/Steam'
import { A } from './materials'
import { useAtelierModel } from './models'
import { useShape } from './shape'

const X = -2.68, Z = 1.25, TOP = 0.9

/** La bouilloire émaillée crème sur son réchaud (Blender : props.py) : elle fume quand on l'écoute chauffer. */
function Kettle() {
  const g = useRef<Group>(null!), steam = useRef<Group>(null!)
  useSquash('kettle', g)
  useFrame(() => void (steam.current.visible = isActive(useStore.getState(), 'kettle')))
  return (
    <group ref={g} userData={{ id: 'kettle' }} position={[X + 0.05, TOP, Z - 0.3]}>
      <Part geo={useShape('kettle')} m={A.prop} />
      <group ref={steam}>
        <Steam at={[0.22, 0.26, 0]} every={0.35} />
      </group>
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
      {/* l'étagère de tasses au-dessus est dans le modèle `leftwall` */}
    </>
  )
}
