import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group } from 'three'
import { approach } from '../../../math'
import { isActive, useStore } from '../../../state/store'
import { reduceMotion, useSquash } from '../../anim'
import { far } from '../../materials'
import { skyFade } from '../../outdoor'
import { LIVE, Static } from '../../Static'
import { Part, rbox, type V3 } from '../../parts'
import { useShape } from '../shape'
import { O } from './props'

// L'accordéoniste du toit voisin : béret, moustache, marinière, foulard, et un accordéon rouge dont le soufflet s'ouvre et se ferme (modèles de
// Blender : beings.py). Interactif (`accordion`) : touché, il joue une valse, se balance et fait respirer son soufflet. À côté de lui, une chaise de
// bistrot et son guéridon : une bouteille, un verre, du pain et du fromage.

const FADE = { c: [0, 0] as [number, number], r0: 7.5, r1: 12.5, below: -4.6 }
const RIDGE = skyFade(far(0xd8525a, { roughness: 0.7 }), FADE)
const VALLEY = skyFade(far(0x6a2430, { roughness: 0.8 }), FADE)
const SLICES = 9, PITCH = 0.036, HALF = (SLICES * PITCH) / 2, END = 0.12, OPEN = 0.22
const HIP = 0.74

/** L'accordéon, tenu à hauteur de poitrine : deux caisses (touches à droite, boutons à gauche) et le soufflet plissé entre elles. */
function Squeezebox() {
  const stack = useRef<Group>(null!), endL = useRef<Group>(null!), endR = useRef<Group>(null!)
  const s = useRef({ amp: 0, phase: 0 })
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), S = s.current
    S.amp = approach(S.amp, isActive(useStore.getState(), 'accordion') && !reduceMotion ? 1 : 0, dt * 1.2)
    S.phase += dt * 1.3
    const open = S.amp * (0.5 + 0.5 * Math.sin(S.phase))
    stack.current.scale.x = 1 + OPEN * open
    endL.current.position.x = HALF + 0.002 + END / 2 + HALF * OPEN * open
    endR.current.position.x = -endL.current.position.x
  })
  return (
    <group position={[0, 1.02, 0.34]} scale={1.2}>
      {/* le soufflet : des plis rouges (hauts) séparés de creux sombres, qui s'étirent ensemble */}
      <group ref={stack} userData={LIVE}>
        <Static>
          {Array.from({ length: SLICES }, (_, i) => {
            const ridge = i % 2 === 0
            return <Part key={i} geo={rbox(PITCH * 0.98, ridge ? 0.33 : 0.29, ridge ? 0.28 : 0.24, 0.014)} m={ridge ? RIDGE : VALLEY} p={[-HALF + PITCH * (i + 0.5), 0, 0]} castShadow={false} />
          })}
        </Static>
      </group>
      {/* le côté gauche du musicien (+x) : la caisse des basses ; les aigus et leur clavier du côté −x */}
      <group ref={endL} userData={LIVE}>
        <Part geo={useShape('box_bass')} m={O.prop} castShadow={false} />
      </group>
      <group ref={endR} userData={LIVE}>
        <Part geo={useShape('box_treble')} m={O.prop} castShadow={false} />
      </group>
    </group>
  )
}

/** `at` : les pieds sur le toit (x, y, z). */
export function Accordionist({ at, ry }: { at: V3; ry: number }) {
  const root = useRef<Group>(null!), upper = useRef<Group>(null!)
  const s = useRef({ amp: 0, phase: 0 })
  const legs = useShape('player_legs'), top = useShape('player_top'), bistro = useShape('bistro')
  useSquash('accordion', root)
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), S = s.current
    S.amp = approach(S.amp, isActive(useStore.getState(), 'accordion') && !reduceMotion ? 1 : 0, dt * 1.2)
    S.phase += dt * 1.7
    upper.current.rotation.z = Math.sin(S.phase) * 0.06 * S.amp
    upper.current.rotation.x = Math.sin(S.phase * 0.5 + 1) * 0.035 * S.amp
  })
  return (
    <>
      <group ref={root} position={at} rotation-y={ry} userData={{ id: 'accordion' }}>
        <Part geo={legs} m={O.prop} castShadow={false} />
        <group ref={upper} position={[0, HIP, 0]}>
          <group position={[0, -HIP, 0]}>
            <Part geo={top} m={O.prop} castShadow={false} />
            <Squeezebox />
          </group>
        </group>
      </group>
      <Part geo={bistro} m={O.prop} p={[at[0] + Math.cos(ry) * 1.0 + Math.sin(ry) * 0.05, at[1], at[2] - Math.sin(ry) * 1.0 + Math.cos(ry) * 0.05]} rotation-y={ry} castShadow={false} />
    </>
  )
}
