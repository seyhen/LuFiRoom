import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { Color } from 'three'
import { rand, smooth } from '../../math'
import { mood, reduceMotion, useParticles } from '../anim'
import { wispTexes } from '../textures'
import type { V3 } from '../parts'
import { SW } from './streetKit'

// La fumée des cheminées de la vieille ville : de gros filets gris qui montent, se tordent et se perdent dans le ciel bas. Un petit
// nombre de cheminées fument (pas toutes), les unes plus que les autres ; la fumée prend la teinte du ciel, claire le jour, bleue la nuit.

/** Le haut des mitres : [x, y, z, cadence]. Ce sont les cheminées du relieur, du pub et de la maison derrière lui. */
const FLUES: [number, number, number, number][] = [
  [-7.35, SW + 10.2, 2.96, 1.1],
  [-7.15, SW + 10.1, -2.6, 1.5],
  [7.5, SW + 10.0, -7.0, 0.9],
  [5.0, SW + 9.85, -6.3, 1.7],
  [7.0, SW + 13.0, -11.3, 1.3],
]
const DAY = new Color(0xdfe3ea), NIGHT = new Color(0x6b7398), RAIN = new Color(0xb2b9c4), tmp = new Color()

function Flue({ at, every }: { at: V3; every: number }) {
  const puffs = useParticles(), since = useRef(rand(0, every))
  useFrame((_, delta) => {
    if (reduceMotion) return
    since.current += Math.min(delta, 0.05)
    if (since.current < every) return
    since.current = 0
    tmp.copy(DAY).lerp(RAIN, smooth(Math.min(1, mood.rain))).lerp(NIGHT, smooth(mood.night))
    puffs.emit(wispTexes, at[0] + rand(-0.04, 0.04), at[1], at[2] + rand(-0.04, 0.04), { size: 0.55, life: 7, vy: 0.42, sway: 0.28, grow: 2.4, peak: 0.34 + mood.rain * 0.1, soft: true, color: tmp })
  })
  return <group ref={puffs.group} />
}

export function ChimneySmoke() {
  return <>{FLUES.map(([x, y, z, e], i) => <Flue key={i} at={[x, y, z]} every={e} />)}</>
}
