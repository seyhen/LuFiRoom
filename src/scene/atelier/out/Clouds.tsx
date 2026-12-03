import { useEffect, useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { BufferGeometry, Color, Float32BufferAttribute, SphereGeometry, type Group } from 'three'
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js'
import { seeded } from '../../../math'
import { reduceMotion } from '../../anim'
import { far } from '../../materials'
import { noRay, type V3 } from '../../parts'
import { skyFade } from '../../outdoor'

// Les nuages de Paris derrière les toits : de gros cumulus au ventre plat et bleuté, dessus clair, faits de quelques grosses masses qui
// se chevauchent (jamais une boule lisse ni mille bulles). Ils glissent lentement vers la droite de l'écran et reviennent hors cadre.

const M = skyFade(far(0xffffff, { roughness: 1, vertexColors: true }), { c: [0, 0], r0: 16, r1: 34 })
const TOP = new Color(0xf0eef2), UNDER = new Color(0xc2c8dc)
const R2 = Math.SQRT1_2

/** Un cumulus de 1 m de demi-largeur : un socle plat de trois masses et des tours qui montent, à moitié enfoncées dans le socle. */
function cumulus(seed: number) {
  const r = seeded(seed), parts: BufferGeometry[] = []
  const ball = (cx: number, cy: number, sx: number, sy: number, sz: number) => {
    const g = new SphereGeometry(1, 22, 14), pos = g.attributes.position, col: number[] = []
    for (let i = 0; i < pos.count; i++) {
      const c = UNDER.clone().lerp(TOP, Math.min(1, Math.max(0, (pos.getY(i) * sy + cy + 0.2) / 0.9)))
      col.push(c.r, c.g, c.b)
    }
    g.setAttribute('color', new Float32BufferAttribute(col, 3))
    g.scale(sx, sy, sz); g.translate(cx, cy, 0)
    parts.push(g)
  }
  ball(0, 0, 1.0, 0.34, 0.62)
  ball(-0.72, -0.04, 0.62, 0.28, 0.5)
  ball(0.7, -0.05, 0.58, 0.26, 0.48)
  const n = 3 + Math.floor(r() * 2)
  for (let i = 0; i < n; i++) {
    const t = (i + 0.5) / n, x = (t - 0.5) * 1.5, mid = 1 - Math.abs(t - 0.5) * 1.3
    ball(x + (r() - 0.5) * 0.15, 0.2 + 0.26 * mid, 0.34 + 0.26 * mid * (0.7 + r() * 0.5), 0.3 + 0.28 * mid, 0.4 + 0.2 * r())
  }
  const out = mergeGeometries(parts, false)!
  parts.forEach((g) => g.dispose())
  return out
}

export interface CloudSpec { p: V3; s: number; seed: number; speed: number }
const U = 17

/** Des cumulus qui glissent vers la droite de l'écran (axe x − z). `p` est leur place de départ ; ils bouclent entre −17 et 17. */
export function Clouds({ list }: { list: CloudSpec[] }) {
  const g = useRef<(Group | null)[]>([]), off = useRef(list.map(() => 0))
  const geos = useMemo(() => list.map((c) => cumulus(c.seed)), [list])
  useEffect(() => () => geos.forEach((x) => x.dispose()), [geos])
  useFrame((_, dt) => {
    list.forEach((c, i) => {
      if (!reduceMotion) off.current[i] += Math.min(dt, 0.05) * c.speed
      const u0 = (c.p[0] - c.p[2]) * R2, span = 2 * U
      const u = ((((u0 + off.current[i] + U) % span) + span) % span) - U, d = u - u0
      g.current[i]?.position.set(c.p[0] + d * R2, c.p[1], c.p[2] - d * R2)
    })
  })
  return (
    <>
      {list.map((c, i) => (
        <group key={i} ref={(o) => void (g.current[i] = o)} position={c.p} rotation-y={Math.PI / 4} scale={c.s}>
          <mesh geometry={geos[i]} material={M} raycast={noRay} />
        </group>
      ))}
    </>
  )
}
