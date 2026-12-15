import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group } from 'three'
import { Part, cyl, noRay, type V3 } from '../parts'
import { Static } from '../Static'
import { reduceMotion } from '../anim'
import { useBeat } from '../objects/useBeat'
import { T } from './materials'
import { WOOD, useBaked } from './baked'

/** La malle : où elle est, et la hauteur de son couvercle. */
export const CHEST = { x: -0.7, z: -2.5, w: 1.05, d: 0.56, h: 0.46, ry: 0.0 }
export const CHEST_TOP = CHEST.h + 0.1
/** Où le banjo est posé sur le couvercle (centre de la caisse) et son orientation. */
export const BANJO = { x: CHEST.x - 0.3, z: CHEST.z - 0.02, ry: -0.32 }

/**
 * La malle de voyage, au fond sous le toit : caisse de bois sombre à lattes, deux sangles de cuir, coins et serrure de laiton,
 * poignée de corde sur le flanc, un autocollant de voyage. Dessus, un carré de tissu plié et une boîte à médiators.
 */
export function Chest() {
  const { x, z, d } = CHEST
  const { geo, m } = useBaked('chest', WOOD, 1.1)
  return (
    <group position={[x, 0, z]}>
      {/* le modèle Blender : caisse à lattes, sangles et boucles, coins et serrure de laiton, poignée de corde, tissu plié et boîte à médiators */}
      <Part geo={geo} m={m} />
      {/* l'autocollant de voyage sur la face avant, entre les sangles (peint) */}
      <mesh material={T.sticker} position={[-0.0, 0.2, d / 2 + 0.012]} raycast={noRay}>
        <planeGeometry args={[0.36, 0.18]} />
      </mesh>
    </group>
  )
}

const POT = { r: 0.19, h: 0.075 }
const NECK = 0.62
/** Le banjo est à l'échelle de la cabane (un peu plus grand que nature, pour se lire de loin). */
const BANJO_S = 1.35
const STR_Y = 0.136 // les cordes passent au-dessus du chevalet et de la touche

/**
 * Le banjo, couché sur la malle : c'est l'objet « radio » de la cabane. Le fût d'érable, la peau claire et sa couronne de tirants de
 * chrome, le résonateur de noyer dessous ; le manche et sa touche sombre, ses frettes, la tête et ses quatre clés, la cinquième clé sur
 * le côté du manche ; le chevalet, le cordier, cinq cordes, un capo de chrome, une sangle tissée posée à plat, la peau usée sous la main. Quand la musique joue : il rebondit sur le temps, les cordes s'allument et
 * vibrent, des notes s'envolent.
 */
export function Banjo({ position, ry = 0 }: { position: V3; ry?: number }) {
  const { geo, m } = useBaked('banjo', { roughness: 0.42, clearcoat: 0.6, sheen: 0 }, 1.06)
  const strings = useRef<Group>(null!), shake = useRef(0)
  const { g, notes } = useBeat(position, 0.4, (on, _t, pulse) => {
    T.string.emissiveIntensity = on ? 0.15 + pulse * 0.6 : 0
    shake.current = on && !reduceMotion ? pulse : 0
  }, 0.05)
  useFrame(({ clock }) => {
    strings.current.position.y = STR_Y + Math.sin(clock.elapsedTime * 90) * 0.0025 * shake.current
  })
  return (
    <>
      <group ref={g} userData={{ id: 'radio' }} position={position} rotation-y={ry}>
        <group scale={BANJO_S}>
        <Static>
          {/* tout le corps de l'instrument est un modèle Blender : fût, peau, cercle et tirants, manche, tête et clés, chevalet, capo, sangle */}
          <Part geo={geo} m={m} />
        </Static>
        {/* les cinq cordes, du cordier à la tête (elles vibrent avec la musique) */}
        <group ref={strings} position={[0, STR_Y, 0]}>
          {[-0.02, -0.01, 0, 0.01, 0.02].map((sz, i) => {
            const x0 = -0.12, x1 = i === 4 ? POT.r + 0.25 : POT.r + NECK - 0.02, len = x1 - x0
            return <mesh key={sz} geometry={cyl(0.004, 0.004, len, 5)} material={T.string} position={[(x0 + x1) / 2, 0.012, sz]} rotation-z={Math.PI / 2} raycast={noRay} />
          })}
        </group>
        </group>
      </group>
      <group ref={notes.group} />
    </>
  )
}
