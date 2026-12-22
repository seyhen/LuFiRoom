import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group } from 'three'
import { Part, SPH, cyl, type V3 } from '../parts'
import { reduceMotion } from '../anim'
import { LIVE } from '../Static'
import { Steam } from '../objects/Steam'
import { K } from './materials'
import { Lantern } from './Lantern'
import { Chef, Customer, LuckyCat } from './Chef'
import { Pot } from './Pot'
import { Wok } from './Wok'
import { useBaked } from './baked'

/** La carriole de ramen : son centre au sol. Le comptoir est au nord (z−), les clients au sud (z+). */
export const YATAI = { x: 0.9, z: -0.75, counter: 0.99 }

/**
 * Un bol de ramen prêt à manger, grand et lisible (modèle Blender `bowl`) : bol blanc à liseré rouge, bouillon doré, nid de nouilles,
 * deux tranches de chashu, un œuf mollet coupé en deux, un narutomaki, des pousses de bambou, une feuille de nori, des rondelles
 * d'oignon vert, des baguettes en travers et une cuillère de porcelaine. Il fume doucement.
 */
function Bowl({ position, rotation = 0 }: { position: V3; rotation?: number }) {
  const [geo, m] = useBaked('bowl', { roughness: 0.4, clearcoat: 0.7 })
  return (
    <group position={position} rotation-y={rotation} scale={1.35}>
      <Part geo={geo} m={m} />
      <Steam at={[0, 0.2, 0]} every={1.5} />
    </group>
  )
}

/** Un tabouret rond (modèle Blender `stool`) : assise de vinyle rouge capitonnée, collerette et fût chromés, repose-pied, socle en cloche. */
function Stool({ position }: { position: V3 }) {
  const [geo, m] = useBaked('stool')
  return <Part geo={geo} m={m} p={position} />
}

/** Le noren de l'arrière-comptoir : trois pans qui se balancent un peu au courant d'air. */
function Noren() {
  const g = useRef<Group>(null!)
  useFrame(({ clock }) => {
    g.current.rotation.x = reduceMotion ? 0 : Math.sin(clock.elapsedTime * 0.9) * 0.025 + Math.sin(clock.elapsedTime * 2.1) * 0.01
  })
  return (
    <group ref={g} userData={LIVE} position={[0, 2.5, -0.52]}>
      <mesh material={K.noren} position={[0, -0.325, 0]} castShadow>
        <planeGeometry args={[1.5, 0.65]} />
      </mesh>
    </group>
  )
}

/**
 * La carriole de ramen : un comptoir de bois clair sur un coffre à bols, deux grandes roues, un menu à la craie, deux poteaux et
 * leur poutre où pendent des lanternes rouges et le noren, un réchaud pour le wok et un autre pour la marmite, deux bols fumants,
 * des condiments, trois tabourets. Le cuisinier est parti fumer.
 */
export function Yatai() {
  const top = YATAI.counter
  const [body, bodyM] = useBaked('yatai')
  return (
    <group position={[YATAI.x, 0, YATAI.z]}>
      {/* le coffre, les roues, les portes, le plateau, les poteaux, les réchauds et la bombonne : un seul modèle Blender (`yatai`) */}
      <Part geo={body} m={bodyM} />
      {/* le menu à la craie, peint, dans son cadre */}
      <mesh material={K.menu} position={[0, 0.6, 0.495]}>
        <planeGeometry args={[0.56, 0.4]} />
      </mesh>
      <Noren />
      <Chef position={[-0.95, 0, -0.78]} />
      <LuckyCat position={[1.1, top, -0.46]} />
      {/* les paniers vapeur, la pile de bols, la planche à découper, les condiments, la théière, le réchaud du wok : dans le modèle `yatai` */}
      <Steam at={[-0.1, top + 0.34, -0.3]} every={1.1} />
      <Wok position={[-0.62, top + 0.04, -0.12]} />
      <Pot position={[0.5, top + 0.04, -0.12]} />
      {/* deux bols servis devant les tabourets */}
      <Bowl position={[-0.6, top, 0.38]} rotation={0.4} />
      <Bowl position={[0.2, top, 0.38]} rotation={2.1} />
      {/* la bouteille de vinaigre, en verre (transparente : hors du modèle) */}
      <Part geo={cyl(0.035, 0.03, 0.12, 12)} m={K.glass} p={[1.07, top + 0.06, 0.38]} castShadow={false} />
      {/* les tabourets de ceux qui mangent */}
      {[-0.6, 0.2, 1.05].map((x) => (
        <Stool key={x} position={[x, 0, 1.12]} />
      ))}
      <Customer position={[-0.6, 0, 1.12]} coat={K.yellow} hair={K.iron} hood ph={0.5} />
      <Customer position={[0.2, 0, 1.12]} coat={K.teal} hair={K.woodDark} ph={2.7} />
      {/* les lanternes d'angle, accrochées à la poutre (celle du milieu est à part : c'est la lampe) */}
      {[-1.1, 1.1].map((x) => (
        <group key={x} position={[x, 2.55, -0.3]}>
          <Part geo={SPH} m={K.lantern} scale={[0.15, 0.18, 0.15]} p={[0, -0.36, 0]} rotation-y={x < 0 ? 0.4 : -0.4} />
          <Part geo={cyl(0.07, 0.07, 0.025, 14)} m={K.lanternCap} p={[0, -0.18, 0]} castShadow={false} />
          <Part geo={cyl(0.07, 0.07, 0.025, 14)} m={K.lanternCap} p={[0, -0.54, 0]} castShadow={false} />
        </group>
      ))}
      <Lantern position={[0.68, 2.55, -0.3]} />
    </group>
  )
}
