import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { AdditiveBlending, SphereGeometry, type Group, type PointLight, type Sprite } from 'three'
import { isActive, useStore } from '../../state/store'
import { TAU, approach, rand, smooth } from '../../math'
import { Part, SPH, cyl, noRay, rbox } from '../parts'
import { mood, reduceMotion, useParticles, useSquash } from '../anim'
import { glowTex } from '../textures'
import { LIVE, Static } from '../Static'
import { O } from './materials'
import { lathe } from './turned'
import { leafTex } from './textures'
import { Foliage } from '../nature/Foliage'
import { Rock } from '../nature/Rock'

// La lanterne de pierre (tōrō), tournée : un socle en coussin, un fût galbé à anneau, une plate-forme en pétales, la chambre du feu à six
// pans (six segments : les fenêtres tombent sur les faces), un grand toit à six pans aux bords relevés, et le joyau du sommet.
const T_BASE = lathe([[0.0, 0], [0.32, 0], [0.345, 0.02], [0.33, 0.07], [0.26, 0.12], [0.17, 0.15], [0.12, 0.16]], 24)
const T_POST = lathe([[0.12, 0.14], [0.125, 0.22], [0.108, 0.36], [0.1, 0.46], [0.118, 0.5], [0.118, 0.54], [0.1, 0.58], [0.092, 0.7], [0.108, 0.76]], 20)
const T_DECK = lathe([[0.1, 0.74], [0.24, 0.755], [0.33, 0.78], [0.35, 0.82], [0.32, 0.86], [0.26, 0.9], [0.0, 0.9]], 6)
const T_BOX = lathe([[0.17, 0.9], [0.195, 0.92], [0.195, 1.24], [0.175, 1.27], [0.0, 1.27]], 6)
const T_ROOF = lathe([[0.2, 1.26], [0.5, 1.265], [0.56, 1.3], [0.55, 1.325], [0.48, 1.322], [0.34, 1.37], [0.22, 1.44], [0.12, 1.51], [0.06, 1.54]], 6)
const T_JEWEL = lathe([[0.0001, 1.53], [0.05, 1.54], [0.072, 1.57], [0.068, 1.61], [0.04, 1.66], [0.0, 1.72]], 14)
const bell = new SphereGeometry(0.083, 20, 10, 0, TAU, 0, Math.PI / 2)

