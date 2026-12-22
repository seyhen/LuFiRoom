import { noRay } from '../parts'
import { L } from './materials'

const IN = -3.0 // la face intérieure du mur du fond

/** Le tableau des objets trouvés, au mur du fond : liège, une chaussette seule, des petites annonces, des punaises de couleur. */
function LostAndFound({ position }: { position: [number, number, number] }) {
  // le cadre, la chaussette orpheline, les annonces et les punaises sont dans le modèle « back » (Zones.tsx) ; ici le liège peint
  return (
    <mesh material={L.cork} position={[position[0], position[1], position[2] + 0.022]} raycast={noRay}>
      <planeGeometry args={[0.76, 0.52]} />
    </mesh>
  )
}

/** Le fond de la laverie : le tableau des objets trouvés (la planche à repasser est dans le modèle « back »). */
export function BackRoom() {
  return <LostAndFound position={[-2.15, 2.4, IN + 0.03]} />
}
