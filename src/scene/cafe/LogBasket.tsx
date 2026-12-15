import { useMemo } from 'react'
import { skin } from '../materials'
import { preloadGlb, useGlbSkin } from '../glb'
import { Part } from '../parts'

// Le panier est ouvert : coque d'osier tressé (tiges et rangs), toile à l'intérieur, bord de cuir clouté, deux anses, six bûches couchées en
// trois lits (écorce, une de bouleau, bouts sciés à cernes) et une hachette appuyée côté salle. Tout vient de Blender
// (scripts/blender/cafe/logbasket.py) : une seule peau, la couleur vient des sommets. Les bûches sont assez courtes (28 cm) pour que leurs
// bouts restent dans le panier.
preloadGlb('cafe', ['logbasket', 'hatchet'])

/** Panier d'osier ouvert, rempli de bûches, au pied de la cheminée. */
export function LogBasket() {
  const b = useGlbSkin('cafe', 'logbasket'), h = useGlbSkin('cafe', 'hatchet')
  const mb = useMemo(() => skin({ map: b.map, normalMap: b.normalMap, vertexColors: false, roughness: 0.62, clearcoat: 0.2, sheen: 0 }), [b])
  const mh = useMemo(() => skin({ map: h.map, normalMap: h.normalMap, vertexColors: false, roughness: 0.5, clearcoat: 0.3, sheen: 0 }), [h])
  return (
    <group position={[-2.12, 0, 1.37]}>
      <Part geo={b.geo} m={mb} />
      <Part geo={h.geo} m={mh} />
    </group>
  )
}
