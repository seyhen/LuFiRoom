import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group } from 'three'
import { approach, rand } from '../../math'
import { isActive, useStore } from '../../state/store'
import { reduceMotion, useParticles, useSquash } from '../anim'
import { Part, type V3 } from '../parts'
import { useBaked } from './baked'
import { LIVE, Static } from '../Static'
import { noteTexA, noteTexB } from '../textures'

/**
 * L'ocarina d'un passager, posé sur le siège du couloir de la rangée 2, sur une écharpe pliée : un oiseau d'argile cuite, ailes d'émail
 * bleu, trous de jeu, cordon rouge noué. Objet `ocarina`, son `ocarina` : à chaque note qu'on entend (le compteur `pulses.ocarina`),
 * l'oiseau se soulève et penche le bec, comme s'il chantait, et une note s'envole. `position` : le dessus de l'assise.
 */
export function Ocarina({ position, ry = 0 }: { position: V3; ry?: number }) {
  const root = useRef<Group>(null!), bird = useRef<Group>(null!)
  const notes = useParticles()
  const [bGeo, bMat] = useBaked('ocarina', { roughness: 0.32, clearcoat: 0.8 }, 1.04)
  const [sGeo, sMat] = useBaked('scarf', { roughness: 0.95, clearcoat: 0, sheen: 0.4, sheenRoughness: 0.6 })
  const s = useRef({ last: -1, kick: 0, amp: 0, flip: false })
  useSquash('ocarina', root)
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), S = s.current, st = useStore.getState(), on = isActive(st, 'ocarina')
    const n = st.pulses.ocarina ?? 0
    if (S.last < 0) S.last = n
    if (n !== S.last) {
      S.last = n
      if (on && !reduceMotion) {
        S.kick = 1
        S.flip = !S.flip
        notes.emit(S.flip ? noteTexA : noteTexB, position[0] + 0.1 + rand(-0.05, 0.08), position[1] + 0.42, position[2] + rand(-0.05, 0.1), { size: 0.2, life: 2.4, vy: 0.32, sway: 0.08 })
      }
    }
    S.kick = approach(S.kick, 0, dt * 2.2)
    S.amp = approach(S.amp, on && !reduceMotion ? 1 : 0, dt)
    bird.current.position.y = 0.03 + S.kick * 0.035
    bird.current.rotation.z = -S.kick * 0.12 - S.amp * 0.04
  })
  return (
    <>
      <group ref={root} position={position} rotation-y={ry} userData={{ id: 'ocarina' }}>
        <Static>
          {/* l'écharpe pliée en quatre sur l'assise : un modèle Blender (scarf.py) */}
          <Part geo={sGeo} m={sMat} />
        </Static>
        <group ref={bird} position={[0, 0.03, 0]} scale={1.4} userData={LIVE}>
          <Static>
            {/* l'oiseau de céramique, ses ailes d'émail, ses trous de jeu, son cordon et son gland : un modèle Blender (ocarina.py) */}
            <Part geo={bGeo} m={bMat} />
          </Static>
        </group>
      </group>
      <group ref={notes.group} />
    </>
  )
}
