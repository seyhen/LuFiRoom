import { Part } from '../parts'
import { WOOD_M, useBaked } from './models'

// Panier en osier plein de bûches, à côté du feu : coque tressée (tiges et rangs), cordon, deux anses de corde, cinq bûches debout à écorce striée et
// bouts clairs à cernes (une de bouleau), un tisonnier de fer appuyé. Tout vient de Blender (scripts/blender/cabin/logbasket.py).

/** Panier d'osier ouvert, rempli de bûches, entre la cheminée et le coffre, sous la couronne. */
export function LogBasket() {
  const [geo, m] = useBaked('logbasket', { ...WOOD_M, roughness: 0.62, clearcoat: 0.2 })
  return <Part geo={geo} m={m} p={[-0.28, 0, -2.52]} />
}
