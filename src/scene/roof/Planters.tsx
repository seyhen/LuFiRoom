import { Part } from '../parts'
import { Lantern } from './Lounge'
import { useBaked, useToy } from './models'
import { R } from './materials'

/**
 * Le jardin du toit : la jardinière de teck du parapet (planter.py) et toutes les plantes de la terrasse en un seul modèle de vraies feuilles
 * (plants.py, coordonnées de la pièce) : l'olivier, la lavande et les tomates, les herbes du parapet, l'aloès et les tomates cerises du devant.
 */
export function Garden() {
  const [geo, m] = useBaked('planter', { roughness: 0.6, clearcoat: 0.1 }, 1.3)
  return (
    <>
      <Part geo={geo} m={m} p={[-0.5, 0, -2.78]} />
      <Part geo={useToy('plants')} m={R.toy} />
      <Lantern position={[-3.19, 1.035, -0.35]} scale={0.8} />
    </>
  )
}
