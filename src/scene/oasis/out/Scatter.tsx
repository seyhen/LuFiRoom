import { useMemo } from 'react'
import { seeded } from '../../../math'
import { slabGap } from '../../outdoor'
import { Foliage } from '../../nature/Foliage'
import { Leaf } from '../../nature/Leaf'
import { GROVE, groundY } from './ground'
import { O } from './materials'

// Les petites choses des dunes : des buissons d'épines (le dromadaire en broute) et des touffes d'herbe sèche, éparpillés à la graine, jamais sur le socle,
// dans le bosquet, devant le dromadaire accroupi ni sur la voie de la caravane (x + z autour de 11,2). Ils cassent le sable nu des côtés et du devant
// sans rien cacher : bas, jaune paille, à 6 m du centre au moins.

const KO = (x: number, z: number) =>
  slabGap(x, z) < 3.2 || Math.hypot(x - GROVE.c[0], z - GROVE.c[1]) < GROVE.r + 1.5 || Math.hypot(x - 5.4, z + 0.6) < 3.4 ||
  Math.abs(x + z - 9.0) < 2.4 || (x < -4 && z > -1 && z < 11 && x > -17.5) || (x > 3.5 && z < -4.5) || Math.hypot(x, z) > 14.5

export function Scatter() {
  const { bushes, tufts } = useMemo(() => {
    const r = seeded(77), b: [number, number, number, number][] = [], t: [number, number, number][] = []
    for (let i = 0; i < 400 && (b.length < 12 || t.length < 14); i++) {
      const a = r() * Math.PI * 2, d = 6 + r() * 8.5, x = Math.cos(a) * d, z = Math.sin(a) * d
      if (KO(x, z) || b.concat(t as never).some((q) => Math.hypot(q[0] - x, q[1] - z) < 2.2)) continue
      if (r() < 0.5 && b.length < 12) b.push([x, z, 0.28 + r() * 0.3, r() * 6])
      else if (t.length < 14) t.push([x, z, r() * 6])
    }
    return { bushes: b, tufts: t }
  }, [])
  return (
    <>
      {bushes.map(([x, z, k, ry], i) => <Foliage key={i} v={i + 2} p={[x, groundY(x, z) - 0.06, z]} s={[k * 1.3, k * 0.8, k]} ry={ry} m={O.thorn} shadow={false} />)}
      {tufts.map(([x, z, seed], i) => (
        <group key={`t${i}`} position={[x, groundY(x, z) - 0.04, z]}>
          {Array.from({ length: 9 }, (_, k) => (
            <group key={k} rotation-y={k * 0.7 + seed}>
              <Leaf kind="lance" w={0.045} l={0.5 + (k % 4) * 0.12} m={O.dryGrass} p={[0, 0, 0.03]} r={[-1.0 - (k % 3) * 0.12, 0, 0]} />
            </group>
          ))}
        </group>
      ))}
    </>
  )
}
