import { Part, rbox, type V3 } from '../../parts'
import { useVC } from '../models'
import { O } from './materials'
import { snowY } from './ground'

// Le mobilier de la clairière, modelé dans Blender (scripts/blender/cabin/yard.py) en couleurs de sommets : tout partage `O.vc` et ne fait qu'un
// tracé dans le `<Static>` du dehors.

/** Un modèle posé sur la neige. */
export function Thing({ name, x, z, ry = 0, s = 1, dy = 0, m = O.vc, cast = true }: { name: string; x: number; z: number; ry?: number; s?: number; dy?: number; m?: typeof O.vc; cast?: boolean }) {
  return <Part geo={useVC(name)} m={m} p={[x, snowY(x, z) + dy, z]} rotation-y={ry} scale={s} castShadow={cast} />
}

/** La barrière de perches, à moitié dans la neige : des poteaux coiffés de neige, deux perches entre chacun (le modèle `rail` fait 2 m, on l'étire). */
export function Fence({ posts }: { posts: [number, number][] }) {
  const post = useVC('post'), rail = useVC('rail')
  const pts = posts.map(([x, z]): V3 => [x, snowY(x, z), z])
  return (
    <>
      {pts.map((p, i) => <Part key={i} geo={post} m={O.vc} p={p} rotation={[0.03 * (i % 2 ? 1 : -1), 0.3 * i, 0.04 * (i % 3 - 1)]} />)}
      {pts.slice(1).map((b, i) => {
        const a = pts[i], dx = b[0] - a[0], dz = b[2] - a[2], d = Math.hypot(dx, dz)
        return <Part key={i} geo={rail} m={O.vc} p={a} rotation={[0, Math.atan2(-dz, dx), Math.atan2(b[1] - a[1], d)]} scale={[d / 2, 1, 1]} />
      })}
    </>
  )
}

/** Le lampadaire du sentier : poteau, potence, houx noué et lanterne de fer ; sa vitre s'allume le soir (voir Surroundings). */
export function LampPost({ x, z }: { x: number; z: number }) {
  return (
    <>
      <Thing name="lamppost" x={x} z={z} />
      <Part geo={rbox(0.18, 0.24, 0.18, 0.03)} m={O.lanternGlass} p={[x + 0.4, snowY(x, z) + 1.63, z]} castShadow={false} />
    </>
  )
}
