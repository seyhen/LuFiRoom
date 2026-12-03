import { useEffect, useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { Color, IcosahedronGeometry, InstancedMesh, Object3D, SphereGeometry, type BufferAttribute, type Group } from 'three'
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js'
import { TAU, seeded } from '../../../math'
import { reduceMotion } from '../../anim'
import { blob, cone, ell, pair } from '../../blob'
import { far } from '../../materials'
import { skyFade } from '../../outdoor'
import { snowTop } from '../../snowTop'
import { LIVE } from '../../Static'
import { Part, noRay } from '../../parts'

// La vie de la banquise : un phoque annelé qui se chauffe sur sa plaque, la tête dressée, un ours blanc qui traverse une plaque au loin,
// la tête basse, des morceaux de glace flottante qui dérivent entre les plaques, une volée de fulmars blancs qui tourne au large.
// Les bêtes sont d'une seule peau (`blob`) ; la couleur vient des sommets.

const F = { c: [0, 0] as [number, number], r0: 7.5, r1: 12.5 }
const fur = () => skyFade(far(0xffffff, { vertexColors: true, roughness: 0.85 }), F)
const SEAL_MAT = fur(), BEAR_MAT = fur()
const ss = (a: number, b: number, x: number) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t) }

const SEAL_GEO = blob([
  ell([0, 0.14, 0], [0.42, 0.15, 0.17], { color: 0x8c949e }),
  ell([-0.18, 0.13, 0], [0.3, 0.14, 0.16], { color: 0x8c949e }),
  cone([0.28, 0.17, 0], [0.45, 0.25, 0], 0.13, 0.1, { color: 0x8c949e }),
  ell([0.5, 0.26, 0], [0.14, 0.11, 0.1], { color: 0x9aa2ac }),
  ell([0.62, 0.23, 0], [0.075, 0.055, 0.065], { color: 0xb7bdc6 }),
  ell([0.69, 0.235, 0], 0.022, { color: 0x1a1a20, k: 0.01 }),
  ...pair(ell([0.58, 0.29, 0.07], 0.02, { color: 0x14141a, k: 0.008 })),
  ...pair(ell([-0.5, 0.07, 0.07], [0.1, 0.022, 0.06], { rot: [0, 0.5, 0], color: 0x6c747e })),
  ...pair(ell([0.2, 0.05, 0.17], [0.09, 0.02, 0.05], { rot: [0, -0.5, 0.2], color: 0x6c747e })),
], {
  h: 0.018, k: 0.05,
  paint: (p, base) => {
    // le ventre clair, des taches sombres en anneaux sur le dos
    base.lerp(new Color(0xd6dade), (1 - ss(0.04, 0.12, p.y)) * 0.8)
    const spot = Math.sin(p.x * 31 + 1) * Math.sin(p.z * 37) * Math.sin(p.y * 29 + p.x * 11)
    if (p.y > 0.1 && spot > 0.3) base.lerp(new Color(0x4d5560), 0.6)
    return base
  },
})

const W = 0xf1ece0, WD = 0xd9d1bf
const BEAR_GEO = blob([
  ell([0, 0.36, 0], [0.48, 0.26, 0.23], { color: W }),
  ell([0.3, 0.4, 0], [0.27, 0.29, 0.24], { color: W }),
  ell([-0.3, 0.36, 0], [0.27, 0.26, 0.22], { color: WD }),
  cone([0.5, 0.4, 0], [0.76, 0.3, 0], 0.17, 0.13, { color: W }),
  ell([0.86, 0.27, 0], [0.17, 0.12, 0.11], { color: W }),
  ell([1.0, 0.23, 0], [0.12, 0.065, 0.07], { color: 0xf6f2e8 }),
  ell([1.1, 0.235, 0], 0.03, { color: 0x1c1c22, k: 0.01 }),
  ...pair(ell([0.9, 0.33, 0.07], 0.02, { color: 0x15151a, k: 0.008 })),
  ...pair(ell([0.8, 0.4, 0.08], 0.045, { color: WD })),
  // les pattes : l'avant gauche et l'arrière droit avancent, les deux autres sont en arrière
  cone([0.32, 0.3, 0.14], [0.46, 0.05, 0.15], 0.1, 0.08, { color: W }),
  cone([0.32, 0.3, -0.14], [0.22, 0.05, -0.15], 0.1, 0.08, { color: WD }),
  cone([-0.3, 0.3, 0.14], [-0.4, 0.05, 0.15], 0.11, 0.085, { color: W }),
  cone([-0.3, 0.3, -0.14], [-0.2, 0.05, -0.15], 0.11, 0.085, { color: WD }),
  ...[[0.48, 0.15], [0.2, -0.15], [-0.42, 0.15], [-0.18, -0.15]].map(([x, z]) => ell([x, 0.04, z], [0.075, 0.035, 0.065], { color: 0xcfc7b4 })),
  ell([-0.76, 0.4, 0], 0.045, { color: WD }),
], { h: 0.02, k: 0.06 })

