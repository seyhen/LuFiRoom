import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { AdditiveBlending, CylinderGeometry, DoubleSide, type Group, type PointLight, type Sprite } from 'three'
import { smooth } from '../../math'
import { Part, SPH, cyl, noRay } from '../parts'
import { mood, reduceMotion, useSquash } from '../anim'
import { glowTex } from '../textures'
import { LIVE, Static } from '../Static'
import { S } from './materials'
import { useBaked, METAL, WOODY } from './baked'
import { FISH_BODY, FISH_MAT, FISH_TAIL, FishEyes } from './Creatures'

/** La table ronde : son centre au sol et la hauteur du plateau. */
export const TABLE = { x: 0.8, z: -0.5, top: 0.8 }
// L'abat-jour : une demi-gouttière de verre vert, ouverte vers le bas et vers l'avant.
const shade = new CylinderGeometry(0.1, 0.1, 0.36, 20, 1, true, -Math.PI * 0.1, Math.PI * 1.2).rotateZ(Math.PI / 2)
const shadeMat = S.lampGlass.clone()
shadeMat.side = DoubleSide

/** La lampe de banquier : pied de laiton, tige, abat-jour vert bouteille, chaînette. Elle fait basculer jour / nuit et éclaire la table. */
function BankerLamp() {
  const g = useRef<Group>(null!), light = useRef<PointLight>(null!), glow = useRef<Sprite>(null!)
  useSquash('lamp', g)
  const model = useBaked('lamp', METAL)
  useFrame(({ clock }) => {
    const e = smooth(mood.night), f = 1 + (reduceMotion ? 0 : Math.sin(clock.elapsedTime * 5.3) * 0.012)
    light.current.intensity = e * 1.7 * f * Math.PI
    shadeMat.emissiveIntensity = 0.05 + e * 0.95
    glow.current.material.opacity = e * 0.7
  })
  return (
    <group ref={g} userData={{ id: 'lamp' }} position={[TABLE.x - 0.2, TABLE.top, TABLE.z - 0.05]} rotation-y={0.55}>
      <Static>
      <Part geo={model.geo} m={model.m} />
      {/* l'abat-jour de verre vert, couché le long de x, qui s'allume (le pied, la tige et les joues sont dans le modèle) */}
      <mesh geometry={shade} material={shadeMat} position={[0, 0.48, 0]} castShadow />
      </Static>
      <pointLight ref={light} color={0xffd9a0} intensity={0} distance={6} decay={1.5} position={[0, 0.45, 0.14]} />
      <sprite ref={glow} scale={1.5} position={[0, 0.45, 0.1]} raycast={noRay}>
        <spriteMaterial map={glowTex} color={0xbfffd0} blending={AdditiveBlending} transparent depthWrite={false} opacity={0} />
      </sprite>
    </group>
  )
}

/**
 * Deux poissons rouges qui tournent dans le bocal, dans le même sens et toujours face à face sur le cercle (ils ne se croisent
 * jamais) ; petits (échelle 0,7), au milieu de l'eau, loin de la paroi et au-dessus de l'algue. L'eau est dans `Part`s, eux seuls bougent.
 */
function Goldfish() {
  const fish = useRef<Group[]>([]), ph = useRef(0)
  useFrame(({ clock }, delta) => {
    const t = reduceMotion ? 0 : clock.elapsedTime
    if (!reduceMotion) ph.current += Math.min(delta, 0.05) * 0.6
    fish.current.forEach((f, i) => {
      const a = ph.current + i * Math.PI, r = 0.05 + i * 0.01
      f.position.set(Math.cos(a) * r, 0.155 + i * 0.03 + Math.sin(t * 0.8 + i * 3) * 0.01, Math.sin(a) * r)
      f.rotation.y = -a - Math.PI / 2
      f.children[1].rotation.y = Math.sin(t * 8 + i) * 0.4
    })
  })
  return (
    <group userData={LIVE}>
      {[0, 1].map((i) => (
        <group key={i} ref={(el) => void (el && (fish.current[i] = el))} scale={0.7}>
          <mesh geometry={FISH_BODY} material={FISH_MAT} />
          <group position={[-0.055, 0, 0]}>
            <mesh geometry={FISH_TAIL} material={FISH_MAT} />
          </group>
          <FishEyes />
        </group>
      ))}
    </group>
  )
}

/**
 * La table ronde du carré, sur son pied de laiton : la lampe de banquier, un bocal à poissons rouges (sable, rocaille, algue), un
 * livre de bord ouvert et une tasse. Le plateau est d'acajou ; on le contourne en tournant sur le tapis.
 */
export function Table() {
  const { x, z, top } = TABLE
  const model = useBaked('table', WOODY)
  return (
    <>
      <Part geo={model.geo} m={model.m} p={[x, 0, z]} />
      <BankerLamp />
      {/* le bocal : l'eau et le verre (le socle, le sable, la rocaille et l'algue sont dans le modèle) ; deux poissons rouges */}
      <group position={[x + 0.24, top, z + 0.12]}>
        <Part geo={SPH} m={S.bowl} scale={[0.155, 0.135, 0.155]} p={[0, 0.17, 0]} castShadow={false} />
        <Part geo={SPH} m={S.glass} scale={[0.17, 0.15, 0.17]} p={[0, 0.17, 0]} castShadow={false} />
        <Part geo={cyl(0.075, 0.07, 0.014, 18)} m={S.glass} p={[0, 0.3, 0]} castShadow={false} />
      <Goldfish />
      </group>
    </>
  )
}
