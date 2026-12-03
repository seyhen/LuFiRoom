import { useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { Color, DoubleSide, MeshStandardMaterial, Shape, ShapeGeometry, type Group } from 'three'
import { blob, box, cone, ell } from '../blob'
import { reduceMotion } from '../anim'
import { far } from '../materials'
import { skyFade } from '../outdoor'
import { LIVE, Static } from '../Static'
import { SPH, cyl, noRay } from '../parts'
import { Part } from './deco'
import { C, WATER } from './isle'

// Des voiliers au large : coque d'une seule peau (liseré corail, dessous marine), pont crème, mât, grand-voile bombée et foc, petit
// fanion. Ils se balancent à peine et dérivent de quelques mètres, la phase s'additionne image après image.

const F = { c: [C.x, C.z] as [number, number], r0: 11, r1: 20 }
const M = {
  hull: skyFade(far(0xffffff, { vertexColors: true, roughness: 0.55 }), F),
  sail: skyFade(new MeshStandardMaterial({ color: 0xfbf3e8, roughness: 0.8, side: DoubleSide }), F),
  sailB: skyFade(new MeshStandardMaterial({ color: 0xf4b7a6, roughness: 0.8, side: DoubleSide }), F),
  wood: skyFade(far(0x9c7a58, { roughness: 0.8 }), F),
  flag: skyFade(far(0xe2564a, { roughness: 0.7, side: DoubleSide }), F),
}

const NAVY = new Color(0x3d5a7c), WHITE = new Color(0xfbf6ee), CORAL = new Color(0xe9806c), DECK = new Color(0xe9d3ae)
let hullGeo: ReturnType<typeof blob> | undefined
const hull = () => (hullGeo ??= blob([
  box([0, 0.12, 0], [0.56, 0.1, 0.19], 0.08, { k: 0.06 }),
  cone([0.4, 0.14, 0], [0.88, 0.2, 0], 0.11, 0.025, { k: 0.08 }),
  ell([-0.5, 0.12, 0], [0.12, 0.1, 0.17], { k: 0.06 }),
  ell([-0.08, 0.31, 0], [0.22, 0.07, 0.11], { k: 0.04 }),
], { h: 0.022, k: 0.06, paint: (p, c) => c.copy(p.y > 0.25 ? DECK : p.y > 0.2 ? CORAL : p.y > 0.06 ? WHITE : NAVY) }))

/** Une voile : un triangle au bord bombé (x le long de la bôme, y le long du mât). */
const sail = (w: number, h: number, belly: number, front: boolean) => {
  const s = new Shape()
  s.moveTo(0, 0)
  if (front) { s.quadraticCurveTo(w * 0.5 + belly, h * 0.45, w * 0.04, h); s.quadraticCurveTo(w * 0.05, h * 0.5, 0, 0) }
  else { s.lineTo(-w, 0.01); s.quadraticCurveTo(-w * 0.62 - belly, h * 0.5, 0, h); s.closePath() }
  return new ShapeGeometry(s, 6)
}
const MAIN = sail(0.62, 1.3, 0.1, false), JIB = sail(0.5, 1.0, 0.06, true), FLAG = (() => { const s = new Shape(); s.moveTo(0, 0); s.lineTo(0.14, 0.035); s.lineTo(0, 0.07); return new ShapeGeometry(s) })()

function Boat({ at, ry, s, phase, travel, tone }: { at: [number, number]; ry: number; s: number; phase: number; travel: number; tone: 'cream' | 'coral' }) {
  const g = useRef<Group>(null!), t = useRef(phase)
  useFrame((_, dt) => {
    if (reduceMotion) return
    t.current += Math.min(dt, 0.05)
    const k = t.current
    g.current.position.set(Math.sin(k * 0.05) * travel, Math.sin(k * 0.9) * 0.012, 0)
    g.current.rotation.set(Math.sin(k * 0.7) * 0.02, 0, Math.sin(k * 0.55 + 1) * 0.035)
  })
  const geo = useMemo(hull, [])
  return (
    <group position={[at[0], WATER - 0.02, at[1]]} rotation-y={ry} scale={s}>
      <group ref={g} userData={LIVE}>
        <Static>
          <Part geo={geo} m={M.hull} castShadow={false} raycast={noRay} />
          <Part geo={cyl(0.014, 0.018, 1.45, 6)} m={M.wood} p={[0.02, 0.8, 0]} castShadow={false} raycast={noRay} />
          <Part geo={MAIN} m={tone === 'coral' ? M.sailB : M.sail} p={[0.0, 0.3, 0.012]} castShadow={false} raycast={noRay} />
          <Part geo={JIB} m={M.sail} p={[0.04, 0.3, -0.012]} scale={[1, 0.98, 1]} castShadow={false} raycast={noRay} />
          <Part geo={FLAG} m={M.flag} p={[0.02, 1.5, 0]} castShadow={false} raycast={noRay} />
          <Part geo={SPH} m={M.wood} p={[0.02, 1.54, 0]} scale={0.02} castShadow={false} raycast={noRay} />
          <Part geo={cyl(0.01, 0.01, 0.62, 5)} m={M.wood} p={[-0.3, 0.32, 0]} rotation-z={Math.PI / 2} castShadow={false} raycast={noRay} />
        </Static>
      </group>
    </group>
  )
}

export function Sailboats() {
  return (
    <>
      <Boat at={[-8.4, -10.0]} ry={0.35} s={1.1} phase={0} travel={0.9} tone="cream" />
      <Boat at={[3.2, -12.4]} ry={1.1} s={0.85} phase={40} travel={0.7} tone="coral" />
      <Boat at={[-15.2, 6.4]} ry={2.6} s={0.7} phase={80} travel={0.5} tone="cream" />
    </>
  )
}
