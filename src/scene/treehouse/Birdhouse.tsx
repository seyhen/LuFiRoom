import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group } from 'three'
import { isActive, useStore } from '../../state/store'
import { approach, smooth } from '../../math'
import { Part, type V3 } from '../parts'
import { LIVE, Static } from '../Static'
import { mood, reduceMotion, useSquash } from '../anim'
import { WOOD, useBaked } from './baked'

const H = 0.3, D = 0.22 // hauteur des murs, profondeur (x) de la boîte
/** Le nichoir est un peu plus grand que nature : il se lit de loin. Son dos touche la branche (voir TreehouseScene). */
export const BH_S = 1.5

/**
 * Le nichoir cloué sur la seconde branche, au-dessus du hamac : une boîte peinte vert sauge, son toit à deux pans de bois blond, le
 * trou d'envol et son perchoir, la planche de dos fixée à la branche par deux colliers de fil de fer, un brin de paille qui dépasse
 * du trou, une soucoupe de graines dessous. C'est l'objet « les oiseaux » : le jour, un rouge-gorge se tient sur le perchoir et chante
 * à chaque phrase qu'on entend (il lève la tête, gonfle sa gorge, sa queue bat) ; la nuit, il rentre dormir.
 */
export function Birdhouse({ position, ry = 0 }: { position: V3; ry?: number }) {
  const g = useRef<Group>(null!), bird = useRef<Group>(null!), head = useRef<Group>(null!)
  const robin = useBaked('robin', { roughness: 0.8, clearcoat: 0.05, sheen: 0.4 }, 1.04)
  const st = useRef({ next: 3, song: 0, show: 1 - mood.night })
  useSquash('birdhouse', g)
  const { geo, m } = useBaked('birdhouse', WOOD, 1.06)
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), s = st.current, store = useStore.getState(), on = isActive(store, 'birdhouse')
    // il chante toutes les sept à quinze secondes tant que les oiseaux (le son « dehors ») se font entendre
    s.next -= dt
    if (s.next <= 0) {
      s.next = 7 + Math.random() * 8
      if (on && !store.night && !reduceMotion) s.song = 1
    }
    s.song = Math.max(0, s.song - dt * 0.6)
    s.show = approach(s.show, mood.night < 0.5 ? 1 : 0, dt * 0.8)
    const k = smooth(s.show), h = Math.sin(Math.min(1, s.song * 1.4) * Math.PI) * (s.song > 0 ? 1 : 0)
    bird.current.visible = k > 0.02
    bird.current.scale.setScalar(Math.max(0.001, k) * 1.2)
    // il chante : la tête se lève, le corps se redresse un peu, de petits frémissements
    bird.current.rotation.z = h * 0.22 + Math.sin(s.song * 40) * 0.03 * s.song
    head.current.scale.setScalar(1 + h * 0.06)
  })
  return (
    <group ref={g} userData={{ id: 'birdhouse' }} position={position} rotation-y={ry}>
     <group scale={BH_S}>
      <Static>
        {/* la planche de dos et ses colliers de fil de fer, la boîte peinte, le toit de bardeaux, le trou d'envol, le perchoir, la paille,
            la mangeoire : le modèle Blender `birdhouse` */}
        <Part geo={geo} m={m} />
      </Static>
      {/* le rouge-gorge, sur le perchoir, tourné vers la cabane */}
      <group position={[D / 2 + 0.08, H * 0.36 + 0.012, 0]} userData={LIVE}>
        <group ref={bird} rotation-y={-0.5}>
          <group ref={head}>
            <mesh geometry={robin.geo} material={robin.m} castShadow />
          </group>
        </group>
      </group>
     </group>
    </group>
  )
}
