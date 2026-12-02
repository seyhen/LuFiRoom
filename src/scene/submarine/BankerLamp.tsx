import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { AdditiveBlending, CatmullRomCurve3, CylinderGeometry, BackSide, DoubleSide, TubeGeometry, Vector3, type Group, type PointLight, type Sprite } from 'three'
import { TAU, smooth } from '../../math'
import { Part, SPH, cyl, noRay, rbox } from '../parts'
import { mood, reduceMotion, useSquash } from '../anim'
import { glowTex } from '../textures'
import { LIVE, Static } from '../Static'
import { DOT, S } from './materials'
import { gummy } from '../materials'
import { Vessel } from '../igloo/Vessel'
import { lathe } from './turned'
import { FISH_BODY, FISH_MAT, FISH_TAIL, FishEyes } from './Creatures'

/** La table ronde : son centre au sol et la hauteur du plateau. */
export const TABLE = { x: 0.8, z: -0.5, top: 0.8 }
// La table : un plateau d'acajou à chant rond (lathe), un balustre de laiton à bagues, trois pieds cambrés qui finissent en boule.
const T_TOP = lathe([[0.0, TABLE.top - 0.06], [0.585, TABLE.top - 0.06], [0.625, TABLE.top - 0.05], [0.64, TABLE.top - 0.03], [0.625, TABLE.top - 0.008], [0.58, TABLE.top], [0.0, TABLE.top]], 44)
const T_STEM = lathe([[0.15, 0.1], [0.17, 0.14], [0.11, 0.2], [0.075, 0.28], [0.095, 0.34], [0.12, 0.38], [0.085, 0.43], [0.068, 0.5], [0.07, 0.62], [0.1, 0.7], [0.14, TABLE.top - 0.1], [0.2, TABLE.top - 0.07]], 24)
const T_LEG = new TubeGeometry(new CatmullRomCurve3([new Vector3(0.08, 0.34, 0), new Vector3(0.22, 0.27, 0), new Vector3(0.36, 0.14, 0), new Vector3(0.46, 0.06, 0), new Vector3(0.5, 0.04, 0)]), 16, 0.032, 8)
// la tasse : une soucoupe creuse tournée, la tasse ouverte (Vessel) et son café
const SAUCER = lathe([[0.0, 0], [0.04, 0], [0.07, 0.008], [0.08, 0.02], [0.073, 0.022], [0.066, 0.012], [0.0, 0.008]], 22)
const cupIn = S.cream.clone()
cupIn.side = BackSide
const coffee = gummy(0x4a2a1c, { roughness: 0.15, clearcoat: 0.9 })

// L'abat-jour : une demi-gouttière de verre vert, ouverte vers le bas et vers l'avant.
const shade = new CylinderGeometry(0.1, 0.1, 0.36, 20, 1, true, -Math.PI * 0.1, Math.PI * 1.2).rotateZ(Math.PI / 2)
const shadeMat = S.lampGlass.clone()
shadeMat.side = DoubleSide

