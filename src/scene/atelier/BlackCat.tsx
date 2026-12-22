import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group } from 'three'
import { reduceMotion } from '../anim'
import { Part, type V3 } from '../parts'
import { LIVE } from '../Static'
import { A } from './materials'
import { useShape } from './shape'

/**
 * Le chat noir de l'atelier, un « smoking » parisien (plastron, museau et chaussettes blancs), endormi en rond sur le pouf, le nez dans la queue
 * (Blender : beings.py). Repère : le visage vers +x, le dessous à y = 0. Il respire doucement ; il ne fait pas de bruit (pas de son à lui).
 */
export function BlackCat({ position, rotation = 0 }: { position: V3; rotation?: number }) {
  const breath = useRef<Group>(null!)
  useFrame(({ clock }) => {
    if (reduceMotion) return
    const b = Math.sin(clock.elapsedTime * 1.6) * 0.5 + 0.5
    breath.current.scale.set(1 + b * 0.012, 1 + b * 0.025, 1 + b * 0.012)
  })
  return (
    <group position={position} rotation-y={rotation}>
      <group ref={breath} userData={LIVE}>
        <Part geo={useShape('cat')} m={A.prop} />
      </group>
    </group>
  )
}
