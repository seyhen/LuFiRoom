import { useMemo } from 'react'
import { useFrame } from '@react-three/fiber'
import { PlaneGeometry } from 'three'
import { Part, noRay, rbox, type V3 } from '../../parts'
import { smooth } from '../../../math'
import { mood } from '../../anim'
import { useShape, type AtelierShape } from '../shape'
import { P } from './materials'
import { O } from './props'
import { R } from './roofMaterials'
import { BRISIS, GLASS, INSET, mansardGeo } from './Haussmann'

// L'habillage des toits de zinc : les terrassons à joints debout, la verrière d'un atelier d'artiste voisin, une cage d'escalier,
// un château d'eau, le linge et le potager d'un toit, des paraboles, des pigeons. Et plus loin, les toits qui se perdent dans la brume.


/** Le soir, la verrière et les lucarnes lointaines s'allument. */
export function RoofEvening() {
  useFrame(() => {
    const n = smooth(mood.night)
    R.glass.emissiveIntensity = n * 1.4
    R.farGlass.emissiveIntensity = n * 1.8
    for (const m of R.farWall) m.emissiveIntensity = n * 1.1
  })
  return null
}

/** Le dessus d'un toit : un plan de zinc à joints debout (une texture, jamais un aplat) posé sur la boîte lisse du terrasson. */
export function Terrasson({ cx, cz, w, d, y, far = false }: { cx: number; cz: number; w: number; d: number; y: number; far?: boolean }) {
  const g = useMemo(() => {
    const p = new PlaneGeometry(w, d), uv = p.attributes.uv
    for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * (w / 3.6), uv.getY(i) * (d / 1.8))
    return p
  }, [w, d])
  return <mesh geometry={g} material={far ? R.farZinc : R.seam} position={[cx, y, cz]} rotation-x={-Math.PI / 2} receiveShadow raycast={noRay} />
}

/** La verrière d'un atelier d'artiste : socle de zinc, fers et pignons (Blender : roofs.py), deux pans de verre qui s'allument le soir. */
export function Skylight({ p, ry = 0 }: { p: V3; ry?: number }) {
  const W = 1.9, D = 1.3, E = 0.28, H = 0.5, L = Math.hypot(D / 2, H), a = Math.atan2(H, D / 2)
  const pane = useMemo(() => new PlaneGeometry(W - 0.06, L), [L])
  return (
    <group position={p} rotation-y={ry}>
      <Part geo={useShape('skylight')} m={O.prop} castShadow={false} />
      <Part geo={pane} m={R.glass} p={[0, E + H / 2, D / 4]} rotation-x={-(Math.PI / 2 - a)} castShadow={false} raycast={noRay} />
      <Part geo={pane} m={R.glass} p={[0, E + H / 2, -D / 4]} rotation-x={-(Math.PI / 2 + a)} castShadow={false} raycast={noRay} />
    </group>
  )
}

/** Une cage d'escalier : murs enduits, porte bleue, toit de zinc à joints, évent, pots de fleurs ; sa lucarne s'allume. */
export function StairCage({ p }: { p: V3 }) {
  return (
    <group position={p}>
      <Part geo={useShape('staircage')} m={O.prop} castShadow={false} />
      <Part geo={rbox(0.31, 0.33, 0.03, 0.01)} m={P.dormerGlass} p={[0.3, 0.6, 0.475]} castShadow={false} />
    </group>
  )
}

/** Un élément posé sur un toit, fait dans Blender (roofs.py, beings.py) : château d'eau, linge, potager, parabole, pigeon… `p` : son pied. */
export function RoofProp({ name, p, ry = 0, s = 1 }: { name: AtelierShape; p: V3; ry?: number; s?: number }) {
  return <Part geo={useShape(name)} m={O.prop} p={p} rotation-y={ry} scale={s} castShadow={false} />
}

/** Une lucarne de loin : le même modèle que celles des voisins, dans la teinte pâle du lointain. */
function FarDormer({ p, ry }: { p: V3; ry: number }) {
  return (
    <group position={p} rotation-y={ry}>
      <Part geo={useShape('dormer')} m={O.farProp} castShadow={false} />
      <Part geo={GLASS} m={R.farGlass} p={[0, -0.04, 0.247]} castShadow={false} />
    </group>
  )
}

export interface FarProps { x0: number; x1: number; z0: number; z1: number; wall: number; top: number; s?: number; dormers?: [number, number]; chimney?: [number, number] }

/** Un immeuble lointain (13 à 17 m du centre) : pierre pâle, brisis et terrasson de zinc à joints, lucarnes et souches. Bas et voilé. */
export function FarBlock({ x0, x1, z0, z1, wall, top, s = 0, dormers = [2, 2], chimney }: FarProps) {
  const w = x1 - x0, d = z1 - z0, B = -8, h = wall - B, cx = (x0 + x1) / 2, cz = (z0 + z1) / 2
  const stack = useShape('chimney3')
  const roof = useMemo(() => mansardGeo(w, d), [w, d])
  const wallGeo = (len: number) => {
    const g = new PlaneGeometry(len, h), uv = g.attributes.uv
    for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * (len / 3.2), uv.getY(i) * (h / 3.2))
    return g
  }
  const front = useMemo(() => wallGeo(w), [w, h]) // eslint-disable-line react-hooks/exhaustive-deps
  const side = useMemo(() => wallGeo(d), [d, h]) // eslint-disable-line react-hooks/exhaustive-deps
  const ty = (wall + BRISIS + top) / 2, th = top - wall - BRISIS + 0.12
  return (
    <group>
      <Part geo={rbox(w, h - 0.03, d, 0.05)} m={R.farStone} p={[cx, B + (h - 0.03) / 2, cz]} castShadow={false} />
      <mesh geometry={front} material={R.farWall[s % 2]} position={[cx, B + h / 2, z1 + 0.006]} raycast={noRay} />
      <mesh geometry={side} material={R.farWall[s % 2]} position={[x1 + 0.006, B + h / 2, cz]} rotation-y={Math.PI / 2} raycast={noRay} />
      <Part geo={rbox(w + 0.24, 0.2, d + 0.24, 0.06)} m={R.farTrim} p={[cx, wall - 0.1, cz]} castShadow={false} />
      <Part geo={roof} m={R.farZinc} p={[cx, wall, cz]} castShadow={false} />
      <Part geo={rbox(w - INSET * 2 + 0.1, th, d - INSET * 2 + 0.1, 0.04)} m={R.farTrim} p={[cx, ty, cz]} castShadow={false} />
      <Terrasson cx={cx} cz={cz} w={w - INSET * 2 + 0.06} d={d - INSET * 2 + 0.06} y={ty + th / 2 + 0.012} far />
      {Array.from({ length: dormers[0] }, (_, i) => <FarDormer key={`z${i}`} p={[x0 + (w * (i + 0.5)) / dormers[0], wall + 1.0, z1 - INSET * 0.6]} ry={0} />)}
      {Array.from({ length: dormers[1] }, (_, i) => <FarDormer key={`x${i}`} p={[x1 - INSET * 0.6, wall + 1.0, z0 + (d * (i + 0.5)) / dormers[1]]} ry={Math.PI / 2} />)}
      {chimney && <Part geo={stack} m={O.farProp} p={[cx + chimney[0], top + 0.06, cz + chimney[1]]} castShadow={false} />}
    </group>
  )
}
