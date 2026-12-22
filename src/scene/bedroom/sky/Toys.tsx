import { useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { CatmullRomCurve3, TubeGeometry, Vector3, type Group, type Material } from 'three'
import { smooth } from '../../../math'
import { preloadGlb } from '../../glb'
import { mood, reduceMotion } from '../../anim'
import { Part, noRay, type V3 } from '../../parts'
import { useVerts } from '../baked'
import { S } from './layout'
import { K } from './materials'

// La lune au bonnet de nuit, l'étoile qui sourit et le ballon sont des modèles Blender (scripts/blender/bedroom/sky.py). L'étoile et le ballon
// sont blancs : chaque copie prend la teinte de son matériau.
preloadGlb('bedroom', ['skymoon', 'skystar', 'balloon'])

interface StarSpec { at: V3; scale: number; mat: Material; tilt: number; bob: number }
const STARS: StarSpec[] = [
  { at: S(5.0, 6.7, -4), scale: 1.7, mat: K.starPink, tilt: 0.25, bob: 0 },
  { at: S(-8.4, 3.6, -3), scale: 1.4, mat: K.starMint, tilt: -0.2, bob: 1.7 },
  { at: S(8.6, 2.4, -3), scale: 1.3, mat: K.starLilac, tilt: 0.3, bob: 3.1 },
  { at: S(-1.2, 7.6, -5), scale: 1.15, mat: K.starButter, tilt: -0.3, bob: 4.4 },
]

/** Un jouet qui flotte : monte et descend doucement (la phase avance image après image, jamais sin(t · f variable)). */
function Float({ at, amp = 0.12, speed = 0.5, phase = 0, children, rot }: { at: V3; amp?: number; speed?: number; phase?: number; children: React.ReactNode; rot?: V3 }) {
  const g = useRef<Group>(null!), ph = useRef(phase)
  useFrame((_, dt) => {
    if (!reduceMotion) ph.current += Math.min(dt, 0.05) * speed
    g.current.position.y = at[1] + Math.sin(ph.current) * amp
    if (rot) g.current.rotation.z = rot[2] + Math.sin(ph.current * 0.8 + 1) * 0.04
  })
  return (
    <group ref={g} position={at} rotation={rot ? [0, Math.PI / 4, rot[2]] : [0, Math.PI / 4, 0]}>
      {children}
    </group>
  )
}

/** La lune et les étoiles en peluche. La nuit, elles luisent un peu plus. */
export function Plushies() {
  const star = useVerts('skystar'), moon = useVerts('skymoon')
  useFrame(() => {
    const e = smooth(mood.night)
    K.moon.emissiveIntensity = 0.14 + e * 0.3
    for (const m of [K.starButter, K.starPink, K.starMint, K.starLilac]) (m as unknown as { emissiveIntensity: number }).emissiveIntensity = 0.12 + e * 0.34
  })
  return (
    <>
      <Float at={S(-4.8, 4.8, -3)} amp={0.16} speed={0.45} rot={[0, 0, 0.18]}>
        <Part geo={moon} m={K.moon} scale={3.1} castShadow={false} receiveShadow={false} />
      </Float>
      {STARS.map((s, i) => (
        <Float key={i} at={s.at} amp={0.1 + (i % 2) * 0.04} speed={0.55 + i * 0.07} phase={s.bob} rot={[0, 0, s.tilt]}>
          <Part geo={star} m={s.mat} scale={s.scale} castShadow={false} receiveShadow={false} />
        </Float>
      ))}
    </>
  )
}

// ───────── les ballons attachés au banc de gauche ─────────
const BALLOONS: { at: V3; mat: Material; s: number; ph: number }[] = [
  { at: S(-5.6, 0.9, 1.2), mat: K.balloonPink, s: 0.52, ph: 0 },
  { at: S(-6.4, 2.0, 0.4), mat: K.balloonMint, s: 0.46, ph: 2 },
  { at: S(-5.0, 2.9, 0.8), mat: K.balloonButter, s: 0.5, ph: 4 },
]
const KNOT_AT = S(-5.9, -2.9, 0.8)

/** Trois ballons gummy tenus par un fil au banc de nuages ; ils tanguent doucement. */
export function Balloons() {
  const balloon = useVerts('balloon')
  const g = useRef<(Group | null)[]>([]), ph = useRef(0)
  const threads = useMemo(
    () =>
      BALLOONS.map((b) => {
        const top = new Vector3(...b.at).add(new Vector3(0, -b.s * 1.24 - 0.08, 0))
        const mid = top.clone().lerp(new Vector3(...KNOT_AT), 0.5).add(new Vector3(0.12, 0, -0.12))
        return new TubeGeometry(new CatmullRomCurve3([top, mid, new Vector3(...KNOT_AT)]), 10, 0.012, 4)
      }),
    [],
  )
  useFrame((_, dt) => {
    if (!reduceMotion) ph.current += Math.min(dt, 0.05)
    g.current.forEach((o, i) => {
      if (!o) return
      o.position.y = BALLOONS[i].at[1] + Math.sin(ph.current * 0.7 + BALLOONS[i].ph) * 0.1
      o.rotation.z = Math.sin(ph.current * 0.5 + BALLOONS[i].ph) * 0.06
    })
  })
  return (
    <>
      {BALLOONS.map((b, i) => (
        <group key={i}>
          <group ref={(o) => void (g.current[i] = o)} position={b.at}>
            <Part geo={balloon} m={b.mat} scale={[b.s, b.s * 1.1, b.s]} castShadow={false} />
          </group>
          <mesh geometry={threads[i]} material={K.thread} raycast={noRay} />
        </group>
      ))}
    </>
  )
}

// ───────── la guirlande de petits nuages, tendue de la lune à un nuage du banc de droite ─────────
const A = S(-4.1, 5.7, -3), Bp = S(2.2, 7.2, -5), Cc = S(8.2, 4.4, -4)
function sag(a: V3, b: V3, drop: number, n = 24): V3[] {
  const pts: V3[] = []
  for (let i = 0; i <= n; i++) {
    const t = i / n
    pts.push([a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t - drop * 4 * t * (1 - t), a[2] + (b[2] - a[2]) * t])
  }
  return pts
}
/** Le fil de la guirlande ; ses petits nuages sont dans le modèle `clouds`, aux mêmes points. */
export const garland = () =>
  ([[A, Bp, 1.0], [Bp, Cc, 1.4]] as [V3, V3, number][]).map(([a, b, drop]) => new TubeGeometry(new CatmullRomCurve3(sag(a, b, drop).map((q) => new Vector3(...q))), 40, 0.018, 5))
