import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { AdditiveBlending, LatheGeometry, Vector2, type Group, type PointLight, type Sprite } from 'three'
import { smooth } from '../../math'
import { mood, useSquash } from '../anim'
import { Part, SPH, noRay, rbox, type V3 } from '../parts'
import { Static } from '../Static'
import { glowTex } from '../textures'
import { L } from './materials'
import { magazineTex } from './textures'
import { useBaked } from './baked'
import { MeshStandardMaterial } from 'three'

const TOP = 0.95
// l'abat-jour plissé : un tronc de cône à seize plis, ouvert en haut et en bas
const SHADE = new LatheGeometry([[0.13, 0], [0.128, 0.02], [0.09, 0.17], [0.088, 0.18]].map(([r, y]) => new Vector2(r, y)), 32)
{
  const p = SHADE.attributes.position
  for (let i = 0; i < p.count; i++) {
    const x = p.getX(i), z = p.getZ(i), a = Math.atan2(z, x), k = 1 + Math.cos(a * 16) * 0.035
    p.setXYZ(i, x * k, p.getY(i), z * k)
  }
  SHADE.computeVertexNormals()
}
const MAG = new MeshStandardMaterial({ map: magazineTex('#e46f9b', '#f6d77a', 'MAISON', 3), roughness: 0.6 })

/**
 * La lampe du comptoir : un pied de céramique menthe, une tige de laiton, l'abat-jour plissé crème, l'ampoule. C'est l'objet du
 * jour / nuit ; le soir elle fait la seule lumière chaude de la laverie, son halo sur le comptoir.
 */
function Lamp({ position }: { position: V3 }) {
  const g = useRef<Group>(null!), light = useRef<PointLight>(null!), glow = useRef<Sprite>(null!)
  useSquash('lamp', g)
  const base = useBaked('lamp', { roughness: 0.3, clearcoat: 0.8, sheen: 0 }, 1.08, 0.08)
  useFrame(() => {
    const e = smooth(mood.night)
    light.current.intensity = (0.12 + e * 1.35) * Math.PI
    glow.current.material.opacity = 0.08 + e * 0.55
    L.shade.emissiveIntensity = 0.12 + e * 0.75
  })
  return (
    <group ref={g} userData={{ id: 'lamp' }} position={position}>
      <Static>
        {/* le pied de céramique, la tige et la douille de laiton, la tirette : un modèle (lamp.glb) ; l'abat-jour luit la nuit */}
        <Part geo={base.geo} m={base.m} />
        <Part geo={SHADE} m={L.shade} p={[0, 0.27, 0]} />
      </Static>
      <mesh geometry={SPH} material={L.bulb} scale={[0.04, 0.05, 0.04]} position={[0, 0.36, 0]} raycast={noRay} />
      <pointLight ref={light} color={0xffb466} intensity={0} distance={6.5} decay={1.4} position={[0, 0.4, 0]} />
      <sprite ref={glow} scale={1.3} position={[0, 0.36, 0.05]} raycast={noRay}>
        <spriteMaterial map={glowTex} color={0xffc070} blending={AdditiveBlending} transparent depthWrite={false} opacity={0} />
      </sprite>
    </group>
  )
}

/**
 * Le petit comptoir du dépôt-pressing, au coin de devant : un meuble peint menthe, son plateau de bois, la plaque « PRESSING ·
 * DÉPÔT », la plinthe. Dessus : la lampe (jour / nuit), la sonnette chromée, la pique à tickets, le carnet ouvert et son stylo, un
 * magazine corné ; derrière, un tabouret haut.
 */
export function Counter({ position }: { position: V3 }) {
  const [x, y, z] = position
  const { geo, m } = useBaked('counter', { roughness: 0.4, clearcoat: 0.6, sheen: 0 }, 1.1, 0.08)
  return (
    <>
      <group position={position}>
        {/* le meuble, le plateau, le casier à tickets, la sonnette, la pique, le carnet, le pot à crayons, la boîte à monnaie et le
            tabouret : un modèle (counter.glb) ; la plaque « PRESSING » peinte */}
        <Part geo={geo} m={m} />
        <mesh material={L.counterSign} position={[0.279, 0.78, 0]} rotation-y={Math.PI / 2} raycast={noRay}>
          <planeGeometry args={[0.6, 0.15]} />
        </mesh>
        {/* un magazine corné, posé de travers */}
        <group position={[0.1, TOP + 0.004, -0.4]} rotation-y={-0.35}>
          <Part geo={rbox(0.2, 0.008, 0.26, 0.003)} m={L.paper} castShadow={false} />
          <mesh material={MAG} position={[0, 0.0045, 0]} rotation-x={-Math.PI / 2} raycast={noRay}>
            <planeGeometry args={[0.2, 0.26]} />
          </mesh>
          <Part geo={rbox(0.05, 0.004, 0.05, 0.002)} m={L.paper} p={[0.075, 0.009, -0.105]} rotation={[0, 0.78, 0.25]} castShadow={false} />
        </group>
      </group>
      <Lamp position={[x - 0.05, y + TOP, z - 0.3]} />
    </>
  )
}
