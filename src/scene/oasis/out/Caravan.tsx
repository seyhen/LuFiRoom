import { useEffect, useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { Object3D, type InstancedMesh, type Mesh } from 'three'
import { blob, cone, ell, pair } from '../../blob'
import { reduceMotion } from '../../anim'
import { LIVE } from '../../Static'
import { noRay } from '../../parts'
import { groundY } from './ground'
import { O } from './materials'

// La caravane : cinq dromadaires et un guide à pied qui longent la crête du fond, de la gauche vers la droite, si lentement qu'on ne voit d'abord que
// le sable bouger. Chaque dromadaire est une seule peau (`blob` : corps, bosse, cou en S, tête, quatre pattes, queue, un ballot sur le dos aux couleurs
// de leur harnais), fabriquée une fois ; les cinq sont une seule série instanciée que l'on déplace à l'image (le balancement : une phase qu'on additionne
// sans jamais changer la fréquence). Ils suivent le sable (`groundY`), le corps penché avec la pente. Immobiles avec `prefers-reduced-motion`.

// Le dromadaire en marche, de profil : poitrail, ventre clair et croupe, la bosse, un cou en S qui porte la tête en avant (museau tombant et
// lèvre), des pattes à genoux (cuisse épaisse, canon fin, sole large), la queue ; sur la bosse une couverture rayée, un tapis roulé et deux
// sacoches qui pendent. Le pas du maillage `h` est petit (0,06) : un canon ou une queue plus fins que 1,2 × h se couperaient en morceaux.
const CAMEL = () => {
  const SAND = 0xc39462, DARK = 0x9a7048, BELLY = 0xdcbc8e, LIP = 0xa8705e, HOOF = 0x6e5236
  const leg = (x: number, z: number, knee: number, thigh: number) => [
    cone([x, 1.22, z], [x + knee, 0.66, z], thigh, 0.095, { color: SAND, k: 0.07 }),
    cone([x + knee, 0.66, z], [x, 0.12, z], 0.09, 0.078, { color: DARK, k: 0.05 }),
    ell([x + 0.04, 0.07, z], [0.13, 0.075, 0.11], { color: HOOF, k: 0.04 }),
  ]
  return blob([
    ell([0, 1.38, 0], [0.84, 0.4, 0.4], { color: SAND, k: 0.1 }),
    ell([0.58, 1.34, 0], [0.4, 0.44, 0.38], { color: SAND, k: 0.1 }),
    ell([-0.6, 1.4, 0], [0.36, 0.4, 0.37], { color: SAND, k: 0.1 }),
    ell([0, 1.12, 0], [0.66, 0.2, 0.33], { color: BELLY, k: 0.08 }),
    ell([-0.05, 1.78, 0], [0.38, 0.34, 0.3], { color: SAND, k: 0.12 }),
    // le cou en S et la tête portée en avant
    cone([0.78, 1.48, 0], [1.08, 1.78, 0], 0.25, 0.17, { color: SAND, k: 0.1 }),
    cone([1.08, 1.78, 0], [1.2, 2.08, 0], 0.17, 0.13, { color: SAND, k: 0.08 }),
    cone([1.2, 2.08, 0], [1.36, 2.2, 0], 0.13, 0.12, { color: SAND, k: 0.06 }),
    ell([1.5, 2.2, 0], [0.22, 0.13, 0.12], { rot: [0, 0, -0.2], color: SAND, k: 0.05 }),
    ell([1.7, 2.11, 0], [0.14, 0.095, 0.09], { rot: [0, 0, -0.35], color: DARK, k: 0.04 }),
    ell([1.78, 2.04, 0], [0.09, 0.075, 0.075], { color: LIP, k: 0.03 }),
    ...pair(cone([1.38, 2.3, 0.08], [1.33, 2.42, 0.12], 0.075, 0.072, { color: DARK, k: 0.03 }), 'z'),
    // les pattes : l'avant au genou vers l'avant, l'arrière au jarret vers l'arrière ; la queue
    ...leg(0.5, 0.19, 0.04, 0.15), ...leg(0.5, -0.19, 0.04, 0.15),
    ...leg(-0.56, 0.19, -0.07, 0.18), ...leg(-0.56, -0.19, -0.07, 0.18),
    cone([-0.92, 1.48, 0], [-1.02, 0.96, 0], 0.085, 0.075, { color: DARK, k: 0.05 }),
    // le bât : la couverture rouge qui retombe sur les flancs, le ballot de toile et le tapis roulé couchés dans la longueur,
    // les sacoches qui pendent de chaque côté (vu de biais, un ballot en travers se lisait comme un sombrero)
    ell([-0.05, 1.76, 0], [0.66, 0.2, 0.44], { color: 0xb5532c, k: 0.08 }),
    ell([-0.1, 2.0, 0], [0.44, 0.12, 0.2], { color: 0xe6d8b6, k: 0.06 }),
    ell([0.02, 2.12, 0], [0.34, 0.085, 0.085], { color: 0xd9a441, k: 0.04 }),
    ...pair(ell([-0.12, 1.5, 0.44], [0.26, 0.2, 0.09], { color: 0x8a5a36, k: 0.05 }), 'z'),
  ], { h: 0.06, k: 0.07 })
}
// Le guide à pied : une djellaba bleue, les épaules, une ceinture rouge, le visage hâlé sous un turban crème dont le pan retombe, un bras qui
// tient la longe vers l'avant, l'autre un bâton.
const GUIDE = () => blob([
  cone([0, 0.05, 0], [0, 0.98, 0], 0.3, 0.18, { color: 0x2a417d, k: 0.08 }),
  ell([0, 1.0, 0], [0.19, 0.1, 0.17], { color: 0x2a417d, k: 0.06 }),
  ell([0, 0.66, 0], [0.24, 0.06, 0.22], { color: 0xb5532c, k: 0.03 }),
  ell([0.02, 1.2, 0], [0.11, 0.13, 0.11], { color: 0xb88358, k: 0.04 }),
  ell([0, 1.31, 0], [0.15, 0.09, 0.15], { color: 0xe9dcc0, k: 0.04 }),
  cone([-0.1, 1.28, 0], [-0.16, 1.02, 0.02], 0.06, 0.05, { color: 0xe9dcc0, k: 0.03 }),
  cone([0.08, 0.96, 0.15], [0.3, 0.74, 0.2], 0.06, 0.05, { color: 0x2a417d, k: 0.04 }),
  ell([0.33, 0.72, 0.2], 0.05, { color: 0xb88358, k: 0.02 }),
  cone([0.06, 0.96, -0.15], [0.14, 0.76, -0.24], 0.06, 0.05, { color: 0x2a417d, k: 0.04 }),
  cone([0.16, 0.05, -0.27], [0.16, 1.42, -0.27], 0.05, 0.05, { color: 0x6e5236, k: 0.02 }),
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
