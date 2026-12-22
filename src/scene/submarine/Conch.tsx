import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { AdditiveBlending, type Group, type Sprite } from 'three'
import { isActive, useStore } from '../../state/store'
import { approach } from '../../math'
import { Part, SPH } from '../parts'
import { useBaked, METAL, PEARL } from './baked'
import { reduceMotion, useSquash } from '../anim'
import { noRay } from '../parts'
import { Static } from '../Static'
import { glowTex } from '../textures'
import { S } from './materials'

/** La conque sur son piédestal, à l'avant gauche : son pied au sol. */
export const CONCH = { x: -1.2, z: 2.1, top: 0.77 }
const SC = 1.6 // l'échelle de la conque : elle se lit depuis la pièce, bien plus haute que sa coupe

/**
 * La grande conque (scripts/blender/submarine/conch.py et conchshell.py) : un piédestal de cuivre vert-de-gris, et dessus un coquillage à la nacre rose, la bouche tournée vers la pièce.
 * Quand le son joue (la mer qu'on entend dans un coquillage), une lueur nacrée respire dans son ouverture et sur sa lèvre, et un halo
 * doux l'accompagne. Au repos, elle ne fait que luire à peine.
 */
export function Conch() {
  const g = useRef<Group>(null!), halo = useRef<Sprite>(null!), st = useRef({ k: 0, ph: 0 })
  useSquash('shell', g)
  const stand = useBaked('conch', METAL), shell = useBaked('conchshell', PEARL)
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), s = st.current, on = isActive(useStore.getState(), 'shell')
    s.k = approach(s.k, on ? 1 : 0, dt * 0.8)
    if (!reduceMotion) s.ph += dt * (0.5 + s.k * 0.7) // la respiration ralentit au repos : phase ajoutée image après image
    const breath = reduceMotion ? 0.6 : 0.5 + 0.5 * Math.sin(s.ph * 2.1)
    S.pearlGlow.emissiveIntensity = 0.15 + s.k * (0.35 + 0.9 * breath)
    halo.current.material.opacity = s.k * (0.25 + 0.55 * breath)
    halo.current.scale.setScalar(0.55 + 0.25 * breath * s.k)
  })
  return (
    <group ref={g} userData={{ id: 'shell' }} position={[CONCH.x, 0, CONCH.z]}>
      <Static>
        {/* le piédestal, son coussin, sa plaque et les coquillages de la base (conch.py) ; la conque couchée, la spire à gauche, la bouche
            vers la pièce (conchshell.py) */}
        <Part geo={stand.geo} m={stand.m} />
        <group position={[0, CONCH.top - 0.005, 0]} rotation-y={0.6} scale={SC}>
          <Part geo={shell.geo} m={shell.m} />
        </group>
      </Static>
      {/* le fond de la bouche, nacré : il rougeoit quand la conque chante */}
      <group position={[0, CONCH.top - 0.005, 0]} rotation-y={0.6} scale={SC}>
        <Part geo={SPH} m={S.pearlGlow} scale={[0.13, 0.06, 0.035]} p={[0.05, 0.14, 0.158]} rotation={[0.25, 0, -0.12]} castShadow={false} />
        <sprite ref={halo} position={[0.08, 0.17, 0.24]} scale={0.55} raycast={noRay}>
          <spriteMaterial map={glowTex} color={0xffb8d0} blending={AdditiveBlending} transparent depthWrite={false} opacity={0} />
        </sprite>
      </group>
    </group>
  )
}
