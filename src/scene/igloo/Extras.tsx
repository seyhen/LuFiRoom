import type { V3 } from '../parts'
import { useBaked, SOFTY, WOODY } from './models'

// Le grand champ de neige du devant : le bonhomme de neige (le seul objet « fait pour rire » du camp). La pelle, le piolet, le bidon et
// le tapis roulé sont dans les modèles `yard` et `gear` (Outside.tsx, Props.tsx).

/**
 * Le bonhomme de neige (modèle Blender snowman.py) : trois boules cabossées, le seau-chapeau et son brin de sapin, le nez de carotte,
 * l'écharpe rayée à pompons, les bras de branches et une moufle rouge. Il regarde vers `ry`.
 */
export function Snowman({ position, ry = 0 }: { position: V3; ry?: number }) {
  const [geo, m] = useBaked('snowman', SOFTY, 1.04)
  return <mesh geometry={geo} material={m} position={position} rotation-y={ry} castShadow receiveShadow />
}

/**
 * Le devant de l'île, un seul modèle Blender (yard.py, dans le repère de la scène) : la pelle plantée, le muret de blocs et la scie à
 * neige, les skis et les bâtons, le corps de la petite lanterne des skis, le tabouret du pêcheur, le seau ouvert.
 */
export function Yard() {
  const [geo, m] = useBaked('yard', WOODY, 1.04)
  return <mesh geometry={geo} material={m} castShadow receiveShadow />
}
