import { Part } from '../parts'
import { C } from './materials'
import { useGlb } from '../glb'

// Une vraie peau de mouton, modelée dans Blender (scripts/blender/cabin/sheepskin.py) : une seule peau bouclée, pattes étirées, cou, queue, touffes
// sur le pourtour ; le milieu est plus plat (on s'y couche : le chat y dort). La couleur vient des sommets (matière `fleece`).

/** Peau de mouton devant la cheminée (à 5 cm de l'âtre), qui chevauche le tapis tressé : le chat dort dessus. */
export function Sheepskin() {
  return <Part geo={useGlb('cabin', 'sheepskin')} m={C.fleece} p={[-1.75, 0, -1.17]} rotation-y={0.06} />
}
