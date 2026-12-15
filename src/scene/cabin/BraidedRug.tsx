import { Part } from '../parts'
import { useVertex } from './models'

// Le tapis tressé, modelé dans Blender (scripts/blender/cabin/rug.py) : onze nattes en spirale de 15 cm, chacune un bourrelet rond couvert de maillons
// obliques en chevrons, du bord (canneberge) au centre. Les couleurs viennent des sommets ; il est posé à plat, son centre à l'origine du modèle.

/** Grand tapis rond tressé au milieu de la pièce, sous le fauteuil : onze nattes bien ourlées, du bord au centre. */
export function BraidedRug() {
  const [geo, m] = useVertex('rug', { roughness: 0.85, clearcoat: 0.05, sheen: 0.4 })
  return <Part geo={geo} m={m} p={[0.2, 0, -0.2]} castShadow={false} />
}
