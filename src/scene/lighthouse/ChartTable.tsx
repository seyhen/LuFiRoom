import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { AdditiveBlending, SphereGeometry, type Group, type PointLight, type Sprite } from 'three'
import { TAU, smooth } from '../../math'
import { Part, cyl, noRay } from '../parts'
import { mood, useSquash } from '../anim'
import { glowTex } from '../textures'
import { L } from './materials'
import { IRON_M, WOOD_M, useBaked } from './models'

/** La table à cartes : son centre au sol, contre le mur du fond, et la hauteur du plateau. */
export const TABLE = { x: -0.5, z: -2.48, top: 1.0 }
const dome = new SphereGeometry(0.1, 20, 10, 0, TAU, 0, Math.PI / 2)

/** La lampe à huile de laiton sur la table : verre fumé, mèche, halo. Bascule jour / nuit et éclaire la table la nuit. */
function OilLamp() {
  const g = useRef<Group>(null!), light = useRef<PointLight>(null!), glow = useRef<Sprite>(null!)
  useSquash('lamp', g)
  const { geo, m } = useBaked('oillamp', IRON_M)
  useFrame(({ clock }) => {
    const e = smooth(mood.night), f = 1 + Math.sin(clock.elapsedTime * 7) * 0.025
    light.current.intensity = e * 1.9 * f * Math.PI // × π : voir materials.ts
    L.glassWarm.emissiveIntensity = 0.08 + e * 1.1
    glow.current.material.opacity = e * 0.8
  })
  return (
    <group ref={g} userData={{ id: 'lamp' }} position={[0.12, TABLE.top + 0.008, TABLE.z + 0.02]}>
      {/* le pied, le réservoir, le brûleur et l'anneau : Blender (scripts/blender/lighthouse/oillamp.py) ; le verre reste ici */}
      <Part geo={geo} m={m} />
      <Part geo={cyl(0.075, 0.06, 0.26, 18)} m={L.glassWarm} p={[0, 0.38, 0]} castShadow={false} />
      <Part geo={dome} m={L.glassWarm} p={[0, 0.51, 0]} scale={[0.75, 0.9, 0.75]} castShadow={false} />
      <pointLight ref={light} color={0xffc27a} intensity={0} distance={7} decay={1.5} position={[0, 0.4, 0.2]} />
      <sprite ref={glow} scale={1.8} position={[0, 0.4, 0]} raycast={noRay}>
        <spriteMaterial map={glowTex} blending={AdditiveBlending} transparent depthWrite={false} opacity={0} />
      </sprite>
    </group>
  )
}

/**
 * La table à cartes du gardien, sous le baromètre : le plateau de chêne, ses pieds tournés, son tiroir, trois cartes roulées sous le
 * plateau et un tabouret de cuir cloué (scripts/blender/lighthouse/charttable.py) ; dessus, une carte marine dépliée et ses instruments (compas
 * à pointes sèches, loupe, boussole de laiton), les livres de bord, un navire dans sa bouteille, la lampe à huile.
 */
export function ChartTable() {
  const { x, z, top } = TABLE
  const { geo, m } = useBaked('charttable', WOOD_M)
  return (
    <>
      {/* le plateau, les pieds, le tablier, le tiroir, les traverses, la planche aux cartes roulées et le tabouret viennent de Blender */}
      <Part geo={geo} m={m} p={[x, 0, z]} />
      {/* la carte, ses coins relevés par un livre de bord et un presse-papier de laiton */}
      {/* (un plan, pas une boîte : sur une rbox la texture ne montrait que son centre) */}
      <group position={[x - 0.1, top + 0.006, z - 0.02]} rotation-y={0.05}>
        <mesh material={L.chart} rotation-x={-Math.PI / 2} receiveShadow>
          <planeGeometry args={[0.98, 0.66]} />
        </mesh>
      </group>
      {/* les instruments (compas, boussole en boîte, loupe, presse-papier), les livres, le berceau et le trois-mâts, le mug : dans le modèle ;
          restent ici les verres de la bouteille */}
      <group position={[x + 0.6, top + 0.008, z - 0.27]} rotation-y={0.4}>
        <Part geo={cyl(0.07, 0.07, 0.3, 16)} m={L.glass} p={[0, 0.11, 0]} rotation-z={Math.PI / 2} castShadow={false} />
        <Part geo={cyl(0.022, 0.03, 0.08, 10)} m={L.glass} p={[0.19, 0.11, 0]} rotation-z={Math.PI / 2} castShadow={false} />
      </group>
      <OilLamp />
    </>
  )
}
