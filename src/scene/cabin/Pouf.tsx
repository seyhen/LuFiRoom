import { Part } from '../parts'
import { WOOL_M, useBaked } from './models'

// Un pouf de grosse maille, modelé dans Blender (scripts/blender/cabin/pouf.py) : corps rond aplati, ceintures canneberge et crème, bourrelet de dessus,
// pompon, poignée. Le foot est à l'origine du modèle.

/** Pouf en grosse maille au bord du tapis. */
export function Pouf() {
  const [geo, knit] = useBaked('pouf', WOOL_M)
  return <Part geo={geo} m={knit} p={[1.2, 0.03, 0.95]} rotation-y={0.4} />
}
