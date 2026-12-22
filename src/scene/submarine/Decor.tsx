import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { AdditiveBlending, type Sprite } from 'three'
import { smooth } from '../../math'
import { Part, SPH, cyl, noRay, type V3 } from '../parts'
import { mood } from '../anim'
import { glowTex } from '../textures'
import { LIVE } from '../Static'
import { S } from './materials'
import { gummy } from '../materials'
import { useBaked, METAL, TRIM } from './baked'

/** Le tapis rond, au centre de la pièce. */
const RUG = { x: 0.55, z: -0.1, r: 1.75 }

/** Le verre bombé des hublots du scaphandre : bleu d'eau, très brillant, assez opaque pour se lire comme une vitre. */
const helmetGlass = gummy(0x9fd6dc, { roughness: 0.04, clearcoat: 1, clearcoatRoughness: 0.05, transparent: true, opacity: 0.6, emissive: 0x2a6a74, emissiveIntensity: 0.25 })

/**
 * Un scaphandre de cuivre sur son piédestal (scripts/blender/submarine/helmet.py : piédestal cannelé, collerette, casque à boulons,
 * bagues des hublots). Ici restent les verres bombés, l'intérieur sombre des hublots et la grille du hublot de face.
 */
function Helmet() {
  const { geo, m } = useBaked('helmet', METAL)
  return (
    <group position={[-2.12, 0, 2.72]} rotation-y={0.8}>
      <Part geo={geo} m={m} />
      <group position={[0, 0.98, 0]}>
        {/* les trois hublots : devant et de chaque côté, avec leur grille */}
        {[0, 0.9, -0.9].map((a, i) => (
          <group key={i} rotation-y={a}>
            <group position={[0, 0.02, 0.29]} scale={i ? 0.7 : 1}>
              {/* l'intérieur sombre et le verre bombé qui dépasse de la bague (la bague est dans le modèle) */}
              <Part geo={SPH} m={S.iron} scale={[0.082, 0.082, 0.03]} p={[0, 0, -0.012]} castShadow={false} />
              <Part geo={SPH} m={helmetGlass} scale={[0.08, 0.08, 0.035]} p={[0, 0, 0.0]} castShadow={false} />
              {i === 0 && [-0.04, 0, 0.04].map((x) => (
                <Part key={x} geo={cyl(0.008, 0.008, 0.17 - Math.abs(x) * 1.2, 6)} m={S.brassDull} p={[x, 0, 0.04]} castShadow={false} />
              ))}
            </group>
          </group>
        ))}
      </group>
    </group>
  )
}

/** Le globe de verre dépoli des appliques : il s'allume la nuit (voir Sconce). */
const globe = gummy(0xfff2d0, { roughness: 0.35, clearcoat: 0.8, emissive: 0xffd48a, emissiveIntensity: 0.15, transparent: true, opacity: 0.92 })

/**
 * Une applique de coursive : une platine ronde de laiton vissée au mur, un globe de verre dépoli en demi-œuf, une bague et une cage
 * de deux arceaux croisés qui le protège. Elle s'allume la nuit. Repère : la platine contre le mur, le globe vers +z.
 */
function Sconce({ position, rotation = 0 }: { position: V3; rotation?: number }) {
  const glow = useRef<Sprite>(null!)
  useFrame(() => {
    const e = smooth(mood.night)
    glow.current.material.opacity = 0.08 + e * 0.7
    globe.emissiveIntensity = 0.15 + e * 1.1
  })
  return (
    <group position={position} rotation-y={rotation} userData={LIVE}>
      {/* le globe (la platine, la bague et la cage sont dans le modèle `trim`) */}
      <Part geo={SPH} m={globe} scale={[0.11, 0.11, 0.1]} p={[0, 0, 0.05]} castShadow={false} />
      <sprite ref={glow} scale={0.9} position={[0, 0, 0.22]} raycast={noRay}>
        <spriteMaterial map={glowTex} color={0xffd890} blending={AdditiveBlending} transparent depthWrite={false} opacity={0.1} />
      </sprite>
    </group>
  )
}

/**
 * L'habillage des murs d'un seul modèle (scripts/blender/submarine/trim.py) : lambris, membrures, corniche, tuyaux et vanne, cadre du
 * hublot, platines et cages des appliques, bouée, écoutille, palmes et masque, fougère de mer dans son pot de cuivre.
 */
function Trim() {
  const { geo, m } = useBaked('trim', TRIM)
  return <Part geo={geo} m={m} />
}

/**
 * Ce qui habille la pièce autour des objets qui sonnent : le tapis rond à médaillon, un scaphandre de cuivre sur son piédestal,
 * une fougère de mer dans un pot de cuivre, des appliques à cage et une bouée de sauvetage.
 */
export function Decor() {
  return (
    <>
      <Part geo={cyl(RUG.r + 0.03, RUG.r + 0.03, 0.02, 56)} m={S.rugEdge} p={[RUG.x, 0.01, RUG.z]} castShadow={false} />
      <mesh material={S.rug} position={[RUG.x, 0.0215, RUG.z]} rotation-x={-Math.PI / 2} rotation-z={0.4} receiveShadow>
        <circleGeometry args={[RUG.r, 56]} />
      </mesh>
      {/* l'ourlet du tapis : un cordon de laine tressée tout autour */}
      <Part m={S.band} p={[RUG.x, 0.026, RUG.z]} rotation-x={Math.PI / 2} scale={[1, 1, 0.6]} castShadow={false}>
        <torusGeometry args={[RUG.r + 0.03, 0.026, 6, 72]} />
      </Part>
      <Helmet />
      <Trim />
      <Sconce position={[-1.05, 2.4, -2.93]} />
      <Sconce position={[-2.93, 3.0, -1.2]} rotation={Math.PI / 2} />
    </>
  )
}
