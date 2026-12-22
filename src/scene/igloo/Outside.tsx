import { useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { AdditiveBlending, type Sprite } from 'three'
import { rand, smooth } from '../../math'
import { Batch, Part, SPH, noRay } from '../parts'
import { LIVE } from '../Static'
import { mood, reduceMotion } from '../anim'
import { glowTex } from '../textures'
import { seeded } from '../paint'
import { I } from './materials'
import { SPH_LO } from './spheres'
import { along, polar } from './IglooShell'
import { useBaked, SOFTY, WOODY } from './models'

/**
 * Le traîneau de l'expédition, garé au bord de l'île à droite : deux patins de bois relevés devant, les montants et le plateau,
 * le chargement sous une bâche kaki sanglée, une pelle à neige, la corde de trait enroulée devant.
 */
export function Sled({ a }: { a: number }) {
  // le modèle Blender (scripts/blender/igloo/sled.py) : patins, montants, plateau, bâche sanglée, tapis roulé, pelle, corde lovée
  const [geo, m] = useBaked('sled', WOODY)
  return (
    <group position={polar(a, 3.55, 0)} rotation-y={along(a)}>
      <Part geo={geo} m={m} />
    </group>
  )
}

/** Un sapin chargé de neige (modèle Blender fir.py, 2 m) : cinq étages de rameaux arrondis coiffés de neige, la congère au pied. */
export function Fir({ a, r, h = 2, ry = 0 }: { a: number; r: number; h?: number; ry?: number }) {
  const [geo, m] = useBaked('fir', SOFTY)
  return <mesh geometry={geo} material={m} position={polar(a, r, 0)} rotation-y={ry} scale={h / 2} castShadow receiveShadow />
}

/**
 * La lanterne de neige, au devant de l'île : une pyramide de boules de neige posées en rangs (on en fait sur le pas de la porte, les
 * soirs d'hiver), une bougie dedans dont la lueur passe entre les boules. Elle luit doucement le jour, chaudement la nuit.
 */
export function SnowLantern({ a }: { a: number }) {
  const glow = useRef<Sprite>(null!), ph = useRef(rand(0, 9))
  // le modèle Blender (snowlantern.py) ; sa lueur (orange, de sa propre texture) est animée ici
  const [geo, m] = useBaked('snowlantern', { ...SOFTY, emissive: 0xffa458 }, 1.03, -1)
  useFrame((_, delta) => {
    if (!reduceMotion) ph.current += Math.min(delta, 0.05) * 5
    const n = smooth(mood.night), f = 1 + Math.sin(ph.current) * 0.06
    glow.current.material.opacity = (0.2 + n * 0.7) * f
    m.emissiveIntensity = (0.04 + n * 0.42) * f
  })
  return (
    <group position={polar(a, 3.55, 0)}>
      <mesh geometry={geo} material={m} castShadow receiveShadow />
      <Part geo={SPH} m={I.flame} scale={[0.02, 0.04, 0.02]} p={[0, 0.12, 0]} castShadow={false} />
      {/* la lueur, un peu devant la pyramide (côté caméra) : derrière les boules, on ne la verrait pas */}
      <sprite ref={glow} scale={1.5} position={[0.28, 0.32, 0.28]} raycast={noRay} userData={LIVE}>
        <spriteMaterial map={glowTex} color={0xffb36a} blending={AdditiveBlending} transparent depthWrite={false} opacity={0} />
      </sprite>
    </group>
  )
}

/**
 * La petite lanterne pendue au bâton de ski, près de l'entrée (les skis, les bâtons et le corps de la lanterne sont dans le modèle
 * `yard`) : son verre et sa lueur, qui éclaire le pas de la porte le soir.
 */
export function Skis({ a }: { a: number }) {
  const glow = useRef<Sprite>(null!)
  useFrame(() => {
    glow.current.material.opacity = 0.1 + smooth(mood.night) * 0.6
  })
  return (
    <group position={polar(a, 3.62, 0)} rotation-y={Math.PI / 4}>
      <group position={[0.15, 1.0, 0.12]}>
        <Part geo={SPH} m={I.lampGlass} scale={[0.045, 0.06, 0.045]} p={[0, 0.03, 0]} castShadow={false} />
        <sprite ref={glow} scale={0.9} position={[0, 0.03, 0.05]} raycast={noRay} userData={LIVE}>
          <spriteMaterial map={glowTex} color={0xffb36a} blending={AdditiveBlending} transparent depthWrite={false} opacity={0} />
        </sprite>
      </group>
    </group>
  )
}

/** Les traces de pas dans la neige, du bord de l'île jusqu'à l'entrée du tunnel : des creux ovales bleutés, gauche, droite. */
export function Footprints({ a0, a1, r0, r1 }: { a0: number; a1: number; r0: number; r1: number }) {
  const items = useMemo(() => {
    const out: { p: [number, number, number]; s: [number, number, number]; r: [number, number, number] }[] = []
    const n = 14, rnd = seeded(31)
    for (let i = 0; i < n; i++) {
      const t = i / (n - 1), a = a0 + (a1 - a0) * t, r = r0 + (r1 - r0) * t, side = i % 2 ? 1 : -1
      const [x, , z] = polar(a, r + side * 0.07, 0), yaw = along(a) + (a1 > a0 ? Math.PI : 0)
      out.push({ p: [x, 0.0015, z], s: [0.075, 0.004, 0.042], r: [0, yaw + (rnd() - 0.5) * 0.25, 0] })
    }
    return out
  }, [a0, a1, r0, r1])
  return <Batch geo={SPH_LO} m={I.snowShade} items={items} />
}