/** Le phoque : sur sa plaque, il respire doucement (le dos qui se gonfle). Repère : pieds au sol, tête vers +x. */
export function Seal({ at, ry }: { at: [number, number, number]; ry: number }) {
  const g = useRef<Group>(null!), ph = useRef(0)
  useFrame((_, dt) => {
    if (reduceMotion) return
    ph.current += Math.min(dt, 0.05) * 1.1
    g.current.scale.set(1, 1 + Math.sin(ph.current) * 0.025, 1 + Math.sin(ph.current) * 0.015)
  })
  return (
    <group position={at} rotation-y={ry} userData={LIVE}>
      <group ref={g}><Part geo={SEAL_GEO} m={SEAL_MAT} castShadow={false} /></group>
    </group>
  )
}

/** L'ours blanc : il marche d'un pas lent sur sa plaque, la tête basse, vers la droite de l'écran. */
export function Bear({ at, ry }: { at: [number, number, number]; ry: number }) {
  const g = useRef<Group>(null!), ph = useRef(0)
  useFrame((_, dt) => {
    if (reduceMotion) return
    ph.current += Math.min(dt, 0.05) * 0.9
    g.current.rotation.z = Math.sin(ph.current) * 0.012
    g.current.position.y = Math.abs(Math.sin(ph.current)) * 0.012
  })
  return (
    <group position={at} rotation-y={ry} userData={LIVE}>
      <group ref={g}><Part geo={BEAR_GEO} m={BEAR_MAT} castShadow={false} /></group>
    </group>
  )
}

// ——— la glace flottante : de petits blocs facettés qui dérivent et tanguent ———
const dummy = new Object3D()
const BRASH = 22
const SEA = -0.38

/** Les plaques déjà posées : [x, z, rayon] (les morceaux les évitent). */
export function Brash({ avoid }: { avoid: [number, number, number][] }) {
  const mesh = useRef<InstancedMesh>(null!)
  const geo = useMemo(() => {
    const g = new IcosahedronGeometry(1, 1), p = g.getAttribute('position') as BufferAttribute, r = seeded(8)
    const jit = new Map<string, number>()
    for (let i = 0; i < p.count; i++) {
      const k = `${p.getX(i).toFixed(3)},${p.getY(i).toFixed(3)},${p.getZ(i).toFixed(3)}`
      if (!jit.has(k)) jit.set(k, 0.8 + r() * 0.4)
      const j = jit.get(k)!
      p.setXYZ(i, p.getX(i) * j, Math.max(-0.2, p.getY(i)) * 0.45 * j, p.getZ(i) * j)
    }
    const flat = mergeGeometries([g])
    flat.computeVertexNormals()
    return flat
  }, [])
  const mat = useMemo(() => skyFade(snowTop(far(0xeaf3fa, { roughness: 0.45 }), 0.5), F), [])
  const st = useMemo(() => {
    const r = seeded(33), out: { x: number; z: number; s: number; ry: number; ph: number; dr: number }[] = []
    for (let tries = 0; out.length < BRASH && tries < 400; tries++) {
      const a = r() * TAU, d = 5.6 + r() * 6.2, x = Math.cos(a) * d, z = Math.sin(a) * d
      if (z < -9.5 || avoid.some(([ax, az, ar]) => Math.hypot(x - ax, z - az) < ar + 0.9)) continue
      out.push({ x, z, s: 0.14 + r() * r() * 0.5, ry: r() * TAU, ph: r() * TAU, dr: 0.012 + r() * 0.02 })
    }
    return out
  }, [avoid])
  const put = () => {
    st.forEach((b, i) => {
      dummy.position.set(b.x, SEA + 0.005 + Math.sin(b.ph) * 0.012, b.z)
      dummy.rotation.set(Math.sin(b.ph * 0.8) * 0.05, b.ry, Math.cos(b.ph * 0.7) * 0.05)
      dummy.scale.set(b.s, b.s * 1.2, b.s)
      dummy.updateMatrix(); mesh.current.setMatrixAt(i, dummy.matrix)
    })
    mesh.current.instanceMatrix.needsUpdate = true
  }
  useEffect(() => { put(); mesh.current.frustumCulled = false }, [st])
  useEffect(() => () => { geo.dispose(); mat.dispose() }, [geo, mat])
  useFrame((_, dt) => {
    if (reduceMotion) return
    const d = Math.min(dt, 0.05)
    // la dérive lente : les morceaux avancent d'un mètre en une minute, puis ne bougent plus (ils tanguent seulement)
    for (const b of st) { b.ph += d * 0.8; b.ry += d * b.dr * 0.3 }
    put()
  })
  return <instancedMesh ref={mesh} args={[geo, mat, st.length]} receiveShadow raycast={noRay} />
}

