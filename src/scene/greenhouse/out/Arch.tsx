import { TorusGeometry, type BufferGeometry } from 'three'
import { blob, ell, type Blob } from '../../blob'
import { Part, cyl } from '../../parts'
import { BUD } from './forms'
import { GROUND, M } from './mats'

// La treille de roses sur l'allée de devant : trois arcs de fer en demi-cercle reliés par un faîtage, et dessus un rosier grimpant (des touffes
// de feuillage d'une seule peau le long des arcs, des roses rondes roses et crème). Ouverte sur la caméra : on passe dessous. L'allée fait
// 1,8 de large ; les arcs ont 2,1 de portée et 2,3 de haut. Axe de l'allée : z (les arcs sont dans le plan z-y, alignés le long de x).

const SPAN = 1.05, TOP = 2.3 - SPAN // le rayon de l'arc ; le centre du demi-cercle est à TOP
const HOOP = new TorusGeometry(SPAN, 0.028, 6, 22, Math.PI)
let leaves: BufferGeometry | undefined
/** Le rosier : des touffes ovales posées le long des trois arcs et du faîtage, de tailles inégales. Repère de la treille (pied des arcs à y = 0). */
export function archLeaves() {
  if (leaves) return leaves
  const D = 0x3f7a4e, L = 0x62a05a, parts: Blob[] = []
  for (const x of [-0.42, 0, 0.42]) {
    for (let i = 0; i < 9; i++) {
      const a = (i / 8) * Math.PI, side = i < 4 || i > 4
      const r = 0.15 + 0.07 * ((i * 5 + (x > 0 ? 1 : 0)) % 3)
      parts.push(ell([x + 0.04 * ((i * 7) % 3 - 1), TOP + Math.sin(a) * SPAN * 0.98 + 0.02, Math.cos(a) * SPAN], [r * 1.1, r * (side ? 1.15 : 0.9), r * 1.05], { color: i % 2 ? L : D, k: 0.12 }))
    }
  }
  // un peu de feuillage sur les montants et sur le faîtage
  for (const s of [-1, 1]) for (let j = 0; j < 3; j++) parts.push(ell([0.0, 0.3 + j * 0.45, s * SPAN], [0.5, 0.2, 0.15], { color: j % 2 ? L : D, k: 0.1 }))
  parts.push(ell([0, 2.34, 0], [0.58, 0.1, 0.12], { color: L, k: 0.1 }))
  leaves = blob(parts, { h: 0.06, k: 0.12, paint: (p, c) => c.lerp(c.clone().setHex(0xa8d078), Math.min(0.5, Math.max(0, (p.y - 0.4) / 3))), pad: 0.05 })
  return leaves
}
/** À rendre au démontage de la scène. */
export function disposeArch() {
  leaves?.dispose()
  leaves = undefined
}

/** Les roses : [z, y] ; sur l'arc (y déduit de z) ou le long d'un montant (z = ±SPAN). */
const ON_ARC = [0.25, 0.7, 1.1, 1.5, 1.95, 2.4, 2.8].map((a): [number, number] => [Math.cos(a) * SPAN, TOP + Math.sin(a) * SPAN])
const ROSES: [number, number][] = [...ON_ARC, [SPAN, 0.55], [-SPAN, 0.9], [SPAN, 1.2], [-SPAN, 0.35], [0, 2.32]]

/** `at` : le centre du passage au sol, au milieu des trois arcs. */
export function RoseArch({ at }: { at: [number, number, number] }) {
  return (
    <group position={[at[0], GROUND, at[2]]}>
      {[-0.42, 0, 0.42].map((x) => (
        <group key={x} position={[x, 0, 0]} rotation-y={Math.PI / 2}>
          <Part geo={cyl(0.04, 0.045, TOP, 8)} m={M.iron} p={[SPAN, TOP / 2, 0]} castShadow={false} />
          <Part geo={cyl(0.04, 0.045, TOP, 8)} m={M.iron} p={[-SPAN, TOP / 2, 0]} castShadow={false} />
          <Part geo={HOOP} m={M.iron} p={[0, TOP, 0]} castShadow={false} />
        </group>
      ))}
      <Part geo={cyl(0.022, 0.022, 0.96, 6)} m={M.iron} p={[0, 2.3, 0]} rotation-z={Math.PI / 2} castShadow={false} />
      <Part geo={archLeaves()} m={M.crown} castShadow={false} />
      {ROSES.map(([z, y], i) => (
        <Part key={i} geo={BUD} m={i % 3 === 1 ? M.bloomC : M.bloomA} p={[((i * 37) % 7 - 3) * 0.12, y, z]} scale={[0.1, 0.09, 0.1]} castShadow={false} />
      ))}
    </group>
  )
}
