import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { AdditiveBlending, SphereGeometry, type Group, type PointLight, type Sprite } from 'three'
import { TAU, smooth } from '../../math'
import { M } from '../materials'
import { Batch, Part, SPH, SPH_MID, cyl, noRay, orient, type Item, type V3 } from '../parts'
import { mood, useSquash } from '../anim'
import { glowTex } from '../textures'

const capGeo = new SphereGeometry(0.34, 40, 18, 0, TAU, 0, Math.PI / 2)
// Les pois du chapeau, posés à plat sur sa surface (le chapeau est une demi-sphère écrasée à 0,72 en hauteur), deux rangs décalés.
const DOTS: Item[] = [[0.38, 7, 0], [0.82, 9, 0.35]].flatMap(([phi, n, off]) =>
  Array.from({ length: n }, (_, i): Item => {
    const t = (i / n) * TAU + off, sx = Math.sin(phi) * Math.cos(t), sz = Math.sin(phi) * Math.sin(t), sy = Math.cos(phi)
    const nrm: V3 = [sx, sy / 0.72, sz]
    const len = Math.hypot(...nrm)
    return { p: [sx * 0.345, 0.33 + sy * 0.34 * 0.72 + 0.004, sz * 0.345], s: [0.042, 0.012, 0.042], r: orient([nrm[0] / len, nrm[1] / len, nrm[2] / len]), c: 0xfff7ec }
  }),
)

/** Lampe champignon sur la table de chevet : bascule jour / nuit, éclaire la pièce la nuit. */
export function Lamp({ position = [-2.55, 0.68, -2.55] }: { position?: V3 }) {
  const g = useRef<Group>(null!), light = useRef<PointLight>(null!), glow = useRef<Sprite>(null!)
  useSquash('lamp', g)
  useFrame(() => {
    const e = smooth(mood.night)
    light.current.intensity = e * 1.8 * Math.PI // × π : voir materials.ts
    M.lampCap.emissiveIntensity = 0.04 + e * 1.0
    glow.current.material.opacity = e * 0.75
  })
  return (
    <group ref={g} userData={{ id: 'lamp' }} position={position}>
      {/* socle au chant roulé, pied ventru, collerette sous le chapeau */}
      <Part geo={cyl(0.16, 0.18, 0.05, 32)} m={M.cream} p={[0, 0.03, 0]} />
      <Part m={M.cream} p={[0, 0.055, 0]} rotation-x={Math.PI / 2} castShadow={false}>
        <torusGeometry args={[0.155, 0.018, 8, 32]} />
      </Part>
      <Part geo={cyl(0.055, 0.085, 0.3, 24)} m={M.cream} p={[0, 0.2, 0]} />
      <Part geo={SPH} m={M.cream} scale={[0.075, 0.05, 0.075]} p={[0, 0.27, 0]} castShadow={false} />
      <Part m={M.cream} p={[0, 0.315, 0]} rotation-x={Math.PI / 2} castShadow={false}>
        <torusGeometry args={[0.11, 0.014, 8, 28]} />
      </Part>
      <Part geo={capGeo} m={M.lampCap} p={[0, 0.33, 0]} scale-y={0.72} />
      <Part geo={cyl(0.335, 0.335, 0.03, 40)} m={M.lampCap} p={[0, 0.33, 0]} />
      <Part m={M.lampCap} p={[0, 0.33, 0]} rotation-x={Math.PI / 2} castShadow={false}>
        <torusGeometry args={[0.335, 0.016, 8, 40]} />
      </Part>
      <Batch geo={SPH_MID} m={M.cream} items={DOTS} />
      <pointLight ref={light} color={0xffb070} intensity={0} distance={9} decay={1.5} position={[0, 0.28, 0.15]} />
      <sprite ref={glow} scale={1.9} position={[0, 0.36, 0]} raycast={noRay}>
        <spriteMaterial map={glowTex} blending={AdditiveBlending} transparent depthWrite={false} opacity={0} />
      </sprite>
    </group>
  )
}