/** Le furin, clochette de verre pendue à l'avant-toit, et sa bande de papier qui prend le vent. */
export function Furin() {
  const g = useRef<Group>(null!), swing = useRef<Group>(null!), strip = useRef<Group>(null!), k = useRef(0.2)
  useSquash('furin', g)
  useFrame(({ clock }, delta) => {
    k.current = approach(k.current, isActive(useStore.getState(), 'furin') ? 1 : 0.2, Math.min(delta, 0.05) * 1.5)
    if (reduceMotion) return
    const t = clock.elapsedTime
    swing.current.rotation.z = Math.sin(t * 1.6) * 0.08 * k.current
    swing.current.rotation.x = Math.sin(t * 1.1 + 1) * 0.06 * k.current
    strip.current.rotation.z = Math.sin(t * 2.6) * 0.35 * k.current
    strip.current.rotation.x = Math.sin(t * 1.9) * 0.25 * k.current
  })
  return (
    <group ref={g} userData={{ id: 'furin' }} position={[-1.9, 3.02, 0.35]}>
      {/* la baguette de bambou clouée sous l'avant-toit et son crochet de fer : ils ne bougent pas */}
      <Static>
        <Part geo={cyl(0.014, 0.014, 0.4, 8)} m={O.bambooDry} p={[0, -0.01, 0]} rotation-z={Math.PI / 2} castShadow={false} />
        <Part m={O.iron} p={[0, -0.055, 0]} rotation-y={Math.PI / 2} castShadow={false}>
          <torusGeometry args={[0.022, 0.005, 6, 14]} />
        </Part>
      </Static>
      {/* deux fois la taille d'origine : on doit lire la cloche de verre, son battant et sa bande de papier sous l'avant-toit */}
      <group ref={swing} userData={LIVE} scale={2} position={[0, -0.06, 0]}>
        <Static>
          <Part geo={cyl(0.005, 0.005, 0.15, 5)} m={O.ink} p={[0, -0.075, 0]} castShadow={false} />
          {/* la calotte de fer qui coiffe la cloche, et le bouton rouge */}
          <Part geo={cyl(0.018, 0.03, 0.026, 10)} m={O.iron} p={[0, -0.163, 0]} castShadow={false} />
          <Part geo={SPH} m={O.red} scale={[0.02, 0.012, 0.02]} p={[0, -0.178, 0]} castShadow={false} />
          {/* le bord peint en rouge et deux poissons rouges sur le verre */}
          <Part m={O.red} p={[0, -0.275, 0]} rotation-x={Math.PI / 2} castShadow={false}>
            <torusGeometry args={[0.083, 0.006, 6, 24]} />
          </Part>
          {[0.6, 2.4].map((a, i) => (
            <Part key={i} geo={SPH} m={O.red} scale={[0.02, 0.012, 0.007]} p={[Math.cos(a) * 0.068, -0.212, Math.sin(a) * 0.068]} rotation-y={-a + Math.PI / 2} castShadow={false} />
          ))}
          {/* le battant de métal, au bout de son fil, et le fil qui descend jusqu'à la bande */}
          <Part geo={cyl(0.002, 0.002, 0.1, 4)} m={O.ink} p={[0, -0.215, 0]} castShadow={false} />
          <Part geo={SPH} m={O.iron} scale={0.013} p={[0, -0.262, 0]} castShadow={false} />
          <Part geo={cyl(0.003, 0.003, 0.15, 4)} m={O.ink} p={[0, -0.345, 0]} castShadow={false} />
        </Static>
        {/* la cloche : un dôme de verre un peu haut, pour qu'on ne la prenne pas pour un couvercle */}
        <Part geo={bell} m={O.furin} p={[0, -0.275, 0]} scale={[1, 1.3, 1]} />
        {/* la bande de papier (tanzaku) : crème, bandeau rose en bas, trait d'encre */}
        <group ref={strip} userData={LIVE} position={[0, -0.42, 0]}>
          <Static>
            <Part geo={rbox(0.085, 0.3, 0.006, 0.003)} m={O.ceramic} p={[0, -0.15, 0]} castShadow={false} />
            <Part geo={rbox(0.087, 0.09, 0.008, 0.003)} m={O.tanzaku} p={[0, -0.255, 0]} castShadow={false} />
            <Part geo={rbox(0.014, 0.12, 0.009, 0.004)} m={O.ink} p={[0, -0.13, 0]} castShadow={false} />
          </Static>
        </group>
      </group>
    </group>
  )
}

/** La lanterne de pierre (tōrō), moussue : sa lumière s'allume le soir et fait luire le bassin. Bascule jour / nuit. */
export function StoneLantern() {
  const g = useRef<Group>(null!), light = useRef<PointLight>(null!), glow = useRef<Sprite>(null!)
  useSquash('lamp', g)
  useFrame(({ clock }) => {
    const e = smooth(mood.night), f = reduceMotion ? 0 : Math.sin(clock.elapsedTime * 7) * 0.05 + Math.sin(clock.elapsedTime * 13) * 0.03
    light.current.intensity = e * (1.5 + f) * Math.PI // × π : voir materials.ts
    O.lanternGlow.emissiveIntensity = 0.05 + e * (1.1 + f)
    glow.current.material.opacity = e * 0.75
  })
  return (
    <group ref={g} userData={{ id: 'lamp' }} position={[2.78, 0, -0.55]}>
      <Part geo={T_BASE} m={O.stone[0]} />
      <Part geo={T_POST} m={O.stone[1]} />
      <Part geo={T_DECK} m={O.stone[0]} />
      {/* la chambre du feu : six pans, la base du toit en dessous */}
      <Part geo={T_BOX} m={O.stone[2]} />
      {/* une fenêtre au milieu de chaque face tournée vers la pièce (les six segments du lathe : faces à 0°, 60°, 120°… en (cos a, sin a)) */}
      {[0, 1, 2, 3].map((i) => {
        const a = (i / 6) * TAU
        return <Part key={i} geo={rbox(0.13, 0.17, 0.02, 0.008)} m={O.lanternGlow} p={[Math.cos(a) * 0.166, 1.08, Math.sin(a) * 0.166]} rotation-y={-a + Math.PI / 2} castShadow={false} />
      })}
      {/* le toit à six pans aux bords relevés, sa mousse, le joyau */}
      <Part geo={T_ROOF} m={O.stone[1]} />
      <Part geo={SPH} m={O.moss} scale={[0.15, 0.035, 0.11]} p={[0.2, 1.4, 0.16]} castShadow={false} />
      <Part geo={T_JEWEL} m={O.stone[2]} />
      <pointLight ref={light} color={0xffb35e} intensity={0} distance={6} decay={1.5} position={[0, 1.1, 0.3]} />
      <sprite ref={glow} scale={1.3} position={[0, 1.11, 0.1]} raycast={noRay}>
        <spriteMaterial map={glowTex} blending={AdditiveBlending} transparent depthWrite={false} opacity={0} />
      </sprite>
    </group>
  )
}

