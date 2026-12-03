import { useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { CircleGeometry, Color, DoubleSide, MeshBasicMaterial, MeshStandardMaterial, type Group, type Mesh } from 'three'
import { blob, cone, ell, pair } from '../blob'
import { smooth } from '../../math'
import { mood } from '../anim'
import { skyFade } from '../outdoor'
import { useEvery } from '../life'
import { noRay } from '../parts'

import { C, WATER } from './isle'

// Deux dauphins qui sautent de loin en loin dans le large : un arc, deux bonds de suite, un rond d'écume là où ils entrent dans
// l'eau. D'une seule peau (dos gris-bleu, ventre clair), calculés au premier saut. Rien avec `prefers-reduced-motion`.

const F = { c: [C.x, C.z] as [number, number], r0: 11, r1: 20 }
const M = skyFade(new MeshStandardMaterial({ vertexColors: true, roughness: 0.5 }), F)
const FOAM = skyFade(new MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0, depthWrite: false, side: DoubleSide }), { ...F, additive: true })
const RING = new CircleGeometry(1, 24)
const BACK = new Color(0x6f8bab), BELLY = new Color(0xe7eff3)

let made: ReturnType<typeof blob> | undefined
const geo = () => (made ??= blob([
  ell([0, 0, 0], [0.34, 0.1, 0.1], { k: 0.05 }),
  ell([0.28, -0.005, 0], [0.16, 0.085, 0.085], { k: 0.06 }),
  cone([0.4, -0.01, 0], [0.55, -0.03, 0], 0.04, 0.022, { k: 0.04 }),
  cone([0.0, 0.07, 0], [-0.1, 0.22, 0], 0.045, 0.012, { k: 0.05 }),
  cone([-0.3, 0.0, 0], [-0.56, 0.05, 0], 0.075, 0.032, { k: 0.06 }),
  pair(ell([-0.6, 0.06, 0.07], [0.05, 0.016, 0.1], { rot: [0, 0.3, 0], k: 0.04 })),
  pair(cone([0.18, -0.05, 0.07], [0.1, -0.13, 0.17], 0.026, 0.012, { k: 0.03 })),
], { h: 0.02, k: 0.05, paint: (p, c) => c.copy(p.y < -0.03 ? BELLY : BACK) }))

const SPOT = { x: -9.6, z: -6.4, ry: Math.PI / 4 }
const DUR = 1.7

/** Le saut : `u` de 0 à 1 ; la position avance de -1,5 à 1,5 le long de l'écran, la hauteur est une parabole, l'angle suit la tangente. */
function pose(u: number, g: Group) {
  const x = -1.5 + 3 * u, y = 1.05 * (1 - (2 * u - 1) ** 2) - 0.1, dy = -1.05 * 4 * (2 * u - 1)
  g.position.set(x, WATER + y, 0)
  g.rotation.set(0, 0, Math.atan2(dy, 3))
}

export function Dolphins() {
  const root = useRef<Group>(null!), d = useRef<(Group | null)[]>([]), rings = useRef<(Mesh | null)[]>([]), t = useRef(-1)
  const g = useMemo(geo, [])
  const calm = () => mood.storm < 0.3 && mood.night < 0.7
  useEvery(70, 150, () => { t.current = 0 }, calm, 25)
  useFrame((_, dt) => {
    const on = t.current >= 0
    root.current.visible = on
    if (!on) { FOAM.opacity = 0; return }
    t.current += Math.min(dt, 0.05)
    let alive = false
    for (let i = 0; i < 2; i++) {
      const u = (t.current - i * 0.55) / DUR, me = d.current[i], ring = rings.current[i]
      if (!me || !ring) continue
      me.visible = u > 0 && u < 1
      if (u > 0 && u < 1) { pose(u, me); alive = true }
      // le rond d'écume : à l'entrée dans l'eau (u = 1), il s'élargit et s'efface en 1,3 s
      const e = (u - 1) * DUR / 1.3
      ring.visible = e > 0 && e < 1
      if (ring.visible) { ring.scale.setScalar(0.25 + e * 1.1); ring.position.set(1.5, WATER + 0.01, 0); ring.userData.o = (1 - e) ** 1.5 }
      if (e < 1) alive = true
    }
    FOAM.opacity = 0.55 * smooth(Math.min(1, rings.current.reduce((a, r) => Math.max(a, r?.visible ? (r.userData.o as number) : 0), 0)))
    if (!alive) t.current = -1
  })
  return (
    <group ref={root} position={[SPOT.x, 0, SPOT.z]} rotation-y={SPOT.ry} visible={false}>
      {[0, 1].map((i) => (
        <group key={i} position={[0, 0, i * 0.7 - 0.2]}>
          <group ref={(o) => void (d.current[i] = o)} scale={i ? 1.45 : 1.8} visible={false}>
            <mesh geometry={g} material={M} raycast={noRay} />
          </group>
          <mesh ref={(o) => void (rings.current[i] = o)} geometry={RING} material={FOAM} rotation-x={-Math.PI / 2} visible={false} raycast={noRay} renderOrder={3} />
        </group>
      ))}
    </group>
  )
}