/** La lampe de banquier : pied de laiton, tige, abat-jour vert bouteille, chaînette. Elle fait basculer jour / nuit et éclaire la table. */
function BankerLamp() {
  const g = useRef<Group>(null!), light = useRef<PointLight>(null!), glow = useRef<Sprite>(null!)
  useSquash('lamp', g)
  useFrame(({ clock }) => {
    const e = smooth(mood.night), f = 1 + (reduceMotion ? 0 : Math.sin(clock.elapsedTime * 5.3) * 0.012)
    light.current.intensity = e * 1.7 * f * Math.PI
    shadeMat.emissiveIntensity = 0.05 + e * 0.95
    glow.current.material.opacity = e * 0.7
  })
  return (
    <group ref={g} userData={{ id: 'lamp' }} position={[TABLE.x - 0.2, TABLE.top, TABLE.z - 0.05]} rotation-y={0.55}>
      <Static>
      <Part geo={cyl(0.13, 0.15, 0.04, 22)} m={S.brass} p={[0, 0.02, 0]} />
      <Part geo={cyl(0.1, 0.12, 0.05, 22)} m={S.brassDull} p={[0, 0.065, 0]} castShadow={false} />
      <Part geo={cyl(0.017, 0.022, 0.3, 10)} m={S.brass} p={[0, 0.22, 0]} />
      <Part geo={DOT} m={S.brass} scale={0.04} p={[0, 0.38, 0]} castShadow={false} />
      {/* le bras et l'abat-jour, couché le long de x, qui penche vers l'avant */}
      <group position={[0, 0.42, 0]} rotation-z={0.04}>
        <Part geo={cyl(0.012, 0.012, 0.1, 6)} m={S.brass} p={[0, -0.02, 0]} castShadow={false} />
        <mesh geometry={shade} material={shadeMat} position={[0, 0.06, 0]} castShadow />
        <Part geo={cyl(0.1, 0.1, 0.015, 20)} m={S.brass} p={[-0.18, 0.06, 0]} rotation-z={Math.PI / 2} castShadow={false} />
        <Part geo={cyl(0.1, 0.1, 0.015, 20)} m={S.brass} p={[0.18, 0.06, 0]} rotation-z={Math.PI / 2} castShadow={false} />
        <Part geo={rbox(0.26, 0.01, 0.02, 0.004)} m={S.brassDull} p={[0, -0.02, 0.06]} castShadow={false} />
      </group>
      {/* la chaînette d'interrupteur */}
      <Part geo={cyl(0.004, 0.004, 0.12, 4)} m={S.brassDull} p={[0.1, 0.33, 0.08]} castShadow={false} />
      <Part geo={DOT} m={S.brass} scale={0.014} p={[0.1, 0.27, 0.08]} castShadow={false} />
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
  return (
    <>
      <Part geo={T_TOP} m={S.wood} p={[x, 0, z]} />
      {/* un jonc de laiton au chant du plateau, un filet incrusté dessus, et la bague sous le plateau */}
      <Part m={S.brass} p={[x, top - 0.03, z]} rotation-x={Math.PI / 2} castShadow={false}>
        <torusGeometry args={[0.642, 0.011, 8, 56]} />
      </Part>
      <Part m={S.brass} p={[x, top + 0.002, z]} rotation-x={Math.PI / 2} scale={[1, 1, 0.3]} castShadow={false}>
        <torusGeometry args={[0.47, 0.006, 6, 56]} />
      </Part>
      <Part geo={T_STEM} m={S.brass} p={[x, 0, z]} />
      {[0, 1, 2].map((i) => {
        const a = (i / 3) * TAU + 0.4
        return (
          <group key={i} position={[x, 0, z]} rotation-y={-a}>
            <Part geo={T_LEG} m={S.brass} />
            <Part geo={SPH} m={S.brassDull} scale={[0.055, 0.045, 0.055]} p={[0.5, 0.045, 0]} castShadow={false} />
          </group>
        )
      })}
      <BankerLamp />
      {/* le bocal : sable, rocaille, algue ; eau et verre transparents ; deux poissons rouges */}
      <group position={[x + 0.24, top, z + 0.12]}>
        <Part geo={cyl(0.1, 0.12, 0.03, 20)} m={S.woodDark} p={[0, 0.015, 0]} castShadow={false} />
        <Part geo={SPH} m={S.bowl} scale={[0.155, 0.135, 0.155]} p={[0, 0.17, 0]} castShadow={false} />
        <Part geo={SPH} m={S.glass} scale={[0.17, 0.15, 0.17]} p={[0, 0.17, 0]} castShadow={false} />
        <Part geo={cyl(0.11, 0.11, 0.026, 20)} m={S.cream} p={[0, 0.045, 0]} castShadow={false} />
        <Part geo={DOT} m={S.steel} scale={[0.035, 0.025, 0.03]} p={[0.04, 0.06, 0.03]} castShadow={false} />
        {/* l'algue : trois rubans courts plantés contre la paroi du fond, sous la nage des poissons */}
        {[[-0.1, -0.05, 0.04, 0.25], [-0.075, -0.085, 0.034, -0.2], [-0.112, -0.012, 0.03, 0.5]].map(([px, pz, h, tilt], i) => (
          <Part key={i} geo={DOT} m={S.verdigris} scale={[0.009, h, 0.018]} p={[px, 0.058 + h * 0.9, pz]} rotation={[tilt * 0.4, 0.6 + i, tilt]} castShadow={false} />
        ))}
        <Part geo={cyl(0.075, 0.07, 0.014, 18)} m={S.glass} p={[0, 0.3, 0]} castShadow={false} />
        <Goldfish />
      </group>
      {/* un livre de bord ouvert et une tasse */}
      <group position={[x - 0.05, top, z + 0.3]} rotation-y={-0.3}>
        <Part geo={rbox(0.3, 0.025, 0.22, 0.01)} m={S.leatherDark} p={[0, 0.0125, 0]} castShadow={false} />
        <Part geo={rbox(0.14, 0.018, 0.2, 0.006)} m={S.paper} p={[-0.075, 0.034, 0]} rotation-z={0.06} castShadow={false} />
        <Part geo={rbox(0.14, 0.018, 0.2, 0.006)} m={S.paper} p={[0.075, 0.034, 0]} rotation-z={-0.06} castShadow={false} />
      </group>
      <group position={[x + 0.35, top, z - 0.28]}>
        <Part geo={SAUCER} m={S.cream} castShadow={false} />
        <Vessel p={[0, 0.012, 0]} rt={0.042} rb={0.032} h={0.07} m={S.cream} inner={cupIn} t={0.005} />
        <Part geo={cyl(0.037, 0.037, 0.004, 16)} m={coffee} p={[0, 0.068, 0]} castShadow={false} />
        <Part m={S.cream} p={[0.047, 0.05, 0]} castShadow={false}>
          <torusGeometry args={[0.022, 0.006, 6, 12, Math.PI * 1.2]} />
        </Part>
      </group>
    </>
  )
}
