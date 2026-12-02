import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { AdditiveBlending, LatheGeometry, SphereGeometry, Vector2, type Group, type PointLight, type Sprite } from 'three'
import { TAU, smooth } from '../../math'
import { Part, SPH, cyl, noRay, rbox } from '../parts'
import { mood, useSquash } from '../anim'
import { glowTex } from '../textures'
import { blob, box, ell } from '../blob'
import { A } from './materials'

const AT: [number, number, number] = [0.2, 0, -2.05]
// Positif : le plateau regarde la pièce (vers +z) et l'auget à crayons est au bord bas. Négatif, on ne voyait que son dos.
const TILT = 0.62
// L'écart des pieds du chevalet : 0,3 au sol de chaque côté, 0,9 de haut.
const LEG = Math.atan2(0.3, 0.9)
const head = new SphereGeometry(0.11, 22, 10, 0, TAU, 0, Math.PI / 2)

/** La lampe d'architecte, posée sur le bureau : deux bras, un ressort, une tête qui éclaire (le bras part vers -x, `rotationY` π le retourne). Jour / nuit. */
export function DraftLamp({ position, rotationY = 0 }: { position: [number, number, number]; rotationY?: number }) {
  const g = useRef<Group>(null!), light = useRef<PointLight>(null!), glow = useRef<Sprite>(null!)
  useSquash('lamp', g)
  useFrame(() => {
    const e = smooth(mood.night)
    light.current.intensity = e * 1.9 * Math.PI // × π : voir materials.ts
    A.shade.emissiveIntensity = e * 0.3
    A.lampShade.emissiveIntensity = e * 0.75
    A.bulb.emissiveIntensity = 0.3 + e * 1.3
    glow.current.material.opacity = e * 0.7
  })
  return (
    <group ref={g} userData={{ id: 'lamp' }} position={position} rotation-y={rotationY}>
      <Part geo={rbox(0.08, 0.1, 0.08, 0.02)} m={A.steel} />
      <group rotation-z={0.35}>
        <Part geo={cyl(0.012, 0.012, 0.6, 6)} m={A.steel} p={[0, 0.3, 0]} />
        <group position={[0, 0.6, 0]} rotation-z={1.7}>
          <Part geo={SPH} m={A.steel} scale={0.022} />
          <Part geo={cyl(0.012, 0.012, 0.55, 6)} m={A.steel} p={[0, 0.27, 0]} />
          <group position={[0, 0.55, 0]} rotation-z={0.9}>
            <Part geo={head} m={A.shade} rotation-x={Math.PI} />
            <mesh geometry={SPH} material={A.bulb} scale={0.045} position={[0, -0.02, 0]} />
          </group>
        </group>
      </group>
      <pointLight ref={light} color={0xffc98a} intensity={0} distance={6} decay={1.6} position={[-0.55, 0.35, 0.1]} />
      <sprite ref={glow} scale={1.1} position={[-0.55, 0.3, 0.05]} raycast={noRay}>
        <spriteMaterial map={glowTex} blending={AdditiveBlending} transparent depthWrite={false} opacity={0} />
      </sprite>
    </group>
  )
}

/** Le crayon posé sur la feuille. */
function Pencil() {
  return (
    <group position={[-0.1, 0.03, 0.05]} rotation={[0.9, 0.4, 0]}>
      <Part geo={cyl(0.008, 0.008, 0.22, 6)} m={A.ochre} p={[0, 0.11, 0]} castShadow={false} />
      <Part m={A.cream} p={[0, -0.01, 0]} rotation-x={Math.PI} castShadow={false}>
        <coneGeometry args={[0.008, 0.03, 6]} />
      </Part>
    </group>
  )
}

