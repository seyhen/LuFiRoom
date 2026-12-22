import { Part, noRay, type V3 } from '../parts'
import { G } from './materials'
import { useBaked } from './models'

/**
 * Ce qui est accroché aux deux parois (scripts/blender/greenhouse/walls.py, un modèle par paroi, dans le repère de la pièce) : le
 * chauffage à eau chaude en fonte (tubes, colliers de laiton, brides, vanne à volant, manomètre), les briques d'aération, les deux
 * lanterneaux et leur crémaillère à chaîne, l'hygromètre, le robinet et le tuyau sur son enrouleur, les stores de toile à demi baissés,
 * les rideaux de lierre qui pendent de la sablière, le chapeau de paille et le tablier du jardinier.
 */
export function Walls() {
  const [back, backM] = useBaked('backwall', { roughness: 0.45, clearcoat: 0.45 }, 1.2)
  const [left, leftM] = useBaked('leftwall', { roughness: 0.45, clearcoat: 0.45 }, 1.2)
  return (
    <>
      <Part geo={back} m={backM} castShadow={false} />
      <Part geo={left} m={leftM} castShadow={false} />
    </>
  )
}

/** Le coin des bottes, à l'angle ouvert de devant : le bac à lattes, deux bottes de caoutchouc rouille à revers jaune, une brosse (boots.py). */
export function BootTray({ position, ry = 0 }: { position: V3; ry?: number }) {
  const [geo, m] = useBaked('boots', { roughness: 0.45, clearcoat: 0.45 }, 1.2)
  return <Part geo={geo} m={m} p={position} rotation-y={ry} />
}

/** La caisse de citrons cueillis, devant le citronnier (crate.py) ; l'étiquette peinte, collée sur la latte de devant. */
export function LemonCrate({ position, ry = 0 }: { position: V3; ry?: number }) {
  const [geo, m] = useBaked('crate', { roughness: 0.55, clearcoat: 0.25 }, 1.2)
  return (
    <group position={position} rotation-y={ry}>
      <Part geo={geo} m={m} />
      <mesh material={G.label} position={[0, 0.15, 0.177]} raycast={noRay}>
        <planeGeometry args={[0.1, 0.06]} />
      </mesh>
    </group>
  )
}

/** L'échelle de bois appuyée au mur du fond, son chiffon, le pot de peinture verte sur un barreau (ladder.py). */
export function Ladder({ position }: { position: V3 }) {
  const [geo, m] = useBaked('ladder', { roughness: 0.6, clearcoat: 0.15 }, 1.2)
  return <Part geo={geo} m={m} p={position} />
}
