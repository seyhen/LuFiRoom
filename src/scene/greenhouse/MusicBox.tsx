import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group } from 'three'
import { TAU } from '../../math'
import { isActive, useStore } from '../../state/store'
import { reduceMotion, useSquash } from '../anim'
import { Part, SPH, cyl, rbox, type V3 } from '../parts'
import { LIVE, Static } from '../Static'
import { G } from './materials'
import { useBaked } from './models'

/**
 * La boîte à musique, objet « berceuse » : un coffret de bois verni aux incrustations claires, le couvercle ouvert sur le peigne de
 * laiton et son cylindre à picots, une petite danseuse en tutu qui tourne sur son pivot, la clé qui tourne sur le côté. À chaque
 * note entendue (`pulses.musicbox`), le cylindre avance d'un cran, la danseuse fait une petite révérence. Sur la table, à côté, une
 * tasse de thé sur sa soucoupe et un livre ouvert.
 */
export function MusicBox({ position }: { position: V3 }) {
  const top = 0.7
  const [table, tableM] = useBaked('reading', { roughness: 0.4, clearcoat: 0.6 }, 1.2)
  const [box, boxM] = useBaked('musicbox', { roughness: 0.3, clearcoat: 0.85 }, 1.2)
  const g = useRef<Group>(null!), dancer = useRef<Group>(null!), cyl_ = useRef<Group>(null!), key = useRef<Group>(null!), st = useRef({ seen: useStore.getState().pulses.musicbox ?? 0, step: 0, bow: 0, ph: 0 })
  useSquash('musicbox', g)
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), s = st.current, store = useStore.getState(), on = isActive(store, 'musicbox')
    const n = store.pulses.musicbox ?? 0
    if (n !== s.seen) {
      s.seen = n
      if (on && !reduceMotion) { s.step += 0.18; s.bow = 1 }
    }
    s.bow = Math.max(0, s.bow - dt * 3)
    if (on && !reduceMotion) s.ph += dt * 1.1
    cyl_.current.rotation.x = s.step
    key.current.rotation.z = -s.ph * 0.9
    dancer.current.rotation.y = s.ph * 2.2
    dancer.current.position.y = 0.19 + Math.sin(s.bow * Math.PI) * 0.012
  })
  return (
    <>
      <group position={[position[0], 0, position[2]]}>
        {/* le guéridon, le livre ouvert, la tasse de thé, les lunettes (scripts/blender/greenhouse/reading.py) */}
        <Static>
          <Part geo={table} m={tableM} />
        </Static>
      </group>
      <group ref={g} userData={{ id: 'musicbox' }} position={[position[0], top, position[2]]} rotation-y={-0.5}>
       {/* un peu plus grande que nature, pour se lire de loin */}
       <group scale={1.5}>
        {/* le coffret, le couvercle ouvert et son miroir, le peigne, les paliers, le pivot (scripts/blender/greenhouse/musicbox.py) */}
        <Static>
          <Part geo={box} m={boxM} />
        </Static>
        {/* le cylindre à picots, qui avance à chaque note */}
        <group ref={cyl_} position={[-0.02, 0.145, -0.03]} rotation-z={Math.PI / 2}>
          <Part geo={cyl(0.026, 0.026, 0.2, 18)} m={G.horn} castShadow={false} />
          {Array.from({ length: 12 }, (_, i) => (
            <group key={i} rotation-y={(i / 12) * TAU}>
              <Part geo={cyl(0.003, 0.003, 0.012, 4)} m={G.steel} p={[0.03, ((i * 5) % 9) * 0.02 - 0.08, 0]} rotation-z={Math.PI / 2} castShadow={false} />
            </group>
          ))}
        </group>
        {/* la danseuse : socle, jupe en tutu, buste, tête, bras levés ; elle tourne sur son pivot */}
        <group ref={dancer} position={[0.07, 0.19, -0.04]} userData={LIVE}>
          <Part geo={cyl(0.01, 0.01, 0.06, 6)} m={G.brass} p={[0, -0.04, 0]} castShadow={false} />
          <Part geo={cyl(0.052, 0.012, 0.03, 16)} m={G.tutu} p={[0, 0.0, 0]} castShadow={false} />
          <Part geo={cyl(0.012, 0.016, 0.04, 8)} m={G.cushion2} p={[0, 0.035, 0]} castShadow={false} />
          <Part geo={SPH} m={G.skinTone} scale={0.014} p={[0, 0.065, 0]} castShadow={false} />
          <Part geo={rbox(0.05, 0.007, 0.007, 0.003)} m={G.skinTone} p={[0, 0.05, 0]} rotation-z={0.5} castShadow={false} />
        </group>
        {/* la clé de remontage, sur le flanc */}
        <group ref={key} position={[0, 0.05, 0.13]} userData={LIVE}>
          <Part geo={cyl(0.008, 0.008, 0.04, 8)} m={G.brass} p={[0, 0, 0.02]} rotation-x={Math.PI / 2} castShadow={false} />
          <Part geo={rbox(0.06, 0.012, 0.01, 0.004)} m={G.brass} p={[0, 0, 0.045]} castShadow={false} />
        </group>
       </group>
      </group>
    </>
  )
}
