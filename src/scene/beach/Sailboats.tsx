import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group } from 'three'
import { reduceMotion } from '../anim'
import { LIVE } from '../Static'
import { noRay } from '../parts'
import { Part } from './deco'
import { WATER } from './isle'
import { V, useBeachGeo } from './models'

// Des voiliers au large : coque à bandes, roof à hublots, voiles gonflées (modèles Blender, scripts/blender/beach/_sail.py). Ils se balancent
// à peine et dérivent de quelques mètres, la phase s'additionne image après image.

function Boat({ at, ry, s, phase, travel, tone }: { at: [number, number]; ry: number; s: number; phase: number; travel: number; tone: 'cream' | 'coral' }) {
  const g = useRef<Group>(null!), t = useRef(phase)
  const geo = useBeachGeo(tone === 'coral' ? 'sail_coral' : 'sail_cream')
  useFrame((_, dt) => {
    if (reduceMotion) return
    t.current += Math.min(dt, 0.05)
    const k = t.current
    g.current.position.set(Math.sin(k * 0.05) * travel, Math.sin(k * 0.9) * 0.012, 0)
    g.current.rotation.set(Math.sin(k * 0.7) * 0.02, 0, Math.sin(k * 0.55 + 1) * 0.035)
  })
  return (
    <group position={[at[0], WATER - 0.07 * s, at[1]]} rotation-y={ry} scale={s}>
      <group ref={g} userData={LIVE}>
        <Part geo={geo} m={V.boat} castShadow={false} raycast={noRay} />
      </group>
    </group>
  )
}

export function Sailboats() {
  return (
    <>
      <Boat at={[-6.6, -8.2]} ry={0.35} s={1.1} phase={0} travel={0.9} tone="cream" />
      <Boat at={[1.6, -11.2]} ry={1.1} s={0.85} phase={40} travel={0.7} tone="coral" />
      <Boat at={[-15.2, 6.4]} ry={2.6} s={0.7} phase={80} travel={0.5} tone="cream" />
    </>
  )
}
