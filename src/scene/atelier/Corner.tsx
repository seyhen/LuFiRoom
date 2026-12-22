import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { PointLight } from 'three'
import { smooth } from '../../math'
import { mood } from '../anim'
import { Part } from '../parts'
import { Candle } from '../objects/Candle'
import { A } from './materials'
import { Armchair } from './Armchair'
import { useAtelierModel } from './models'
import { useShape } from './shape'

/** La bibliothèque haute à gauche de la verrière : le modèle de Blender (caisson, livres d'art, vase, cadre, bocaux, pot du dessus) ; la bougie reste ici, la plante qui retombe du haut est dans `bay`. */
export function Bookcase() {
  const model = useAtelierModel('bookcase')
  return (
    <group position={[-2.2, 0, -2.75]}>
      <Part geo={model.geo} m={model.m} />
      <Candle position={[0.3, 1.8, 0.05]} holder="jar" height={0.1} radius={0.035} />
    </group>
  )
}

/**
 * Le coin lecture : le fauteuil de velours ocre ; autour, en un seul modèle (`nook`, coordonnées de la pièce), le guéridon et ses livres, le pied
 * du lampadaire, l'échelle aux plaids, le repose-pieds, la pile de livres d'art et le panier de dessins roulés. L'abat-jour plissé luit le soir.
 */
export function ReadingCorner() {
  return (
    <>
      <group position={[-1.15, 0, 2.15]} rotation-y={1.05}>
        <Armchair />
      </group>
      <Part geo={useShape('nook')} m={A.prop} />
      <group position={[-1.75, 0, 2.95]}>
        <Part geo={useShape('lampshade')} m={A.abatjour} p={[0, 1.58, 0]} />
        <FloorLampLight />
      </group>
    </>
  )
}

/** Le tapis berbère, épais, au milieu de la pièce (Blender : rug.py). */
export function Rug() {
  return <Part geo={useShape('rug')} m={A.prop} p={[0.35, 0, 0.55]} castShadow={false} />
}

/** Le coin de droite : un grand caoutchouc dans son panier (avec un petit arrosoir) et le casier à toiles. Deux modèles de Blender. */
export function CanvasCorner() {
  const ficus = useAtelierModel('ficus'), rack = useAtelierModel('canvasrack')
  return (
    <>
      <group position={[2.7, 0, 2.55]}>
        <Part geo={ficus.geo} m={ficus.m} />
      </group>
      <group position={[2.45, 0, 1.4]} rotation-y={-0.2}>
        <Part geo={rack.geo} m={rack.m} />
      </group>
    </>
  )
}

/** La lumière chaude du lampadaire, le soir : elle fait un cocon autour du fauteuil. */
function FloorLampLight() {
  const l = useRef<PointLight>(null!)
  useFrame(() => void (l.current.intensity = smooth(mood.night) * 1.15 * Math.PI)) // × π : voir materials.ts
  return <pointLight ref={l} color={0xffbf78} intensity={0} distance={7} decay={1.4} position={[0.3, 1.35, -0.3]} />
}
