import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group } from 'three'
import { reduceMotion } from '../../anim'
import { Part, type V3 } from '../../parts'
import { useShape } from '../shape'
import { O } from './props'

/** Le ballon captif : une enveloppe à fuseaux bombés rouges et crème, une nacelle d'osier lestée (Blender : beings.py) ; il monte et descend au bout de son câble et pivote doucement. */
export function Balloon({ p, s = 1 }: { p: V3; s?: number }) {
  const g = useRef<Group>(null!), t = useRef(0)
  useFrame((_, dt) => {
    if (!reduceMotion) t.current += Math.min(dt, 0.05) * 0.5
    g.current.position.y = p[1] + Math.sin(t.current) * 0.22
    g.current.rotation.y += reduceMotion ? 0 : Math.min(dt, 0.05) * 0.08
  })
  return (
    <group ref={g} position={p} scale={s}>
      <Part geo={useShape('balloon')} m={O.balloon} p={[0, 0.6, 0]} castShadow={false} />
    </group>
  )
}
