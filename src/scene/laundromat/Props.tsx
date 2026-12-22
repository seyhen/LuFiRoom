import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { AdditiveBlending, MeshBasicMaterial, MeshStandardMaterial, type Group } from 'three'
import { TAU, smooth } from '../../math'
import { mood } from '../anim'
import { Part, SPH, cyl, noRay, rbox, type V3 } from '../parts'
import { LIVE } from '../Static'
import { Cat } from '../objects/Cat'
import { gummy } from '../materials'
import { L } from './materials'
import { magazineTex, sheenTex } from './textures'
import { Sleeper } from './Sleeper'
import { JugLabel } from './Jug'

const IN = -3.0

/**
 * Le banc de plastique moulé sous la vitrine : trois coques jaune moutarde sur une poutre d'acier et deux pieds en T. Le client
 * assoupi sur la coque du milieu ; sur celle de gauche, une pile de magazines cornés ; à ses pieds, son grand sac de linge bleu.
 */
const MAGS = [magazineTex('#2a63b8', '#f4a6c6', 'ÉTÉ', 1), magazineTex('#3faa7a', '#f6d77a', 'JARDIN', 2), magazineTex('#e8705a', '#8cc6ee', 'CINÉ', 4)].map(
  (t) => new MeshStandardMaterial({ map: t, roughness: 0.6 }),
)
const SEATS = [-1.0, -0.38, 0.24]
export function Bench({ position }: { position: V3 }) {
  // le banc, le sac de linge, le gobelet : dans le modèle « back » (Zones.tsx) ; ici les couvertures peintes des magazines et le client assoupi
  return (
    <group position={position}>
      {MAGS.map((m, i) => (
        <group key={i} position={[-1.0 + i * 0.02, 0.45 + i * 0.012, 0.04 - i * 0.015]} rotation-y={(i - 1) * 0.3}>
          <Part geo={rbox(0.21, 0.01, 0.27, 0.003)} m={L.paper} castShadow={false} />
          <mesh material={m} position={[0, 0.0055, 0]} rotation-x={-Math.PI / 2} raycast={noRay}>
            <planeGeometry args={[0.21, 0.27]} />
          </mesh>
        </group>
      ))}
      <Sleeper position={[SEATS[1], 0.45, 0.0]} />
    </group>
  )
}

/**
 * Le seau de ménage et sa serpillière, le panneau jaune « sol glissant » à côté, et la flaque calme, encore humide, qui brille sur le
 * carrelage : c'est tout ce qu'on voit de la pluie à l'intérieur (avec les reflets).
 */
export function WetFloor({ position }: { position: V3 }) {
  // le panneau, le seau, l'essoreuse et la serpillière : dans le modèle « floor » (Zones.tsx) ; ici les pictogrammes, l'eau grise, la flaque
  return (
    <group position={position}>
      <group position={[0.55, 0, 0.0]} rotation-y={0.7}>
        {[-1, 1].map((s) => (
          <group key={s} position={[0, 0, s * 0.11]} rotation-x={s * 0.24}>
            <mesh material={L.wetSign} position={[0, 0.3, s * 0.0165]} rotation-y={s > 0 ? 0 : Math.PI} raycast={noRay}>
              <planeGeometry args={[0.28, 0.42]} />
            </mesh>
          </group>
        ))}
      </group>
      <Part geo={cyl(0.148, 0.148, 0.01, 24)} m={L.mopWater} p={[-0.1, 0.26, 0]} castShadow={false} />
      <mesh material={L.puddle} position={[0.28, 0.006, 0.42]} rotation-x={-Math.PI / 2} raycast={noRay}>
        <planeGeometry args={[0.7, 0.38]} />
      </mesh>
    </group>
  )
}

/**
 * Le panier de linge chaud tout juste sorti du séchoir, au pied de la rangée, et le chat du quartier qui s'y est roulé en boule :
 * un chat crème tigré de roux, venu se mettre au chaud par la porte. Le panier de plastique ajouré, ses anses, les serviettes.
 */
const CAT_COAT = { fur: gummy(0xead8bd, { roughness: 0.6 }), light: gummy(0xfbf4e8, { roughness: 0.6 }), dark: gummy(0xc98a58, { roughness: 0.6 }) }
export function CatBasket({ position }: { position: V3 }) {
  // le panier ajouré, ses anses et ses serviettes roulées en nid : dans le modèle « floor » (Zones.tsx) ; le chat reste dedans
  return (
    <group position={position}>
      <Cat position={[0.02, 0.17, 0.0]} rotation={0.4} coat={CAT_COAT} pattern="tabby" />
    </group>
  )
}

