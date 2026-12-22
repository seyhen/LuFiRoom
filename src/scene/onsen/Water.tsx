import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group, Mesh } from 'three'
import { isActive, useStore } from '../../state/store'
import { approach } from '../../math'
import { Part, SPH, cyl, noRay } from '../parts'
import { reduceMotion, useSquash } from '../anim'
import { LIVE } from '../Static'
import { O } from './materials'
import { POOL } from './Pool'
import { preloadGlb } from '../glb'
import { WOOD, useBaked } from './baked'

// le bout du bec (spout.py) : l'eau en tombe, au-dessus du bassin
const SPOUT = { x: 1.15, y: 0.77, z: -2.25, tip: 0.85 }
preloadGlb('onsen', ['spout'])

/** Le bec de bambou (kakehi) qui verse l'eau chaude de la source dans le bassin ; le filet grossit quand on l'écoute. */
export function Spout() {
  const { geo, m } = useBaked('spout', WOOD)
  const g = useRef<Group>(null!), stream = useRef<Mesh>(null!), flow = useRef(0)
  useSquash('spring', g)
  useFrame(({ clock }, delta) => {
    flow.current = approach(flow.current, isActive(useStore.getState(), 'spring') ? 1 : 0.35, Math.min(delta, 0.05) * 2)
    const k = flow.current, w = reduceMotion ? 0 : Math.sin(clock.elapsedTime * 23) * 0.12
    stream.current.scale.set(k * (1 + w), 1, k * (1 - w))
  })
  const len = SPOUT.y - POOL.y
  return (
    <group ref={g} userData={{ id: 'spring' }} position={[SPOUT.x, 0, SPOUT.z]}>
      {/* les bambous croisés et ligaturés, le long bec penché vers le bassin, l'arrivée et la pierre moussue : un modèle Blender */}
      <Part geo={geo} m={m} />
      {/* le filet d'eau, et l'éclaboussure en bas */}
      <mesh ref={stream} userData={LIVE} geometry={cyl(0.025, 0.035, len, 10)} material={O.stream} position={[0, POOL.y + len / 2, SPOUT.tip]} raycast={noRay} />
      <Part geo={SPH} m={O.stream} scale={[0.12, 0.03, 0.12]} p={[0, POOL.y + 0.01, SPOUT.tip]} castShadow={false} />
    </group>
  )
}
