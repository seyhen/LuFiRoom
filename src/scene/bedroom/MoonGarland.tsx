import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group } from 'three'
import { isActive, useStore } from '../../state/store'
import { smooth } from '../../math'
import { mood, reduceMotion } from '../anim'
import { gummy } from '../materials'
import { Part, SPH, cyl } from '../parts'
import { blob, ell } from '../blob'

// Les cinq phases de la lune, en feutrine beurre, enfilées sur un fil sous l'étagère : la pleine lune au milieu, les croissants de part et d'autre.
// Chaque phase est une pastille bombée creusée par une autre, décalée (plus le décalage est petit, plus le croissant est fin).
// Elles luisent la nuit et se balancent quand le ventilo souffle.
const felt = gummy(0xf6d071, { roughness: 0.85, clearcoat: 0.05, emissive: 0xffd27a, emissiveIntensity: 0 })
const thread = gummy(0xfff3e6, { roughness: 0.7, clearcoat: 0.05 })
const phase = (cut: number) =>
  blob(cut > 0 ? [ell([0, 0, 0], [0.085, 0.085, 0.025]), ell([cut, 0.0, 0], [0.085, 0.09, 0.06], { op: 'sub', k: 0.01 })] : [ell([0, 0, 0], [0.085, 0.085, 0.025])], { h: 0.008, k: 0.01 })
const PHASES = [0.09, 0.12, 0, 0.12, 0.09].map((c, i) => ({ g: phase(c), y: -0.15 - i * 0.22, flip: i > 2 }))

export function MoonGarland() {
  const m = useRef<Group>(null!), sway = useRef(0)
  useFrame(({ clock }, delta) => {
    felt.emissiveIntensity = smooth(mood.night) * 0.55
    const st = useStore.getState(), target = !reduceMotion && isActive(st, 'fan') ? 1 : 0
    sway.current += (target - sway.current) * Math.min(1, Math.min(delta, 0.05) * 1.5)
    m.current.rotation.z = sway.current * Math.sin(clock.elapsedTime * 1.8) * 0.08
  })
  return (
    <group position={[-2.1, 2.25, -2.9]}>
      <group ref={m}>
        <Part geo={cyl(0.004, 0.004, 1.15, 5)} m={thread} p={[0, -0.575, 0]} castShadow={false} />
        {PHASES.map(({ g, y, flip }, i) => (
          <Part key={i} geo={g} m={felt} p={[0, y, 0.01]} rotation-y={flip ? Math.PI : 0} castShadow={false} />
        ))}
        <Part geo={SPH} m={thread} scale={0.012} p={[0, -1.15, 0]} castShadow={false} />
      </group>
    </group>
  )
}
