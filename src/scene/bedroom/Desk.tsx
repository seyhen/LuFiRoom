import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { rand } from '../../math'
import { M } from '../materials'
import { Part, cyl, noRay, rbox } from '../parts'
import { reduceMotion, useParticles } from '../anim'
import { wispTex, wispTexes } from '../textures'
import { B } from './materials'
import { WOOD, useBaked, useVerts } from './baked'
import { preloadGlb } from '../glb'

preloadGlb('bedroom', ['desk', 'deskset'])

const MUG = [2.7, 1.35, -2.2] as const

/** Bureau en bois clair (modelé dans Blender, scripts/blender/bedroom/desk.py) : sous-main, cahier ouvert, et ce qui est posé dessus (deskset.py : portable, pot à crayons lapin, mug endormi, bloc de notes). Le mug fume toujours. Le ventilo et la radio sont posés dessus aussi. */
export function Desk() {
  const desk = useBaked('desk', WOOD), set = useVerts('deskset')
  const steam = useParticles(), since = useRef(0)
  useFrame((_, delta) => {
    if (reduceMotion) return
    since.current += Math.min(delta, 0.05)
    if (since.current > 0.45) {
      since.current = 0
      steam.emit(wispTexes, MUG[0] + rand(-0.03, 0.03), MUG[1] + 0.3, MUG[2] + rand(-0.02, 0.02), { size: 0.3, life: 2.9, vy: 0.2, sway: 0.05, grow: 0.8, peak: 0.85, soft: true })
    }
  })
  return (
    <>
      {/* le bureau (plateau, ceinture, tiroirs, pieds, traverses, sous-main, crayon posé) vient de Blender */}
      <Part geo={desk.geo} m={desk.m} />
      <Part geo={rbox(0.6, 0.03, 0.4, 0.015)} m={B.notebook} p={[1.3, 1.372, -2.1]} rotation-y={0.12} />
      <Part geo={set} m={B.vinyl} />
      {/* la boisson, un peu sous le bord du mug */}
      <Part geo={cyl(0.089, 0.089, 0.01, 24)} m={M.toffee} p={[MUG[0], MUG[1] + 0.182, MUG[2]]} castShadow={false} />
      <group ref={steam.group} />
      {reduceMotion && (
        <sprite scale={0.34} position={[MUG[0], MUG[1] + 0.5, MUG[2]]} raycast={noRay}>
          <spriteMaterial map={wispTex} transparent depthWrite={false} opacity={0.8} />
        </sprite>
      )}
    </>
  )
}
