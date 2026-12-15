import { Part } from '../parts'
import { IRON_M, useBaked } from './models'

// Une ancre à jas appuyée à plat contre le mur de gauche (scripts/blender/lighthouse/anchor.py) : des bras en croissant épais qui se relèvent
// en pattes à larges flukes, le fût effilé, le jas de bois ferré aux boules de fer, l'organeau en haut, trois tours de cordage et quelques coquilles
// collées. Repère : l'ancre est dans le plan xy, face vers +z, le pied du fût à l'origine ; le groupe parent la tourne vers +x, face à la caméra.
export function Anchor() {
  const { geo, m } = useBaked('anchor', IRON_M)
  return <Part geo={geo} m={m} />
}
