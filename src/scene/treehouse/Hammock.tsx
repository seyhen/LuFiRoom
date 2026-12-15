import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { Vector3, type Group } from 'three'
import { isActive, useStore } from '../../state/store'
import { TAU, approach } from '../../math'
import { Part, cyl, orient, type V3 } from '../parts'
import { Static } from '../Static'
import { reduceMotion, useSquash } from '../anim'
import { T } from './materials'
import { CLOTH, useBaked } from './baked'
import { HAMMOCK, TRUNK, LIMB } from './layout'
import { trunkR } from './Oak'

// La période d'un aller-retour, la même que celle du son (audio/channels/hammock.ts, SWING) : la toile suit les bouts de course qu'on entend.
const SWING = 4.4
const [A, B] = [new Vector3(...HAMMOCK.a), new Vector3(...HAMMOCK.b)]
const SPAN = A.distanceTo(B)
// la toile, de f0 à f1 le long de la portée ; les barres d'écartement juste au-delà ; la flèche au milieu
const F0 = 0.62, F1 = SPAN - 0.62, END_Y = -0.4, LOW = -0.88, HALF = 0.4
/** La hauteur du fond de la toile (axe du hamac), à la distance x de l'attache du tronc. */
const yAt = (x: number) => {
  const u = (x - F0) / (F1 - F0)
  return END_Y + (LOW - END_Y) * (1 - (2 * u - 1) ** 2)
}

/** Un bout de ficelle droit entre deux points. */
function Cord({ a, b, r = 0.009 }: { a: V3; b: V3; r?: number }) {
  const d: V3 = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], l = Math.hypot(...d)
  return <Part geo={cyl(r, r, 1, 5)} m={T.rope} scale={[1, l, 1]} p={[(a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2]} rotation={orient(d)} castShadow={false} />
}

/** Un bout du hamac : la barre d'écartement, les ficelles en éventail jusqu'à l'anneau, l'anneau. `x` la barre, `tie` l'anneau. */
function End({ x, tie }: { x: number; tie: number }) {
  const y = yAt(x) + 0.02
  return (
    <>
      {[-1, -0.5, 0, 0.5, 1].map((k) => <Cord key={k} a={[x, y + 0.02, k * HALF]} b={[tie, -0.03, 0]} />)}
      <Part m={T.iron} p={[tie, 0, 0]} rotation-y={Math.PI / 2} castShadow={false}>
        <torusGeometry args={[0.035, 0.009, 6, 16]} />
      </Part>
    </>
  )
}

/**
 * Le hamac de toile rayée, tendu entre le tronc et la seconde branche : la toile en berceau, ses deux barres d'écartement et leurs
 * ficelles en éventail, les cordes nouées en plusieurs tours autour de l'écorce. Dedans : un coussin, un plaid jeté, un livre ouvert
 * retourné. Quand le son joue, il se balance autour de son axe, au rythme qu'on entend (ses bouts de course tombent sur le « mmh » de
 * la corde) ; sinon il bouge à peine.
 */
export function Hammock() {
  const g = useRef<Group>(null!), swing = useRef<Group>(null!)
  const st = useRef({ ph: 0, amp: 0 })
  useSquash('hammock', g)
  const { geo, m } = useBaked('hammock', CLOTH, 1.05)
  const dir = new Vector3().subVectors(B, A)
  const ry = -Math.atan2(dir.z, dir.x)
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), s = st.current, store = useStore.getState(), on = isActive(store, 'hammock')
    s.ph = (s.ph + dt * (TAU / SWING)) % (TAU * 100)
    s.amp = approach(s.amp, reduceMotion ? 0 : on ? 0.16 : 0.02, dt * 0.06)
    swing.current.rotation.x = Math.sin(s.ph) * s.amp
  })
  return (
    <>
      {/* les attaches, qui ne bougent pas : plusieurs tours de corde autour du tronc et autour de la branche */}
      {[0, 1, 2].map((k) => (
        <Part key={k} m={T.rope} p={[TRUNK.x, HAMMOCK.a[1] + 0.03 - k * 0.035, TRUNK.z]} rotation-x={Math.PI / 2} castShadow={false}>
          <torusGeometry args={[trunkR(HAMMOCK.a[1]) + 0.012, 0.016, 6, 28]} />
        </Part>
      ))}
      {[0, 1, 2].map((k) => (
        <Part key={`l${k}`} m={T.rope} p={[LIMB.x, HAMMOCK.b[1] + 0.03 - k * 0.035, LIMB.z]} rotation-x={Math.PI / 2} castShadow={false}>
          <torusGeometry args={[0.2, 0.016, 6, 20]} />
        </Part>
      ))}
      <group ref={g} userData={{ id: 'hammock' }} position={HAMMOCK.a} rotation-y={ry}>
        <group ref={swing}>
          <Static>
            {/* la corde de l'anneau au nœud, de chaque côté */}
            <Cord a={[0.02, 0, 0]} b={[0.3, -0.04, 0]} r={0.014} />
            <Cord a={[SPAN - 0.02, 0, 0]} b={[SPAN - 0.3, -0.04, 0]} r={0.014} />
            <End x={F0 - 0.02} tie={0.3} />
            <End x={F1 + 0.02} tie={SPAN - 0.3} />
            {/* la toile rayée, ses ourlets, les barres à franges, le coussin, le plaid et le livre : un seul modèle Blender */}
            <Part geo={geo} m={m} />
          </Static>
        </group>
      </group>
    </>
  )
}

/** Où pend le bouton du hamac : au creux de la toile. */
export const HAMMOCK_ANCHOR: V3 = (() => {
  const m = A.clone().lerp(B, 0.5)
  return [m.x, m.y + LOW + 0.15, m.z]
})()
