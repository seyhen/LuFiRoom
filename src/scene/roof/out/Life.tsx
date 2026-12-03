import { useEffect, useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { InstancedMesh, Matrix4, Object3D, SphereGeometry } from 'three'
import { TAU, rand, seeded } from '../../../math'
import { mood, reduceMotion, useParticles } from '../../anim'
import { far } from '../../materials'
import { noRay, type V3 } from '../../parts'
import { skyFade } from '../../outdoor'
import { wispTexes } from '../../textures'

/** Le panache de la cheminée de vapeur du chauffage urbain : de grosses volutes blanches qui montent et s'étalent, jour et nuit. */
export function Plume({ at }: { at: V3 }) {
  const puffs = useParticles(), since = useRef(rand(0, 1))
  useFrame((_, delta) => {
    if (reduceMotion) return
    since.current += Math.min(delta, 0.05)
    if (since.current > 0.42) {
      since.current = 0
      puffs.emit(wispTexes, at[0] + rand(-0.05, 0.05), at[1], at[2] + rand(-0.05, 0.05), { size: 0.55, life: 6.5, vy: 0.5, sway: 0.28, grow: 2.2, peak: 0.5, soft: true })
    }
  })
  return <group ref={puffs.group} />
}

// La volée de pigeons : sept oiseaux qui tournent au-dessus des toits, ailes qui battent. Trois séries (corps, aile gauche, aile
// droite), un tracé chacune. Les phases s'additionnent image après image (jamais sin(t × fréquence qui change)).
const M = skyFade(far(0x6e7488, { roughness: 0.75 }), { c: [0, 0], r0: 10, r1: 18 })
const BODY = new SphereGeometry(1, 10, 7), WING = new SphereGeometry(1, 10, 5)
const N = 7
const TMP = new Matrix4(), BODY_S = new Matrix4().makeScale(0.05, 0.045, 0.1)

export function Flock({ center, radius, y }: { center: [number, number]; radius: number; y: number }) {
  const body = useRef<InstancedMesh>(null!), wl = useRef<InstancedMesh>(null!), wr = useRef<InstancedMesh>(null!)
  const st = useMemo(() => {
    const r = seeded(9)
    return Array.from({ length: N }, (_, i) => ({ a: (i / N) * TAU + r(), w: 0.2 + r() * 0.07, rad: radius * (0.8 + r() * 0.4), h: y + (r() - 0.5) * 1.2, flap: r() * TAU, bob: r() * TAU }))
  }, [radius, y])
  const root = useMemo(() => new Object3D(), []), left = useMemo(() => new Object3D(), []), right = useMemo(() => new Object3D(), [])
  useEffect(() => { root.add(left, right) }, [root, left, right])
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05)
    const away = mood.night > 0.6 || mood.storm > 0.3 || mood.rain > 0.6
    body.current.visible = wl.current.visible = wr.current.visible = !away
    if (away) return
    st.forEach((b, i) => {
      if (!reduceMotion) { b.a += b.w * dt; b.flap += 13 * dt; b.bob += 0.9 * dt }
      const x = center[0] + Math.cos(b.a) * b.rad, z = center[1] + Math.sin(b.a) * b.rad * 0.8
      root.position.set(x, b.h + Math.sin(b.bob) * 0.25, z)
      root.rotation.set(0, Math.atan2(-Math.sin(b.a) * b.rad, Math.cos(b.a) * b.rad * 0.8), 0.18)
      root.scale.setScalar(1.7)
      const f = Math.sin(b.flap) * 0.75
      left.position.set(-0.05, 0.01, 0); left.rotation.set(0, 0, f); left.scale.set(0.15, 0.014, 0.08)
      right.position.set(0.05, 0.01, 0); right.rotation.set(0, 0, -f); right.scale.set(0.15, 0.014, 0.08)
      left.updateMatrix(); right.updateMatrix(); root.updateMatrix(); root.updateMatrixWorld(true)
      // le corps : l'objet racine, aplati le long de son axe de vol
      body.current.setMatrixAt(i, TMP.copy(root.matrixWorld).multiply(BODY_S))
      // les ailes : s'écartent de part et d'autre, battent autour de l'axe de vol
      wl.current.setMatrixAt(i, left.matrixWorld)
      wr.current.setMatrixAt(i, right.matrixWorld)
    })
    for (const m of [body.current, wl.current, wr.current]) m.instanceMatrix.needsUpdate = true
  })
  return (
    <>
      <instancedMesh ref={body} args={[BODY, M, N]} raycast={noRay} frustumCulled={false} />
      <instancedMesh ref={wl} args={[WING, M, N]} raycast={noRay} frustumCulled={false} />
      <instancedMesh ref={wr} args={[WING, M, N]} raycast={noRay} frustumCulled={false} />
    </>
  )
}
