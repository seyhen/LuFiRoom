import { Part, rbox } from '../parts'
import { preloadGlb } from '../glb'
import { O } from './materials'
import { WOOD, useBaked } from './baked'

const DECK = 0.42

// Ce qui habille l'onsen est fait dans Blender (scripts/blender/onsen/*.py) : sur l'engawa, l'andon, le bonsaï, le zabuton, le yukata
// plié et l'éventail (engawa.py) ; dans la cour, la barrique de saké, le jizō, la chaîne de pluie et son bassin, le banc et son service,
// les geta et les pas japonais (court.py). La couverture et l'aile sont dans wing.py et roof.py.
preloadGlb('onsen', ['engawa', 'court'])

/** Tout ce qui habille l'onsen : deux modèles, et le papier de l'andon qui s'allume le soir (`lanternGlow`). */
export function OnsenDress() {
  const engawa = useBaked('engawa', WOOD, undefined, [0.03, 0.28])
  const court = useBaked('court', WOOD)
  return (
    <>
      <Part geo={engawa.geo} m={engawa.m} />
      <Part geo={court.geo} m={court.m} />
      {/* le papier de l'andon, entre ses montants */}
      <group position={[-2.5, DECK + 0.003, 1.32]} rotation-y={0.2}>
        <Part geo={rbox(0.2, 0.4, 0.2, 0.01)} m={O.lanternGlow} p={[0, 0.265, 0]} />
      </group>
    </>
  )
}
