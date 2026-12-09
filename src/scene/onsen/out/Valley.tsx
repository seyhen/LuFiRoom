import { useEffect, useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { Color, Object3D, Shape, ShapeGeometry, Vector3, type BufferGeometry, type InstancedMesh, type Mesh } from 'three'
import { TAU, seeded, smooth } from '../../../math'
import { mood, reduceMotion } from '../../anim'
import { LIVE } from '../../Static'
import { Part, cyl, noRay, rbox, type V3 } from '../../parts'
import { blob, cone, ell, type Blob } from '../../blob'
import { noise, sstep } from '../../outdoor'
import type { Fir } from '../../nature/firs'
import { N } from './materials'
import { lathe } from './turned'
import { groundY } from './ground'

// Le fond de l'onsen : une vallée d'érables en automne. Devant, des collines aux masses de feuillage rouge, orange et or, piquées de
// cèdres sombres ; sur l'une d'elles, une pagode à cinq étages dont les papiers s'allument le soir ; derrière, de grandes montagnes
// bleu-violet à la crête enneigée ; entre les plans, des bancs de brume qui dérivent. Quelques feuilles d'érable tombent doucement.
// Tout se pose sur un arc derrière la pièce : l'angle va de -45° (le côté gauche de l'écran) à 135° (le côté droit), 0° est le haut gauche.

/** Position au sol d'un point de l'arc : angle en degrés, distance au centre. */
const arc = (deg: number, R: number): [number, number] => [-Math.cos((deg * Math.PI) / 180) * R, -Math.sin((deg * Math.PI) / 180) * R]

const PAL = [0xc4352a, 0xe2602a, 0xf0a23a, 0xa83a2a, 0xdc7a2c, 0x5a7a44].map((c) => new Color(c))
const tmp = new Color()

/**
 * Une colline : une masse large et quatre ou cinq gros lobes qui se chevauchent (la moitié du volume qui les porte), pour un contour
 * irrégulier ; la couleur par plaques (érables rouges, orangés, dorés, un peu de vert) et plus claire au sommet.
 */
function hillGeo(seed: number, w: number, h: number) {
  const r = seeded(seed), parts: Blob[] = [ell([0, 0, 0], [w, h, w * 0.8], { k: 0.6 })]
  const n = 5
  for (let i = 0; i < n; i++) {
    const a = (i / n) * TAU + r() * 0.8, d = w * (0.35 + r() * 0.35), rr = w * (0.36 + r() * 0.2)
    parts.push(ell([Math.cos(a) * d, h * (0.05 + r() * 0.35), Math.sin(a) * d * 0.9], [rr, rr * (0.75 + r() * 0.3), rr * 0.9], { k: 0.7 }))
  }
  return blob(parts, {
    h: 0.32, k: 0.7,
    paint: (p) => {
      const n1 = noise(p.x * 0.6 + seed, p.z * 0.6 + p.y * 0.5), n2 = noise(p.x * 1.5 + seed * 3, p.z * 1.5 - p.y * 0.9)
      const t = Math.min(PAL.length - 1.001, Math.max(0, (n1 * 0.8 + n2 * 0.4 + 1) * 0.5 * PAL.length))
      const i = Math.floor(t), f = smooth(t - i)
      tmp.copy(PAL[i]).lerp(PAL[Math.min(PAL.length - 1, i + 1)], f)
      return tmp.multiplyScalar(0.5 + 0.3 * sstep(-0.3 * h, h, p.y))
    },
  })
}

/**
 * Une montagne : un cône arrondi, deux épaules et un second sommet décalé ; pierre bleu-violet, la neige au-dessus d'une ligne
 * irrégulière et un voile plus clair au pied (la brume de la vallée).
 */
function mountGeo(seed: number, w: number, h: number) {
  const r = seeded(seed), parts: Blob[] = [
    // un vrai sommet : un cône étroit à pointe fine, flanqué d'un second sommet plus bas et de deux contreforts qui ferment les pieds
    cone([0, -h * 0.3, 0], [0, h, 0], w, 0.1, { k: 0.3 }),
    cone([w * (0.42 + r() * 0.12), -h * 0.3, w * 0.12], [w * 0.55, h * (0.58 + r() * 0.08), w * 0.1], w * 0.55, 0.1, { k: 0.3 }),
    cone([-w * (0.5 + r() * 0.1), -h * 0.3, -w * 0.1], [-w * 0.52, h * (0.4 + r() * 0.08), -w * 0.08], w * 0.5, 0.1, { k: 0.3 }),
    ell([-w * 0.3, -h * 0.05, w * 0.35], [w * 0.7, h * 0.22, w * 0.5], { k: 0.5 }),
    ell([w * 0.25, -h * 0.05, -w * 0.4], [w * 0.7, h * 0.2, w * 0.5], { k: 0.5 }),
  ]
  const snowAt = h * 0.55
  return blob(parts, {
    h: 0.3, k: 0.5, pad: 0.1,
    paint: (p) => {
      // des couloirs verticaux : la roche s'assombrit dedans et la neige y descend plus bas ; la ligne des neiges est dentelée
      const a = Math.atan2(p.z, p.x), gully = noise(a * 5 + seed, p.y * 0.5 + seed), jag = noise(p.x * 1.3 + seed, p.z * 1.3) * 0.08 * h
      const s = sstep(snowAt - 0.1 * h + jag - gully * 0.12 * h, snowAt + 0.06 * h + jag - gully * 0.12 * h, p.y)
      tmp.setRGB(0.3, 0.4, 0.42).lerp(MOUNT_ROCK, sstep(0.05 * h, h * 0.4, p.y))
      tmp.multiplyScalar(0.88 + gully * 0.2)
      return tmp.lerp(MOUNT_SNOW, s * 0.95)
    },
  })
}
const MOUNT_ROCK = new Color(0x7f86a6), MOUNT_SNOW = new Color(0xeef2fa)

/** [angle, distance, demi-largeur, hauteur, graine] */
const HILLS: [number, number, number, number, number][] = [
  [-16, 10.2, 3.2, 2.2, 3], [2, 9.6, 3.6, 2.6, 7], [40, 9.8, 3.8, 2.8, 11], [78, 9.4, 3.4, 2.3, 15], [118, 9.2, 3.2, 2.1, 21],
]
const MOUNTS: [number, number, number, number, number][] = [
  [-8, 13.5, 4.6, 6.2, 31], [28, 14.5, 5.2, 7.4, 37], [64, 14.2, 5.0, 6.6, 41], [102, 13.6, 4.4, 5.8, 47], [-14, 14.0, 4.2, 5.0, 53],
]

let cache: { hills: BufferGeometry[]; mounts: BufferGeometry[] } | undefined
const shapes = () => (cache ??= {
  hills: HILLS.map(([, , w, h, s]) => hillGeo(s, w, h)),
  mounts: MOUNTS.map(([, , w, h, s]) => mountGeo(s, w, h)),
})

/** Une colline posée dans le sol : elle s'enfonce d'un tiers de sa hauteur. */
const hillAt = (i: number): V3 => {
  const [x, z] = arc(HILLS[i][0], HILLS[i][1])
  return [x, groundY(x, z) - HILLS[i][3] * 0.35, z]
}

/** Les cèdres sur les collines : des petits sugi dans les creux et sur les flancs. */
export const HILL_FIRS: Fir[] = (() => {
  const r = seeded(77), out: Fir[] = []
  HILLS.forEach(([, , w, h], i) => {
    const [cx, cy, cz] = hillAt(i)
    for (let k = 0; k < 3; k++) {
      const a = r() * TAU, d = w * (0.15 + r() * 0.7), x = cx + Math.cos(a) * d, z = cz + Math.sin(a) * d * 0.9
      // la hauteur de la colline à cet endroit : on reste sur la croupe, pas au pied
      const top = cy + h * (0.95 - 0.55 * (d / w) ** 2)
      if (d < w * 0.9) out.push({ p: [x, top - 0.12, z], h: 1.5 + r() * 1.1, w: 0.5, tiers: 3, snow: 0 })
    }
  })
  return out
})()

/** La pagode : cinq étages qui rétrécissent, toits à quatre pans relevés aux coins, papiers qui s'éclairent, pointe de laiton. */
const ROOF = lathe([[0, 0.3], [0.18, 0.28], [0.48, 0.17], [0.76, 0.07], [0.93, 0.07], [1.03, 0.14], [1.0, 0.13], [0.9, 0.02], [0.5, 0.02], [0, 0.02]], 4)
ROOF.rotateY(Math.PI / 4)

function Pagoda({ p, s = 1 }: { p: V3; s?: number }) {
  const tiers = [0, 1, 2, 3, 4]
  let y = 0
  return (
    <group position={p} scale={s}>
      <Part geo={rbox(1.5, 0.16, 1.5, 0.05)} m={N.lantern} p={[0, 0.08, 0]} castShadow={false} />
      {tiers.map((i) => {
        const k = 1 - i * 0.14, bodyH = 0.34, base = y
        y += bodyH + 0.1
        const half = 0.5 * k
        return (
          <group key={i} position={[0, 0.16 + base, 0]}>
            <Part geo={rbox(1.0 * k, bodyH, 1.0 * k, 0.03)} m={N.paper} p={[0, bodyH / 2, 0]} castShadow={false} />
            {[[-1, -1], [1, -1], [-1, 1], [1, 1]].map(([sx, sz]) => (
              <Part key={`${sx}${sz}`} geo={cyl(0.035, 0.035, bodyH + 0.02, 6)} m={N.vermilion} p={[sx * half, bodyH / 2, sz * half]} castShadow={false} />
            ))}
            <Part geo={ROOF} m={N.tile} p={[0, bodyH - 0.02, 0]} scale={[1.0 * k, 1, 1.0 * k]} castShadow={false} />
          </group>
        )
      })}
      <Part geo={cyl(0.03, 0.045, 0.9, 8)} m={N.brass} p={[0, 0.16 + y + 0.3, 0]} castShadow={false} />
      {[0.16, 0.36, 0.56].map((o) => <Part key={o} geo={cyl(0.1 - o * 0.1, 0.1 - o * 0.1, 0.03, 10)} m={N.brass} p={[0, 0.16 + y + 0.05 + o, 0]} castShadow={false} />)}
    </group>
  )
}

/** Le décor immobile du fond : collines, montagnes, pagode. À poser dans le `<Static>` de la scène. */
export function ValleyStatic() {
  const g = shapes()
  const pagoda = useMemo<V3>(() => {
    const [x, y, z] = hillAt(2)
    return [x + 0.2, y + HILLS[2][3] * 0.93, z + 0.1]
  }, [])
  return (
    <>
      {g.mounts.map((geo, i) => {
        const [x, z] = arc(MOUNTS[i][0], MOUNTS[i][1])
        return <Part key={`m${i}`} geo={geo} m={N.mount} p={[x, -0.2, z]} rotation-y={i} castShadow={false} />
      })}
      {g.hills.map((geo, i) => <Part key={`h${i}`} geo={geo} m={N.hill} p={hillAt(i)} rotation-y={i * 1.3} castShadow={false} />)}
      <Pagoda p={pagoda} s={0.62} />
    </>
  )
}

/** Une feuille d'érable à cinq lobes, à plat : la pointe vers +x. */
const LEAF = (() => {
  const s = new Shape(), n = 5, pts: [number, number][] = []
  for (let i = 0; i < n * 2; i++) {
    const a = (i / (n * 2)) * TAU, r = i % 2 ? 0.32 : 1
    pts.push([Math.cos(a) * r, Math.sin(a) * r * 0.9])
  }
  pts.forEach(([x, y], i) => (i ? s.lineTo(x, y) : s.moveTo(x, y)))
  return new ShapeGeometry(s, 1)
})()

/** Les brumes et les feuilles qui tombent. */
export function ValleyLife() {
  const mists = useRef<(Mesh | null)[]>([])
  const leaves = useRef<InstancedMesh>(null!)
  const dummy = useMemo(() => new Object3D(), [])
  const banks = useMemo(() => [
    { p: arc(18, 8.2), y: 1.7, w: 6.5, d: 2.8, ph: 0, sp: 0.045 },
    { p: arc(62, 8.6), y: 1.9, w: 7.5, d: 3.0, ph: 2, sp: -0.04 },
    { p: arc(102, 8.4), y: 1.5, w: 6, d: 2.6, ph: 4, sp: 0.05 },
  ], [])
  const fall = useMemo(() => {
    const r = seeded(5)
    return Array.from({ length: 26 }, () => {
      // des feuilles autour du bassin, surtout sur les côtés et au fond (jamais sur la tablette de devant)
      const a = r() * TAU, d = 4.6 + r() * 4.2
      return { x: Math.cos(a) * d, z: Math.sin(a) * d, y: r() * 6, v: 0.22 + r() * 0.18, ph: r() * TAU, s: 0.11 + r() * 0.07, c: PAL[(r() * 5) | 0] }
    })
  }, [])
  useEffect(() => {
    fall.forEach((f, i) => leaves.current.setColorAt(i, f.c))
    if (leaves.current.instanceColor) leaves.current.instanceColor.needsUpdate = true
  }, [fall])
  const t = useRef(0)
  const pos = useMemo(() => new Vector3(), [])
  useFrame((_, delta) => {
    const dt = reduceMotion ? 0 : Math.min(delta, 0.05), n = smooth(mood.night)
    t.current += dt
    N.mist.opacity = (0.34 - n * 0.12) * (1 - mood.storm * 0.2)
    N.mist.color.setRGB(1 - n * 0.35, 1 - n * 0.3, 1 - n * 0.12)
    banks.forEach((b, i) => {
      const m = mists.current[i]
      if (!m) return
      b.ph += dt * b.sp
      m.position.set(b.p[0] + Math.sin(b.ph) * 1.1, b.y + Math.sin(b.ph * 1.7) * 0.06, b.p[1] + Math.cos(b.ph * 0.8) * 0.5)
    })
    fall.forEach((f, i) => {
      f.y -= dt * f.v
      f.ph += dt * 1.1
      if (f.y < -0.2) f.y = 5.5
      const sway = Math.sin(f.ph) * 0.35
      pos.set(f.x + sway, groundY(f.x, f.z) + 0.1 + f.y, f.z + Math.cos(f.ph * 0.7) * 0.3)
      dummy.position.copy(pos)
      dummy.rotation.set(1.1 + Math.sin(f.ph * 1.3) * 0.7, f.ph * 0.6, Math.cos(f.ph) * 0.8)
      dummy.scale.setScalar(f.s * Math.min(1, f.y * 2 + 0.3, (5.6 - f.y) * 2))
      dummy.updateMatrix()
      leaves.current.setMatrixAt(i, dummy.matrix)
    })
    leaves.current.instanceMatrix.needsUpdate = true
  })
  return (
    <>
      {banks.map((b, i) => (
        <mesh key={i} ref={(m) => { mists.current[i] = m }} position={[b.p[0], b.y, b.p[1]]} rotation-x={-Math.PI / 2} rotation-z={Math.PI / 4} material={N.mist} renderOrder={1} raycast={noRay} userData={LIVE}>
          <planeGeometry args={[b.w, b.d]} />
        </mesh>
      ))}
      <instancedMesh ref={leaves} args={[LEAF, N.leaf, fall.length]} frustumCulled={false} raycast={noRay} userData={LIVE} />
    </>
  )
}
