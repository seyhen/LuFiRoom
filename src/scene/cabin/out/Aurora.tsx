import { useEffect, useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { AdditiveBlending, MeshBasicMaterial, type Mesh } from 'three'
import { smooth } from '../../../math'
import { mood, reduceMotion } from '../../anim'
import { skyFade } from '../../outdoor'
import { noRay } from '../../parts'
import { canvasTex, seeded } from '../../paint'

// L'aurore boréale des nuits de neige : des rideaux verts et violets très doux, loin derrière les montagnes. Un seul plan additif,
// visible la nuit seulement par ciel dégagé ; il ondule à peine (le décalage de la texture avance image par image).

const tex = canvasTex(512, 128, (x) => {
  const r = seeded(21)
  x.clearRect(0, 0, 512, 128)
  for (let i = 0; i < 64; i++) {
    const X = (i / 64) * 512 + (r() - 0.5) * 4, w = 8 + r() * 10, hh = 50 + r() * 60 + Math.sin(i * 0.27) * 22
    const g = x.createLinearGradient(0, 128, 0, 128 - hh)
    const hue = i % 9 < 3 ? '190,140,255' : '120,255,200'
    g.addColorStop(0, `rgba(${hue},0)`); g.addColorStop(0.2, `rgba(${hue},${0.14 + r() * 0.1})`); g.addColorStop(1, `rgba(${hue},0)`)
    x.fillStyle = g; x.fillRect(X, 128 - hh, w, hh)
  }
}, [1, 1])

export function Aurora() {
  const ref = useRef<Mesh>(null!)
  const m = useMemo(() => skyFade(new MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false, blending: AdditiveBlending, opacity: 0 }), { c: [0, 0], r0: 13, r1: 25, additive: true }), [])
  useEffect(() => () => m.dispose(), [m])
  const phase = useRef(0)
  useFrame(({ camera }, dt) => {
    const k = smooth(mood.night) * (1 - Math.min(1, mood.rain + mood.snow + mood.storm))
    m.opacity = 0.75 * k
    ref.current.visible = k > 0.02
    if (!ref.current.visible) return
    ref.current.quaternion.copy(camera.quaternion)
    if (!reduceMotion) phase.current += Math.min(dt, 0.05) * 0.004
    tex.offset.x = phase.current
  })
  return (
    <mesh ref={ref} position={[-8.2, 3.6, -8.2]} material={m} raycast={noRay} renderOrder={-1} visible={false}>
      <planeGeometry args={[24, 5.5]} />
    </mesh>
  )
}
