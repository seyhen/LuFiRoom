import { Part } from '../parts'
import { IRON_M, useBaked } from './models'

/** L'escalier en colimaçon : son centre, son rayon, le nombre de marches, la hauteur de chacune et l'angle entre deux. */
export const STAIRS = { x: -2.05, z: 1.35, r: 0.8, n: 14, rise: 0.28, turn: 0.49, y0: 0.28, a0: 0.5 }

/**
 * L'escalier de fonte qui monte vers la lanterne (scripts/blender/lighthouse/staircase.py) : platine boulonnée, fût à bagues de laiton,
 * marches de tôle larmée à nez de laiton usé, consoles, balustres tournés, rampe de chêne en hélice et sa pomme de laiton. Il sort par le
 * haut de la pièce.
 */
export function Staircase() {
  const { geo, m } = useBaked('staircase', IRON_M)
  return <Part geo={geo} m={m} p={[STAIRS.x, 0, STAIRS.z]} />
}
