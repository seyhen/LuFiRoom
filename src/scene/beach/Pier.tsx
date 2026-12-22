import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Sprite } from 'three'
import { smooth } from '../../math'
import { mood } from '../anim'
import { cyl, noRay } from '../parts'
import { Part } from './deco'
import { glowTex } from '../textures'
import { S } from './surroundMaterials'
import { SittingGull } from './Gulls'
import { WOODY, useBeachModel } from './models'

/** Les poteaux plantés dans l'eau (x, z, rayon du rond d'écume). */
export const PIER_FOAM: [number, number, number][] = [-4.5, -6.3, -9.0].flatMap((z): [number, number, number][] => [[4.48, z, 0.2], [5.72, z, 0.2]]).concat([[5.72, -8.15, 0.2]])

/** Le verre de la lanterne, au bout de sa potence : il s'allume le soir. */
function LanternGlow() {
  const glow = useRef<Sprite>(null!)
  useFrame(() => {
    const n = smooth(mood.night)
    S.lantern.emissiveIntensity = 0.15 + n * 1.6
    glow.current.material.opacity = n * 0.85
  })
  return (
    <group position={[4.75, 0.72, -9.0]}>
      <Part geo={cyl(0.078, 0.078, 0.2, 18)} m={S.lantern} castShadow={false} />
      <sprite ref={glow} scale={2.4} raycast={noRay}>
        <spriteMaterial map={glowTex} blending={2} transparent depthWrite={false} opacity={0} />
      </sprite>
    </group>
  )
}

/**
 * Le ponton de bois flotté : un débarcadère contre le bungalow, puis le ponton qui traverse le sable et s'enfonce dans la mer. Planches une à une,
 * poteaux cerclés de corde, rambarde, caisse de poissons, seau, canne à pêche, échelle de bain, potence de la lanterne : un seul modèle en repère
 * monde (scripts/blender/beach/pier.py). Deux mouettes se posent sur les poteaux.
 */
export function Pier() {
  const [geo, mat] = useBeachModel('pier', WOODY, 1.15)
  return (
    <>
      <Part geo={geo} m={mat} />
      <LanternGlow />
      <SittingGull p={[5.72, 0.612, -9.0]} ry={Math.PI - 1.2} scale={1.5} />
      <SittingGull p={[4.48, 0.112, -4.5]} ry={Math.PI + 2.6} scale={1.4} />
    </>
  )
}
