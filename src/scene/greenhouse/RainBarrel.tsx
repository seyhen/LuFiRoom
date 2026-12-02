import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { MeshBasicMaterial, DoubleSide, type Group, type Mesh } from 'three'
import { useMemo } from 'react'
import { TAU } from '../../math'
import { isActive, useStore } from '../../state/store'
import { reduceMotion, useSquash } from '../anim'
import { Part, SPH_LO, cyl, orient, type V3 } from '../parts'
const SPH_RIVET = SPH_LO
import { LIVE, Static } from '../Static'
import { turn } from './soft'
import { G } from './materials'

const BH = 0.9, WATER = 0.76
// Le tonneau est un vrai fût : les douves bombent (0,38 au pied, 0,47 au ventre, 0,41 au bord), elles sont creusées de rainures
// verticales, et le bord se roule vers l'intérieur. `rAt(y)` : le rayon extérieur à la hauteur y.
const rAt = (y: number) => 0.385 + 0.085 * Math.pow(Math.sin(Math.PI * Math.min(1, Math.max(0, (y + 0.06) / (BH + 0.12)))), 0.9) * (1 + 0.02 * y)
const BARREL = (() => {
  const pts: [number, number][] = [[0.001, 0], [rAt(0) - 0.03, 0], [rAt(0) - 0.01, 0.012]]
  for (let i = 1; i <= 16; i++) { const y = (i / 16) * BH; pts.push([rAt(y), y]) }
  // le bord : il s'arrondit et plonge vers l'intérieur, jusqu'à sous la surface de l'eau
  pts.push([rAt(BH) - 0.004, BH + 0.01], [rAt(BH) - 0.02, BH + 0.012], [rAt(BH) - 0.03, BH - 0.01])
  for (let i = 1; i <= 5; i++) { const y = BH - 0.01 - (i / 5) * 0.2; pts.push([rAt(y) - 0.03, y]) }
  const g = turn(pts, 80)
  // des rainures entre les douves : vingt douves, un sillon étroit à chaque jonction
  const pos = g.attributes.position
  for (let i = 0; i < pos.count; i++) {
    const x = pos.getX(i), z = pos.getZ(i), r = Math.hypot(x, z), a = Math.atan2(z, x)
    if (r < 0.2) continue
    const groove = Math.pow(Math.abs(Math.cos((a * 20) / 2)), 14)
    const k = 1 - groove * 0.012
    pos.setXYZ(i, x * k, pos.getY(i), z * k)
  }
  g.computeVertexNormals()
  return g
})()
// le bol de la louche : une demi-sphère creuse tournée
const LADLE = turn([[0.001, 0], [0.025, 0.004], [0.04, 0.025], [0.044, 0.05], [0.04, 0.048], [0.034, 0.028], [0.02, 0.012], [0.001, 0.008]], 18)
const hoop = (y: number, h = 0.03) => turn([[rAt(y) - 0.005, y - h], [rAt(y) + 0.012, y - h], [rAt(y) + 0.018, y - h * 0.5], [rAt(y) + 0.018, y + h * 0.5], [rAt(y) + 0.012, y + h], [rAt(y) - 0.005, y + h]], 48)
const HOOPS = [0.07, 0.2, 0.7, 0.83].map((y, i) => hoop(y, i % 3 === 0 ? 0.034 : 0.026))

/**
 * Le tonneau d'eau de pluie, objet « gouttière » : un tonneau de chêne cerclé de fer, plein d'eau jusqu'au bord ; au-dessus, la
 * gouttière qui descend du chéneau le long du poteau, son coude et sa goulotte d'où tombe un filet. Quand le son joue, le filet est
 * plein, des ronds s'élargissent sur l'eau ; sinon il goutte à peine. Une louche de cuivre est accrochée au bord.
 * `position` est le pied du tonneau, collé au poteau d'angle.
 */
