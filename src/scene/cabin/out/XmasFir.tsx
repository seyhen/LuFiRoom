import { useMemo } from 'react'
import { ExtrudeGeometry, Shape, SphereGeometry } from 'three'
import { smooth } from '../../../math'
import { mood } from '../../anim'
import { GlowPoints } from '../../objects/GlowPoints'
import { Static } from '../../Static'
import { Batch, Part, type Item, type V3 } from '../../parts'
import { skirtAt } from '../ChristmasTree'
import { useVC } from '../models'
import { O } from './materials'
import { snowY } from './ground'

/** Le sapin de Noël du dehors : le grand sapin enneigé de la forêt, ses boules rouges, or et canard, un fil de lumières qui s'allume le soir, une étoile, et les paquets au pied. */
const XMAS = { x: -6.5, z: 5.6, h: 3.3, w: 1.16 }
const BAUBLES = [0xc8414f, 0xf4c75a, 0x3f9aa0, 0xfff0d8, 0xd9687d]
const BALL = new SphereGeometry(1, 14, 10)

const STAR = (() => {
  const s = new Shape()
  for (let i = 0; i < 10; i++) {
    const a = (i / 10) * Math.PI * 2 + Math.PI / 2, r = i % 2 ? 0.085 : 0.18
    if (i) s.lineTo(Math.cos(a) * r, Math.sin(a) * r); else s.moveTo(Math.cos(a) * r, Math.sin(a) * r)
  }
  s.closePath()
  return new ExtrudeGeometry(s, { depth: 0.05, bevelEnabled: true, bevelThickness: 0.035, bevelSize: 0.035, bevelSegments: 3 })
})()

/** Boules et lumières, posées sur les festons du modèle `fir_a` : mêmes jupes que scripts/blender/cabin/firs.py (quatre étages, neuf festons, sept en haut). */
function layout() {
  const { h: H, w } = XMAS, balls: Item[] = [], lights: V3[] = []
  for (let i = 0; i < 4; i++) {
    const t = i / 3, y0 = 0.12, y1 = 0.985 - 0.31 * 1.16, L = t > 0.7 ? 7 : 9
    const tier: [number, number, number] = [y0 + (y1 - y0) * t, 0.36 * (1 - t * 0.52), 0.31 * (1 + 0.16 * t)]
    for (let j = 0; j < L; j++) {
      const a = ((j + 0.5) / L) * Math.PI * 2, [bx, by, bz] = skirtAt(tier, L, i * 1.1, a, 1, 0.004)
      balls.push({ p: [bx * H * w, by * H - 0.1, bz * H * w], s: 0.085 + ((j * 7 + i * 3) % 3) * 0.012, c: BAUBLES[(i + j) % BAUBLES.length] })
      const [lx, ly, lz] = skirtAt(tier, L, i * 1.1, (j / L) * Math.PI * 2, 0.8, 0.02)
      lights.push([lx * H * w, ly * H, lz * H * w])
    }
  }
  return { balls, lights, top: H }
}

export function XmasFir() {
  const L = useMemo(layout, [])
  const g = snowY(XMAS.x, XMAS.z) - 0.05
  const lit = () => Math.min(1, smooth(mood.night) * 0.95 + mood.rain * 0.2 + mood.snow * 0.2)
  const points = useMemo(() => L.lights.map((p): V3 => [XMAS.x + p[0], g + p[1], XMAS.z + p[2]]), [L, g])
  const fir = useVC('fir_a'), gifts = useVC('xmas_gifts')
  return (
    <>
      <group position={[XMAS.x, g, XMAS.z]}>
        <Static>
          <Part geo={fir} m={O.vc} scale={[XMAS.h * XMAS.w, XMAS.h, XMAS.h * XMAS.w]} castShadow={false} />
          <Part geo={gifts} m={O.vc} castShadow={false} />
        </Static>
        <Batch geo={BALL} m={O.bauble} items={L.balls} />
        {/* l'étoile : tournée vers la caméra, ses pointes dans le plan de l'écran */}
        <Part geo={STAR} m={O.starGold} p={[0, L.top + 0.1, 0.0]} rotation-y={Math.PI / 4} scale={1.1} castShadow={false} />
      </group>
      <GlowPoints points={points} size={0.42} color={0xffd488} level={() => lit() * 0.95} />
      <GlowPoints points={[[XMAS.x + 0.35, g + L.top + 0.1, XMAS.z + 0.35]]} size={1.4} color={0xffe29a} level={() => lit() * 0.8} />
    </>
  )
}
