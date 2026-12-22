import { Part } from '../parts'
import { PLASTIC, useBaked } from './baked'

/**
 * Les modèles « zone » de la laverie, posés dans le repère de la pièce : un seul tracé par coin (scripts/blender/laundromat/*.py).
 * - floor : le seau et sa serpillière, le panneau « sol glissant », la bouche d'évacuation, le tapis, le panier du chat, le panier à linge, la sansevieria ;
 * - back : le banc, le sac de linge, les gobelets, la poubelle à pédale, le porte-parapluies, le gant, la planche à repasser, le cadre des objets trouvés ;
 * - rail : le portant du pressing et ses habits, le chariot à linge et sa chemise et sa robe ;
 * - wall : l'étagère et ses bidons, les cadres, l'horloge, la ventilation, l'extincteur, le split, le bloc sortie, la patère, l'affiche, le dessus des machines.
 * Ce qui bouge, s'allume ou porte une face peinte reste dans le composant de l'objet.
 */
function Zone({ name, o = PLASTIC, lift = 1.1, glow = 0.08 }: { name: string; o?: Parameters<typeof useBaked>[1]; lift?: number; glow?: number }) {
  const { geo, m } = useBaked(name, o, lift, glow)
  return <Part geo={geo} m={m} />
}

export function Zones() {
  return (
    <>
      <Zone name="floor" />
      <Zone name="back" />
      <Zone name="rail" o={{ roughness: 0.5, clearcoat: 0.5, sheen: 0.2 }} />
      <Zone name="wall" />
    </>
  )
}
