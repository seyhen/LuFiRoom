import { Part } from '../parts'
import { useBaked, useToy } from './models'
import { SHED } from './RoofShell'
import { R } from './materials'

/**
 * Le haut de l'immeuble, en modèles Blender posés dans les coordonnées de la pièce : la maçonnerie (pierres du couronnement, piliers de brique,
 * chaîne d'angle et corniche de la cage d'escalier, modillons de l'immeuble : masonry.py), l'habillage de la cage (porte à panneaux et son cadre,
 * applique, descente d'eau, dévidoir et tuyau, paillasson, bottes, balai, boîte aux lettres : stairhead.py), et le bord de la terrasse (cadre de
 * l'enseigne, souche d'aération, balcon de fer du voisin : roofside.py). Le tonneau de récupération est sous la descente d'eau (barrel.py).
 */
export function Extras() {
  const masonry = useToy('masonry'), stairhead = useToy('stairhead'), roofside = useToy('roofside')
  const [barrelGeo, barrelM] = useBaked('barrel', { roughness: 0.6, clearcoat: 0.12 }, 1.22)
  return (
    <>
      <Part geo={masonry} m={R.toy} />
      <Part geo={stairhead} m={R.toy} />
      <Part geo={roofside} m={R.toy} castShadow={false} />
      <Part geo={barrelGeo} m={barrelM} p={[SHED.x1 + 0.3, 0, -1.98]} rotation-y={Math.PI / 2} />
    </>
  )
}
