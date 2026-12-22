import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group } from 'three'
import { smooth } from '../../../math'
import { mood, reduceMotion } from '../../anim'
import { LIVE } from '../../Static'
import { Part, SPH_LO, noRay, rbox, type V3 } from '../../parts'
import { GlowPoints } from '../../objects/GlowPoints'
import { useToy } from '../models'
import { O } from './materials'

// Ce qui vit sur les toits voisins : tout l'immobile (climatiseurs, cheminées, verrière, potager, pigeonnier, charpente du panneau, châteaux d'eau,
// escaliers de secours, coin bronzette…) est un seul modèle Blender dans les coordonnées de la pièce (scripts/blender/roof/gear.py). Ici, seulement
// ce qui tourne, ce qui s'éclaire et l'affiche : leurs places sont celles du script.

/** Une pièce qui tourne sur elle-même autour de y (pales, turbine), à `rate` tours par seconde. */
function Spin({ rate, name, p }: { rate: number; name: 'fan' | 'turbine'; p: V3 }) {
  const g = useRef<Group>(null!), geo = useToy(name)
  useFrame((_, dt) => { if (!reduceMotion) g.current.rotation.y += Math.min(dt, 0.05) * rate * Math.PI * 2 })
  return <group ref={g} userData={LIVE} position={p}><Part geo={geo} m={O.toy} castShadow={false} /></group>
}

const FANS: V3[] = [[-6.0, -2.3, -3.0], [1.8, -1.5, -4.8], [4.75, -1.75, -0.2], [6.25, -1.75, -0.05]]
const TURBINES: V3[] = [[6.6, -2.0, -5.4], [8.6, -1.75, -1.6], [-5.0, -2.55, 6.3]]

export function Gear() {
  return (
    <>
      <Part geo={useToy('gear')} m={O.toy} />
      {FANS.map(([x, y, z], i) => <Spin key={i} name="fan" rate={1.4 + (i % 2) * 0.3} p={[x, y + 0.76, z]} />)}
      {TURBINES.map(([x, y, z], i) => <Spin key={i} name="turbine" rate={0.45} p={[x, y + 0.79, z]} />)}
      {/* les deux pans de verre de la verrière, posés sous sa charpente ; ils s'éclairent du dedans le soir */}
      {[-1, 1].map((s) => (
        <Part key={s} geo={rbox(1.38, 0.02, 0.56, 0.008)} m={O.glass} p={[6.3, -1.75 + 0.455, -2.6 + s * 0.255]} rotation-x={s * 0.532} castShadow={false} />
      ))}
    </>
  )
}

const LAMPS = [-1.1, 0, 1.1], W = 3.4, H = 1.5, Y = 1.5

/**
 * L'affiche peinte du panneau sur le toit voisin (une tasse fumante, « COFFEE · day & night ») et les ampoules de ses trois lampes en col de
 * cygne, qui l'éclairent le soir ; cadre, jambes et passerelle sont dans le modèle. Tourné vers la caméra.
 */
export function Billboard({ p, ry = Math.PI / 4 }: { p: V3; ry?: number }) {
  return (
    <group position={p} rotation-y={ry}>
      <mesh position={[0, Y + H / 2 + 0.1, -0.13]} material={O.billboard} raycast={noRay}>
        <planeGeometry args={[W, H]} />
      </mesh>
      {LAMPS.map((x) => <Part key={x} geo={SPH_LO} m={O.bulb} p={[x, Y + H + 0.4, 0.34]} scale={0.055} castShadow={false} />)}
      <GlowPoints points={LAMPS.map((x): V3 => [x, Y + H + 0.36, 0.42])} color={0xffcf80} size={0.8} level={() => O.glow.opacity} />
    </group>
  )
}

/** La nuit, le dehors garde un peu de sa couleur (la lune seule le rendrait gris). */
export function GearGlow() {
  useFrame(() => void (O.toy.emissiveIntensity = 0.02 + smooth(mood.night) * 0.1))
  return null
}
