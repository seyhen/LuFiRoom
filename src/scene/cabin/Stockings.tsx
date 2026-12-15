import { Part } from '../parts'
import { WOOL_M, useBaked } from './models'

// Dans le repère de la cheminée : deux chaussettes de Noël pendues à des crochets dorés sous le manteau (scripts/blender/cabin/stockings.py) :
// jambe et pied en tricot, bandes, revers de laine, talon et bout crème. La canneberge à gauche, la verte à droite.

/** Deux chaussettes de Noël pendues à des crochets dorés : revers en laine, talon et bout crème. */
export function Stockings() {
  const [geo, wool] = useBaked('stockings', WOOL_M)
  return <Part geo={geo} m={wool} castShadow={false} />
}
