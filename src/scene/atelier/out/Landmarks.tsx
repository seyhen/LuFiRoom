import { useEffect, useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { BoxGeometry, BufferGeometry, CatmullRomCurve3, ConeGeometry, Float32BufferAttribute, LatheGeometry, SphereGeometry, TorusGeometry, TubeGeometry, Vector2, Vector3, type Group } from 'three'
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js'
import { smooth } from '../../../math'
import { mood, reduceMotion } from '../../anim'
import { far } from '../../materials'
import { Part, cyl, noRay, rbox, type V3 } from '../../parts'
import { skyFade } from '../../outdoor'

// Les repères de Paris, loin derrière les toits : la tour Eiffel (fer en treillis, qui s'allume d'ambre le soir), la basilique du
// Sacré-Cœur sur sa butte (dômes blancs, campanile) et le ballon captif qui monte et descend au bout de son câble. Tout est lointain :
// teintes pâles, fondu large (comme `FarBlock`), formes simples mais reconnaissables à la silhouette.

const F = { c: [0, 0] as [number, number], r0: 11, r1: 22 }
const L = {
  iron: skyFade(far(0x8a94a8, { roughness: 0.55, emissive: 0xffa84a, emissiveIntensity: 0 }), F),
  stone: skyFade(far(0xeee6d4, { roughness: 0.8 }), F),
  dome: skyFade(far(0xe6e2d8, { roughness: 0.6 }), F),
  hill: skyFade(far(0xc4bcb4, { roughness: 0.95 }), F),
  roofs: skyFade(far(0xc9b9a6, { roughness: 0.9 }), F),
  rope: skyFade(far(0x6a5a56, { roughness: 0.8 }), F),
  basket: skyFade(far(0xb98a5e, { roughness: 0.8 }), F),
  skin: skyFade(far(0xffffff, { roughness: 0.55, vertexColors: true }), F),
  lamp: skyFade(far(0xffe2a8, { roughness: 0.3, emissive: 0xffbe6a, emissiveIntensity: 0.1 }), F),
}

/** Le soir, le fer de la tour s'allume d'ambre (les ampoules du scintillement) et les fenêtres de la basilique aussi. */
export function Evening() {
  useFrame(() => {
    const n = smooth(mood.night)
    L.iron.emissiveIntensity = n * 0.75
    L.lamp.emissiveIntensity = 0.1 + n * 1.4
  })
  return null
}

/** La largeur d'une jambe de la tour à la hauteur y (0 à 1) : un profil en exponentielle, large au pied, fin au sommet. */
const half = (y: number) => 0.5 * Math.pow(1 - y, 2.7) + 0.012

/** La tour Eiffel d'une hauteur de 1 : quatre jambes courbes, arcs du premier étage, trois plates-formes, croisillons, fût, flèche. */
function eiffelGeo() {
  const parts: BufferGeometry[] = []
  const add = (g: BufferGeometry) => parts.push(g.index ? g.toNonIndexed() : g)
  const tube = (pts: V3[], r: number, seg = 14) => add(new TubeGeometry(new CatmullRomCurve3(pts.map((p) => new Vector3(...p))), seg, r, 4, false))
  const corners: [number, number][] = [[1, 1], [1, -1], [-1, -1], [-1, 1]]
  const levels = [0, 0.1, 0.2, 0.3, 0.42, 0.56, 0.7, 0.82]
  // les quatre jambes
  for (const [sx, sz] of corners) tube(levels.map((y): V3 => [sx * half(y), y, sz * half(y)]), 0.02, 24)
  // les croisillons : deux diagonales par face et par tronçon, jusqu'à la deuxième plate-forme
  for (let i = 0; i < 5; i++) {
    const y0 = levels[i], y1 = levels[i + 1], w0 = half(y0), w1 = half(y1)
    for (const [ax, az, bx, bz] of [[1, 1, 1, -1], [1, -1, -1, -1], [-1, -1, -1, 1], [-1, 1, 1, 1]] as const) {
      tube([[ax * w0, y0, az * w0], [bx * w1, y1, bz * w1]], 0.0065, 2)
      tube([[bx * w0, y0, bz * w0], [ax * w1, y1, az * w1]], 0.0065, 2)
    }
  }
  // l'arc du premier étage, sur chaque face : un demi-tore aplati entre deux jambes, tout en bas
  for (let f = 0; f < 4; f++) {
    const t = new TorusGeometry(0.4, 0.012, 4, 20, Math.PI)
    t.scale(1, 0.28, 1); t.translate(0, 0.02, 0.455); t.rotateY((f * Math.PI) / 2)
    add(t)
  }
  // les plates-formes et leurs garde-corps
  for (const [y, k] of [[0.3, 1], [0.56, 0.78], [0.82, 0.55]] as const) {
    const w = half(y) * 2 + 0.05 * k
    add(new BoxGeometry(w, 0.018, w).translate(0, y, 0))
    add(new BoxGeometry(w - 0.01, 0.022, w - 0.01).translate(0, y + 0.02, 0))
  }
  // le fût et la flèche
  tube([[0, 0.82, 0], [0, 0.92, 0], [0, 0.98, 0]], 0.012, 4)
  add(new ConeGeometry(0.014, 0.12, 5).translate(0, 1.0, 0))
  const g = mergeGeometries(parts, false)!
  parts.forEach((p) => p.dispose())
  return g
}

/** La tour Eiffel : `h` mètres de haut, posée en `p`. */
export function Eiffel({ p, h = 4 }: { p: V3; h?: number }) {
  const geo = useMemo(eiffelGeo, [])
  useEffect(() => () => geo.dispose(), [geo])
  return <mesh geometry={geo} material={L.iron} position={p} scale={h} raycast={noRay} />
}

/** Une coupole romano-byzantine : la forme tournée d'un dôme un peu pointu, sur son tambour. */
const dome = (r: number, hh: number) => new LatheGeometry([[0.001, 0], [r, 0], [r * 1.0, hh * 0.18], [r * 0.9, hh * 0.46], [r * 0.64, hh * 0.74], [r * 0.3, hh * 0.92], [r * 0.08, hh * 0.99], [0.001, hh]].map(([x, y]) => new Vector2(x, y)), 18)

/** La butte de Montmartre et la basilique : nef, deux petites coupoles, grand dôme sur son tambour à colonnes, campanile. `p` est le pied de la butte. */
export function SacreCoeur({ p, s = 1 }: { p: V3; s?: number }) {
  const big = useMemo(() => dome(0.42, 0.95), []), small = useMemo(() => dome(0.2, 0.46), [])
  const hill = useMemo(() => new SphereGeometry(1, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2), [])
  useEffect(() => () => { big.dispose(); small.dispose(); hill.dispose() }, [big, small, hill])
  return (
    <group position={p} scale={s}>
      {/* la butte, et les toits de son village tout autour */}
      <Part geo={hill} m={L.hill} scale={[2.3, 0.5, 1.6]} castShadow={false} />
      <group position={[0, 0.42, 0]}>
        <Part geo={rbox(1.9, 0.32, 0.8, 0.04)} m={L.stone} p={[0, 0.16, 0]} castShadow={false} />
        {/* le porche à trois arcs */}
        {[-0.5, 0, 0.5].map((x) => <Part key={x} geo={rbox(0.26, 0.2, 0.04, 0.02)} m={L.roofs} p={[x, 0.14, 0.41]} castShadow={false} />)}
        {/* le grand dôme sur son tambour */}
        <Part geo={cyl(0.46, 0.5, 0.42, 20)} m={L.stone} p={[0, 0.52, 0]} castShadow={false} />
        {Array.from({ length: 12 }, (_, i) => <Part key={i} geo={cyl(0.025, 0.025, 0.3, 6)} m={L.dome} p={[Math.cos((i / 12) * 6.283) * 0.47, 0.52, Math.sin((i / 12) * 6.283) * 0.47]} castShadow={false} />)}
        <Part geo={big} m={L.dome} p={[0, 0.73, 0]} castShadow={false} />
        <Part geo={cyl(0.07, 0.09, 0.2, 10)} m={L.stone} p={[0, 1.76, 0]} castShadow={false} />
        <Part geo={small} m={L.dome} p={[0, 1.86, 0]} scale={[0.33, 0.45, 0.33]} castShadow={false} />
        {/* les deux coupoles de la façade */}
        {[-0.72, 0.72].map((x) => (
          <group key={x} position={[x, 0.32, 0.05]}>
            <Part geo={cyl(0.2, 0.22, 0.22, 14)} m={L.stone} p={[0, 0.11, 0]} castShadow={false} />
            <Part geo={small} m={L.dome} p={[0, 0.22, 0]} castShadow={false} />
          </group>
        ))}
        {/* le campanile carré, derrière */}
        <Part geo={rbox(0.26, 0.9, 0.26, 0.03)} m={L.stone} p={[-0.8, 0.45, -0.38]} castShadow={false} />
        <Part geo={rbox(0.12, 0.18, 0.03, 0.01)} m={L.lamp} p={[-0.8, 0.7, -0.24]} castShadow={false} />
        <Part geo={small} m={L.dome} p={[-0.8, 0.9, -0.38]} scale={[0.6, 0.55, 0.6]} castShadow={false} />
      </group>
    </group>
  )
}

/** Le ballon captif : une enveloppe rayée de bandes, une nacelle, quatre cordes ; il monte et descend au bout de son câble et pivote doucement. */
export function Balloon({ p, s = 1 }: { p: V3; s?: number }) {
  const g = useRef<Group>(null!), t = useRef(0)
  const skin = useMemo(() => {
    const prof = [[0.001, 0], [0.18, 0.02], [0.4, 0.12], [0.58, 0.36], [0.64, 0.62], [0.58, 0.88], [0.4, 1.1], [0.18, 1.24], [0.001, 1.3]].map(([x, y]) => new Vector2(x, y))
    const geo = new LatheGeometry(prof, 16)
    const col: number[] = [], pos = geo.attributes.position, A = [0.82, 0.3, 0.3], B = [0.93, 0.89, 0.78]
    for (let i = 0; i < pos.count; i++) {
      const seg = Math.floor(((Math.atan2(pos.getZ(i), pos.getX(i)) + Math.PI) / (Math.PI * 2)) * 16 + 0.5) % 16, c = seg % 2 ? A : B
      col.push(c[0], c[1], c[2])
    }
    geo.setAttribute('color', new Float32BufferAttribute(col, 3))
    return geo
  }, [])
  useEffect(() => () => skin.dispose(), [skin])
  useFrame((_, dt) => {
    if (!reduceMotion) t.current += Math.min(dt, 0.05) * 0.5
    g.current.position.y = p[1] + Math.sin(t.current) * 0.22
    g.current.rotation.y += reduceMotion ? 0 : Math.min(dt, 0.05) * 0.08
  })
  return (
    <group ref={g} position={p} scale={s}>
      <Part geo={skin} m={L.skin} p={[0, 0.6, 0]} castShadow={false} />
      <Part geo={cyl(0.24, 0.22, 0.12, 12)} m={L.roofs} p={[0, 0.58, 0]} castShadow={false} />
      <Part geo={rbox(0.26, 0.16, 0.26, 0.03)} m={L.basket} p={[0, 0.34, 0]} castShadow={false} />
      {[[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([x, z], i) => <Part key={i} geo={cyl(0.004, 0.004, 0.32, 4)} m={L.rope} p={[x * 0.1, 0.5, z * 0.1]} rotation={[z * 0.13, 0, -x * 0.13]} castShadow={false} />)}
      <Part geo={cyl(0.004, 0.004, 3, 4)} m={L.rope} p={[0, -1.2, 0]} castShadow={false} />
    </group>
  )
}
