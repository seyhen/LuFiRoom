import { Part } from '../parts'
import { useBaked } from './models'

/**
 * Le canapé d'extérieur en teck contre le parapet : cadre massif à lattes et pieds tournés, deux assises et deux dossiers en coussins
 * passepoilés, trois coussins de couleur, un plaid écossais frangé, un livre sur l'accoudoir. Tout est modélisé dans Blender
 * (scripts/blender/roof/sofa.py) ; le centre du canapé est l'origine, le dossier à -x (la caméra voit l'avant et le bout +z).
 */
export function Sofa() {
  const [geo, m] = useBaked('sofa', { roughness: 0.7, clearcoat: 0.06, sheen: 0.5, sheenRoughness: 0.6 }, 1.22)
  return (
    <group position={[-2.6, 0, 0.15]}>
      <Part geo={geo} m={m} />
    </group>
  )
}
