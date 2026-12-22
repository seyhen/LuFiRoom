import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { type Group, type MeshStandardMaterial } from 'three'
import { approach } from '../../../math'
import { isActive, useStore } from '../../../state/store'
import { reduceMotion, useSquash } from '../../anim'
import { farOf } from '../../materials'
import { skyFade } from '../../outdoor'
import { LIVE, Static } from '../../Static'
import { Part } from '../../parts'
import { preloadGlb } from '../../glb'
import { useBaked } from '../baked'
import { groundY } from './ground'

// La joueuse de koto : à genoux sur un tatami, au bord du sentier, devant son koto (treize cordes, treize chevalets d'ivoire, deux
// sabots de bois sombre). Interactive (`koto`) : touchée, elle joue (le son `koto`), son buste se balance et sa main droite plonge
// sur les cordes à chaque note entendue (`pulses.koto`). Un plateau de thé à côté d'elle.
const F = { c: [0, 0] as [number, number], r0: 8.5, r1: 14 }
// Le tatami, le koto, le plateau de thé, puis le buste et le bras droit (qui bougent) sont des modèles Blender (scripts/blender/onsen/koto.py) :
// des matériaux légers du dehors, qui se fondent dans le ciel au loin.
const fade = (m: MeshStandardMaterial) => skyFade(farOf(m), F)
preloadGlb('onsen', ['koto', 'kotobody', 'kotoarm'])
const CLOTH = { roughness: 0.75, clearcoat: 0.1, sheen: 0 } as const

/** `at` : le centre du tatami au sol (x, z) ; la joueuse regarde vers +z tourné de `ry`. */
export function KotoPlayer({ at, ry = 0.5, scale = 0.9 }: { at: [number, number]; ry?: number; scale?: number }) {
  const root = useRef<Group>(null!), upper = useRef<Group>(null!), hand = useRef<Group>(null!)
  const s = useRef({ amp: 0, phase: 0, dip: 0, seen: 0 })
  const base = useBaked('koto', CLOTH, fade), body = useBaked('kotobody', CLOTH, fade), arm = useBaked('kotoarm', CLOTH, fade)
  useSquash('koto', root)
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), S = s.current
    S.amp = approach(S.amp, isActive(useStore.getState(), 'koto') && !reduceMotion ? 1 : 0, dt * 1.2)
    S.phase += dt * 1.1
    // chaque note entendue fait plonger la main droite, qui remonte ensuite
    const n = useStore.getState().pulses.koto ?? 0
    if (n !== S.seen) { S.seen = n; S.dip = 1 }
    S.dip = approach(S.dip, 0, dt * 5) * S.amp
    upper.current.rotation.z = Math.sin(S.phase) * 0.045 * S.amp
    upper.current.rotation.x = 0.14 + Math.sin(S.phase * 0.5 + 1) * 0.03 * S.amp
    hand.current.rotation.x = 0.16 * S.dip
  })
  // le tatami suit le sol : on le pose à la plus haute des hauteurs sous lui, et on l'épaissit vers le bas
  const g = Math.max(...[[-1, -1], [1, -1], [-1, 1], [1, 1], [0, 0]].map(([a, b]) => groundY(at[0] + a, at[1] + b)))
  return (
    <group ref={root} position={[at[0], g + 0.02, at[1]]} rotation-y={ry} userData={{ id: 'koto' }}>
      <group scale={scale}>
        <Static>
          <Part geo={base.geo} m={base.m} />
        </Static>
        {/* le buste, penché vers les cordes, pivote autour des hanches */}
        <group position={[0, 0.3, 0]} ref={upper} userData={LIVE}>
          <Static>
            <Part geo={body.geo} m={body.m} castShadow={false} />
          </Static>
          {/* la main droite : elle plonge sur les cordes à chaque note */}
          <group position={[-0.2, 0.42, 0]} ref={hand} userData={LIVE}>
            <Static>
              <Part geo={arm.geo} m={arm.m} castShadow={false} />
            </Static>
          </group>
        </group>
      </group>
    </group>
  )
}