/** La table à dessin inclinée, son croquis d'immeuble, la règle, les crayons, et la lampe d'architecte. */
export function DraftingTable() {
  return (
    <group position={AT}>
      {/* le piètement : de chaque côté un chevalet en A (deux pieds qui s'écartent vers le sol, une entretoise), la tête sous le
          pivot du plateau ; une traverse relie les deux A. Les pieds restent sous le plateau incliné, sans le traverser. */}
      {[-0.55, 0.55].map((x) => (
        <group key={x} position={[x, 0, 0]}>
          {[1, -1].map((s) => (
            // le pied part du sol à z = ±0,3 et monte vers la tête (z = 0, y = 0,9) : il penche vers le centre en haut
            <Part key={s} geo={rbox(0.05, 0.95, 0.05, 0.02)} m={A.oakDark} p={[0, 0.45, s * 0.15]} rotation-x={-s * LEG} />
          ))}
          <Part geo={rbox(0.045, 0.04, 0.44, 0.015)} m={A.oakDark} p={[0, 0.3, 0]} castShadow={false} />
          {/* la tête du chevalet et le pivot du plateau, avec son bouton de serrage en laiton */}
          <Part geo={rbox(0.07, 0.1, 0.1, 0.03)} m={A.oakDark} p={[0, 0.875, 0]} />
          <Part geo={cyl(0.028, 0.028, 0.03, 12)} m={A.brass} p={[x > 0 ? 0.045 : -0.045, 0.885, 0]} rotation-z={Math.PI / 2} castShadow={false} />
        </group>
      ))}
      <Part geo={rbox(1.15, 0.04, 0.04, 0.015)} m={A.oakDark} p={[0, 0.3, 0]} castShadow={false} />
      <group position={[0, 1.0, 0]} rotation-x={TILT}>
        <Part geo={rbox(1.3, 0.04, 0.9, 0.02)} m={A.white} />
        <mesh material={A.sketch} position={[-0.05, 0.022, 0.02]} rotation-x={-Math.PI / 2} receiveShadow>
          <planeGeometry args={[0.84, 0.6]} />
        </mesh>
        {/* la règle parallèle et ses câbles */}
        <Part geo={rbox(1.28, 0.02, 0.05, 0.01)} m={A.steel} p={[0, 0.03, 0.2]} castShadow={false} />
        <Part geo={rbox(0.06, 0.02, 0.5, 0.01)} m={A.blush} p={[0.45, 0.03, -0.05]} rotation-y={0.2} castShadow={false} />
        <Pencil />
        {/* l'auget à crayons, en bas */}
        <Part geo={rbox(1.3, 0.05, 0.06, 0.015)} m={A.oak} p={[0, 0.03, 0.46]} />
        {[[-0.4, A.prussian], [-0.32, A.terracotta], [-0.2, A.sage]].map(([x, m], i) => (
          <Part key={i} geo={cyl(0.007, 0.007, 0.2, 6)} m={m as typeof A.sage} p={[x as number, 0.07, 0.45]} rotation-z={Math.PI / 2} castShadow={false} />
        ))}
      </group>
      {/* le pot à crayons et la tasse, sur une petite desserte */}
      <group position={[-0.85, 0, 0.1]}>
        <Part geo={cyl(0.2, 0.2, 0.03, 18)} m={A.oak} p={[0, 0.82, 0]} />
        <Part geo={cyl(0.02, 0.02, 0.8, 8)} m={A.steel} p={[0, 0.4, 0]} />
        <Part geo={cyl(0.18, 0.2, 0.03, 18)} m={A.steel} p={[0, 0.015, 0]} castShadow={false} />
        <Part geo={cyl(0.05, 0.05, 0.12, 14)} m={A.terracotta} p={[-0.05, 0.9, 0]} />
        {[[-0.07, 0.02, A.ochre], [-0.04, -0.02, A.prussian], [-0.03, 0.02, A.sage], [-0.06, -0.01, A.blush]].map(([x, z, m], i) => (
          <Part key={i} geo={cyl(0.007, 0.007, 0.2, 5)} m={m as typeof A.sage} p={[x as number, 0.98, z as number]} rotation={[(i - 1.5) * 0.12, 0, (i - 1.5) * 0.1]} castShadow={false} />
        ))}
        <Part geo={cyl(0.05, 0.042, 0.09, 16)} m={A.cream} p={[0.08, 0.88, 0.05]} />
      </group>
    </group>
  )
}

// L'assise du tabouret : un coussin de cuir terre cuite bombé, piqué de petits points de couture, d'un seul tenant (blob)
const SEAT = blob(
  [
    box([0, 0, 0], [0.205, 0.035, 0.205], 0.035, { color: 0xb2582c }),
    ell([0, 0.025, 0], [0.19, 0.04, 0.19], { color: 0xc7703e, k: 0.05 }),
  ],
  { h: 0.014 },
)
const COLUMN = new LatheGeometry([[0.001, 0], [0.035, 0.004], [0.03, 0.02], [0.018, 0.05], [0.018, 0.22], [0.034, 0.25], [0.034, 0.3], [0.022, 0.32], [0.022, 0.5], [0.04, 0.52], [0.001, 0.52]].map(([x, y]) => new Vector2(x, y)), 14)

/** Le tabouret d'atelier, réglable, devant la table : assise de cuir, colonne tournée à vis de réglage, quatre pieds et leur repose-pieds. */
export function Stool() {
  return (
    <group position={[0.25, 0, -1.2]}>
      <Part geo={cyl(0.185, 0.185, 0.02, 20)} m={A.steel} p={[0, 0.628, 0]} castShadow={false} />
      <Part geo={SEAT} m={A.plush} p={[0, 0.655, 0]} />
      <Part geo={COLUMN} m={A.steel} p={[0, 0.13, 0]} />
      {[0, 1, 2, 3].map((i) => {
        const a = (i / 4) * TAU + 0.4
        return (
          <group key={i}>
            <Part geo={cyl(0.015, 0.015, 0.42, 6)} m={A.steel} p={[Math.cos(a) * 0.12, 0.17, Math.sin(a) * 0.12]} rotation={[-Math.sin(a) * 0.65, 0, Math.cos(a) * 0.65]} />
            <Part geo={SPH} m={A.ink} scale={[0.026, 0.014, 0.026]} p={[Math.cos(a) * 0.245, 0.012, Math.sin(a) * 0.245]} castShadow={false} />
          </group>
        )
      })}
      <Part m={A.steel} p={[0, 0.22, 0]} rotation-x={Math.PI / 2} castShadow={false}>
        <torusGeometry args={[0.17, 0.01, 6, 20]} />
      </Part>
    </group>
  )
}
