import { useMemo } from 'react'
import { ExtrudeGeometry, Path, Shape, ShapeGeometry } from 'three'
import { rb } from './box'
import { Part, rrPath, worldUV } from '../parts'
import { T } from './materials'
import { WOOD, useBaked } from './baked'
import { DECK, LIMB, ROOF, TRUNK, roofY } from './layout'

const HOLE = TRUNK.r + 0.09 // le jour laissé autour du tronc : le chêne grandit, la cabane ne le serre pas

/** Le plancher percé pour le tronc : la dalle (ses chants) et le dessus de planches (un plan, pour que la texture garde sa taille). */
function deckGeos() {
  const { x0, x1, z0, z1, t } = DECK
  // la forme est dans le plan (x, -z) : tournée de -90° autour de x, elle se couche à plat
  const outline = () => {
    const s = rrPath(new Shape(), x0, -z1, x1 - x0, z1 - z0, 0.12)
    s.holes.push(new Path().absarc(TRUNK.x, -TRUNK.z, HOLE, 0, Math.PI * 2, true))
    s.holes.push(new Path().absarc(LIMB.x, -LIMB.z, LIMB.r + 0.1, 0, Math.PI * 2, true))
    return s
  }
  const slab = new ExtrudeGeometry(outline(), { depth: t, bevelEnabled: true, bevelThickness: 0.025, bevelSize: 0.025, bevelSegments: 2, curveSegments: 24 })
  const top = new ShapeGeometry(outline(), 24)
  // UV du dessus en unités de la pièce : une tuile de planches tous les deux mètres
  const uv = top.attributes.uv
  for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) / 2, uv.getY(i) / 2)
  return { slab, top }
}

/**
 * La plateforme dans le chêne : le plancher de planches blondes percé pour le tronc, sa rive, et le toit en appentis de bardeaux
 * terracotta sur la bande du fond, percé pour le tronc. Toute la charpente (solives, garde-corps, poteaux, mains courantes de corde et
 * fanions, pannes, chevrons, rives) est le modèle Blender `frame`.
 */
export function Deck() {
  const { slab, top } = useMemo(deckGeos, [])
  const frame = useBaked('frame', WOOD, 1.06)
  const { x0, x1, z0, z1, t } = DECK
  const { yBack, yFront } = ROOF
  const slope = Math.atan2(yBack - yFront, ROOF.z1 - ROOF.z0)
  // le toit en morceaux, autour du tronc : [x0, x1, z0, z1]
  const gapX0 = TRUNK.x - TRUNK.rTop - 0.16, gapX1 = TRUNK.x + TRUNK.rTop + 0.16
  const pieces: [number, number, number, number][] = [
    [ROOF.x0, gapX0, ROOF.z0, ROOF.z1],
    [gapX1, ROOF.x1, ROOF.z0, ROOF.z1],
    [gapX0, gapX1, ROOF.z0, TRUNK.z - TRUNK.rTop - 0.16],
    [gapX0, gapX1, TRUNK.z + TRUNK.rTop + 0.16, ROOF.z1],
  ]
  return (
    <>
      {/* la dalle du plancher et ses chants, le dessus de planches */}
      <Part m={T.plank} geometry={slab} p={[0, -t - 0.025, 0]} rotation-x={-Math.PI / 2} />
      <mesh geometry={top} material={T.deck} position={[0, 0.003, 0]} rotation-x={-Math.PI / 2} receiveShadow />
      {/* la rive : une planche de chant le long des deux bords qu'on voit */}
      <Part geo={worldUV(rb(0.06, 0.2, z1 - z0 - 0.1, 0.02), 1)} m={T.boards} p={[x1 + 0.02, -0.09, (z0 + z1) / 2]} castShadow={false} />
      <Part geo={worldUV(rb(x1 - x0 - 0.1, 0.2, 0.06, 0.02), 1)} m={T.boards} p={[(x0 + x1) / 2, -0.09, z1 + 0.02]} castShadow={false} />
      {/* la charpente : solives, poutres, garde-corps, poteaux, mains courantes de corde et fanions, poteaux, pannes et chevrons du
          toit, rives, gouttière, mousse du tronc : le modèle Blender `frame` */}
      <Part geo={frame.geo} m={frame.m} />
      {pieces.map(([a, b, c, d]) => {
        const w = b - a, l = (d - c) / Math.cos(slope), z = (c + d) / 2, y = roofY(z)
        return (
          <group key={`${a}${c}`} position={[(a + b) / 2, y + ROOF.t / 2, z]} rotation-x={slope}>
            <Part geo={rb(w, ROOF.t, l, 0.03)} m={T.plank} />
            <mesh material={T.shingles} position={[0, ROOF.t / 2 + 0.008, 0]} rotation-x={-Math.PI / 2} receiveShadow castShadow>
              <planeGeometry args={[w - 0.02, l - 0.02]} />
            </mesh>
          </group>
        )
      })}
    </>
  )
}

/** L'échelle de corde qui pend du bord de droite, dans l'ouverture du garde-corps : deux cordes, des barreaux de bois rond. */
export function RopeLadder() {
  const { geo, m } = useBaked('ladder', WOOD, 1.08)
  return <Part geo={geo} m={m} />
}
