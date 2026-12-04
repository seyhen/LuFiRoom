import { useEffect, useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { Object3D, type InstancedMesh, type Mesh } from 'three'
import { blob, cone, ell } from '../../blob'
import { reduceMotion } from '../../anim'
import { LIVE } from '../../Static'
import { noRay } from '../../parts'
import { groundY } from './ground'
import { O } from './materials'

// La caravane : cinq dromadaires et un guide à pied qui longent la crête du fond, de la gauche vers la droite, si lentement qu'on ne voit d'abord que
// le sable bouger. Chaque dromadaire est une seule peau (`blob` : corps, bosse, cou en S, tête, quatre pattes, queue, un ballot sur le dos aux couleurs
// de leur harnais), fabriquée une fois ; les cinq sont une seule série instanciée que l'on déplace à l'image (le balancement : une phase qu'on additionne
// sans jamais changer la fréquence). Ils suivent le sable (`groundY`), le corps penché avec la pente. Immobiles avec `prefers-reduced-motion`.

const CAMEL = () => {
  const SAND = 0xb98a58, DARK = 0x86603c
  return blob([
    ell([0, 1.36, 0], [0.9, 0.44, 0.44], { color: SAND, k: 0.08 }),
    ell([-0.05, 1.82, 0], [0.34, 0.4, 0.32], { color: SAND, k: 0.12 }),
    ell([0.66, 1.46, 0], [0.4, 0.36, 0.38], { color: SAND, k: 0.1 }),
    // le cou en S : monte puis se penche, la tête vers l'avant
    cone([0.82, 1.5, 0], [1.08, 1.98, 0], 0.21, 0.14, { color: SAND, k: 0.1 }),
    cone([1.08, 1.98, 0], [1.3, 2.2, 0], 0.14, 0.11, { color: SAND, k: 0.08 }),
    ell([1.46, 2.22, 0], [0.26, 0.14, 0.13], { rot: [0, 0, -0.18], color: DARK, k: 0.06 }),
    // quatre pattes qui s'effilent, la queue
    cone([0.55, 1.2, 0.18], [0.58, 0.04, 0.2], 0.15, 0.07, { color: DARK, k: 0.06 }),
    cone([0.55, 1.2, -0.18], [0.5, 0.04, -0.2], 0.15, 0.07, { color: DARK, k: 0.06 }),
    cone([-0.55, 1.2, 0.18], [-0.5, 0.04, 0.2], 0.15, 0.07, { color: DARK, k: 0.06 }),
    cone([-0.55, 1.2, -0.18], [-0.6, 0.04, -0.2], 0.15, 0.07, { color: DARK, k: 0.06 }),
    cone([-0.85, 1.42, 0], [-0.98, 0.82, 0], 0.07, 0.04, { color: DARK, k: 0.05 }),
    // le ballot sur la bosse : une couverture rouge et un sac crème
    ell([-0.05, 2.05, 0], [0.34, 0.2, 0.36], { color: 0xb5532c, k: 0.05 }),
    ell([-0.05, 2.25, 0.02], [0.22, 0.14, 0.26], { color: 0xe6d8b6, k: 0.05 }),
  ], { h: 0.075, k: 0.07 })
}
const GUIDE = () => blob([
  cone([0, 0.05, 0], [0, 1.05, 0], 0.3, 0.17, { color: 0x2a417d, k: 0.08 }),
  ell([0, 1.28, 0], 0.13, { color: 0xcfa07a, k: 0.05 }),
  ell([0, 1.38, 0], [0.16, 0.1, 0.16], { color: 0xe9dcc0, k: 0.05 }),
  cone([0.1, 0.9, 0.12], [0.34, 0.56, 0.2], 0.05, 0.04, { color: 0x2a417d, k: 0.04 }),
], { h: 0.04, k: 0.05 })

/**
 * Où est la caravane : une voie horizontale à l'écran (x + z constant : la caméra regarde en diagonale, on ne bouge donc que le long de x − z), un peu
 * en dessous de la pièce, devant le dromadaire accroupi et au-dessus du mixeur. `sx` est l'abscisse d'écran (de -15 à 15 : hors du cadre aux deux
 * bouts, et le fondu `skyFade` la voile avant). Elle avance de gauche à droite, en mètres par seconde.
 */
const LANE = { c: 9.0, x0: -15, x1: 15, speed: 0.2 }
const N = 5, GAP = 2.7
const at = (sx: number) => [(LANE.c + sx * Math.SQRT2) / 2, (LANE.c - sx * Math.SQRT2) / 2] as const

export function Caravan() {
  const geo = useMemo(() => ({ camel: CAMEL(), guide: GUIDE() }), [])
  useEffect(() => () => { geo.camel.dispose(); geo.guide.dispose() }, [geo])
  const mesh = useRef<InstancedMesh>(null!), guide = useRef<Mesh>(null!)
  const d = useMemo(() => new Object3D(), [])
  const s = useRef({ lead: LANE.x0 + 14, ph: 0 })
  useFrame((_, dt) => {
    const S = s.current, step = Math.min(dt, 0.05)
    if (!reduceMotion) {
      S.lead += step * LANE.speed
      S.ph += step * 2.1
      // tous sortis par la droite : on repart de la gauche
      if (S.lead - N * GAP - 3 > LANE.x1) S.lead = LANE.x0
    }
    const put = (o: Object3D, sx: number, sc: number, phase: number) => {
      const [x, z] = at(sx), [x1, z1] = at(sx + 0.5), [x0, z0] = at(sx - 0.5)
      const pitch = Math.atan2(groundY(x1, z1) - groundY(x0, z0), 1)
      // le pas : le corps monte et descend à chaque foulée, un léger roulis
      const bob = Math.abs(Math.sin(S.ph + phase)) * 0.045 * sc
      o.position.set(x, groundY(x, z) - 0.1 + bob, z)
      o.rotation.set(0, Math.PI / 4, pitch + Math.sin(S.ph + phase) * 0.018)
      o.scale.setScalar(sc)
      o.updateMatrix()
    }
    for (let i = 0; i < N; i++) {
      put(d, S.lead - (i + 1) * GAP, 0.78, i * 0.9)
      mesh.current.setMatrixAt(i, d.matrix)
    }
    mesh.current.instanceMatrix.needsUpdate = true
    put(guide.current, S.lead, 0.8, 0)
  })
  return (
    <group userData={LIVE}>
      <instancedMesh ref={mesh} args={[geo.camel, O.caravan, N]} raycast={noRay} frustumCulled={false} />
      <mesh ref={guide} geometry={geo.guide} material={O.caravan} raycast={noRay} frustumCulled={false} />
    </group>
  )
}
