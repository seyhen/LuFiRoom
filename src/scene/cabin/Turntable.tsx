import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { AdditiveBlending, type Group, type Sprite } from 'three'
import { isActive, useStore } from '../../state/store'
import { approach, rand } from '../../math'
import { Part, SPH, cyl, noRay, rbox, type V3 } from '../parts'
import { reduceMotion, useParticles, useSquash } from '../anim'
import { glowTex, noteTexA, noteTexB } from '../textures'
import { Static } from '../Static'
import { C } from './materials'
import { useBaked } from './models'

// Plateau : le disque tourne au centre de (DX, 0) ; le bras pivote en (PX, PZ), à l'arrière droit.
const DX = -0.16
const PX = 0.38, PZ = -0.2
const ARM = 0.52
// Angle du bras (autour de la verticale) : posé sur son repos, hors du disque, puis sur le premier sillon.
const REST = -0.2, DROP = 0.03

const LED_ON = 0xffb454, LED_OFF = 0x5a3a2a

/**
 * Tourne-disque valise : le disque tourne, le bras se pose sur le sillon, le voyant s'allume, des notes s'envolent
 * et le haut-parleur du couvercle bat sur le kick. Il pilote la musique de la cabane (le son « radio »).
 */
export function Turntable({ position = [1.9, 0.71, -2.64] }: { position?: V3 }) {
  const [px, py, pz] = position
  const g = useRef<Group>(null!), disc = useRef<Group>(null!), arm = useRef<Group>(null!), glow = useRef<Sprite>(null!)
  const [body, deck] = useBaked('turntable', { roughness: 0.45, clearcoat: 0.45 })
  const notes = useParticles()
  const play = useRef({ speed: 0, angle: 0, arm: REST, lift: 0.1 })
  const beat = useRef({ seen: useStore.getState().kicks, at: -10, flip: false })
  useFrame(({ clock }, delta) => {
    const dt = Math.min(delta, 0.05), t = clock.elapsedTime, s = useStore.getState(), on = isActive(s, 'turntable'), p = play.current, b = beat.current
    if (s.kicks !== b.seen) {
      b.seen = s.kicks
      b.at = t
      if (on) {
        b.flip = !b.flip
        notes.emit(b.flip ? noteTexA : noteTexB, px + rand(-0.35, 0.3), py + 0.95, pz + 0.3, { size: 0.28, life: 2.8, vy: 0.5, sway: 0.14 })
      }
    }
    // Le disque prend de la vitesse, le bras se pose (et se lève avant de revenir au repos).
    p.speed = approach(p.speed, on && !reduceMotion ? 3.4 : 0, dt * 1.6)
    p.angle -= p.speed * dt
    disc.current.rotation.y = p.angle
    const target = on ? DROP + (reduceMotion ? 0 : 0.035 * Math.sin(t * 0.12)) : REST
    p.arm += (target - p.arm) * Math.min(1, dt * (reduceMotion ? 60 : 2.4))
    p.lift += ((on ? 0 : 0.11) - p.lift) * Math.min(1, dt * (reduceMotion ? 60 : 3.2))
    arm.current.rotation.set(0, p.arm, -p.lift)
    C.led.color.setHex(on ? LED_ON : LED_OFF)
    glow.current.material.opacity = on ? 0.8 + Math.sin(t * 2) * 0.05 : 0
  })
  useSquash('turntable', g, (t) => (isActive(useStore.getState(), 'turntable') ? Math.exp(-(t - beat.current.at) * 9) * 0.04 : 0))
  return (
    <>
      <group ref={g} userData={{ id: 'turntable' }} position={position}>
        {/* valise, platine, boutons, couvercle au haut-parleur et ses pochettes : scripts/blender/cabin/turntable.py */}
        <Part geo={body} m={deck} />
        <Part geo={SPH} m={C.led} scale={0.02} p={[0.488, 0.24, 0.23]} castShadow={false} />
        <sprite ref={glow} scale={0.26} position={[0.488, 0.25, 0.23]} raycast={noRay}>
          <spriteMaterial map={glowTex} blending={AdditiveBlending} transparent depthWrite={false} opacity={0} />
        </sprite>
        {/* le disque qui tourne, son étiquette, l'axe */}
        <group ref={disc} position={[DX, 0, 0]}>
          <mesh geometry={cyl(0.256, 0.256, 0.012, 56)} material={[C.vinylEdge, C.vinyl, C.vinylEdge]} position={[0, 0.283, 0]} castShadow receiveShadow />
          <mesh geometry={cyl(0.085, 0.085, 0.006, 28)} material={[C.vinylEdge, C.label, C.vinylEdge]} position={[0, 0.2905, 0]} />
        </group>
        <Part geo={cyl(0.012, 0.012, 0.045, 10)} m={C.brass} p={[DX, 0.305, 0]} castShadow={false} />
        {/* le bras : pivot, tube, contrepoids, tête de lecture (une matière, un tracé) */}
        <group ref={arm} position={[PX, 0.305, PZ]} rotation-y={REST}>
          <Static>
            <Part geo={cyl(0.036, 0.036, 0.05, 14)} m={C.brass} p={[0, 0.01, 0]} castShadow={false} />
            <Part geo={cyl(0.013, 0.013, ARM, 8)} m={C.brass} p={[-ARM / 2, 0, 0]} rotation-z={Math.PI / 2} castShadow={false} />
            <Part geo={cyl(0.04, 0.04, 0.085, 14)} m={C.brass} p={[0.1, 0, 0]} rotation-z={Math.PI / 2} castShadow={false} />
            <Part geo={rbox(0.12, 0.028, 0.06, 0.012)} m={C.brass} p={[-ARM - 0.025, -0.012, 0.012]} rotation-y={-0.32} castShadow={false} />
          </Static>
        </group>
      </group>
      <group ref={notes.group} />
    </>
  )
}
