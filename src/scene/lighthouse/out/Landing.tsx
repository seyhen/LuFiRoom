import { useEffect, useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { NoColorSpace, type Group } from 'three'
import { smooth } from '../../../math'
import { mood, reduceMotion } from '../../anim'
import { LIVE, Static } from '../../Static'
import { Part, SPH, cyl } from '../../parts'
import { useBakedOut } from '../models'
import { S, bakedOut } from './materials'
import { useGlbSkin } from '../../glb'
import { SEA } from './Sea'

/**
 * Le ponton du gardien, contre la face +x du socle (côté caméra, entre la pièce et le phare) : son centre et son orientation. Le
 * ponton est dessiné l'échelle vers -z ; tourné d'un quart de tour, l'échelle se plaque contre la roche sous la pièce.
 */
export const DOCK = { x: 3.98, z: -0.5, ry: Math.PI / 2 }

/**
 * Le ponton du gardien : une échelle de fer qui descend le long de la roche, un plancher sur pilotis au ras de l'eau, un anneau
 * d'amarrage, et la barque bleue qui danse sur la houle (elle tangue plus fort dans la tempête), ses avirons rangés dedans.
 */
export function Landing() {
  const boat = useRef<Group>(null!), ph = useRef(0)
  const skiff = useGlbSkin('lighthouse', 'rowboat')
  const skiffM = useMemo(() => {
    if (skiff.map && skiff.map.colorSpace !== NoColorSpace) { skiff.map.colorSpace = NoColorSpace; skiff.map.needsUpdate = true }
    return bakedOut(skiff.map, skiff.normalMap)
  }, [skiff.map, skiff.normalMap])
  useEffect(() => () => skiffM.dispose(), [skiffM])
  const dock = useBakedOut('dock')
  useFrame((_, dt) => {
    const st = smooth(mood.storm)
    if (!reduceMotion) ph.current += Math.min(dt, 0.05) * (1.1 + st * 1.4)
    const p = ph.current, k = 1 + st * 2.2
    boat.current.position.y = SEA + 0.02 + Math.sin(p) * 0.035 * k
    boat.current.rotation.set(Math.sin(p * 0.8 + 1) * 0.05 * k, -0.5, Math.sin(p * 1.1) * 0.06 * k)
    // la lanterne du ponton : allumée le soir, un peu dès que le temps s'assombrit
    const lit = Math.min(1, smooth(mood.night) + smooth(mood.rain) * 0.3 + st * 0.3)
    S.dockLamp.emissiveIntensity = lit * 3
    S.dockGlow.opacity = lit * 0.85
    S.dockPool.opacity = lit * 0.6
  })
  return (
    <group position={[DOCK.x, 0, DOCK.z]} rotation-y={DOCK.ry}>
      <Static>
        {/* l'échelle, le plancher, les pieux, la bitte et l'aussière, le pneu-défense, le poteau de la lanterne, le casier, le cordage et
            le seau : Blender (scripts/blender/lighthouse/dock.py) ; la lanterne qui s'allume reste ici */}
        <Part geo={dock.geo} m={dock.m} p={[0, SEA, 0]} />
        <Part geo={cyl(0.055, 0.055, 0.14, 10)} m={S.dockLamp} p={[0.78, SEA + 0.97, -0.38]} castShadow={false} />
      </Static>
      <sprite material={S.dockGlow} position={[0.78, SEA + 0.97, -0.38]} scale={1.6} renderOrder={4} raycast={() => null} />
      {/* la flaque de lumière de la lanterne sur le plancher et l'eau autour */}
      <mesh material={S.dockPool} position={[0.5, SEA + 0.33, 0.2]} rotation-x={-Math.PI / 2} renderOrder={3} raycast={() => null}><planeGeometry args={[2.6, 2.6]} /></mesh>
      <group ref={boat} position={[1.15, SEA, 0.95]} userData={LIVE}>
        <Static>
          {/* la même barque que celle du large (Blender), ses avirons posés en travers des bancs */}
          <Part geo={skiff.geo} m={skiffM} />
          {[-0.1, 0.1].map((dz) => <Part key={dz} geo={cyl(0.018, 0.018, 1.4, 6)} m={S.wood} p={[0, 0.23, dz]} rotation-z={Math.PI / 2 - 0.04} castShadow={false} />)}
        </Static>
      </group>
    </group>
  )
}

/** La bouée à cloche qui roule sur la houle : flotteur rouge et blanc, cage, cloche, lanterne verte. */
export function BellBuoy({ x, z }: { x: number; z: number }) {
  const g = useRef<Group>(null!), ph = useRef(0)
  const buoy = useBakedOut('bellbuoy')
  useFrame((_, dt) => {
    const st = smooth(mood.storm)
    if (!reduceMotion) ph.current += Math.min(dt, 0.05) * (0.9 + st)
    const p = ph.current, k = 1 + st * 2
    g.current.position.y = SEA + Math.sin(p) * 0.05 * k
    g.current.rotation.set(Math.sin(p * 0.9) * 0.08 * k, 0, Math.cos(p * 0.7) * 0.08 * k)
  })
  return (
    <group ref={g} position={[x, SEA, z]} userData={LIVE}>
      <Static>
        {/* le flotteur, la cage, la cloche et ses battants : Blender (scripts/blender/lighthouse/bellbuoy.py) ; le feu vert reste ici */}
        <Part geo={buoy.geo} m={buoy.m} />
        <Part geo={SPH} m={S.lamp} p={[0, 1.15, 0]} scale={0.06} castShadow={false} />
      </Static>
    </group>
  )
}
