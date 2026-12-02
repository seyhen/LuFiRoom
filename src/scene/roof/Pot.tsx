import { LatheGeometry, Vector2, type BufferGeometry } from 'three'
import { Part, cyl, type V3 } from '../parts'
import { R } from './materials'

const cache = new Map<string, BufferGeometry>()

/**
 * Le profil tourné d'un pot de terre cuite OUVERT : pied, ventre galbé, collerette roulée au bord, paroi intérieure qui redescend
 * jusqu'au fond. `r` est le rayon du bord, `h` la hauteur ; la terre se pose à `h - 0,04`.
 */
function potGeo(r: number, h: number) {
  const key = `${r},${h}`
  let g = cache.get(key)
  if (!g) {
    const rb = r * 0.74, ri = r * 0.86, lip = Math.min(h * 0.16, 0.05)
    const pts: [number, number][] = [
      [0.001, 0], [rb * 0.96, 0], [rb, 0.008 * h], [rb + (r - rb) * 0.55, h * 0.5], [r * 0.97, h - lip - 0.01],
      // la collerette : un bourrelet plus large que le ventre, arrondi, qui revient vers l'intérieur
      [r * 1.04, h - lip], [r * 1.07, h - lip * 0.45], [r * 1.03, h - 0.002], [r * 0.95, h], [ri, h - 0.006],
      // la paroi du dedans et le fond
      [ri * 0.97, h * 0.55], [0.001, h * 0.5],
    ]
    cache.set(key, (g = new LatheGeometry(pts.map(([x, y]) => new Vector2(x, y)), 28)))
  }
  return g
}

/** Un pot de terre cuite galbé et sa terre (le bord reste visible) ; `p` est son pied. Un pot ouvert : on voit la terre dedans. */
export function Pot({ p, r, h, soil = true, castShadow = true }: { p: V3; r: number; h: number; soil?: boolean; castShadow?: boolean }) {
  return (
    <group position={p}>
      <Part geo={potGeo(r, h)} m={R.terracotta} castShadow={castShadow} />
      {soil && <Part geo={cyl(r * 0.84, r * 0.84, 0.02, 20)} m={R.log} p={[0, h - 0.045, 0]} castShadow={false} />}
    </group>
  )
}
