import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group } from 'three'
import { isActive, useStore } from '../../state/store'
import { smooth } from '../../math'
import { mood, reduceMotion } from '../anim'
import { preloadGlb } from '../glb'
import { skin } from '../materials'
import { Part } from '../parts'
import { vertexGlow } from './materials'
import { useVerts } from './baked'

// Les cinq phases de la lune en feutrine, enfilées sur un fil sous l'étagère (modèle Blender, scripts/blender/bedroom/moons.py) : la
// pleine lune endormie au milieu, quartiers et croissants de part et d'autre, étoiles et perles entre eux.
// Elles luisent la nuit et se balancent quand le ventilo souffle.
preloadGlb('bedroom', ['moons'])
const felt = vertexGlow(skin({ roughness: 0.85, clearcoat: 0.05, emissive: 0xffffff, emissiveIntensity: 0.1 }))

export function MoonGarland() {
  const geo = useVerts('moons')
  const m = useRef<Group>(null!), sway = useRef(0)
  useFrame(({ clock }, delta) => {
    felt.emissiveIntensity = 0.1 + smooth(mood.night) * 0.45
    const st = useStore.getState(), target = !reduceMotion && isActive(st, 'fan') ? 1 : 0
    sway.current += (target - sway.current) * Math.min(1, Math.min(delta, 0.05) * 1.5)
    m.current.rotation.z = sway.current * Math.sin(clock.elapsedTime * 1.8) * 0.08
  })
  return (
    <group position={[-2.1, 2.25, -2.9]}>
      <group ref={m}>
        <Part geo={geo} m={felt} castShadow={false} />
      </group>
    </group>
  )
}
