import { Thing } from './Yard'

/** L'abri à bois : son centre, sa face ouverte vers +x (la caméra la voit de côté). */
export const SHED = { x: 5.75, z: -1.75 }

/**
 * L'abri à bois, à droite de la cabane (scripts/blender/cabin/yard.py, `woodshed`) : poteaux de rondins, toit de planches sous un gros édredon de
 * neige et ses glaçons, réserve de bûches au bout coupé, et devant, le billot avec la hache plantée et des bûches fendues.
 */
export function Woodshed() {
  return <Thing name="woodshed" x={SHED.x} z={SHED.z} />
}
