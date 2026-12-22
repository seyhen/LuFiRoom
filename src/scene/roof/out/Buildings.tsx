import { useMemo } from 'react'
import { PlaneGeometry, RepeatWrapping } from 'three'
import { Part, noRay, rbox } from '../../parts'
import { O } from './materials'

/** Une travée-étage de la texture de façade : 3 travées × 3 étages = 6,9 × 7,8 m. */
const TILE_W = 6.9, TILE_H = 7.8
for (const m of O.facade) {
  const t = m.map!, g = m.emissiveMap!
  t.wrapS = t.wrapT = g.wrapS = g.wrapT = RepeatWrapping
}

/** Le bas des immeubles : ils plongent dans le ciel (le fondu les efface bien avant). */
const BOTTOM = -12

/** Un plan de façade de `w` × `h`, dont la texture commence en haut (le dernier étage) et garde son échelle. */
function facadeGeo(w: number, h: number, shift = 0) {
  const g = new PlaneGeometry(w, h)
  const uv = g.attributes.uv
  for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * (w / TILE_W) + shift, 1 - (1 - uv.getY(i)) * (h / TILE_H))
  return g
}

export interface BlockProps {
  x0: number; x1: number; z0: number; z1: number
  /** Le dessus du toit. */
  top: number
  /** La brique (0 rouge, 1 blonde, 2 prune). */
  b: number
  /** Un parapet autour du toit (les voisins) ; notre immeuble n'en a pas (la terrasse est dessus). */
  parapet?: boolean
  /** Où commence la texture le long de la façade (deux voisins ne montrent pas les mêmes fenêtres). */
  shift?: number
}

/** Un immeuble : sa masse, ses deux façades vues (+x, +z), un toit de bitume et son parapet coiffé de pierre. */
export function Block({ x0, x1, z0, z1, top, b, parapet = true, shift = 0 }: BlockProps) {
  const w = x1 - x0, d = z1 - z0, h = top - BOTTOM
  const front = useMemo(() => facadeGeo(w, h - 0.6, shift), [w, h, shift])
  const side = useMemo(() => facadeGeo(d, h - 0.6, shift + 0.37), [d, h, shift])
  const cx = (x0 + x1) / 2, cz = (z0 + z1) / 2, fy = top - 0.6 - (h - 0.6) / 2
  return (
    <group>
      <Part geo={rbox(w, h, d, 0.05)} m={O.brick[b]} p={[cx, BOTTOM + h / 2, cz]} castShadow={false} />
      <mesh geometry={front} material={O.facade[b]} position={[cx, fy, z1 + 0.006]} receiveShadow raycast={noRay} />
      <mesh geometry={side} material={O.facade[b]} position={[x1 + 0.006, fy, cz]} rotation-y={Math.PI / 2} receiveShadow raycast={noRay} />
      {/* la corniche sous le toit */}
      <Part geo={rbox(w + 0.16, 0.16, d + 0.16, 0.05)} m={O.coping} p={[cx, top - 0.5, cz]} castShadow={false} />
      {parapet && (
        <>
          <Part geo={rbox(w - 0.04, 0.03, d - 0.04, 0.01)} m={O.tar} p={[cx, top + 0.005, cz]} castShadow={false} />
          {([[cx, z0 + 0.12, w, 0.24], [cx, z1 - 0.12, w, 0.24], [x0 + 0.12, cz, 0.24, d], [x1 - 0.12, cz, 0.24, d]] as const).map(([px, pz, pw, pd], i) => (
            <group key={i}>
              <Part geo={rbox(pw, 0.5, pd, 0.04)} m={O.brick[b]} p={[px, top + 0.25, pz]} castShadow={false} />
              <Part geo={rbox(pw + 0.06, 0.07, pd + 0.06, 0.025)} m={O.coping} p={[px, top + 0.53, pz]} castShadow={false} />
            </group>
          ))}
        </>
      )}
    </group>
  )
}
