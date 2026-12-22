import { useRef } from 'react'
import type { Group } from 'three'
import { Part, SPH_LO } from '../parts'
import { useSquash } from '../anim'
import { Static } from '../Static'
import { Flames } from '../objects/Flames'
import { R } from './materials'
import { useBaked } from './models'

const AT = [-0.85, 0, 0.35] as const
const EMBERS = [[-0.2, 0.02], [0.17, -0.02], [0.07, 0.25], [-0.06, -0.22], [0.24, 0.24], [-0.27, 0.2], [0.02, 0.03]] as const

/**
 * Le braséro de corten sur ses trois pieds cintrés, ses bûches croisées, son tisonnier et sa brochette de guimauves (modèle Blender :
 * brazier.py) : on y allume un feu pour la soirée. Les braises qui luisent et les flammes sont ici.
 */
export function Brazier() {
  const g = useRef<Group>(null!)
  const [geo, m] = useBaked('brazier', { roughness: 0.65, clearcoat: 0.12 }, 1.2)
  useSquash('brazier', g)
  return (
    <group ref={g} userData={{ id: 'brazier' }} position={AT as unknown as [number, number, number]}>
      <Part geo={geo} m={m} />
      <Static>
        {EMBERS.map(([x, z], i) => (
          <mesh key={i} geometry={SPH_LO} material={R.ember} scale={[0.06, 0.035, 0.05]} position={[x, 0.525, z]} rotation-y={i} />
        ))}
      </Static>
      <Flames
        id="brazier"
        position={[0, 0.62, 0]}
        size={0.75}
        light={{ at: [0, 0.5, 0.2], intensity: 1.4, distance: 7 }}
        glow={{ at: [0, 0.25, 0.1], scale: 2.2 }}
        embers={{ spread: 0.2, at: [0, 0.2, 0] }}
        onFrame={(k, t) => (R.ember.emissiveIntensity = 0.1 + k * (1.2 + Math.sin(t * 2.3) * 0.25))}
      />
    </group>
  )
}
