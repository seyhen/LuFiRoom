import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group } from 'three'
import { useStore } from '../../state/store'
import { approach, rand, smooth } from '../../math'
import type { V3 } from '../parts'
import { LIVE } from '../Static'
import { mood, reduceMotion } from '../anim'
import { useEvery } from '../life'
import { useBaked } from './baked'

// Les bêtes de la cabane perchée, des modèles Blender (scripts/blender/treehouse/squirrel.py, owl.py, robin.py) : l'écureuil roux sur
// le garde-corps, la hulotte qui se pose le soir (le rouge-gorge est dans Birdhouse.tsx). Chaque bête est dessinée dans son repère
// (x vers l'avant, y en haut), puis tournée vers la caméra ; ce qui bouge (la queue, la tête) est un modèle à part.

const FURRY = { roughness: 0.8, clearcoat: 0.05, sheen: 0.45 } as const

/** Le pied de la queue de l'écureuil, pivot de son mouvement (dans le repère de l'écureuil). */
const TAIL_ROOT: V3 = [-0.06, 0.05, 0]

/**
 * L'écureuil roux, assis sur la main courante de droite, un gland entre les pattes, la queue en panache relevée sur le dos.
 * De loin en loin, sa queue fouette et il tourne la tête (jamais avec `prefers-reduced-motion`) ; il respire.
 */
export function Squirrel({ position, ry = 0 }: { position: V3; ry?: number }) {
  const body = useBaked('squirrel', FURRY, 1.05), tailM = useBaked('squirreltail', FURRY, 1.05)
  const g = useRef<Group>(null!), tail = useRef<Group>(null!)
  const st = useRef({ flick: 0, look: 0, lookT: 0, t: 0 })
  useEvery(14, 30, () => { st.current.flick = 1 })
  useEvery(9, 20, () => { st.current.lookT = rand(-0.6, 0.5) })
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), s = st.current
    s.t += dt
    s.flick = Math.max(0, s.flick - dt * 1.4)
    s.look = approach(s.look, s.lookT, dt * 1.5)
    const breathe = reduceMotion ? 0 : Math.sin(s.t * 3.1) * 0.012
    g.current.scale.set(1.7 * (1 + breathe), 1.7 * (1 - breathe * 0.5), 1.7 * (1 + breathe))
    tail.current.rotation.z = Math.sin(s.flick * Math.PI * 4) * 0.22 * s.flick
    g.current.rotation.y = ry + s.look * 0.5
  })
  return (
    <group position={position} userData={LIVE}>
      <group ref={g} rotation-y={ry} scale={1.7}>
        <mesh geometry={body.geo} material={body.m} castShadow receiveShadow />
        <group ref={tail} position={TAIL_ROOT}>
          <mesh geometry={tailM.geo} material={tailM.m} castShadow receiveShadow />
        </group>
      </group>
    </group>
  )
}

/**
 * La hulotte, posée sur le coin du toit à la tombée de la nuit. Le jour, elle n'est pas là. Quand les oiseaux chantent la nuit, c'est
 * elle qu'on entend : à chaque hululement, elle gonfle sa gorge et hoche la tête ; de temps en temps, elle tourne la tête vers la cabane.
 */
export function Owl({ position, ry = 0 }: { position: V3; ry?: number }) {
  // elle ne sort que la nuit : sa lueur de nuit (celle de tous les modèles cuits) laisse lire son disque facial dans le noir
  const body = useBaked('owl', FURRY, 1.08), headM = useBaked('owlhead', FURRY, 1.08)
  const g = useRef<Group>(null!), head = useRef<Group>(null!)
  const st = useRef({ next: 6, hoot: 0, turn: 0, turnT: 0, show: mood.night })
  useEvery(10, 24, () => { st.current.turnT = rand(-0.9, 0.6) })
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), s = st.current, store = useStore.getState()
    // la nuit, elle hulule de loin en loin tant que le son du dehors (grillons) joue
    s.next -= dt
    if (s.next <= 0) {
      s.next = 18 + Math.random() * 22
      if (store.night && store.on.outside && !reduceMotion) s.hoot = 1
    }
    s.hoot = Math.max(0, s.hoot - dt * 1.2)
    s.turn = approach(s.turn, reduceMotion ? 0 : s.turnT, dt * 1.2)
    // elle arrive avec la nuit et repart au matin (elle grandit de rien, sur son perchoir)
    s.show = approach(s.show, mood.night > 0.6 ? 1 : 0, dt * 0.6)
    const k = smooth(s.show)
    g.current.visible = k > 0.01
    g.current.scale.setScalar(Math.max(0.001, k) * 1.5)
    const h = Math.sin(s.hoot * Math.PI)
    head.current.rotation.set(0, s.turn, -h * 0.18)
    head.current.position.y = 0.315 - h * 0.012
  })
  return (
    <group position={position} rotation-y={ry} userData={LIVE}>
      <group ref={g}>
        <mesh geometry={body.geo} material={body.m} castShadow receiveShadow />
        <group ref={head} position={[0.01, 0.315, 0]}>
          <mesh geometry={headM.geo} material={headM.m} castShadow />
        </group>
      </group>
    </group>
  )
}