// ——— les fulmars : des oiseaux blancs aux ailes raides, qui planent en cercle au large ———
const BIRDS = 5
function birdGeo() {
  const part = (s: [number, number, number], p: [number, number, number], rot: [number, number, number] = [0, 0, 0]) => {
    const g = new SphereGeometry(1, 10, 6)
    g.scale(...s); g.rotateX(rot[0]); g.rotateY(rot[1]); g.translate(...p)
    g.deleteAttribute('uv'); g.deleteAttribute('normal')
    return g
  }
  const g = mergeGeometries([
    part([0.22, 0.07, 0.065], [0, 0, 0]),
    part([0.08, 0.05, 0.05], [0.22, 0.02, 0]),
    part([0.17, 0.014, 0.3], [0, 0.02, 0.28], [0.1, 0, 0]),
    part([0.17, 0.014, 0.3], [0, 0.02, -0.28], [-0.1, 0, 0]),
    part([0.1, 0.012, 0.06], [-0.24, 0, 0]),
  ])
  g.computeVertexNormals()
  return g
}
export function Fulmars() {
  const mesh = useRef<InstancedMesh>(null!)
  const geo = useMemo(birdGeo, [])
  const mat = useMemo(() => skyFade(far(0xeef1f3, { roughness: 0.7 }), { c: [0, 0], r0: 9, r1: 15 }), [])
  const st = useMemo(() => {
    const r = seeded(23)
    return Array.from({ length: BIRDS }, (_, i) => ({ a: r() * TAU, w: 0.07 + r() * 0.04, R: 2 + r() * 2, y: 4.4 + r() * 1.6, cx: -2 + (i % 2) * 4, cz: -7.5 - (i % 3) * 0.8, dir: i % 2 ? 1 : -1 }))
  }, [])
  const put = () => {
    st.forEach((b, i) => {
      const x = b.cx + Math.cos(b.a) * b.R, z = b.cz + Math.sin(b.a) * b.R * 0.7, y = b.y + Math.sin(b.a * 2 + i) * 0.25
      const hx = -Math.sin(b.a) * b.dir, hz = Math.cos(b.a) * 0.7 * b.dir
      dummy.position.set(x, y, z); dummy.rotation.set(0.12 * b.dir, -Math.atan2(hz, hx), 0)
      dummy.scale.setScalar(0.6); dummy.updateMatrix(); mesh.current.setMatrixAt(i, dummy.matrix)
    })
    mesh.current.instanceMatrix.needsUpdate = true
  }
  useEffect(() => { put(); mesh.current.frustumCulled = false }, [st])
  useEffect(() => () => { geo.dispose(); mat.dispose() }, [geo, mat])
  useFrame((_, dt) => {
    if (reduceMotion) return
    for (const b of st) b.a += Math.min(dt, 0.05) * b.w * b.dir
    put()
  })
  return <instancedMesh ref={mesh} args={[geo, mat, BIRDS]} raycast={noRay} />
}
