import { useMemo } from 'react'
import { BufferGeometry, Float32BufferAttribute } from 'three'
import { seeded } from '../../../math'
import { Batch, SPH_LO, noRay, type Item, type V3 } from '../../parts'
import { groundGrid, noise, sstep } from '../../outdoor'
import { Rock } from '../../nature/Rock'
import { D, useSeaModel } from './materials'

/** Le fond : sable à -3,4, des dunes douces, un récif qui monte derrière à gauche. */
export const FLOOR = -3.4
export function floorY(x: number, z: number) {
  const behind = -(x + z) / Math.SQRT2
  return FLOOR + noise(x * 0.3, z * 0.3) * 0.25 + 1.2 * sstep(4.5, 10, behind) + 0.6 * sstep(5, 9, -x)
}
const floorColor = (x: number, z: number): [number, number, number] => {
  const n = noise(x * 0.5 + 4, z * 0.5) * 0.06
  return [0.92 + n, 0.94 + n, 0.92 + n]
}

/** Un éventail de mer : une feuille dentelée dressée (u en travers, v en hauteur : le courant la fait onduler). */
function fanGeo() {
  const pos: number[] = [], uv: number[] = [], idx: number[] = [], N = 10, M = 6
  for (let j = 0; j <= M; j++) for (let i = 0; i <= N; i++) {
    const u = i / N - 0.5, v = j / M, w = Math.sin(Math.PI * Math.min(1, v * 1.2 + 0.1)) * 0.5
    pos.push(u * w * 1.2, v * 0.7, Math.sin(u * 3) * 0.03); uv.push(u + 0.5, v)
  }
  for (let j = 0; j < M; j++) for (let i = 0; i < N; i++) { const a = j * (N + 1) + i, b = a + N + 1; idx.push(a, b, a + 1, a + 1, b, b + 1) }
  const g = new BufferGeometry()
  g.setAttribute('position', new Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new Float32BufferAttribute(uv, 2)); g.setIndex(idx); g.computeVertexNormals()
  return g
}

/** Les massifs du récif : [x, z, couleur d'origine des coraux branchus (les modèles reefa et reefb ont leurs couleurs)]. */
const PATCHES: [number, number, number][] = [[-5.2, 3.6, 0xf08a9a], [5.4, -3.0, 0xffb86a], [4.6, 4.8, 0xa8e0d0], [-6.2, -2.8, 0xff9a6a], [-2.2, 6.4, 0xd8a0f0], [7.0, 1.4, 0xf4d06a]]

/**
 * Le fond de la mer sous le sous-marin : du sable ridé où dansent les reflets de la surface, des roches, des massifs de corail
 * (branchus, cerveaux, éponges en tubes, éventails qui ondulent, anémones), des étoiles de mer.
 */
export function Seabed() {
  const ground = useMemo(() => {
    const g = groundGrid(0, 0, 30, 60, floorY, floorColor, 3)
    return g
  }, [])
  const reefA = useSeaModel('reefa'), reefB = useSeaModel('reefb')
  const reef = useMemo(() => {
    const r = seeded(41), anem: Item[] = [], fans: { p: V3; ry: number; s: number }[] = []
    PATCHES.forEach(([x, z], k) => {
      fans.push({ p: [x - 0.4, floorY(x - 0.4, z - 0.7), z - 0.7], ry: r() * 3, s: 0.9 + r() * 0.5 })
      for (let i = 0; i < 6; i++) { const a = r() * 6.3, ax = x + 1.0 + Math.cos(a) * 0.15, az = z + 0.4 + Math.sin(a) * 0.15; anem.push({ p: [ax, floorY(ax, az) + 0.12, az], s: [0.025, 0.14, 0.025], c: k % 2 ? 0xff7ab0 : 0x8affd8 }) }
    })
    // les massifs de corail (deux modèles Blender, en alternance) : posés au sol du centre, tournés et agrandis chacun à sa façon
    const patches = PATCHES.map(([x, z], k) => ({ p: [x, floorY(x, z), z] as V3, ry: k * 1.9 + 0.4, s: 1.05 + (k % 3) * 0.18, b: k % 2 === 1 }))
    return { anem, fans, patches }
  }, [])
  const fan = useMemo(fanGeo, [])
  return (
    <>
      <mesh geometry={ground} material={D.sand} receiveShadow raycast={noRay} />
      <mesh geometry={ground} material={D.caustic} position={[0, 0.02, 0]} renderOrder={2} raycast={noRay} />
      {reef.patches.map((c, i) => {
        const mdl = c.b ? reefB : reefA
        return <mesh key={i} geometry={mdl.geo} material={mdl.m} position={c.p} rotation-y={c.ry} scale={c.s} raycast={noRay} />
      })}
      <Batch geo={SPH_LO} m={D.anemone} items={reef.anem} />
      {reef.fans.map((f, i) => <mesh key={i} geometry={fan} material={D.fan} position={f.p} rotation-y={f.ry} scale={f.s} raycast={noRay} />)}
      {[[-4.0, -4.4, 1.0, 1], [6.4, -0.8, 0.7, 3], [-1.0, 7.4, 0.6, 5], [8.0, -5.6, 1.2, 2], [-7.6, 1.0, 0.9, 4]].map(([x, z, s, v], i) => (
        <Rock key={i} v={v} p={[x, floorY(x, z) - 0.1, z]} s={[s, s * 0.7, s * 0.9]} ry={i} m={D.rock[i % 2]} shadow={false} />
      ))}
    </>
  )
}
