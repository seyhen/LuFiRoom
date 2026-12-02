import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group, Mesh } from 'three'
import { isActive, useStore } from '../../state/store'
import { rand } from '../../math'
import { M, skin } from '../materials'
import { blob, box, ell } from '../blob'
import { Part, SPH, cyl, rbox } from '../parts'
import { useParticles, useSquash } from '../anim'
import { noteTexA, noteTexB } from '../textures'
import type { V3 } from '../parts'

// Le corps de la radio, d'une seule peau laquée (blob) : un galet menthe aux bords très ronds, une façade crème un peu bombée qui
// porte le haut-parleur et le cadran, un liseré plus foncé où elles se rejoignent, et quatre petits pieds.
const MINT = 0x8fd8c6, CREAM = 0xfff3e2, DEEP = 0x58b3a3
const BODY = blob(
  [
    box([0, 0.26, 0], [0.42, 0.24, 0.17], 0.14, { color: MINT }),
    box([0.01, 0.25, 0.155], [0.38, 0.2, 0.03], 0.03, { color: CREAM, k: 0.03 }),
    ...[[-0.3, -0.1], [0.3, -0.1], [-0.3, 0.1], [0.3, 0.1]].map(([x, z]) => ell([x, 0.025, z], [0.045, 0.03, 0.045], { color: DEEP, k: 0.02 })),
  ],
  { h: 0.014, k: 0.025, paint: (p, c) => (Math.abs(p.z - 0.13) < 0.012 && p.y > 0.06 ? c.set(DEEP) : c) },
)
const lacquer = skin({ roughness: 0.35, clearcoat: 0.8, clearcoatRoughness: 0.18, sheen: 0 })

/** Radio (sur le bureau par défaut) : cadran éclairé, antenne qui bouge, une note qui s'envole et une pulsation à chaque kick. */
export function Radio({ position = [1.9, 1.35, -2.55] }: { position?: V3 }) {
  const [px, py, pz] = position
  const g = useRef<Group>(null!), needle = useRef<Mesh>(null!), antenna = useRef<Group>(null!)
  const notes = useParticles()
  const beat = useRef({ seen: useStore.getState().kicks, at: -10, flip: false })
  useFrame(({ clock }) => {
    const s = useStore.getState(), on = isActive(s, 'radio'), t = clock.elapsedTime, b = beat.current
    if (s.kicks !== b.seen) {
      b.seen = s.kicks
      b.at = t
      if (on) {
        b.flip = !b.flip
        notes.emit(b.flip ? noteTexA : noteTexB, px + rand(-0.3, 0.3), py + 0.7, pz + 0.15, { size: 0.26, life: 2.6, vy: 0.55, sway: 0.12 })
      }
    }
    M.dial.emissiveIntensity = on ? 0.9 : 0.08
    needle.current.position.x = 0.1 + (on ? 0.1 + Math.sin(t * 0.3) * 0.02 : 0)
    antenna.current.rotation.z = 0.35 + (on ? Math.sin(t * 3.1) * 0.05 : 0)
  })
  useSquash('radio', g, (t) => (isActive(useStore.getState(), 'radio') ? Math.exp(-(t - beat.current.at) * 9) * 0.05 : 0))
  return (
    <>
      <group ref={g} userData={{ id: 'radio' }} position={position}>
        <Part geo={BODY} m={lacquer} />
        {/* haut-parleur : une membrane menthe foncé, deux anneaux de grille et un cache bombé au milieu */}
        <Part m={M.mintDark} p={[-0.18, 0.24, 0.18]} rotation-x={Math.PI / 2}>
          <cylinderGeometry args={[0.15, 0.15, 0.03, 32]} />
        </Part>
        {[0.15, 0.1, 0.055].map((r, i) => (
          <Part key={r} m={i ? M.mint : M.cream} p={[-0.18, 0.24, 0.196 + (i ? 0.002 : 0)]} castShadow={false}>
            <torusGeometry args={[r, i ? 0.009 : 0.022, 8, 32]} />
          </Part>
        ))}
        <Part geo={SPH} m={M.cream} scale={[0.03, 0.03, 0.018]} p={[-0.18, 0.24, 0.198]} castShadow={false} />
        {/* cadran et aiguille */}
        <Part geo={rbox(0.3, 0.12, 0.04, 0.02)} m={M.dial} p={[0.18, 0.32, 0.18]} />
        <mesh ref={needle} geometry={rbox(0.014, 0.09, 0.02, 0.006)} material={M.red} position={[0.1, 0.32, 0.205]} castShadow receiveShadow />
        {/* deux boutons crantés, coiffés d'un petit chapeau crème */}
        {[0.1, 0.27].map((x) => (
          <group key={x}>
            <Part m={M.plum} p={[x, 0.15, 0.19]} rotation-x={Math.PI / 2}>
              <cylinderGeometry args={[0.047, 0.047, 0.05, 12]} />
            </Part>
            <Part geo={SPH} m={M.cream} scale={[0.03, 0.03, 0.012]} p={[x, 0.15, 0.216]} castShadow={false} />
          </group>
        ))}
        {/* poignée */}
        <Part m={M.plum} p={[0, 0.47, 0]}>
          <torusGeometry args={[0.22, 0.034, 12, 28, Math.PI]} />
        </Part>
        {[-0.22, 0.22].map((x) => (
          <Part key={x} geo={SPH} m={M.plum} scale={[0.045, 0.03, 0.045]} p={[x, 0.475, 0]} castShadow={false} />
        ))}
        <group ref={antenna} position={[-0.3, 0.48, -0.08]} rotation-z={0.35}>
          <Part geo={cyl(0.012, 0.012, 0.62, 8)} m={M.plum} p={[0, 0.31, 0]} />
          <Part geo={SPH} m={M.pink} scale={0.035} p={[0, 0.63, 0]} />
        </group>
      </group>
      <group ref={notes.group} />
    </>
  )
}
