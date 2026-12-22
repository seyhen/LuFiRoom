import { useMemo } from 'react'
import { CircleGeometry } from 'three'
import { Batch, type Item } from '../../parts'
import { Rock } from '../../nature/Rock'
import { O } from './materials'
import { snowY } from './ground'
import { Thing } from './Yard'

/** Le devant de la clairière est à 10 à 14 du centre : fondu large (`O.vcWide`), sinon tout n'y est que fantôme bleuté. */
const M = O.vcWide
// Les détails de la clairière, pour que la neige du devant ne soit pas un grand aplat vide : souches coiffées de neige, pierres
// enneigées, touffes de ronces sèches, piquets de la vieille clôture, une branche tombée, les traces d'un lièvre.

const PAW = new CircleGeometry(1, 12)

/** Une pierre de la clairière sous son bonnet de neige. */
function SnowRock({ x, z, s, v, ry = 0 }: { x: number; z: number; s: number; v: number; ry?: number }) {
  return <Rock v={v} p={[x, snowY(x, z) - s * 0.15, z]} s={[s, s * 0.78, s * 0.86]} ry={ry} m={O.rockWide} moss={O.snowWide} shadow={false} />
}

type At = { x: number; z: number; s?: number; ry?: number }
/** Souche sciée coiffée de neige, ronces sèches et leurs baies, branche tombée, piquet de la vieille clôture : scripts/blender/cabin/yard.py. */
const Stump = (p: At) => <Thing name="stump" m={M} dy={-0.03} cast={false} {...p} />
const Brambles = (p: At) => <Thing name="brambles" m={M} dy={-0.03} cast={false} {...p} />
const FallenBranch = (p: At) => <Thing name="branch" m={M} cast={false} {...p} />
const Stake = (p: At) => <Thing name="stake" m={M} dy={-0.02} cast={false} {...p} />

/** Les traces d'un lièvre : par bonds, deux grandes pattes de derrière côte à côte, deux petites devant, qui filent de la lisière à la ronce. */
function hareTracks(from: [number, number], to: [number, number]): Item[] {
  const out: Item[] = [], dx = to[0] - from[0], dz = to[1] - from[1], len = Math.hypot(dx, dz), ux = dx / len, uz = dz / len, ang = Math.atan2(ux, uz)
  const n = Math.floor(len / 0.62)
  for (let k = 0; k < n; k++) {
    const t = (k + 0.5) / n, cx = from[0] + dx * t, cz = from[1] + dz * t
    // les pattes arrière (grandes, côte à côte) puis les pattes avant (petites, l'une derrière l'autre)
    for (const s of [-1, 1]) {
      const hx = cx - uz * s * 0.1, hz = cz + ux * s * 0.1
      out.push({ p: [hx, snowY(hx, hz) + 0.014, hz], s: [0.045, 0.11, 1], r: [-Math.PI / 2, 0, ang] })
      const fx = cx - ux * 0.3 - uz * s * 0.03 * (k % 2 ? 1 : -1), fz = cz - uz * 0.3 + ux * s * 0.03 * (k % 2 ? 1 : -1)
      out.push({ p: [fx, snowY(fx, fz) + 0.014, fz], s: [0.03, 0.05, 1], r: [-Math.PI / 2, 0, ang] })
    }
  }
  return out
}

/** La clairière du devant : à poser dans le `<Static>` du dehors. Les positions viennent de la projection à 1440 px (le devant, de part et d'autre du mixeur). */
export function Clearing() {
  const tracks = useMemo(() => [...hareTracks([-10.5, 6.2], [-7.4, 10.4]), ...hareTracks([15.2, -6.2], [12.4, -2.2])], [])
  return (
    <>
      {/* devant à gauche */}
      <Stump x={-6.4} z={8.1} s={1.1} ry={0.6} />
      <SnowRock x={-8.2} z={7.0} s={0.46} v={2} ry={1.2} />
      <SnowRock x={-7.6} z={7.6} s={0.27} v={5} ry={0.3} />
      <Brambles x={-5.0} z={9.1} s={1.1} />
      <Stake x={-8.6} z={4.6} />
      <Stake x={-9.4} z={3.4} s={0.85} ry={1.8} />
      <FallenBranch x={-4.4} z={7.6} ry={0.55} />
      <Stump x={-2.8} z={11.2} s={0.95} ry={1.4} />
      <SnowRock x={-5.8} z={11.0} s={0.55} v={4} ry={0.9} />
      <SnowRock x={-5.2} z={11.6} s={0.3} v={0} ry={2.0} />
      <Brambles x={-7.4} z={10.2} s={1.2} />
      <FallenBranch x={-2.2} z={10.0} ry={0.2} />
      {/* devant à droite, au-delà du sentier */}
      <Stump x={11.8} z={-0.8} s={1.2} ry={2.1} />
      <SnowRock x={13.0} z={-3.0} s={0.52} v={3} ry={0.8} />
      <SnowRock x={13.4} z={-1.2} s={0.34} v={1} ry={2.2} />
      <Brambles x={12.8} z={-4.4} s={1.15} />
      <FallenBranch x={13.6} z={-3.6} ry={-0.4} />
      <Batch geo={PAW} m={O.print} items={tracks} />
    </>
  )
}
