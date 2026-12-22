import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group } from 'three'
import { isActive, useStore } from '../../state/store'
import { clamp, smooth } from '../../math'
import { reduceMotion, useSquash } from '../anim'
import { Part, noRay, rbox, type V3 } from '../parts'
import { LIVE, Static } from '../Static'
import { L } from './materials'
import { JugLabel } from './Jug'
import { PLASTIC, useBaked } from './baked'

const TOP = 0.9 // le dessus de la table
const T = 0.014 // l'épaisseur de la serviette
// le geste, en secondes depuis le début du son (channels/fold.ts) : secouer, poser, lisser deux fois, plier
const SHAKE = 0.5, LAND = 0.65, PATS = [0.95, 1.25], FOLD0 = 1.55, FOLD1 = 2.15

/**
 * La grande table pliante au milieu de la laverie : un plateau de stratifié crème bordé de menthe, ses pieds de tube et leurs
 * patins, l'étagère du bas (une bassine de linge propre, une boîte de lingettes). Sur le plateau : la pile de serviettes pliées,
 * la bouteille d'adoucissant, une paire de chaussettes roulées, un ticket. Quand son son joue, à chaque geste qu'on entend
 * (`pulses.fold`), la serviette bleue se soulève, se secoue et s'ouvre, retombe à plat, on la lisse deux fois, puis on la plie.
 */
export function FoldingTable({ position }: { position: V3 }) {
  const g = useRef<Group>(null!), towel = useRef<Group>(null!), flap = useRef<Group>(null!)
  const st = useRef({ seen: 0, t: 99 })
  useSquash('folding', g)
  const { geo, m } = useBaked('foldtable', PLASTIC, 1.1, 0.08)
  useFrame((_, delta) => {
    const s = st.current, store = useStore.getState(), p = 0
    if (p !== s.seen) {
      s.seen = p
      if (isActive(store, 'folding') && !reduceMotion) s.t = 0
    }
    s.t += Math.min(delta, 0.05)
    const t = s.t
    // ouverte (0) ou pliée (π) : elle s'ouvre en secouant, se replie à la fin
    const open = t < FOLD0 ? smooth(clamp(t / 0.25, 0, 1)) : 1 - smooth(clamp((t - FOLD0) / (FOLD1 - FOLD0), 0, 1))
    const up = t < LAND ? Math.sin(clamp(t / LAND, 0, 1) * Math.PI) : 0
    const wave = t < SHAKE ? Math.sin(t * 30) * 0.18 * (1 - t / SHAKE) : 0
    const pat = PATS.reduce((a, at) => a + Math.max(0, 1 - Math.abs(t - at) / 0.07), 0)
    flap.current.rotation.x = Math.PI * (1 - open) + wave * 0.6
    towel.current.position.y = TOP + up * 0.2
    towel.current.rotation.x = wave * 0.5
    towel.current.scale.set(1, 1 - pat * 0.4, 1)
  })
  return (
    <group ref={g} userData={{ id: 'folding' }} position={position}>
      <Static>
        {/* la table, son étagère et tout ce qui est posé dessus et dessous : un modèle Blender (foldtable.glb) ; l'étiquette du bidon, peinte */}
        <Part geo={geo} m={m} />
        <JugLabel p={[-0.27, TOP, -0.31]} ry={0.3} label={L.labelPink} w={0.1} h={0.19} d={0.075} />
      </Static>
      {/* la serviette qu'on plie : une moitié posée, l'autre qui se rabat dessus ; l'éponge et sa bande sur chaque face */}
      <group ref={towel} position={[0, TOP, 0.02]} userData={LIVE}>
        <group position={[0, 0, 0.13]}>
          <mesh geometry={rbox(0.4, T, 0.26, 0.006)} material={L.sky} position={[0, T / 2, 0]} castShadow receiveShadow raycast={noRay} />
          <mesh material={L.towelSky} position={[0, T + 0.002, 0]} rotation-x={-Math.PI / 2} raycast={noRay}>
            <planeGeometry args={[0.39, 0.25]} />
          </mesh>
        </group>
        <group ref={flap} position={[0, T, 0]} rotation-x={Math.PI}>
          <mesh geometry={rbox(0.4, T, 0.26, 0.006)} material={L.sky} position={[0, -T / 2, -0.13]} castShadow receiveShadow raycast={noRay} />
          <mesh material={L.towelSky} position={[0, 0.002, -0.13]} rotation-x={-Math.PI / 2} raycast={noRay}>
            <planeGeometry args={[0.39, 0.25]} />
          </mesh>
          <mesh material={L.towelSky} position={[0, -T - 0.002, -0.13]} rotation-x={Math.PI / 2} raycast={noRay}>
            <planeGeometry args={[0.39, 0.25]} />
          </mesh>
        </group>
      </group>
    </group>
  )
}
