import { Part } from '../parts'
import { useBaked } from './baked'

/**
 * L'appui de la baie, sous le tram (modèle Blender `sill`, repère du monde) : un cactus fleuri, un pot de baguettes, un aloès, une pile de
 * serviettes, un jade, une boîte de thé et ses tasses, espacés de 0,15 au moins, le plus haut à 0,5 (ils ne cachent pas la vue du boulevard).
 */
export function SillPlants() {
  const [geo, m] = useBaked('sill', { roughness: 0.45, clearcoat: 0.5 })
  return <Part geo={geo} m={m} />
}
