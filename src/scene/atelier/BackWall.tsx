import { Part } from '../parts'
import { A } from './materials'
import { useAtelierModel } from './models'
import { useShape } from './shape'

/** Un mannequin de couture en toile sur son pied de bois : le buste piqué d'épingles, un mètre ruban autour de la taille, une pelote à épingles au pied (Blender : scripts/blender/atelier/dressform.py). `position` est le sol. */
export function DressForm({ position, ry = 0 }: { position: [number, number, number]; ry?: number }) {
  const model = useAtelierModel('dressform')
  return (
    <group position={position} rotation-y={ry}>
      <Part geo={model.geo} m={model.m} />
    </group>
  )
}

/**
 * Le mur de gauche : la pendule, le panneau d'outils, le tableau de liège, l'étagère de pots, les cadres, l'étagère de tasses, en un seul
 * modèle (scripts/blender/atelier/leftwall.py, coordonnées de la pièce) ; le liège peint et les illustrations sont dans Desk.tsx et
 * Rafters.tsx. Le mannequin de couture est contre le mur.
 */
export function BackWall() {
  return (
    <>
      <Part geo={useShape('leftwall')} m={A.prop} />
      <DressForm position={[-2.45, 0, -2.2]} ry={0.5} />
    </>
  )
}
