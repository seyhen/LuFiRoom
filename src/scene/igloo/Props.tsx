import { useLayoutEffect, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { AdditiveBlending, type Group, type Mesh } from 'three'
import { isActive, useStore } from '../../state/store'
import { Part, SPH, cyl, noRay, rbox, type V3 } from '../parts'
import { LIVE } from '../Static'
import { reduceMotion, useParticles } from '../anim'
import { glowTex, mistTex } from '../textures'
import { rand } from '../../math'
import { I } from './materials'
import { BENCH, along, polar } from './IglooShell'
import { useBaked, SOFTY, WOODY, GLOSSY } from './models'

/** L'angle qui fait regarder un objet vers le centre de l'igloo depuis la direction `a` (degrés). */
export const facing = (a: number) => Math.atan2(-Math.cos((a * Math.PI) / 180), -Math.sin((a * Math.PI) / 180))

/**
 * Le couchage sur la banquette de neige, en couches comme au bivouac : une peau de mouton découpée, le tapis de mousse à côtes,
 * le sac de couchage momie (rouille, ses boudins gonflés, sa fermeture éclair sur le flanc, sa capuche doublée de flanelle à
 * carreaux et son cordon à deux arrêts, l'oreiller de laine dedans), la couverture de laine rayée jetée sur les pieds, et posés
 * dessus le livre ouvert retourné et la frontale.
 */
export function Bedding() {
  const h = BENCH.h
  const [sheep, sheepM] = useBaked('sheepskin', SOFTY)
  // le modèle Blender (bedding.py) : tapis, sac, capuche, oreiller, couverture rayée, livre, frontale
  const [bed, bedM] = useBaked('bedding', SOFTY)
  return (
    <>
      {/* la peau de mouton, découpée (la même forme que la peau de renne du sol), à plat sur la banquette */}
      <group position={polar(224, 2.43, h)} rotation-y={along(224)}>
        <mesh geometry={sheep} material={sheepM} position={[0, -0.003, 0]} receiveShadow />
      </group>
      <group position={polar(232, 2.45, h + 0.032)} rotation-y={along(232)}>
        <mesh geometry={bed} material={bedM} castShadow receiveShadow />
      </group>
    </>
  )
}

/** Les peaux au sol : une grande peau de renne au milieu, où dort le chien. */
export function Rugs() {
  // le modèle Blender (hide.py) : épais, le bord roulé, les pattes rondes ; son dessus est à ~0,03 (le husky s'y couche)
  const [geo, m] = useBaked('reindeer', SOFTY)
  return <mesh geometry={geo} material={m} position={[-1.05, -0.006, 0.25]} rotation-y={0.5} receiveShadow />
}

/**
 * Le réchaud de camp au milieu, sur une planchette : son brûleur, sa petite flamme bleue, la casserole cabossée où fond la neige,
 * son couvercle, et la vapeur qui s'en échappe en brume douce.
 */
export function Stove({ position }: { position: V3 }) {
  const [geo, m] = useBaked('stove', GLOSSY)
  const steam = useParticles(), since = useRef(0), flame = useRef<Mesh>(null!), ph = useRef(0)
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), on = isActive(useStore.getState(), 'stove') // le son joue : le gaz souffle plus fort, plus de vapeur
    if (!reduceMotion) {
      ph.current += dt * 9
      since.current += dt
      if (since.current > (on ? 0.55 : 1.3)) {
        since.current = 0
        steam.emit(mistTex, position[0] + rand(-0.05, 0.05), position[1] + 0.48, position[2] + rand(-0.04, 0.04), { size: 0.3, life: 3, vy: 0.16, sway: 0.04, grow: 1.4, peak: 0.35, soft: true })
      }
    }
    flame.current.scale.y = (on ? 1.5 : 1) + Math.sin(ph.current) * (on ? 0.25 : 0.15)
  })
  return (
    <>
      <group position={position}>
        {/* le modèle Blender (stove.py) : planchette, brûleur, pattes, casserole ouverte (la neige dedans, la cuillère), couvercle, anse, cartouche, tuyau, allumettes */}
        <Part geo={geo} m={m} />
        {/* la flamme bleue, au-dessus de la tête du brûleur */}
        <mesh ref={flame} position={[0, 0.17, 0]} userData={LIVE} raycast={noRay}>
          <cylinderGeometry args={[0.055, 0.04, 0.03, 16, 1, true]} />
          <meshBasicMaterial color={0x6ab0ff} transparent opacity={0.7} />
        </mesh>
      </group>
      <group ref={steam.group} />
    </>
  )
}

/** La caisse de vivres au fond à droite, ses planches et son couvercle de corde : la lampe tempête est posée dessus. */
export function SupplyCrate({ position, ry = 0, top = 0.5 }: { position: V3; ry?: number; top?: number }) {
  // le modèle Blender (supplycrate.py, dessus à 0,5) : lattes, couvercle, sangles, poignées de corde ; le pochoir peint reste ici
  const [geo, m] = useBaked('supplycrate', WOODY)
  return (
    <group position={position} rotation-y={ry} scale={top / 0.5}>
      <Part geo={geo} m={m} />
      <mesh material={I.stencil} position={[0, 0.25, 0.218]}>
        <planeGeometry args={[0.44, 0.22]} />
      </mesh>
    </group>
  )
}

/**
 * Une niche creusée dans la paroi au-dessus de la banquette, une bougie dedans : sa petite lueur chaude sur la neige. Pas de
 * lumière (la lampe tempête suffit) : un halo seulement.
 */
export function IceNiche({ a, y }: { a: number; y: number }) {
  const g = useRef<Group>(null!), glow = useRef<{ material: { opacity: number } }>(null!), ph = useRef(rand(0, 9))
  const r = Math.sqrt(3.0 * 3.0 - y * y) - 0.03
  useLayoutEffect(() => g.current.lookAt(0, y * 0.6, 0), [y])
  useFrame((_, delta) => {
    if (!reduceMotion) ph.current += Math.min(delta, 0.05) * 6
    glow.current.material.opacity = 0.55 + Math.sin(ph.current) * 0.06
  })
  return (
    <group ref={g} position={polar(a, r, y)} userData={LIVE}>
      {/* le creux, plus bleu, avec son petit rebord */}
      <mesh material={I.niche} position={[0, 0, 0.03]}>
        <circleGeometry args={[0.2, 24]} />
      </mesh>
      <Part geo={rbox(0.36, 0.04, 0.12, 0.02)} m={I.snow} p={[0, -0.16, 0.08]} castShadow={false} />
      {/* la bougie et sa flamme */}
      <Part geo={cyl(0.035, 0.035, 0.12, 14)} m={I.wool} p={[0, -0.08, 0.09]} castShadow={false} />
      <Part geo={SPH} m={I.flame} scale={[0.014, 0.03, 0.014]} p={[0, 0.0, 0.09]} castShadow={false} />
      <sprite ref={glow as never} scale={0.55} position={[0, 0.0, 0.13]} raycast={noRay}>
        <spriteMaterial map={glowTex} blending={AdditiveBlending} transparent depthWrite={false} opacity={0.5} />
      </sprite>
    </group>
  )
}

/**
 * L'équipement le long de la paroi, un seul modèle Blender (gear.py, dans le repère de la scène) : le sac d'expédition et son piolet
 * sanglé, les raquettes appuyées, la patère (le bonnet, la corde lovée), le bidon d'eau et le tapis roulé, le piolet contre la banquette.
 */
export function Gear() {
  const [geo, m] = useBaked('gear', SOFTY)
  return <mesh geometry={geo} material={m} castShadow receiveShadow />
}
