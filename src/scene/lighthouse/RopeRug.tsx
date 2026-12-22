import { Part } from '../parts'
import { useBaked } from './models'

/** Le tapis rond de cordage : son centre au sol, son rayon (voir Reading). */
export const RUG = { x: 0.35, z: 0.25, r: 1.5 }

/**
 * Le tapis de cordage cousu en spirale, au milieu de la pièce (scripts/blender/lighthouse/roperug.py) : des tours bombés en deux tons de
 * chanvre, une couronne marine et un filet rouge près du bord, des points de couture, le bout de la corde en épissure.
 */
export function RopeRug() {
  const { geo, m } = useBaked('roperug', { roughness: 0.85, clearcoat: 0.05 })
  return <Part geo={geo} m={m} p={[RUG.x, 0, RUG.z]} castShadow={false} />
}
