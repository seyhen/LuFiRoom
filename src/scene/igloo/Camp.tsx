import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group } from 'three'
import { rand } from '../../math'
import { Part, SPH, cyl, rbox, type V3 } from '../parts'
import { LIVE, Static } from '../Static'
import { reduceMotion } from '../anim'
import { I } from './materials'
import { Trout } from './Trout'
import { FABRIC, MITT, SCARF, SOCKS } from './Soft'
import { useBaked, WOODY } from './models'

// Ce qui sèche sur le séchoir : [x le long de la barre, sorte, couleur].
const LAUNDRY: [number, 'sock' | 'mitten' | 'scarf', 'red' | 'wool' | 'grey'][] = [
  [-0.3, 'sock', 'red'], [-0.12, 'mitten', 'grey'], [0.06, 'sock', 'wool'], [0.26, 'scarf', 'red'],
]

/**
 * Le séchoir pliant de bois, près du réchaud : deux cadres en A reliés par deux barres, et ce qu'on fait sécher à la chaleur
 * (des chaussettes de laine, une moufle, une écharpe), pincé par des pinces à linge. Le linge se balance à peine dans l'air chaud.
 */
export function DryingRack({ position, ry = 0 }: { position: V3; ry?: number }) {
  const sway = useRef<Group[]>([]), ph = useRef(LAUNDRY.map(() => rand(0, 6)))
  useFrame((_, delta) => {
    if (reduceMotion) return
    sway.current.forEach((g, i) => {
      ph.current[i] += Math.min(delta, 0.05) * (0.9 + i * 0.13)
      g.rotation.x = Math.sin(ph.current[i]) * 0.05
    })
  })
  const [frame, frameM] = useBaked('rack', WOODY)
  const mat = (c: 'red' | 'wool' | 'grey') => (c === 'red' ? I.woolRed : c === 'wool' ? I.wool : I.greyFur)
  return (
    <group position={position} rotation-y={ry}>
      {/* le modèle Blender (rack.py) : les cadres en A, les barres, la ficelle, les bottes de feutre qui sèchent dessous */}
      <Static>
        <Part geo={frame} m={frameM} />
      </Static>
      {LAUNDRY.map(([x, kind, c], i) => (
        <group key={x} ref={(el) => void (el && (sway.current[i] = el))} position={[x, 0.86, 0]} userData={LIVE}>
          {/* la pince à linge */}
          <Part geo={rbox(0.018, 0.05, 0.024, 0.006)} m={I.crate} p={[0, 0.01, 0]} castShadow={false} />
          {kind === 'sock' && (
            <>
              <mesh geometry={SOCKS[c === 'red' ? 'red' : 'wool']} material={FABRIC} castShadow />
              {/* la maille du talon : trois points de couture */}
              {[0, 1, 2].map((k) => (
                <Part key={k} geo={SPH} m={c === 'red' ? I.wool : I.woolRed} scale={[0.004, 0.004, 0.004]} p={[-0.018, -0.215 - k * 0.012, 0.034]} castShadow={false} />
              ))}
            </>
          )}
          {kind === 'mitten' && (
            <>
              <mesh geometry={MITT} material={FABRIC} castShadow />
              <Part geo={cyl(0.05, 0.05, 0.06, 14)} m={mat(c)} p={[0, -0.025, 0]} />
            </>
          )}
          {kind === 'scarf' && (
            <>
              <mesh geometry={SCARF[0]} material={FABRIC} position={[-0.02, 0, 0.012]} castShadow />
              <mesh geometry={SCARF[1]} material={FABRIC} position={[0.04, 0, -0.012]} castShadow />
              {/* les franges de laine au bout du pan de devant */}
              {Array.from({ length: 7 }, (_, k) => (
                <Part key={k} geo={cyl(0.004, 0.0035, 0.045, 4)} m={I.woolRed} p={[-0.02 - 0.05 + k * 0.0167, -0.43, 0.012]} castShadow={false} />
              ))}
            </>
          )}
        </group>
      ))}
    </group>
  )
}

/**
 * Le seau du pêcheur, près du trou : un seau d'acier émaillé et son anse, de l'eau, et la prise du jour, une truite argentée dont
 * la queue dépasse.
 */
export function FishBucket({ position }: { position: V3 }) {
  // le seau lui-même (ouvert, son anse) est dans le modèle `yard` ; ici l'eau et la truite
  return (
    <group position={position}>
      <Part geo={cyl(0.129, 0.127, 0.01, 24)} m={I.water} p={[0, 0.215, 0]} castShadow={false} />
      {/* la truite : d'une seule peau (voir Trout.tsx), le corps qui sort de l'eau en biais, la queue en l'air */}
      <Trout />
    </group>
  )
}
