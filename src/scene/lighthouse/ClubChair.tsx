import { Part } from '../parts'
import { LEATHER_M, useBaked } from './models'

// Le fauteuil club du gardien vient de Blender (scripts/blender/lighthouse/clubchair.py) : une caisse de cuir cognac, une assise bombée, un
// dossier capitonné incliné (un bouton de laiton au fond de chaque creux, des coussinets de cuir entre eux), deux accoudoirs roulés à
// volutes, des clous de tapissier, quatre pieds de chêne tournés, et une couverture rayée marine et crème, bordée de rouge, jetée sur
// l'accoudoir droit. Il regarde vers +z.

/** Le fauteuil club en cuir cognac et sa couverture rayée : il est posé à (0,55 ; 0,65) en tournant de 0,55 rad (voir Reading). */
export function ClubChair() {
  const { geo, m } = useBaked('clubchair', LEATHER_M)
  return <Part geo={geo} m={m} />
}
