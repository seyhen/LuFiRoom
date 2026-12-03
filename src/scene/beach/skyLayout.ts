import type { V3 } from '../parts'

// Les repères du ciel de la plage : on compose en coordonnées d'écran (`sx` vers la droite, `sy` vers le haut, `dz` vers la caméra),
// `S` les rend en coordonnées du monde. Même caméra que la chambre (sky/layout.ts).
const LOOK: V3 = [0, 1.85, 0]
const RX: V3 = [0.7071, 0, -0.7071]
const UP: V3 = [-0.344, 0.861, -0.344]
const TO: V3 = [0.615, 0.492, 0.615]
export const S = (sx: number, sy: number, dz = 0): V3 => [
  LOOK[0] + RX[0] * sx + UP[0] * sy + TO[0] * dz,
  LOOK[1] + RX[1] * sx + UP[1] * sy + TO[1] * dz,
  LOOK[2] + RX[2] * sx + UP[2] * sy + TO[2] * dz,
]
