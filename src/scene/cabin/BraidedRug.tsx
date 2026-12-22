import { Part } from '../parts'
import { VC, useVC } from './models'

// Le tapis tressé, modelé dans Blender (scripts/blender/cabin/rug.py) : onze nattes de 15 cm, dont le relief et la teinte dessinent la tresse en
// chevrons, du bord (canneberge) au centre. Les couleurs viennent des sommets ; il est posé à plat, son centre à l'origine du modèle.

/** Grand tapis rond tressé au milieu de la pièce, sous le fauteuil. */
export function BraidedRug() {
  return <Part geo={useVC('rug')} m={VC} p={[0.2, 0, -0.2]} castShadow={false} />
}
