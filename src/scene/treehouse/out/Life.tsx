import { useEffect, useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { Color, InstancedMesh, Object3D, SphereGeometry } from 'three'
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js'
import { TAU, seeded } from '../../../math'
import { reduceMotion } from '../../anim'
import { far } from '../../materials'
import { skyFade } from '../../outdoor'
import { noRay } from '../../parts'

// La vie lente du dehors de la cabane perchée : une volée d'hirondelles qui tourne au-dessus des collines, et des feuilles du chêne
// voisin qui descendent en tournoyant jusqu'à la forêt. Un seul tracé chacun (copies d'une même forme). Immobiles avec
// `prefers-reduced-motion`.

const F = { c: [0, 0] as [number, number], r0: 10, r1: 17 }
const dummy = new Object3D()

/** Une hirondelle vue de loin : un fuseau, deux ailes en faucille (aplaties, fines au bout), une queue fourchue. */
function birdGeo() {
  const part = (s: [number, number, number], p: [number, number, number], rot: [number, number, number] = [0, 0, 0]) => {
    const g = new SphereGeometry(1, 10, 6)
    g.scale(...s); g.rotateX(rot[0]); g.rotateY(rot[1]); g.rotateZ(rot[2]); g.translate(...p)
    return g.deleteAttribute('uv'), g.deleteAttribute('normal'), g
  }
  const g = mergeGeometries([
    part([0.2, 0.06, 0.055], [0, 0, 0]),
    part([0.07, 0.025, 0.05], [0.2, 0, 0]),
    part([0.13, 0.014, 0.2], [0.02, 0.03, 0.2], [0.18, 0, 0]),
    part([0.13, 0.014, 0.2], [0.02, 0.03, -0.2], [-0.18, 0, 0]),
    part([0.1, 0.012, 0.045], [-0.2, 0, 0.04], [0, 0.4, 0]),
    part([0.1, 0.012, 0.045], [-0.2, 0, -0.04], [0, -0.4, 0]),
  ])
  g.computeVertexNormals()
  return g
}

const BIRDS = 6

function Swallows() {
  const mesh = useRef<InstancedMesh>(null!)
  const geo = useMemo(birdGeo, [])
  const mat = useMemo(() => skyFade(far(0x33403a, { roughness: 0.8 }), F), [])
  const st = useMemo(() => {
    const r = seeded(19)
    return Array.from({ length: BIRDS }, (_, i) => ({ a: r() * TAU, w: 0.1 + r() * 0.05, R: 2.4 + r() * 1.8, y: 5.2 + r() * 1.6, f: r() * TAU, dir: i % 3 === 0 ? -1 : 1, cx: -5.5 + (i % 2) * 2.5, cz: -8 - (i % 3) }))
  }, [])
  const put = (flap: number[]) => {
    st.forEach((b, i) => {
      const x = b.cx + Math.cos(b.a) * b.R, z = b.cz + Math.sin(b.a) * b.R * 0.7, y = b.y + Math.sin(b.a * 1.7 + i) * 0.35
      // le cap suit la tangente du cercle
      const hx = -Math.sin(b.a) * b.dir, hz = Math.cos(b.a) * 0.7 * b.dir
      dummy.position.set(x, y, z); dummy.rotation.set(0, -Math.atan2(hz, hx), Math.sin(b.a * 1.7 + i) * 0.1)
      dummy.scale.set(0.8, 0.35 + 0.35 * flap[i], 0.3 + 0.4 * flap[i])
      dummy.updateMatrix(); mesh.current.setMatrixAt(i, dummy.matrix)
    })
    mesh.current.instanceMatrix.needsUpdate = true
  }
  useEffect(() => { put(st.map(() => 1)); mesh.current.computeBoundingSphere(); mesh.current.frustumCulled = false }, [st])
  useEffect(() => () => { geo.dispose(); mat.dispose() }, [geo, mat])
  useFrame((_, dt) => {
    if (reduceMotion) return
    const d = Math.min(dt, 0.05)
    // les phases s'additionnent image après image : jamais sin(t · f(k))
    for (const b of st) { b.a += d * b.w * b.dir; b.f += d * 5.2 }
    put(st.map((b) => 0.55 + 0.45 * Math.abs(Math.sin(b.f))))
  })
  return <instancedMesh ref={mesh} args={[geo, mat, BIRDS]} raycast={noRay} />
}

const LEAVES = 16
const LEAF_COLORS = [0x86b04e, 0xa9c45a, 0xd8c45a, 0x6c9a48, 0xe0a850]

/** Les feuilles du chêne voisin : elles se détachent du houppier, tournent et se balancent en descendant, puis reviennent en haut. */
function FallingLeaves() {
  const mesh = useRef<InstancedMesh>(null!)
  const geo = useMemo(() => { const g = new SphereGeometry(1, 8, 5); g.scale(0.1, 0.012, 0.05); return g }, [])
  const mat = useMemo(() => skyFade(far(0xffffff, { roughness: 0.7, side: 2 }), F), [])
  const st = useMemo(() => {
    const r = seeded(5)
    return Array.from({ length: LEAVES }, () => ({ t: r(), x: 6.2 + r() * 2.6, z: -3.6 + r() * 3.2, sp: 0.045 + r() * 0.03, ph: r() * TAU, sw: 0.35 + r() * 0.4 }))
  }, [])
  const put = () => {
    st.forEach((l, i) => {
      const y = 4.2 - l.t * 7.2, k = Math.sin(l.ph)
      dummy.position.set(l.x + k * l.sw - l.t * 0.8, y, l.z + Math.cos(l.ph * 0.8) * l.sw * 0.5)
      dummy.rotation.set(Math.sin(l.ph * 1.3) * 0.7, l.ph * 0.9, Math.cos(l.ph) * 0.6)
      dummy.scale.setScalar(1)
      dummy.updateMatrix(); mesh.current.setMatrixAt(i, dummy.matrix)
    })
    mesh.current.instanceMatrix.needsUpdate = true
  }
  useEffect(() => {
    const c = new Color()
    st.forEach((_, i) => mesh.current.setColorAt(i, c.setHex(LEAF_COLORS[i % LEAF_COLORS.length])))
    mesh.current.instanceColor!.needsUpdate = true
    put(); mesh.current.frustumCulled = false
  }, [st])
  useEffect(() => () => { geo.dispose(); mat.dispose() }, [geo, mat])
  useFrame((_, dt) => {
    if (reduceMotion) return
    const d = Math.min(dt, 0.05)
    for (const l of st) { l.t += d * l.sp; if (l.t > 1) l.t -= 1; l.ph += d * (0.8 + l.sw) }
    put()
  })
  return <instancedMesh ref={mesh} args={[geo, mat, LEAVES]} raycast={noRay} />
}

export function Life() {
  return (
    <>
      <Swallows />
      <FallingLeaves />
    </>
  )
}
