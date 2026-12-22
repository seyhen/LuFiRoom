import { useEffect, useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { InstancedMesh, Matrix4, Object3D, type BufferGeometry } from 'three'
import { TAU, seeded } from '../../../math'
import { mood, reduceMotion } from '../../anim'
import { noRay } from '../../parts'
import { useShape } from '../shape'
import { O } from './props'

// La volée de pigeons : sept pigeons qui tournent au-dessus des toits de Paris, ailes qui battent. Trois séries (corps, aile gauche, aile
// droite : modèles de Blender, beings.py), un tracé chacune. Les phases s'additionnent image après image (jamais sin(t × fréquence qui change)).

const mirrored = new Map<BufferGeometry, BufferGeometry>()
/** L'aile gauche : la droite en miroir, faces remises dans le bon sens (une échelle négative ne marche pas dans une série instanciée). */
function mirror(src: BufferGeometry) {
  let g = mirrored.get(src)
  if (!g) {
    g = src.clone().scale(-1, 1, 1)
    const ix = g.index!
    for (let i = 0; i < ix.count; i += 3) { const a = ix.getX(i); ix.setX(i, ix.getX(i + 1)); ix.setX(i + 1, a) }
    mirrored.set(src, g)
  }
  return g
}
const N = 7
const TMP = new Matrix4(), BODY_S = new Matrix4().makeScale(0.8, 0.8, 0.8).setPosition(0, -0.08, 0)

export function Flock({ center, radius, y }: { center: [number, number]; radius: number; y: number }) {
  const bodyGeo = useShape('bird_body'), wing = useShape('bird_wing')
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
      left.position.set(-0.035, 0.02, 0.02); left.rotation.set(0, 0, f); left.scale.setScalar(0.95)
      right.position.set(0.035, 0.02, 0.02); right.rotation.set(0, 0, -f); right.scale.setScalar(0.95)
      left.updateMatrix(); right.updateMatrix(); root.updateMatrix(); root.updateMatrixWorld(true)
      // le corps : le modèle, centré sur l'axe de vol
      body.current.setMatrixAt(i, TMP.copy(root.matrixWorld).multiply(BODY_S))
      // les ailes : s'écartent de part et d'autre, battent autour de l'axe de vol
      wl.current.setMatrixAt(i, left.matrixWorld)
      wr.current.setMatrixAt(i, right.matrixWorld)
    })
    for (const m of [body.current, wl.current, wr.current]) m.instanceMatrix.needsUpdate = true
  })
  return (
    <>
      <instancedMesh ref={body} args={[bodyGeo, O.bird, N]} raycast={noRay} frustumCulled={false} />
      <instancedMesh ref={wl} args={[mirror(wing), O.bird, N]} raycast={noRay} frustumCulled={false} />
      <instancedMesh ref={wr} args={[wing, O.bird, N]} raycast={noRay} frustumCulled={false} />
    </>
  )
}
