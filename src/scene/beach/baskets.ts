import { Color } from 'three'
import { blob, cone, ell } from './../blob'
import { gummy, skin } from '../materials'
import { turned } from './soft'

/** Un panier de rotin tressé qui se rebiffe en haut (rayon de la bouche ~0,27) : fond plat, ventre rond, col, bord roulé. */
export const BASKET_TALL = turned([[0.001, 0], [0.19, 0], [0.22, 0.02], [0.27, 0.09], [0.295, 0.2], [0.29, 0.3], [0.268, 0.38], [0.262, 0.405], [0.285, 0.425], [0.292, 0.45], [0.27, 0.465], [0.255, 0.45], [0.255, 0.41], [0.001, 0.41]], 30)
/** Le même, plus bas et plus large : le panier à plaid. */
export const BASKET_LOW = turned([[0.001, 0], [0.17, 0], [0.2, 0.02], [0.245, 0.09], [0.265, 0.19], [0.255, 0.29], [0.25, 0.315], [0.27, 0.335], [0.275, 0.36], [0.255, 0.372], [0.24, 0.355], [0.001, 0.3]], 28)
/** Le bas d'un panier de plante : la terre, un peu bombée. */
export const soilMat = gummy(0x5b4636, { roughness: 0.95, clearcoat: 0 })
export const pebbleMat = skin({ roughness: 0.5, clearcoat: 0.3, sheen: 0 })

// Un plaid roulé, serré par deux bandes (corail), et une serviette rayée turquoise et beurre.
const sc = new Color()
export const PLAID_ROLL = blob(
  [cone([-0.21, 0, 0], [0.21, 0, 0], 0.085, 0.085, { color: 0xf2b8a0 }), ell([-0.215, 0, 0], [0.03, 0.082, 0.082], { color: 0xe8a088, k: 0.03 }), ell([0.215, 0, 0], [0.03, 0.082, 0.082], { color: 0xe8a088, k: 0.03 })],
  { h: 0.018, k: 0.04, paint: (p, c) => (Math.abs(Math.abs(p.x) - 0.13) < 0.016 ? c.copy(sc.set(0xf08a76)) : c.lerp(sc.set(0xdc9a84), Math.max(0, Math.sin(p.y * 70 + p.z * 20)) * 0.25)) },
)
export const TOWEL_ROLL = blob(
  [cone([-0.19, 0, 0], [0.19, 0, 0], 0.07, 0.07, { color: 0x3fb8b0 })],
  { h: 0.016, k: 0.04, paint: (p, c) => c.copy(sc.set(Math.floor((p.x + 1) / 0.05) % 2 ? 0xf6d071 : 0x3fb8b0)) },
)