/** L'étagère au-dessus des lave-linge, ses bidons et ses boîtes : dans le modèle « wall » (Zones.tsx) ; ici les étiquettes peintes des bidons. */
export function Shelf() {
  return (
    <group>
      <JugLabel p={[IN + 0.13, 1.64, -1.4]} label={L.labelBlue} h={0.22} />
      <JugLabel p={[IN + 0.13, 1.64, -1.15]} label={L.labelPink} h={0.2} />
      <JugLabel p={[IN + 0.13, 1.64, 0.9]} label={L.labelBlue} h={0.22} />
    </group>
  )
}

/**
 * Ce qui habille les murs : le tableau des tarifs, les consignes, l'horloge (elle donne l'heure de l'appareil), les petites annonces
 * à côté du distributeur, la grille de ventilation au-dessus des séchoirs et la gaine qui y monte, un extincteur.
 */
export function WallDecor() {
  const hour = useRef<Group>(null!), minute = useRef<Group>(null!)
  useFrame(() => {
    const d = new Date(), m = d.getMinutes() + d.getSeconds() / 60
    minute.current.rotation.z = -(m / 60) * TAU
    hour.current.rotation.z = -(((d.getHours() % 12) + m / 60) / 12) * TAU
  })
  return (
    <group>
      {/* les tarifs, en émail bleu, et les consignes scotchées */}
      <mesh material={L.price} position={[IN + 0.012, 2.35, -0.55]} rotation-y={Math.PI / 2} raycast={noRay}>
        <planeGeometry args={[1.05, 0.7]} />
      </mesh>
      <mesh material={L.rules} position={[IN + 0.012, 2.3, 0.6]} rotation={[0, Math.PI / 2, 0.04]} raycast={noRay}>
        <planeGeometry args={[0.36, 0.48]} />
      </mesh>
      {/* l'horloge murale */}
      <group position={[IN + 0.03, 2.62, 1.55]} rotation-y={Math.PI / 2}>
        <mesh material={L.clock} position={[0, 0, 0.027]} raycast={noRay}>
          <circleGeometry args={[0.24, 36]} />
        </mesh>
        <group ref={hour} userData={LIVE} position={[0, 0, 0.035]}>
          <Part geo={rbox(0.024, 0.13, 0.01, 0.008)} m={L.hand} p={[0, 0.05, 0]} castShadow={false} />
        </group>
        <group ref={minute} userData={LIVE} position={[0, 0, 0.045]}>
          <Part geo={rbox(0.016, 0.2, 0.01, 0.006)} m={L.hand} p={[0, 0.08, 0]} castShadow={false} />
        </group>
        <Part geo={SPH} m={L.capBlue} scale={0.018} p={[0, 0, 0.05]} castShadow={false} />
      </group>
      {/* les petites annonces, punaisées au-dessus du distributeur */}
      <mesh material={L.cork} position={[2.72, 2.35, IN + 0.012]} raycast={noRay}>
        <planeGeometry args={[0.66, 0.53]} />
      </mesh>
    </group>
  )
}

/**
 * Les reflets doux sur le carrelage vernis : la lueur froide de la vitrine (la rue la nuit), la tache chaude du distributeur et de
 * la lampe. Des plans additifs posés juste au-dessus du sol ; ils suivent la nuit.
 */
const sheenCool = new MeshBasicMaterial({ map: sheenTex, color: 0x9fd8ff, transparent: true, opacity: 0, depthWrite: false, blending: AdditiveBlending })
const sheenWarm = new MeshBasicMaterial({ map: sheenTex, color: 0xffc070, transparent: true, opacity: 0, depthWrite: false, blending: AdditiveBlending })
export function FloorSheen() {
  useFrame(() => {
    const n = smooth(mood.night), wet = mood.rain
    sheenCool.opacity = 0.06 + n * 0.16 + wet * 0.05
    sheenWarm.opacity = 0.03 + n * 0.2
  })
  return (
    <group raycast={noRay}>
      <mesh material={sheenCool} position={[0.55, 0.007, -1.95]} rotation-x={-Math.PI / 2} raycast={noRay}>
        <planeGeometry args={[4.2, 1.4]} />
      </mesh>
      <mesh material={sheenWarm} position={[2.0, 0.007, 1.6]} rotation-x={-Math.PI / 2} raycast={noRay}>
        <planeGeometry args={[1.4, 1.4]} />
      </mesh>
    </group>
  )
}
