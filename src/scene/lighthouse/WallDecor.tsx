import { Part, cyl } from '../parts'
import { gummy } from '../materials'
import { L } from './materials'
import { shipPainting } from './textures'
import { Anchor } from './Anchor'
import { WOOD_M, useBaked } from './models'

/** Le verre de la lanterne de tempête du mur de gauche : il luit un peu, sans éclairer. */
const lanternGlass = gummy(0xffd890, { roughness: 0.1, clearcoat: 1, transparent: true, opacity: 0.55, emissive: 0xffa24a, emissiveIntensity: 0.15, depthWrite: false })

/**
 * Le décor des murs et du sol, autour des objets qui sonnent, en trois modèles Blender (repère de la pièce) :
 * - `backwall` (scripts/blender/lighthouse/backwall.py) : le cadre du hublot, la bouée de sauvetage, la barre à roue, le cadre du plan,
 *   l'étagère aux mugs et à la longue-vue, le bar naturalisé, la corniche, les corbeaux, le montant de chêne ;
 * - `leftwall` (leftwall.py) : la corniche, le pilastre de l'angle, le ciré et le suroît sur leur patère, le cadre du tableau, la
 *   lanterne de tempête, la guirlande de fanions ;
 * - `floor` (floor.py) : les bottes qui sèchent devant le poêle, le sac de marin, la feuille de chants et l'harmonica, la nasse, la
 *   caisse de flotteurs de verre, le seau et sa serpillière, la longue-vue sur trépied, la cage de la lanterne posée sur le tonneau.
 * Restent ici les plans peints (le plan du phare, le tableau), les verres, et l'ancre (son propre modèle).
 */
export function WallDecor() {
  const back = useBaked('backwall', WOOD_M), side = useBaked('leftwall', WOOD_M), floor = useBaked('floor', WOOD_M)
  return (
    <>
      <Part geo={back.geo} m={back.m} castShadow={false} />
      <Part geo={side.geo} m={side.m} castShadow={false} />
      <Part geo={floor.geo} m={floor.m} />
      {/* le plan du phare, sous verre, dans son cadre de chêne */}
      <mesh material={L.plan} position={[-1.5, 2.85, -2.935]}>
        <planeGeometry args={[0.5, 0.76]} />
      </mesh>
      {/* le tableau de navire sous voiles, sur la paroi de gauche */}
      <mesh position={[-2.932, 3.35, -0.05]} rotation-y={Math.PI / 2}>
        <planeGeometry args={[0.82, 0.54]} />
        <meshBasicMaterial map={shipPainting} />
      </mesh>
      {/* une ancre à jas appuyée à plat au mur de gauche */}
      <group position={[-2.68, 0.02, -0.35]} rotation-y={Math.PI / 2}>
        <group rotation-z={0.06}>
          <Anchor />
        </group>
      </group>
      {/* les verres des deux lanternes de tempête : celle du mur de gauche, celle du tonneau (le dessus est à 0,92) */}
      <Part geo={cyl(0.07, 0.07, 0.19, 14)} m={lanternGlass} p={[-2.67, 2.275, 2.8]} castShadow={false} />
      <Part geo={cyl(0.075, 0.075, 0.22, 14)} m={L.glassWarm} p={[2.55, 1.06, -2.35]} castShadow={false} />
    </>
  )
}
