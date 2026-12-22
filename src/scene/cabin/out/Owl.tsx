import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { type Group } from 'three'
import { approach } from '../../../math'
import { isActive, useStore } from '../../../state/store'
import { reduceMotion, useSquash } from '../../anim'
import { Part } from '../../parts'
import { far } from '../../materials'
import { skyFade } from '../../outdoor'
import { useVC } from '../models'
import { snowY } from './ground'

// Le hibou de la clairière : perché sur un vieux chicot enneigé au bord du sentier, tourné vers la cabane. Interactif (`owl`) :
// touché, la forêt de nuit se fait entendre et il tourne lentement la tête, les plumes gonflées. Éteint, il dort, le bec dans le plumage.
// Modelé dans Blender (scripts/blender/cabin/yard.py) : `owl_stump`, `owl_body` (le corps respire) et `owl_head` (la tête tourne), couleurs de sommets.
const M = skyFade(far(0xffffff, { vertexColors: true, roughness: 0.7 }), { c: [0, 0], r0: 9, r1: 16.5 })
const TRUNK = 1.45

/** `at` : le pied du chicot (x, z) ; la hauteur de neige vient de `snowY`. */
export function Owl({ at, ry = Math.PI / 4 }: { at: [number, number]; ry?: number }) {
  const root = useRef<Group>(null!), head = useRef<Group>(null!), body = useRef<Group>(null!)
  const s = useRef({ amp: 0, phase: 0, puff: 0 })
  useSquash('owl', root)
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), S = s.current
    S.amp = approach(S.amp, isActive(useStore.getState(), 'owl') && !reduceMotion ? 1 : 0, dt * 0.9)
    S.phase += dt * 0.55
    S.puff += dt * 1.1
    // la tête tourne d'un côté, marque une pause, revient ; le corps respire un peu plus large quand la forêt est éveillée
    head.current.rotation.y = Math.sin(S.phase) * 0.9 * S.amp
    head.current.rotation.z = Math.sin(S.phase * 0.5) * 0.12 * S.amp
    const k = 1 + Math.sin(S.puff) * 0.025 * S.amp + 0.04 * S.amp
    body.current.scale.set(k, 1 + (k - 1) * 0.6, k)
  })
  const g = snowY(at[0], at[1])
  return (
    <group position={[at[0], g, at[1]]} userData={{ id: 'owl' }} ref={root}>
      <Part geo={useVC('owl_stump')} m={M} />
      {/* le hibou, posé au sommet, de face */}
      <group position={[0, TRUNK + 0.07, 0]} rotation-y={ry} scale={1.1}>
        <group ref={body}>
          <Part geo={useVC('owl_body')} m={M} />
        </group>
        <group ref={head} position={[0, 0.57, 0.01]}>
          <Part geo={useVC('owl_head')} m={M} />
        </group>
      </group>
    </group>
  )
}
