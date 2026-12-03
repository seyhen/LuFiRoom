import { useMemo } from 'react'
import { ExtrudeGeometry, Shape } from 'three'
import { smooth, seeded } from '../../../math'
import { mood } from '../../anim'
import { GlowPoints } from '../../objects/GlowPoints'
import { TIER, TIER_SNOW } from '../../nature/firs'
import { Batch, Part, SPH, cyl, rbox, type Item, type V3 } from '../../parts'
import { O } from './materials'
import { snowY } from './ground'

/** Le sapin de Noël du dehors : un grand sapin enneigé aux boules rouges, or et canard, un fil de lumières qui s'allume le soir, une étoile, et trois paquets au pied. */
export const XMAS = { x: -6.5, z: 5.6, h: 3.2, w: 1.12, tiers: 5 }
const BAUBLES = [0xc8414f, 0xf4c75a, 0x3f9aa0, 0xfff0d8, 0xc8414f]

const STAR = (() => {
  const s = new Shape()
  for (let i = 0; i < 10; i++) {
    const a = (i / 10) * Math.PI * 2 + Math.PI / 2, r = i % 2 ? 0.075 : 0.17
    if (i) s.lineTo(Math.cos(a) * r, Math.sin(a) * r); else s.moveTo(Math.cos(a) * r, Math.sin(a) * r)
  }
  s.closePath()
  return new ExtrudeGeometry(s, { depth: 0.05, bevelEnabled: true, bevelThickness: 0.03, bevelSize: 0.03, bevelSegments: 3 })
})()

function layout() {
  const { h, w, tiers } = XMAS, r = seeded(12)
  const trunkH = h * 0.12, R = h * 0.36 * w, tierH = (h - trunkH) / (1 + (tiers - 1) * 0.55)
  const leaves: Item[] = [], snow: Item[] = [], balls: Item[] = [], lights: V3[] = []
  for (let i = 0; i < tiers; i++) {
    const k = 1 - (i / tiers) * 0.62, y = trunkH + i * tierH * 0.55, th = tierH * (i === tiers - 1 ? 0.85 : 1), ry = r() * 6.3
    leaves.push({ p: [0, y, 0], s: [R * k, th, R * k], r: [0, ry, 0] })
    snow.push({ p: [0, y + tierH * 0.012, 0], s: [R * k * 0.99, th, R * k * 0.99], r: [0, ry, 0] })
    const n = 10 - i, rr = R * k * 0.93
    for (let j = 0; j < n; j++) {
      const a = (j / n) * Math.PI * 2 + i * 0.7 + (r() - 0.5) * 0.3
      const bp: V3 = [Math.cos(a) * rr, y + th * 0.12, Math.sin(a) * rr]
      balls.push({ p: bp, s: 0.075 + r() * 0.025, c: BAUBLES[(i + j) % BAUBLES.length] })
      // le fil de lumières : une ampoule entre deux boules, un peu plus haut et plus près du tronc
      const b2 = a + Math.PI / n, r2 = rr * 0.86
      lights.push([Math.cos(b2) * r2, y + th * 0.2, Math.sin(b2) * r2])
    }
  }
  return { leaves, snow, balls, lights, top: trunkH + (tiers - 1) * tierH * 0.55 + tierH * 0.85 }
}

export function XmasFir() {
  const L = useMemo(layout, [])
  const g = snowY(XMAS.x, XMAS.z) - 0.05
  const lit = () => Math.min(1, smooth(mood.night) * 0.95 + mood.rain * 0.2 + mood.snow * 0.2)
  const points = useMemo(() => L.lights.map((p): V3 => [XMAS.x + p[0], g + p[1], XMAS.z + p[2]]), [L, g])
  return (
    <>
      <group position={[XMAS.x, g, XMAS.z]}>
        <Batch geo={TIER} m={O.fir} items={L.leaves} />
        <Batch geo={TIER_SNOW} m={O.snowCap} items={L.snow} />
        <Part geo={cyl(0.5, 0.6, 1, 10)} m={O.trunk} p={[0, XMAS.h * 0.06, 0]} scale={[0.24, XMAS.h * 0.15, 0.24]} castShadow={false} />
        <Batch geo={SPH} m={O.bauble} items={L.balls} />
        {/* l'étoile : tournée vers la caméra, ses pointes dans le plan de l'écran */}
        <Part geo={STAR} m={O.starGold} p={[0, L.top + 0.08, 0.0]} rotation-y={Math.PI / 4} scale={1.1} castShadow={false} />
        {/* trois paquets au pied, sous un peu de neige */}
        <group position={[0.95, 0.02, 0.55]} rotation-y={0.5}>
          <Part geo={rbox(0.32, 0.26, 0.32, 0.04)} m={O.runner} p={[0, 0.13, 0]} castShadow={false} />
          <Part geo={rbox(0.05, 0.27, 0.33, 0.015)} m={O.ribbon} p={[0, 0.13, 0]} castShadow={false} />
          <Part geo={rbox(0.33, 0.27, 0.05, 0.015)} m={O.ribbon} p={[0, 0.13, 0]} castShadow={false} />
          <Part geo={rbox(0.26, 0.03, 0.26, 0.012)} m={O.snowCap} p={[0, 0.27, 0]} castShadow={false} />
        </group>
        <group position={[1.3, 0.02, 0.0]} rotation-y={-0.3}>
          <Part geo={rbox(0.26, 0.2, 0.26, 0.04)} m={O.giftGreen} p={[0, 0.1, 0]} castShadow={false} />
          <Part geo={rbox(0.04, 0.21, 0.27, 0.015)} m={O.scarfCream} p={[0, 0.1, 0]} castShadow={false} />
          <Part geo={rbox(0.27, 0.21, 0.04, 0.015)} m={O.scarfCream} p={[0, 0.1, 0]} castShadow={false} />
        </group>
        <group position={[0.7, 0.02, 1.05]} rotation-y={0.9}>
          <Part geo={rbox(0.22, 0.34, 0.22, 0.04)} m={O.scarf} p={[0, 0.17, 0]} castShadow={false} />
          <Part geo={rbox(0.03, 0.35, 0.23, 0.012)} m={O.ribbon} p={[0, 0.17, 0]} castShadow={false} />
          <Part geo={rbox(0.23, 0.35, 0.03, 0.012)} m={O.ribbon} p={[0, 0.17, 0]} castShadow={false} />
        </group>
      </group>
      <GlowPoints points={points} size={0.42} color={0xffd488} level={() => lit() * 0.95} />
      <GlowPoints points={[[XMAS.x, g + L.top + 0.1, XMAS.z]]} size={1.4} color={0xffe29a} level={() => lit() * 0.8} />
    </>
  )
}
