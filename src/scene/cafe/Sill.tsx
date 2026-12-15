import { Part } from '../parts'
import { preloadGlb } from '../glb'
import { Candle } from '../objects/Candle'
import { CLOTH, WOOD, useBaked } from './decorMat'

// Le pot de bruyère (terre cuite sur sa soucoupe, la terre, seize brins à trois fleurs) et la pile de trois livres (dos vers nous, signet)
// viennent de Blender (scripts/blender/cafe/sill.py). La bougie reste Candle.
preloadGlb('cafe', ['heather', 'sillbooks'])

/** Sur l'appui de fenêtre : une bougie dans son verre, un pot de bruyère des Highlands, trois livres. */
export function Sill() {
  const [HEATHER, cloth] = useBaked('heather', CLOTH), [BOOKS, lacquer] = useBaked('sillbooks', WOOD)
  return (
    <group position={[0, 2.12, -2.86]}>
      <Candle position={[0.5, 0, 0.02]} holder="jar" height={0.1} radius={0.035} />
      <Part geo={HEATHER} m={cloth} p={[2.28, 0, 0]} scale={1.2} />
      <Part geo={BOOKS} m={lacquer} p={[1.85, 0, 0]} scale={1.2} castShadow />
    </group>
  )
}
