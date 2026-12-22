import { preloadGlb } from '../../glb'
import { Part } from '../../parts'
import { useVerts } from '../baked'
import { S } from './layout'
import { K } from './materials'

// L'îlot du village : la colline lilas aux maisons rondes que la fenêtre montre au loin, ici posée sur un nuage, plus près. Modelé dans
// Blender (scripts/blender/bedroom/sky.py) : trois maisons champignons, arbres en barbe à papa, chemin de galets, clôture, lanternes, roche en
// gradins ; ses fenêtres sont un modèle à part, elles s'allument la nuit.
preloadGlb('bedroom', ['islet', 'islet_win'])

/** Le dehors de la fenêtre, en volume. Les fenêtres brillent la nuit. */
export function Islet() {
  const isle = useVerts('islet'), win = useVerts('islet_win')
  return (
    <group position={S(7.4, 0.5, -1.5)} rotation-y={0.2} scale={1.05}>
      <Part geo={isle} m={K.toy} castShadow={false} />
      <Part geo={win} m={K.win} castShadow={false} />
    </group>
  )
}
