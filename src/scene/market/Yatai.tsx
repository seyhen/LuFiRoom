import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group } from 'three'
import { Part, SPH, cyl, rbox, type V3 } from '../parts'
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
      {/* la pile de paniers vapeur et la pile de bols propres, derrière la planche à découper */}
      <group position={[-0.1, top, -0.3]}>
        {[0, 1, 2].map((i) => (
          <group key={i} position={[0, i * 0.075, 0]}>
            <Part geo={cyl(0.13, 0.13, 0.065, 18)} m={K.woodPale} p={[0, 0.035, 0]} />
            <Part geo={cyl(0.133, 0.133, 0.014, 18)} m={K.wood} p={[0, 0.0, 0]} castShadow={false} />
          </group>
        ))}
        <Part geo={cyl(0.14, 0.12, 0.03, 18)} m={K.wood} p={[0, 0.26, 0]} castShadow={false} />
        <Part geo={SPH} m={K.woodDark} scale={0.022} p={[0, 0.29, 0]} castShadow={false} />
        <Steam at={[0, 0.34, 0]} every={1.1} />
      </group>
      <group position={[0.2, top, -0.36]}>
        {[0, 1, 2, 3].map((i) => (
          <Part key={i} geo={cyl(0.1, 0.055, 0.05, 18)} m={K.bowl} p={[0, 0.03 + i * 0.04, 0]} castShadow={i === 3} />
        ))}
      </group>
      <Wok position={[-0.62, top + 0.04, -0.12]} />
      <Pot position={[0.5, top + 0.04, -0.12]} />
      {/* la planche à découper : oignons verts hachés, rondelles de chashu, un grand couteau */}
      <group position={[-0.02, top, 0.22]} rotation-y={0.1}>
        <Part geo={rbox(0.5, 0.035, 0.28, 0.012)} m={K.woodPale} p={[0, 0.0175, 0]} />
        {Array.from({ length: 9 }, (_, i) => (
          <Part key={i} geo={cyl(0.012, 0.012, 0.012, 6)} m={K.scallion} p={[-0.16 + (i % 5) * 0.025, 0.041, -0.05 + Math.floor(i / 5) * 0.03]} castShadow={false} />
        ))}
        {[0, 1, 2].map((i) => (
          <Part key={i} geo={cyl(0.035, 0.035, 0.01, 12)} m={K.pork} p={[0.1 + i * 0.02, 0.04 + i * 0.01, 0.02]} castShadow={false} />
        ))}
        <Part geo={rbox(0.22, 0.01, 0.045, 0.004)} m={K.steel} p={[0.1, 0.04, -0.08]} rotation-y={0.3} castShadow={false} />
        <Part geo={rbox(0.1, 0.02, 0.025, 0.008)} m={K.woodDark} p={[0.26, 0.045, -0.12]} rotation-y={0.3} castShadow={false} />
      </group>
      {/* deux bols servis devant les tabourets */}
      <Bowl position={[-0.6, top, 0.38]} rotation={0.4} />
      <Bowl position={[0.2, top, 0.38]} rotation={2.1} />
      {/* les condiments au bout du comptoir : sauce soja, piment, vinaigre, poivre, un pot de baguettes, une boîte de mouchoirs */}
      <group position={[1.0, top, 0.36]}>
        <Part geo={cyl(0.035, 0.035, 0.14, 12)} m={K.bowl} p={[-0.1, 0.07, 0]} />
        <Part geo={cyl(0.037, 0.037, 0.04, 12)} m={K.red} p={[-0.1, 0.16, 0]} castShadow={false} />
        <Part geo={cyl(0.03, 0.03, 0.1, 12)} m={K.redDark} p={[-0.02, 0.05, 0]} castShadow={false} />
        <Part geo={cyl(0.028, 0.028, 0.03, 12)} m={K.cream} p={[-0.02, 0.115, 0]} castShadow={false} />
        <Part geo={cyl(0.035, 0.03, 0.12, 12)} m={K.glass} p={[0.07, 0.06, 0.02]} castShadow={false} />
        <Part geo={cyl(0.045, 0.04, 0.1, 14)} m={K.teal} p={[0.17, 0.05, -0.02]} />
        {[0, 1, 2, 3].map((i) => (
          <Part key={i} geo={cyl(0.004, 0.004, 0.2, 4)} m={K.woodPale} p={[0.17 + (i - 1.5) * 0.008, 0.16, -0.02]} rotation={[(i - 1.5) * 0.06, 0, (i - 1.5) * 0.08]} castShadow={false} />
        ))}
      </group>
      <group position={[-1.0, top, 0.3]}>
        {/* la théière de fonte : ventre rond, couvercle à bouton, bec, anse, pied */}
        <Part geo={cyl(0.05, 0.055, 0.015, 16)} m={K.iron} p={[0, 0.0075, 0]} castShadow={false} />
        <Part geo={SPH} m={K.teal} scale={[0.082, 0.065, 0.082]} p={[0, 0.07, 0]} />
        <Part geo={cyl(0.04, 0.05, 0.02, 16)} m={K.iron} p={[0, 0.13, 0]} castShadow={false} />
        <Part geo={SPH} m={K.iron} scale={[0.016, 0.014, 0.016]} p={[0, 0.15, 0]} castShadow={false} />
        <Part geo={cyl(0.009, 0.02, 0.1, 8)} m={K.teal} p={[0.1, 0.1, 0]} rotation-z={-0.9} castShadow={false} />
        <Part m={K.iron} p={[-0.08, 0.08, 0]} castShadow={false}>
          <torusGeometry args={[0.045, 0.009, 6, 14, Math.PI * 1.1]} />
        </Part>
        {[0.13, 0.21].map((x, i) => (
          <group key={x} position={[x + 0.02, 0, i * 0.06 - 0.03]}>
            <Part geo={cyl(0.05, 0.05, 0.008, 14)} m={K.bowl} p={[0, 0.004, 0]} castShadow={false} />
            <Part geo={cyl(0.03, 0.022, 0.05, 12)} m={K.bowl} p={[0, 0.033, 0]} castShadow={false} />
          </group>
        ))}
      </group>
      {/* les tabourets de ceux qui mangent */}
      {[-0.6, 0.2, 1.05].map((x) => (
        <Stool key={x} position={[x, 0, 1.12]} />
      ))}
      <Customer position={[-0.6, 0, 1.12]} coat={K.yellow} hair={K.iron} hood ph={0.5} />
      <Customer position={[0.2, 0, 1.12]} coat={K.teal} hair={K.woodDark} ph={2.7} />
      {/* les lanternes d'angle, accrochées à la poutre (celle du milieu est à part : c'est la lampe) */}
      {[-1.1, 1.1].map((x) => (
        <group key={x} position={[x, 2.55, -0.3]}>
          <Part geo={cyl(0.006, 0.006, 0.25, 4)} m={K.iron} p={[0, -0.13, 0]} castShadow={false} />
          <Part geo={rbox(0.03, 0.03, 0.26, 0.01)} m={K.woodDark} p={[0, 0, 0.1]} castShadow={false} />
          <Part geo={SPH} m={K.lantern} scale={[0.15, 0.18, 0.15]} p={[0, -0.36, 0]} rotation-y={x < 0 ? 0.4 : -0.4} />
          <Part geo={cyl(0.07, 0.07, 0.025, 14)} m={K.lanternCap} p={[0, -0.18, 0]} castShadow={false} />
          <Part geo={cyl(0.07, 0.07, 0.025, 14)} m={K.lanternCap} p={[0, -0.54, 0]} castShadow={false} />
        </group>
      ))}
      <Lantern position={[0.68, 2.55, -0.3]} />
    </group>
  )
}
