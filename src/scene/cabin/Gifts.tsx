import { Part } from '../parts'
import { useBaked } from './models'

// Les paquets au pied du sapin, modelés dans Blender (scripts/blender/cabin/gifts.py) : papier aux arêtes rondes, ruban croisé en relief, pois ou rayures,
// nœuds à deux boucles et queues, une étiquette sur le paquet vert. Au pied du sapin, du côté de la pièce : le dessous des branches est à 0,36 du sol
// au plus bas, aucun paquet ne dépasse 24 cm, nœud compris. L'origine du modèle est le milieu du groupe.

/** Paquets au pied du sapin. */
export function Gifts() {
  const [geo, paper] = useBaked('gifts', { roughness: 0.5, clearcoat: 0.55 })
  return <Part geo={geo} m={paper} p={[-1.4, 0, 2.3]} castShadow={false} />
}
