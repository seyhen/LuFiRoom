import { useEffect, useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { Shape, ShapeGeometry, type BufferGeometry, type Group } from 'three'
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js'
import { reduceMotion } from '../../anim'
import { LIVE, Static } from '../../Static'
import { Part, SPH, cyl, noRay, rbox, type V3 } from '../../parts'
import { S } from './materials'
import { SEA, ringGeo } from './Sea'
import { archGeo, cliffGeo, trawlerGeo } from './Stacks'

// Le fond du phare : la côte de granit qui sort de la mer derrière la pièce (falaises d'un seul volume, strates peintes, calotte d'herbe),
// l'arche et son aiguille tout au fond à gauche, des voiliers au large et un chalutier qui passe. Les falaises se posent à 8 à 16 du centre :
// trois plans (près, loin, voile) au fondu de plus en plus large, sinon `skyFade` les efface avant qu'on les voie (coins du haut d'un grand écran).

type Plane = 'near' | 'far' | 'veil'
/** [x, z, largeur, hauteur, rotation, graine, forme (a : arche)] */
type Spec = [number, number, number, number, number, number, 'c' | 'a']

const CLIFFS: Spec[] = [
  [-9.8, -1.4, 1.25, 2.9, 0.4, 1, 'c'],
  [-7.4, -7.2, 1.35, 3.1, 1.2, 4, 'c'],
  [-10.8, 3.6, 0.95, 1.7, 0.9, 2, 'c'],
]
/** Le grand fond (grand écran) : des falaises plus hautes à 12 à 16 du centre, de la gauche au fond puis à droite. */
const FAR_CLIFFS: Spec[] = [
  [-14.4, -1.5, 2.0, 3.8, 0.6, 3, 'c'],
  [-11.6, -8.6, 1.9, 4.0, Math.PI / 4, 5, 'a'],
  [-6.0, -12.8, 2.0, 3.6, 2.4, 0, 'c'],
  [0.4, -14.4, 2.2, 3.8, 0.2, 7, 'c'],
  [12.6, -10.2, 2.0, 3.4, 2.8, 4, 'c'],
]
/** Le tout dernier plan, à 18 du centre : un cap à gauche et un à droite, pour les coins du haut d'un grand écran. */
const VEIL_CLIFFS: Spec[] = [
  [-16.8, -1.2, 1.8, 3.2, 0.9, 2, 'c'],
  [0.2, -17.0, 2.0, 3.6, 2.1, 6, 'c'],
]

const CELL = { near: 0.13, far: 0.2, veil: 0.26 }
const VEIL = { near: 0, far: 0.1, veil: 0.3 }

let cache: Record<Plane, BufferGeometry[]> | undefined
const shapes = () => (cache ??= {
  near: CLIFFS.map(([, , w, h, , s, k]) => (k === 'a' ? archGeo : cliffGeo)(s, w, h, CELL.near, VEIL.near)),
  far: FAR_CLIFFS.map(([, , w, h, , s, k]) => (k === 'a' ? archGeo : cliffGeo)(s, w, h, CELL.far, VEIL.far)),
  veil: VEIL_CLIFFS.map(([, , w, h, , s, k]) => (k === 'a' ? archGeo : cliffGeo)(s, w, h, CELL.veil, VEIL.veil)),
})

/** L'écume au pied de toutes les falaises d'un plan, fusionnée en un seul maillage (au lieu d'un par falaise). */
function CliffFoam({ list, plane }: { list: Spec[]; plane: Plane }) {
  const g = useMemo(() => {
    const geos = list.map(([x, z, w, , , s, k], i) => {
      const r = ringGeo(w * (k === 'a' ? 1.7 : 1.1), 0.32 + w * 0.14, s * 2.3 + i)
      return r.translate(x, SEA + 0.02, z)
    })
    return mergeGeometries(geos)!
  }, [list])
  useEffect(() => () => g.dispose(), [g])
  return <mesh geometry={g} material={plane === 'veil' ? S.foamVeil : plane === 'far' ? S.foamFar : S.foam} renderOrder={3} raycast={noRay} />
}

const MATS = { near: 'cliff', far: 'cliffFar', veil: 'cliffVeil' } as const

/** La voile triangulaire, dans le plan (x, y) : bord d'attaque vertical, bord de fuite en biais. */
const sailGeo = (() => {
  const s = new Shape()
  s.moveTo(0, 0); s.lineTo(0, 1); s.quadraticCurveTo(0.48, 0.5, 0.52, 0.04); s.lineTo(0, 0)
  return new ShapeGeometry(s, 8)
})()

/** Un voilier au large : coque, cabine, mât, grand-voile et foc. */
function Sailboat({ p, ry, s = 1 }: { p: V3; ry: number; s?: number }) {
  return (
    <group position={p} rotation-y={ry} scale={s}>
      <Part geo={SPH} m={S.hull} p={[0, 0.1, 0]} scale={[0.62, 0.2, 0.22]} castShadow={false} />
      <Part geo={rbox(0.3, 0.1, 0.16, 0.04)} m={S.white} p={[-0.04, 0.33, 0]} castShadow={false} />
      <Part geo={cyl(0.014, 0.014, 1.5, 6)} m={S.iron} p={[0.06, 0.88, 0]} castShadow={false} />
      <mesh geometry={sailGeo} material={S.sail} position={[0.0, 0.3, 0]} scale={[1.0, 1.35, 1]} />
      <mesh geometry={sailGeo} material={S.sailRed} position={[0.12, 0.33, 0]} scale={[0.7, 0.9, 1]} rotation-y={Math.PI} />
    </group>
  )
}

/**
 * Le chalutier du large : il passe très lentement derrière la pièce, de gauche à droite de l'écran (u en mètres le long de l'écran,
 * recul `D`), tangue sur la houle ; aux bouts de sa course, loin, il se fond dans la brume (le fondu des matériaux du dehors).
 */
const SX = Math.SQRT1_2, TRAWL_D = 8.4
function Trawler() {
  const g = useRef<Group>(null!), t = useRef(0.3), ph = useRef(0)
  const geo = useMemo(() => trawlerGeo(), [])
  useFrame((_, dt) => {
    if (reduceMotion) { g.current.position.set((-2 * 1 - TRAWL_D) * SX, SEA + 0.02, (2 - TRAWL_D) * SX); return }
    const d = Math.min(dt, 0.05)
    t.current = (t.current + d * 0.0075) % 1
    ph.current += d * 0.9
    const u = -9 + t.current * 18
    g.current.position.set((u - TRAWL_D) * SX, SEA + 0.04 + Math.sin(ph.current) * 0.03, (-u - TRAWL_D) * SX)
    // la proue vers la droite de l'écran (+u = direction (1, 0, -1)) : l'axe +x du bateau tourne de -45°
    g.current.rotation.set(Math.sin(ph.current * 0.8) * 0.03, -Math.PI / 4, Math.sin(ph.current * 1.2 + 1) * 0.035)
  })
  return (
    <group ref={g} userData={LIVE}>
      <mesh geometry={geo} material={S.trawler} scale={1.5} raycast={noRay} />
    </group>
  )
}

export function Headlands() {
  const g = shapes()
  return (
    <>
      <Static>
        {(['near', 'far', 'veil'] as Plane[]).map((pl) => {
          const list = { near: CLIFFS, far: FAR_CLIFFS, veil: VEIL_CLIFFS }[pl]
          return list.map(([x, z, , , ry], i) => <Part key={`${pl}${i}`} geo={g[pl][i]} m={S[MATS[pl]]} p={[x, SEA, z]} rotation-y={ry} castShadow={false} />)
        })}
        <Sailboat p={[-7.6, SEA + 0.02, 1.4]} ry={0.5} />
        <Sailboat p={[3.4, SEA + 0.02, -10.4]} ry={2.5} s={0.8} />
        <Sailboat p={[-3.2, SEA + 0.02, -9.8]} ry={0.2} s={0.7} />
      </Static>
      <CliffFoam list={CLIFFS} plane="near" />
      <CliffFoam list={FAR_CLIFFS} plane="far" />
      <CliffFoam list={VEIL_CLIFFS} plane="veil" />
      <Trawler />
    </>
  )
}
