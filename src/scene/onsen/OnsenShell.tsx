import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { PointLight } from 'three'
import { smooth } from '../../math'
import { Part, rbox } from '../parts'
import { mood } from '../anim'
import { O } from './materials'
import { preloadGlb } from '../glb'
import { STONE, WOOD, useBaked } from './baked'

/** La lumière chaude qui passe à travers les shōji, le soir. */
function ShojiGlow() {
  const light = useRef<PointLight>(null!)
  useFrame(() => {
    const e = smooth(mood.night)
    O.shoji.emissiveIntensity = 0.04 + e * 0.75
    light.current.intensity = e * 1.6 * Math.PI // × π : voir materials.ts
    // La nuit, le sol de dalles, le cèdre et l'engawa gardent la chaleur des shōji et des lanternes (sinon ils tombent au bleu sombre).
    O.flags.emissiveIntensity = e * 0.16
    O.cedar.emissiveIntensity = e * 0.2
    O.deck.emissiveIntensity = e * 0.22
  })
  return <pointLight ref={light} color={0xffb877} intensity={0} distance={7.5} decay={1.5} position={[-2.0, 1.5, 0.4]} />
}

preloadGlb('onsen', ['wing', 'roof', 'fence'])

/**
 * Le sol de dalles moussues, l'aile du ryokan à gauche (poteaux de cèdre, shōji, avant-toit de tuiles), son engawa de bois,
 * et la palissade de bambou au fond.
 */
export function OnsenShell() {
  // la nuit, le bois garde la chaleur des shōji et des lanternes (comme l'ancien `cedar` / `deck` émissifs)
  const wing = useBaked('wing', WOOD, undefined, [0.03, 0.3])
  const roof = useBaked('roof', STONE)
  const fence = useBaked('fence', WOOD)
  return (
    <>
      <Part geo={rbox(6.86, 0.55, 6.86, 0.2)} m={O.base} p={[-0.07, -0.44, -0.07]} />
      <Part geo={rbox(6.54, 0.24, 6.54, 0.08)} m={O.earth} p={[-0.07, -0.12, -0.07]} />
      <mesh material={O.flags} position={[-0.07, 0.003, -0.07]} rotation-x={-Math.PI / 2} receiveShadow>
        <planeGeometry args={[6.4, 6.4]} />
      </mesh>
      {/* les panneaux de papier des shōji et de la frise, qui s'allument le soir (leurs cadres et petits bois sont dans le modèle de l'aile) */}
      {[-1.5, -0.5, 0.5, 1.5].map((z) => (
        <mesh key={z} material={O.shoji} position={[-2.995, 1.55, z]} rotation-y={Math.PI / 2}>
          <planeGeometry args={[0.92, 1.96]} />
        </mesh>
      ))}
      <mesh material={O.paper} position={[-2.995, 2.95, 0]} rotation-y={Math.PI / 2}>
        <planeGeometry args={[6.3, 0.62]} />
      </mesh>
      {/* l'aile (mur, poteaux, shōji, engawa, ema, pierre à sandales), l'avant-toit de tuiles et la palissade : trois modèles Blender */}
      <Part geo={wing.geo} m={wing.m} />
      <Part geo={roof.geo} m={roof.m} />
      <Part geo={fence.geo} m={fence.m} castShadow={false} />
      <ShojiGlow />
    </>
  )
}
