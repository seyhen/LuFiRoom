import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { AdditiveBlending, SpriteMaterial, type Group } from 'three'
import { smooth } from '../../../math'
import { mood, reduceMotion } from '../../anim'
import { LIVE, Static } from '../../Static'
import { Part, cyl, type V3 } from '../../parts'
import { gummy } from '../../materials'
import { glowTex } from '../../textures'
import { SkyFadeClock } from '../../outdoor'
import { Foliage } from '../../nature/Foliage'
import { treehouse } from '../../../rooms/treehouse'
import { GlowPoints } from '../../objects/GlowPoints'
import { T } from '../materials'
import { WOOD, useBaked } from '../baked'
import { BRIDGE, DECK } from '../layout'
import { Hills } from './Hills'
import { Flautist } from './Flautist'
import { Life } from './Life'

// Le dehors de la cabane perchée : un pont de corde file au-dessus des cimes jusqu'à une vigie dans le chêne voisin (un petit
// plancher rond, un garde-corps, un toit pointu de bardeaux, une longue-vue, un fanion), des bocaux-lanternes pendus aux cordes
// qui s'allument le soir, et une balançoire-pneu sous une branche du voisin. Tout ce qui ne luit ni ne pousse est un modèle Blender
// (`bridge`, `nest`, `tire`) ; le feuillage, le verre des bocaux, le flûtiste et le lointain restent dans le code.

/** La vigie : le pied du chêne voisin, le plancher. */
const NEST = { x: 7.0, z: -1.9, y: 0.35, r: 1.05 }
/** Les deux bouts du pont : au bord droit de notre plancher, au milieu de l'ouverture du garde-corps (derrière l'échelle), et sur le plancher de la vigie. */
const A: V3 = [DECK.x1 + 0.05, -0.02, (BRIDGE.z0 + BRIDGE.z1) / 2], B: V3 = [NEST.x - NEST.r + 0.05, NEST.y, NEST.z + 0.1]
const SAG = 0.55

const at = (t: number, dy = 0, dz = 0): V3 => [A[0] + (B[0] - A[0]) * t, A[1] + (B[1] - A[1]) * t - SAG * Math.sin(Math.PI * t) + dy, A[2] + (B[2] - A[2]) * t + dz]

const lanternGlass = gummy(0xfff2cc, { roughness: 0.15, clearcoat: 1, emissive: 0xffc070, emissiveIntensity: 0.1 })
const glow = new SpriteMaterial({ map: glowTex, color: 0xffcf80, transparent: true, opacity: 0, depthWrite: false, blending: AdditiveBlending })

/** Le pont de corde (modèle Blender `bridge`) : planches, cordes porteuses, mains courantes, suspentes, montures des bocaux. */
function RopeBridge() {
  const { geo, m } = useBaked('bridge', { roughness: 0.75, clearcoat: 0.1, sheen: 0.2 }, 1.05)
  return <Part geo={geo} m={m} castShadow={false} />
}

/** Le verre d'un bocal-lanterne pendu à la main courante (sa ficelle et son couvercle sont dans `bridge`) : il luit le soir. */
function JarLantern({ t, dz }: { t: number; dz: number }) {
  const p = at(t, 0.75, dz)
  return <Part geo={cyl(0.055, 0.05, 0.11, 14)} m={lanternGlass} p={[p[0], p[1] - 0.28, p[2]]} castShadow={false} />
}

/**
 * La vigie dans le chêne voisin (modèle Blender `nest`) : tronc noueux, branches, plancher rond, balustres, toit pointu d'écailles de
 * bardeaux, longue-vue, caisse et lanterne, branche basse de la balançoire ; et le houppier du chêne voisin (feuillage partagé).
 */
function Nest() {
  const { x, z, y } = NEST
  const { geo, m } = useBaked('nest', WOOD, 1.06)
  return (
    <group>
      <Part geo={geo} m={m} />
      {/* le houppier du chêne voisin : de gros lobes en deux étages, derrière et au-dessus (jamais devant la vigie) */}
      <Foliage v={2} p={[x - 1.0, y + 2.0, z - 1.3]} s={[1.6, 1.05, 1.4]} m={T.oak} shadow={false} />
      <Foliage v={4} p={[x + 1.3, y + 1.8, z - 1.0]} s={[1.4, 0.95, 1.2]} m={T.oakLight} shadow={false} />
      <Foliage v={1} p={[x + 0.2, y + 3.0, z - 1.5]} s={[1.5, 0.9, 1.3]} m={T.oakDeep} shadow={false} />
      <Foliage v={3} p={[x - 0.2, y + 2.2, z - 2.2]} s={[1.8, 1.1, 1.3]} m={T.oakDeep} shadow={false} />
      <Foliage v={0} p={[x + 2.1, y + 2.5, z - 2.0]} s={[1.2, 0.85, 1.1]} m={T.oak} shadow={false} />
      <Foliage v={5} p={[x - 2.1, y + 3.0, z - 2.4]} s={[1.3, 0.85, 1.1]} m={T.oakLight} shadow={false} />
      {/* un bouquet plus bas sur le tronc, sous le plancher */}
      <Foliage v={2} p={[x + 0.7, y - 1.5, z - 0.8]} s={[1.0, 0.65, 0.9]} m={T.oakDeep} shadow={false} />
    </group>
  )
}

/** La balançoire-pneu sous une branche du voisin, qui se balance doucement. */
function TireSwing() {
  const g = useRef<Group>(null!), ph = useRef(0)
  const top: V3 = [NEST.x + 1.3, NEST.y - 0.25, NEST.z + 1.0]
  const { geo, m } = useBaked('tire', { roughness: 0.6, clearcoat: 0.2, sheen: 0.1 }, 1.05)
  useFrame((_, dt) => {
    if (!reduceMotion) ph.current += Math.min(dt, 0.05) * 1.1
    g.current.rotation.z = Math.sin(ph.current) * 0.08
    g.current.rotation.x = Math.sin(ph.current * 0.7) * 0.05
  })
  // la branche basse qui la porte est dans le modèle `nest`
  return (
    <group ref={g} position={top} userData={LIVE}>
      <Part geo={geo} m={m} />
    </group>
  )
}

/** Le joueur de flûte : debout sur les planches, entre les deux mains courantes, à un tiers du pont. */
const FLAUTIST = at(0.36)
const LANTERNS: [number, number][] = [[0.22, 0.36], [0.5, -0.36], [0.78, 0.36]]

export function Surroundings() {
  useFrame(() => {
    const k = Math.min(1, smooth(mood.night) + mood.rain * 0.2)
    lanternGlass.emissiveIntensity = 0.1 + k * 1.8
    glow.opacity = k * 0.8
  })
  return (
    <>
      <SkyFadeClock room={treehouse} />
      <Static>
        <RopeBridge />
        {LANTERNS.map(([t, dz]) => <JarLantern key={t} t={t} dz={dz} />)}
        <Nest />
      </Static>
      <GlowPoints points={LANTERNS.map(([t, dz]): V3 => { const p = at(t, 0.75, dz); return [p[0], p[1] - 0.28, p[2] + 0.05] })} color={0xffcf80} size={0.55} level={() => glow.opacity} />
      <Hills />
      <Life />
      <TireSwing />
      <Flautist at={[FLAUTIST[0], FLAUTIST[1] + 0.04, FLAUTIST[2]]} />
    </>
  )
}
