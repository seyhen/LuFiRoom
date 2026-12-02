import { Part } from '../parts'
import { L } from './materials'

/** Le tapis rond de cordage : son centre au sol, son rayon (voir Reading). */
export const RUG = { x: 0.35, z: 0.25, r: 1.5 }

// Un tapis de cordage cousu en spirale : des anneaux de manille aplatis, de plus en plus larges, en deux tons de chanvre, une couronne
// marine et un filet rouge près du bord. Chaque anneau est un tore écrasé, posé sur le précédent sans le traverser.
const TUBE = 0.046, STEP = 0.082, FLAT = 0.5
const rings = (() => {
  const out: { r: number; m: typeof L.rope }[] = []
  let i = 0
  for (let r = 0.14; r <= RUG.r - TUBE + 0.001; r += STEP, i++) {
    const fromEdge = Math.round((RUG.r - TUBE - r) / STEP)
    const m = fromEdge === 0 || fromEdge === 1 ? L.rugEdge : fromEdge === 4 ? L.red : i % 2 ? L.ropeDark : L.rope
    out.push({ r, m })
  }
  return out
})()

/** Le tapis de cordage en spirale, au milieu de la pièce : rond, bombé, avec une nappe en dessous pour qu'on ne voie pas le sol entre les anneaux. */
export function RopeRug() {
  return (
    <group position={[RUG.x, 0, RUG.z]}>
      <Part m={L.ropeDark} p={[0, 0.012, 0]} rotation-x={-Math.PI / 2} castShadow={false}>
        <circleGeometry args={[RUG.r - TUBE, 56]} />
      </Part>
      {rings.map(({ r, m }, i) => (
        <Part key={i} m={m} p={[0, 0.03, 0]} rotation-x={Math.PI / 2} scale={[1, 1, FLAT]} castShadow={false}>
          <torusGeometry args={[r, TUBE, 8, Math.max(24, Math.round(r * 46))]} />
        </Part>
      ))}
      {/* le point de départ : un petit disque tressé au centre */}
      <Part m={L.rugEdge} p={[0, 0.03, 0]} rotation-x={Math.PI / 2} scale={[1, 1, FLAT]} castShadow={false}>
        <sphereGeometry args={[0.12, 14, 8]} />
      </Part>
    </group>
  )
}