export function RainBarrel({ position }: { position: V3 }) {
  const g = useRef<Group>(null!), stream = useRef<Mesh>(null!), rings = [useRef<Mesh>(null!), useRef<Mesh>(null!)], t = useRef(0)
  const mats = useMemo(() => [0, 1].map(() => new MeshBasicMaterial({ color: 0xeafaff, transparent: true, opacity: 0, depthWrite: false, side: DoubleSide })), [])
  useSquash('barrel', g)
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), on = isActive(useStore.getState(), 'barrel')
    if (!reduceMotion) t.current += dt * (on ? 1 : 0.35)
    const k = on ? 1 : 0.3
    stream.current.scale.set(k, 1, k)
    const sm = stream.current.material as MeshBasicMaterial
    sm.opacity = on ? 0.75 : 0.35
    rings.forEach((r, i) => {
      const f = (t.current * 0.9 + i * 0.5) % 1
      r.current.scale.setScalar(0.04 + f * 0.3)
      mats[i].opacity = (1 - f) * (on ? 0.6 : 0.25)
    })
  })
  return (
    <group ref={g} userData={{ id: 'barrel' }} position={position}>
      <Static>
        <Part geo={BARREL} m={G.wood} />
        {/* l'eau, un peu sous le bord */}
        <Part geo={cyl(rAt(WATER) - 0.035, rAt(WATER) - 0.035, 0.012, 32)} m={G.barrelWater} p={[0, WATER, 0]} castShadow={false} />
        {/* les cerceaux de fer, rivetés : deux larges, aux deux bouts, deux fins au ventre */}
        {HOOPS.map((g, i) => <Part key={i} geo={g} m={G.ironDark} castShadow={false} />)}
        {HOOPS.slice(0, 1).concat(HOOPS.slice(3)).flatMap((_, k) => [0, 1, 2, 3, 4, 5, 6, 7].map((n) => {
          const y = k ? 0.83 : 0.07, a = (n / 8) * TAU + k * 0.2
          return <Part key={`${k}${n}`} geo={SPH_RIVET} m={G.brass} scale={0.009} p={[Math.cos(a) * (rAt(y) + 0.019), y, Math.sin(a) * (rAt(y) + 0.019)]} castShadow={false} />
        }))}
        {/* la louche de cuivre accrochée au bord : manche, bol */}
        <group position={[0.34, BH - 0.01, 0.3]} rotation-y={0.7}>
          <Part geo={cyl(0.008, 0.008, 0.4, 6)} m={G.horn} p={[0, 0.0, 0]} rotation-z={Math.PI / 2 - 0.5} castShadow={false} />
          <Part geo={LADLE} m={G.horn} p={[-0.16, 0.12, 0]} castShadow={false} />
        </group>
        {/* la gouttière : descente verticale le long du poteau, coude, goulotte au-dessus du tonneau */}
        <Part geo={cyl(0.035, 0.035, 2.4, 10)} m={G.ironDark} p={[-0.38, 2.6, -0.42]} castShadow={false} />
        <Part geo={cyl(0.045, 0.045, 0.05, 10)} m={G.brass} p={[-0.38, 1.4, -0.42]} castShadow={false} />
        <Part geo={cyl(0.045, 0.045, 0.05, 10)} m={G.brass} p={[-0.38, 2.6, -0.42]} castShadow={false} />
        <Part geo={cyl(0.035, 0.035, 0.52, 10)} m={G.ironDark} p={[-0.2, 1.35, -0.22]} rotation={orient([0.36, -0.1, 0.4])} castShadow={false} />
        <Part geo={cyl(0.03, 0.03, 0.06, 10)} m={G.ironDark} p={[-0.02, 1.3, -0.02]} castShadow={false} />
        <Part geo={cyl(0.026, 0.045, 0.1, 10)} m={G.brass} p={[-0.02, 1.26, -0.02]} castShadow={false} />
      </Static>
      {/* le filet : un fin cylindre d'eau, de la goulotte à la surface */}
      <mesh ref={stream} material={G.stream} position={[-0.02, (1.22 + WATER) / 2, -0.02]} userData={LIVE} raycast={() => {}}>
        <cylinderGeometry args={[0.013, 0.01, 1.22 - WATER, 8]} />
      </mesh>
      {rings.map((r, i) => (
        <mesh key={i} ref={r} material={mats[i]} position={[-0.02, WATER + 0.01, -0.02]} rotation-x={-Math.PI / 2} userData={LIVE} raycast={() => {}}>
          <ringGeometry args={[0.9, 1, 28]} />
        </mesh>
      ))}
    </group>
  )
}