// Le houppier de l'érable, penché vers le bassin : des masses de feuillage (relatives au pied), [x, bas, z, demi-largeur, hauteur].
const CANOPY: [number, number, number, number, number][] = [
  [-1.3, 2.25, 0.75, 0.48, 0.55], [-0.55, 2.5, 0.35, 0.6, 0.7], [0.1, 2.4, -0.2, 0.5, 0.6], [-0.95, 2.95, 0.0, 0.52, 0.6],
  [-0.2, 3.1, 0.45, 0.48, 0.55], [-1.7, 2.65, 1.05, 0.36, 0.42], [0.35, 2.9, 0.35, 0.4, 0.48], [-0.6, 2.15, 1.1, 0.4, 0.42],
  [-0.4, 3.45, -0.05, 0.36, 0.4],
]

/**
 * L'érable du Japon (momiji) penché au-dessus du bassin, rouge et orange : ses feuilles tombent doucement, un peu plus
 * quand on écoute le jardin (les oiseaux le jour, les grillons la nuit).
 */
export function Maple() {
  const g = useRef<Group>(null!), leaves = useParticles(), since = useRef(0)
  useSquash('maple', g)
  useFrame((_, delta) => {
    if (reduceMotion) return
    since.current += Math.min(delta, 0.05)
    const every = isActive(useStore.getState(), 'maple') ? 0.6 : 1.6
    if (since.current > every) {
      since.current = 0
      const [x, y, z, w] = CANOPY[(Math.random() * CANOPY.length) | 0]
      leaves.emit(leafTex, 2.75 + x + rand(-w, w) * 0.7, y, -2.75 + z + rand(-w, w) * 0.7, { size: 0.13, life: 5.5, vy: -0.42, sway: 0.25, peak: 1 })
    }
  })
  return (
    <>
      <group ref={g} userData={{ id: 'maple' }} position={[2.75, 0, -2.75]}>
        {/* le tronc qui s'incline vers le bassin, deux branches */}
        <Part geo={cyl(0.07, 0.13, 1.5, 12)} m={O.bark} p={[-0.1, 0.72, 0.05]} rotation-z={0.15} />
        <Part geo={cyl(0.05, 0.075, 1.2, 10)} m={O.bark} p={[-0.55, 1.8, 0.25]} rotation={[0.25, 0, 0.75]} />
        <Part geo={cyl(0.04, 0.06, 1.0, 10)} m={O.bark} p={[-0.11, 1.95, 0.05]} rotation-z={-0.2} />
        <Part geo={cyl(0.025, 0.04, 0.8, 8)} m={O.bark} p={[-1.09, 2.19, 0.43]} rotation={[0.6, 0, 1.0]} />
        <Part geo={cyl(0.025, 0.035, 0.7, 8)} m={O.bark} p={[-0.72, 2.09, 0.16]} rotation={[-0.3, 0, 0.5]} />
        {/* les racines qui affleurent */}
        {[0.4, 2.2, 4.1].map((a, i) => (
          <Part key={i} geo={cyl(0.02, 0.05, 0.36, 8)} m={O.bark} p={[Math.cos(a) * 0.14, 0.04, Math.sin(a) * 0.14]} rotation={[-Math.sin(a) * 1.3, 0, Math.cos(a) * 1.3]} castShadow={false} />
        ))}
        {CANOPY.map(([x, y, z, w, h], i) => (
          <Foliage key={i} v={i} p={[x, y, z]} s={[w, h, w * 0.9]} ry={i * 2.1} m={O.mapleF[i % 4]} shadow={i % 2 === 0} />
        ))}
        <Rock v={7} p={[0, -0.03, 0]} s={[0.5, 0.05, 0.44]} m={O.moss} shadow={false} />
      </group>
      <group ref={leaves.group} />
    </>
  )
}
