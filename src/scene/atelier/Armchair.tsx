import { Part } from '../parts'
import { useAtelierModel } from './models'

/**
 * Le fauteuil de lecture : velours ocre moelleux, coussin bleu de Prusse, plaid de laine frangé, clous de laiton, pieds tournés.
 * Tout vient de Blender (scripts/blender/atelier/armchair.py). Repère : le pied du fauteuil, dos à -z.
 */
export function Armchair() {
  const model = useAtelierModel('armchair')
  return <Part geo={model.geo} m={model.m} />
}
