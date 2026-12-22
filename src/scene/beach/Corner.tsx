import { Part, cyl } from '../parts'
import { Candle } from '../objects/Candle'
import { Vessel } from '../igloo/Vessel'
import { B } from './materials'
import { ShadowCasters } from './ShadowCasters'
import { V, WICKER, WOODY, useBeachGeo, useBeachModel } from './models'

/**
 * Les murs : le filet de pêcheur et ses boules de verre, le macramé, les deux chapeaux de paille, le cadre de bois flotté du miroir et la
 * bouée de sauvetage. Un seul modèle en repère monde (scripts/blender/beach/walldecor.py) ; le verre du miroir, brillant, reste ici.
 */
export function WallDecor() {
  const geo = useBeachGeo('walldecor')
  return (
    <>
      <Part geo={geo} m={V.deco} castShadow={false} />
      <Part geo={cyl(0.2, 0.2, 0.012, 36)} m={B.mirror} p={[-2.952, 2.02, 1.32]} rotation-z={Math.PI / 2} castShadow={false} />
    </>
  )
}

/** Au mur de gauche : la caisse à disques sous le ukulélé, la planche de surf, l'étagère aux trésors (scripts/blender/beach/leftset.py), et ce qui est de verre ou brûle. */
export function LeftSet() {
  const [geo, mat] = useBeachModel('leftset', WOODY)
  return (
    <>
      <Part geo={geo} m={mat} castShadow={false} />
      <group position={[-2.82, 1.95, -0.3]}>
        {/* la bouteille du bateau : son fût couché sur le berceau, son goulot côté bouchon */}
        <Part geo={cyl(0.07, 0.07, 0.3, 20)} m={B.glass} p={[0, 0.125, -0.45]} rotation-x={Math.PI / 2} castShadow={false} />
        <Part geo={cyl(0.03, 0.05, 0.07, 14)} m={B.glass} p={[0, 0.125, -0.635]} rotation-x={-Math.PI / 2} castShadow={false} />
        <Candle position={[0, 0.034, -0.12]} holder="jar" height={0.09} radius={0.03} />
        <Vessel p={[0, 0.034, 0.12]} rt={0.058} rb={0.058} h={0.16} m={B.glass} inner={B.glassIn} t={0.005} />
      </group>
    </>
  )
}

/**
 * Ce qui est posé au sol : le tabouret de la lampe, le cabas à pompons et les tongs, le paillasson, la lanterne, le panier aux plaids, le ballon
 * (un seul modèle en repère monde, scripts/blender/beach/floorset.py), et la glacière (cooler.py).
 */
export function FloorSet() {
  const [geo, mat] = useBeachModel('floorset', WICKER)
  const [cooler, coolerMat] = useBeachModel('cooler', WOODY)
  return (
    <>
      <Part geo={geo} m={mat} castShadow={false} />
      <ShadowCasters />
      <Part geo={cooler} m={coolerMat} p={[-2.05, 0, 2.55]} rotation-y={0.2} />
    </>
  )
}

/**
 * Dehors, sur la terrasse : un vrai transat de plage en bois (les deux cadres qui se croisent, les traverses, la toile rayée qui
 * pend du haut du dossier à la barre de devant) tourné vers la mer, une serviette jetée sur le dossier ; à côté, un tabouret de
 * bois flotté avec un verre, un seau de sable et sa pelle. Tout le fixe vient d'un modèle Blender (scripts/blender/beach/deckchair.py,
 * repère monde) ; seul le verre de citronnade, transparent, reste ici.
 */
export function DeckChair() {
  const [geo, mat] = useBeachModel('deckchair', WICKER)
  return (
    <>
      <Part geo={geo} m={mat} />
      <group position={[2.35, 0, -3.45]}>
        <Vessel p={[0.03, 0.405, 0]} rt={0.045} rb={0.04} h={0.13} m={B.glass} inner={B.glassIn} t={0.004} />
        <Part geo={cyl(0.04, 0.036, 0.09, 14)} m={B.lemonade} p={[0.03, 0.455, 0]} castShadow={false} />
        <Part geo={cyl(0.005, 0.005, 0.17, 6)} m={B.coral} p={[0.045, 0.5, 0]} rotation-z={-0.25} castShadow={false} />
      </group>
    </>
  )
}
