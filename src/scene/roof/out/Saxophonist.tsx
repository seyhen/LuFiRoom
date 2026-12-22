import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group } from 'three'
import { approach } from '../../../math'
import { isActive, useStore } from '../../../state/store'
import { reduceMotion, useSquash } from '../../anim'
import { Part, type V3 } from '../../parts'
import { useToy } from '../models'
import { O } from './materials'

const HIP = 0.74

/**
 * Le saxophoniste du toit d'en face : un air doux qui monte dans le soir, de l'autre côté de la rue. Interactif (`sax`) : touché, il joue et se
 * balance (la phase s'additionne image après image). Deux modèles Blender (saxman.py) : les jambes et l'étui ouvert, qui ne bougent pas, et le
 * buste avec ses bras, sa tête à casquette et son saxophone de laiton, qui pivote à la hanche. `at` : les pieds sur le toit.
 */
export function Saxophonist({ at, ry }: { at: V3; ry: number }) {
  const root = useRef<Group>(null!), upper = useRef<Group>(null!), s = useRef({ amp: 0, phase: 0 })
  const legs = useToy('sax_legs'), body = useToy('sax_body')
  useSquash('sax', root)
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), S = s.current
    S.amp = approach(S.amp, isActive(useStore.getState(), 'sax') && !reduceMotion ? 1 : 0, dt * 1.2)
    S.phase += dt * 1.7
    upper.current.rotation.z = Math.sin(S.phase) * 0.06 * S.amp
    upper.current.rotation.x = Math.sin(S.phase * 0.5 + 1) * 0.035 * S.amp
  })
  return (
    <group ref={root} position={at} rotation-y={ry} userData={{ id: 'sax' }}>
      <Part geo={legs} m={O.toy} />
      <group ref={upper} position={[0, HIP, 0]}>
        <Part geo={body} m={O.toy} p={[0, -HIP, 0]} />
      </group>
    </group>
  )
}
