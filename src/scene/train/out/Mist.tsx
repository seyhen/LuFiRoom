import { useEffect, useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { BufferGeometry, Color, Float32BufferAttribute, SphereGeometry, type Group } from 'three'
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js'
import { seeded } from '../../../math'
import { reduceMotion } from '../../anim'
import { far } from '../../materials'
import { LIVE } from '../../Static'
import { noRay } from '../../parts'
import { skyFade } from '../../outdoor'
import { GROUND, SPEED } from './Line'

// Les bancs de brume au pied des montagnes : quelques grosses masses basses qui se chevauchent, dessus clair et ventre bleuté, qui
// glissent lentement (25 % de la vitesse du train) devant les massifs et derrière la forêt.

const P = 60
const M = skyFade(far(0xffffff, { roughness: 1, vertexColors: true }), { c: [0, 0], r0: 14, r1: 30, sx: 2.4, sz: 1 })
const TOP = new Color(0xe9eef7), UNDER = new Color(0xb9c6dc)

/** [x, z, longueur, hauteur] de chaque banc dans le motif. */
const BANKS: [number, number, number, number][] = [[6, -13.4, 6.5, 1.0], [24, -14.6, 8, 1.2], [43, -13.6, 6, 0.9], [54, -15.2, 5, 0.8]]

function bankGeo() {
  const r = seeded(77), parts: BufferGeometry[] = []
  const ball = (cx: number, cy: number, cz: number, sx: number, sy: number, sz: number) => {
    const g = new SphereGeometry(1, 22, 12), pos = g.attributes.position, col: number[] = []
    for (let i = 0; i < pos.count; i++) {
      const y = pos.getY(i), c = UNDER.clone().lerp(TOP, Math.min(1, Math.max(0, (y + 0.55) / 1.35)))
      col.push(c.r, c.g, c.b)
    }
    g.setAttribute('color', new Float32BufferAttribute(col, 3))
    g.scale(sx, sy, sz); g.translate(cx, cy, cz)
    parts.push(g)
  }
  for (const [x, z, len, h] of BANKS) {
    const n = 5
    for (let i = 0; i < n; i++) {
      const t = i / (n - 1), mid = 1 - Math.abs(t - 0.5) * 1.5
      ball(x + (t - 0.5) * len, GROUND + 2.0 + h * 0.25 * mid, z + (r() - 0.5) * 0.6, len / n * (0.95 + r() * 0.35), h * (0.5 + 0.5 * mid), 1.0 + r() * 0.5)
    }
    // les grosses bosses du dessus, à moitié enfoncées
    for (const t of [0.28, 0.55, 0.78]) ball(x + (t - 0.5) * len, GROUND + 2.0 + h * 0.62, z, len * 0.14, h * 0.4, 0.8)
  }
  // les trois motifs côte à côte dans une seule géométrie : un seul tracé
  const all = [-1, 0, 1].flatMap((k) => parts.map((g) => g.clone().translate(k * P, 0, 0)))
  const out = mergeGeometries(all, false)!
  parts.forEach((g) => g.dispose()); all.forEach((g) => g.dispose())
  return out
}

export function Mist() {
  const g = useRef<Group>(null!), s = useRef(0)
  const geo = useMemo(bankGeo, [])
  useEffect(() => () => geo.dispose(), [geo])
  useFrame((_, delta) => {
    if (!reduceMotion) s.current = (s.current + Math.min(delta, 0.05) * SPEED * 0.25) % P
    g.current.position.x = -s.current
  })
  return (
    <group ref={g} userData={LIVE}>
      <mesh geometry={geo} material={M} raycast={noRay} frustumCulled={false} />
    </group>
  )
}
