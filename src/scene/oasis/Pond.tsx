import { useEffect, useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { CircleGeometry, type Group, type Mesh } from 'three'
import { approach } from '../../math'
import { isActive, useStore } from '../../state/store'
import { reduceMotion, useSquash } from '../anim'
import { Part, cyl, noRay, type V3 } from '../parts'
import { LIVE, Static } from '../Static'
import { innerR } from '../igloo/Vessel'
import { STONY, useBaked } from './baked'
import { D } from './materials'

/** Le centre de la mare (dans la pièce) et ses rayons : l'eau, puis le sable mouillé autour. */
export const POND = { at: [1.85, 0, -1.0] as V3, rx: 0.95, rz: 0.75, wx: 1.3, wz: 1.05 }
const WATER_Y = 0.03
// la source : une pierre à 0,55 de haut, dans le fond de la mare ; le filet tombe devant, vers la caméra
const SPRING: V3 = [0.5, 0, -0.5]
const LIP_Y = 0.56
const SPLASH: V3 = [0.5 + 0.1, WATER_Y + 0.004, -0.5 + 0.1]
const DISC = new CircleGeometry(1, 44)

/**
 * La mare (objet « source » : le clapotis) : une petite nappe turquoise bordée de sable mouillé, de galets plats et de trois
 * bouquets de roseaux avec leurs massettes, quatre nénuphars, un seau de cuir au bord ; au fond, un chaos de grès roux d'où tombe un
 * filet d'eau (il s'amincit quand le son se tait). Quand la source joue, des ronds s'élargissent à l'endroit où le filet touche l'eau.
 * `position` est le centre de la mare, au sol.
 */
export function Pond() {
  const g = useRef<Group>(null!), stream = useRef<Mesh>(null!), rings = useRef<(Mesh | null)[]>([])
  const st = useRef({ on: 0, ph: 0 })
  const [rocksGeo, rocksMat] = useBaked('pondrocks', STONY)
  const ringMats = useMemo(() => [0, 1, 2].map(() => D.ring.clone()), [])
  useEffect(() => () => ringMats.forEach((m) => m.dispose()), [ringMats])
  useSquash('waterhole', g)
  useFrame(({ clock }, delta) => {
    const dt = Math.min(delta, 0.05), s = st.current
    s.on = approach(s.on, isActive(useStore.getState(), 'waterhole') ? 1 : 0, dt * 1.2)
    s.ph += dt * (0.4 + s.on * 1.1)
    // le filet : une texture qui descend, plus large et plus claire quand la source joue
    D.stream.map!.offset.y = -s.ph
    stream.current.scale.set(0.45 + s.on * 0.55, 1, 1)
    D.stream.opacity = 0.5 + s.on * 0.35
    // les ronds : trois anneaux décalés d'un tiers de période, qui s'élargissent et s'effacent
    const t = clock.elapsedTime
    rings.current.forEach((m, i) => {
      if (!m) return
      const k = reduceMotion ? 0.5 : (t * 0.55 + i / 3) % 1, r = 0.06 + k * 0.5
      m.scale.set(r, r * 0.8, 1)
      ringMats[i].opacity = Math.sin(Math.PI * k) * 0.7 * s.on
      m.visible = s.on > 0.02
    })
  })
  return (
    <group ref={g} userData={{ id: 'waterhole' }} position={POND.at}>
      <Static>
        {/* le modèle Blender `pondrocks` : la couronne de galets plats autour de l'eau, le chaos de grès roux d'où sort la source et son bec de
            pierre, trois bouquets de roseaux et leurs massettes, quatre nénuphars (une fleur), le seau de cuir cousu */}
        <Part geo={rocksGeo} m={rocksMat} />
        {/* l'eau du seau de cuir (le seau, ses cerclages et son anse sont dans le modèle) */}
        <Part geo={cyl(innerR(0.12, 0.095, 0.2, 0.12, 0.008), innerR(0.12, 0.095, 0.2, 0.12, 0.008), 0.004, 20)} m={D.water} p={[-0.62, 0.12, 0.62]} castShadow={false} />
      </Static>
      <mesh geometry={DISC} material={D.wet} position={[0, 0.006, 0]} rotation-x={-Math.PI / 2} scale={[POND.wx, POND.wz, 1]} raycast={noRay} />
      <group userData={LIVE}>
        <mesh geometry={DISC} material={D.water} position={[0, WATER_Y, 0]} rotation-x={-Math.PI / 2} scale={[POND.rx, POND.rz, 1]} receiveShadow raycast={noRay} renderOrder={1} />
        {/* le filet d'eau, du bec à la mare : un plan debout vers la caméra, dont la texture descend */}
        <mesh ref={stream} material={D.stream} position={[SPRING[0] + 0.06, (LIP_Y + WATER_Y) / 2 - 0.01, SPRING[2] + 0.12]} rotation-y={Math.PI / 4} raycast={noRay} renderOrder={2}>
          <planeGeometry args={[0.06, LIP_Y - WATER_Y - 0.02]} />
        </mesh>
        {[0, 1, 2].map((i) => (
          <mesh key={i} ref={(m) => { rings.current[i] = m }} material={ringMats[i]} position={SPLASH} rotation-x={-Math.PI / 2} raycast={noRay} renderOrder={3}>
            <planeGeometry args={[1, 1]} />
          </mesh>
        ))}
      </group>
    </group>
  )
}
