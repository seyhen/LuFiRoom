import { Part } from '../parts'
import { useBaked, LEATHER } from './baked'

/**
 * La banquette sous le hublot, d'un seul modèle (scripts/blender/submarine/banquette.py) : trois coussins d'assise capitonnés et trois
 * dossiers boutonnés en cuir lie-de-vin, deux coussins sarcelle, le coffre d'acajou à panneaux et ses clous de laiton, un rouleau de
 * cartes marines. Le contenu du groupe de la banquette (voir Seating : le groupe est posé en (PORT.x, 0, -2,58), le coffre en 2,3 × 0,7).
 */
export function Banquette() {
  const { geo, m } = useBaked('banquette', LEATHER)
  return <Part geo={geo} m={m} />
}
