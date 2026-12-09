import { useEffect, useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { Float32BufferAttribute, LatheGeometry, SphereGeometry, Vector2, type Group } from 'three'
import { smooth } from '../../../math'
import { mood, reduceMotion } from '../../anim'
import { far } from '../../materials'
import { Part, cyl, rbox, type V3 } from '../../parts'
import { skyFade } from '../../outdoor'

// Les repères de Paris, loin derrière les toits : la basilique du
// Sacré-Cœur sur sa butte (dômes blancs, campanile) et le ballon captif qui monte et descend au bout de son câble. Tout est lointain :
// teintes pâles, fondu large (comme `FarBlock`), formes simples mais reconnaissables à la silhouette.

const F = { c: [0, 0] as [number, number], r0: 11, r1: 22 }
const L = {
  stone: skyFade(far(0xeee6d4, { roughness: 0.8 }), F),
  dome: skyFade(far(0xe6e2d8, { roughness: 0.6 }), F),
  hill: skyFade(far(0xa5a98f, { roughness: 0.95 }), F),
  roofs: skyFade(far(0xc9b9a6, { roughness: 0.9 }), F),
  rope: skyFade(far(0x6a5a56, { roughness: 0.8 }), F),
  basket: skyFade(far(0xb98a5e, { roughness: 0.8 }), F),
  skin: skyFade(far(0xffffff, { roughness: 0.55, vertexColors: true }), F),
  lamp: skyFade(far(0xffe2a8, { roughness: 0.3, emissive: 0xffbe6a, emissiveIntensity: 0.1 }), F),
}

/** Le soir, les fenêtres de la basilique s'allument. */
export function Evening() {
  useFrame(() => {
    const n = smooth(mood.night)
    L.lamp.emissiveIntensity = 0.1 + n * 1.4
  })
  return null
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
      <Part geo={hill} m={L.hill} scale={[2.3, 1.0, 1.6]} castShadow={false} />
      <group position={[0, 0.92, 0]}>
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
