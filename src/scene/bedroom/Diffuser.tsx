import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { type Group } from 'three'
import { isActive, useStore } from '../../state/store'
import { approach, rand } from '../../math'
import { gummy } from '../materials'
import { preloadGlb } from '../glb'
import { Part } from '../parts'
import { reduceMotion, useParticles, useSquash } from '../anim'
import { mistTex } from '../textures'
import { B } from './materials'
import { useVerts } from './baked'

preloadGlb('bedroom', ['diffuser'])

/** Le diffuseur d'huiles : son pied, posé sur le tabouret du coin lecture (voir ReadingNook). */
export const DIFFUSER = { x: 2.72, y: 0.525, z: 0.42 }
const led = gummy(0xffd0e8, { emissive: 0xff9ccd, emissiveIntensity: 0.1 })

/**
 * Le diffuseur d'huiles essentielles (modelé dans Blender, scripts/blender/bedroom/diffuser.py) : un pot de céramique lilas qui dort, un
 * couvercle nuage, un anneau de lumière rose à sa base.
 * Quand le son joue, l'anneau s'éclaire et une colonne de brume douce monte du couvercle, s'étale et se dissout. Il prend la place
 * des livres sur le tabouret : la bougie reste sur le bord, à un pas.
 */
export function Diffuser() {
  const geo = useVerts('diffuser')
  const g = useRef<Group>(null!), mist = useParticles(), st = useRef({ k: 0, since: 0 })
  useSquash('mist', g)
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), s = st.current, on = isActive(useStore.getState(), 'mist')
    s.k = approach(s.k, on ? 1 : 0, dt * 0.9)
    led.emissiveIntensity = 0.1 + s.k * 0.9
    if (!on || reduceMotion) return
    s.since += dt
    if (s.since > 0.3) {
      s.since = 0
      mist.emit(mistTex, rand(-0.015, 0.015), 0.4, rand(-0.012, 0.012), { size: 0.28, life: 4.2, vy: 0.2, sway: 0.06, grow: 2.2, peak: 1, soft: true })
    }
  })
  return (
    <group ref={g} userData={{ id: 'mist' }} position={[DIFFUSER.x, DIFFUSER.y, DIFFUSER.z]}>
      <group scale={1.45}>
      <Part geo={geo} m={B.vinyl} />
      {/* l'anneau de lumière douce, autour du pot */}
      <Part m={led} p={[0, 0.043, 0]} rotation-x={Math.PI / 2} castShadow={false}>
        <torusGeometry args={[0.108, 0.013, 8, 32]} />
      </Part>
      </group>
      {/* la brume monte du couvercle, dans le repère du pot */}
      <group ref={mist.group} />
    </group>
  )
}
