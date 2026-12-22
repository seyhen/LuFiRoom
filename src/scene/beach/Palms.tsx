import { Part } from './deco'
import { onGround } from './isle'
import { V, useBeachGeo } from './models'

/** La hauteur du palmier dans son modèle (scripts/blender/beach/palm.py), qui penche vers +x. */
const MODEL_H = 4.3

/**
 * Un palmier : tronc en bagues, noix de coco, palmes épaisses qui battent dans le vent (voir `sway`). Un seul modèle, tourné du côté où l'arbre
 * penche (`lean`, en x et z) et mis à la hauteur `h` ; pas d'ombre portée, pour ne pas assombrir la pièce.
 */
export function Palm({ at, h, lean }: { at: [number, number]; h: number; lean: [number, number] }) {
  return <Part geo={useBeachGeo('palm')} m={V.palm} p={onGround(at[0], at[1], -0.06)} rotation-y={-Math.atan2(lean[1], lean[0])} scale={h / MODEL_H} />
}
