import { useRef } from 'react'
import { LatheGeometry, Vector2 } from 'three'
import { Vessel } from '../igloo/Vessel'
import { useFrame } from '@react-three/fiber'
import { rand } from '../../math'
import { M } from '../materials'
import { Batch, Part, SPH, cyl, noRay, rbox, type Item } from '../parts'
import { reduceMotion, useParticles } from '../anim'
import { wispTex, wispTexes } from '../textures'
import { B } from './materials'

const LEGS = [[0.42, -2.9], [0.42, -2.1], [2.78, -2.9], [2.78, -2.1]]
const MUG = [2.72, 1.35, -2.2] as const
const POT = [0.52, 1.35, -2.25] as const

// Crayons dans le pot : ils partent en éventail.
const PENCILS: Item[] = [
  { p: [POT[0] - 0.02, POT[1] + 0.24, POT[2]], s: [0.012, 0.3, 0.012], r: [0, 0, 0.25], c: 0xf3afc6 },
  { p: [POT[0] + 0.02, POT[1] + 0.25, POT[2] + 0.01], s: [0.012, 0.32, 0.012], r: [0.2, 0, -0.18], c: 0x37a3b5 },
  { p: [POT[0], POT[1] + 0.23, POT[2] - 0.02], s: [0.012, 0.28, 0.012], r: [-0.25, 0, 0.05], c: 0xf6d071 },
]

const MUG_GEO = new LatheGeometry(
  [[0.0001, 0], [0.075, 0], [0.085, 0.008], [0.09, 0.05], [0.094, 0.15], [0.097, 0.195], [0.093, 0.205], [0.086, 0.198], [0.082, 0.15], [0.0001, 0.15]].map(([r, y]) => new Vector2(r, y)),
  40,
)
MUG_GEO.computeVertexNormals()

/** Bureau en bois clair : sous-main, cahier ouvert et crayon, pot à crayons, et un mug qui fume toujours. Le portable, le ventilo et la radio sont posés dessus. */
export function Desk() {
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
      {/* plateau au chant arrondi, ceinture, et un tiroir à droite (il dépasse de la ceinture : pas de grésillement) */}
      <Part geo={rbox(2.6, 0.12, 1.0, 0.06)} m={M.woodLight} p={[1.6, 1.29, -2.5]} />
      <Part geo={rbox(2.3, 0.12, 0.84, 0.04)} m={M.woodLeg} p={[1.6, 1.17, -2.5]} />
      <Part geo={rbox(0.74, 0.15, 0.06, 0.035)} m={M.woodLight} p={[2.3, 1.16, -2.065]} />
      <Part geo={cyl(0.035, 0.035, 0.04, 14)} m={M.butter} p={[2.3, 1.16, -2.02]} rotation-x={Math.PI / 2} castShadow={false} />
      <Part geo={SPH} m={M.butter} scale={[0.04, 0.04, 0.025]} p={[2.3, 1.16, -1.995]} castShadow={false} />
      {/* pieds fuselés, chaussés d'un patin */}
      {LEGS.map(([x, z]) => (
        <group key={`${x}${z}`}>
          <Part geo={cyl(0.055, 0.032, 1.12, 14)} m={M.woodLeg} p={[x, 0.62, z]} />
          <Part geo={SPH} m={M.plum} scale={[0.04, 0.03, 0.04]} p={[x, 0.03, z]} castShadow={false} />
        </group>
      ))}
      <Part geo={rbox(1.15, 0.014, 0.52, 0.01)} m={B.lilac} p={[1.3, 1.357, -2.3]} castShadow={false} />
      <Part geo={rbox(0.6, 0.03, 0.4, 0.015)} m={B.notebook} p={[1.3, 1.372, -2.1]} rotation-y={0.12} />
      <Part geo={cyl(0.011, 0.011, 0.3, 8)} m={M.butter} p={[1.58, 1.4, -2.08]} rotation={[0, 0.5, Math.PI / 2]} castShadow={false} />
      {/* le pot à crayons : un gobelet ouvert à lèvre roulée (on voit les crayons y entrer), une bande rose */}
      <Vessel p={[POT[0], POT[1], POT[2]]} rt={0.08} rb={0.066} h={0.17} m={M.mint} inner={B.potInner} rim={M.mint} t={0.012} />
      <Part m={B.blush} p={[POT[0], POT[1] + 0.06, POT[2]]} rotation-x={Math.PI / 2} castShadow={false}>
        <torusGeometry args={[0.072, 0.008, 6, 28]} />
      </Part>
      <Batch geo={cyl(1, 1, 1, 6)} m={B.trim} items={PENCILS} />
      {/* le mug : un gobelet tourné au pied un peu resserré, à lèvre arrondie, un cœur rose peint sur le côté */}
      <Part geo={MUG_GEO} m={M.mug} p={[MUG[0], MUG[1], MUG[2]]} />
      <Part geo={SPH} m={B.blush} scale={[0.004, 0.03, 0.03]} p={[MUG[0] + 0.066, MUG[1] + 0.1, MUG[2] + 0.066]} rotation-y={Math.PI / 4} castShadow={false} />
      {/* l'anse sur le côté droit de l'écran (la caméra regarde vers -x, -z) : de face, elle se lit comme un anneau, pas comme une pastille collée */}
      <Part m={M.mug} p={[MUG[0] + 0.085, MUG[1] + 0.11, MUG[2] - 0.085]} rotation-y={Math.PI / 4}>
        <torusGeometry args={[0.055, 0.017, 8, 18]} />
      </Part>
      {/* la boisson dépasse d'un cheveu du bord : à la même hauteur que lui, les deux surfaces se disputent le pixel et grésillent */}
      <Part geo={cyl(0.083, 0.083, 0.01, 24)} m={M.toffee} p={[MUG[0], MUG[1] + 0.186, MUG[2]]} castShadow={false} />
      <group ref={steam.group} />
      {reduceMotion && (
        <sprite scale={0.34} position={[MUG[0], MUG[1] + 0.5, MUG[2]]} raycast={noRay}>
          <spriteMaterial map={wispTex} transparent depthWrite={false} opacity={0.8} />
        </sprite>
      )}
    </>
  )
}
