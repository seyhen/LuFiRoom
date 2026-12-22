import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { AdditiveBlending, LatheGeometry, Vector2, type Group, type Mesh, type PointLight, type Sprite } from 'three'
import { TAU, smooth } from '../../math'
import { Part, SPH, cyl, noRay } from '../parts'
import { mood, reduceMotion, useSquash } from '../anim'
import { glowTex } from '../textures'
import { Steam } from '../objects/Steam'
import { LIVE } from '../Static'
import { Hourglass } from './Hourglass'
import { T } from './materials'
import { useTrain } from './models'
import { Vessel, innerR } from '../igloo/Vessel'

const TOP = 1.0, Z = -2.68
/** L'abat-jour plissé : seize plis en côtes, plus large en bas, un bord roulé ; ouvert en haut et en bas. */
const SHADE = (() => {
  const g = new LatheGeometry([[0.2, 0], [0.212, 0.008], [0.205, 0.02], [0.125, 0.22], [0.118, 0.232], [0.11, 0.225]].map(([x, y]) => new Vector2(x, y)), 64)
  const p = g.attributes.position
  for (let i = 0; i < p.count; i++) {
    const x = p.getX(i), z = p.getZ(i), a = Math.atan2(z, x), k = 1 + 0.045 * Math.cos(a * 16)
    p.setXYZ(i, x * k, p.getY(i), z * k)
  }
  g.computeVertexNormals()
  return g
})()

/** La lampe de table à abat-jour plissé bordeaux, frangé : la lumière du compartiment, jour / nuit. */
function TableLamp() {
  const g = useRef<Group>(null!), light = useRef<PointLight>(null!), berth = useRef<PointLight>(null!), glow = useRef<Sprite>(null!), fringe = useRef<Group>(null!)
  const [base, baseM] = useTrain('lamp', 'glossy')
  useSquash('lamp', g)
  useFrame(({ clock }) => {
    const e = smooth(mood.night)
    light.current.intensity = (0.25 + e * 1.55) * Math.PI // × π : voir materials.ts
    berth.current.intensity = e * 0.9 * Math.PI
    T.shade.emissiveIntensity = 0.12 + e * 0.75
    glow.current.material.opacity = 0.15 + e * 0.6
    if (!reduceMotion) fringe.current.rotation.z = Math.sin(clock.elapsedTime * 2.1) * 0.03
  })
  return (
    <group ref={g} userData={{ id: 'lamp' }} position={[-0.05, TOP, Z]}>
      {/* le pied de laiton tourné (lamp.py) ; l'abat-jour plissé, ses glands et l'ampoule s'allument : ils restent ici */}
      <Part geo={base} m={baseM} />
      <Part geo={SHADE} m={T.shade} p={[0, 0.35, 0]} />
      <group ref={fringe} userData={LIVE} position={[0, 0.34, 0]}>
        {Array.from({ length: 12 }, (_, i) => {
          const a = (i / 12) * TAU
          return (
            <group key={i} position={[Math.cos(a) * 0.205, 0, Math.sin(a) * 0.205]}>
              <Part geo={cyl(0.008, 0.012, 0.035, 6)} m={T.gold} p={[0, -0.005, 0]} castShadow={false} />
              <Part geo={SPH} m={T.gold} scale={[0.016, 0.022, 0.016]} p={[0, -0.035, 0]} castShadow={false} />
            </group>
          )
        })}
      </group>
      <mesh geometry={SPH} material={T.bulb} scale={0.04} position={[0, 0.4, 0]} />
      <pointLight ref={light} color={0xffb36a} intensity={0} distance={8} decay={1.5} position={[0, 0.32, 0.25]} />
      {/* les appliques de lecture des couchettes, allumées avec elle */}
      <pointLight ref={berth} color={0xffc08a} intensity={0} distance={6} decay={1.5} position={[-2.0, 0.6, 1.0]} />
      <sprite ref={glow} scale={1.4} position={[0, 0.42, 0.05]} raycast={noRay}>
        <spriteMaterial map={glowTex} blending={AdditiveBlending} transparent depthWrite={false} opacity={0} />
      </sprite>
    </group>
  )
}

/** Le verre de thé dans son porte-verre ciselé (du décor) : il fume, et la cuillère tremble avec le train. */
function TeaGlass() {
  const spoon = useRef<Mesh>(null!), on = useRef(true)
  useFrame(({ clock }) => {
    if (reduceMotion) return
    const t = clock.elapsedTime, k = 0.3
    spoon.current.rotation.z = 0.18 + Math.sin(t * 23) * 0.04 * k + Math.sin(t * 7.1) * 0.03 * k
  })
  return (
    <group position={[0.75, TOP, Z + 0.05]}>
      {/* plus gros que nature : la soucoupe, le porte-verre ciselé et la rondelle de citron sont dans table.py ; ici le verre, le thé, la cuillère */}
      <group scale={1.4}>
        {/* le verre est ouvert : le thé s'arrête sous le bord, la cuillère plonge dedans et dépasse */}
        <Vessel p={[0, 0.07, 0]} rt={0.064} rb={0.052} h={0.15} m={T.glass} inner={T.glassIn} t={0.004} />
        <Part geo={cyl(innerR(0.064, 0.052, 0.15, 0.12, 0.004), innerR(0.064, 0.052, 0.15, 0, 0.004), 0.12, 18)} m={T.tea} p={[0, 0.136, 0]} castShadow={false} />
        <mesh ref={spoon} userData={LIVE} geometry={cyl(0.004, 0.004, 0.17, 5)} material={T.brass} position={[-0.02, 0.17, 0]} rotation-z={0.18} />
        <TeaSteam on={on} />
      </group>
    </group>
  )
}

function TeaSteam({ on }: { on: { current: boolean } }) {
  const g = useRef<Group>(null!)
  useFrame(() => void (g.current.visible = on.current))
  return (
    <group ref={g}>
      <Steam at={[0, 0.2, 0]} every={0.7} />
    </group>
  )
}

/**
 * La tablette sous la fenêtre (table.py) : plateau d'acajou à galerie, consoles, chemin de lin festonné, porte-verre, assiette et croissant,
 * confiture, soliflore et sa rose, billet, montre de gousset ; la lampe, le verre de thé et le sablier restent ici (ils bougent ou s'allument).
 */
export function Table() {
  const [geo, m] = useTrain('table', 'glossy')
  return (
    <>
      <Part geo={geo} m={m} p={[0.9, 0, Z]} />
      <TableLamp />
      <TeaGlass />
      {/* le sablier, plus loin sur la tablette, entre le thé et le bord */}
      <Hourglass position={[1.78, TOP, Z + 0.04]} />
    </>
  )
}
