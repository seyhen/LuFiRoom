import { useEffect, useMemo } from 'react'
import { BufferAttribute, type Material } from 'three'
import { preloadGlb, useGlb } from '../../glb'
import { seeded } from '../../../math'
import { Batch, Part, cyl, orient, type Item, type V3 } from '../../parts'
import { Foliage } from '../../nature/Foliage'
import { N, fadeOut } from './materials'
import { WOOD, useBaked } from '../baked'
import { groundY } from './ground'

preloadGlb('onsen', ['bambooleaf'])

// Les troncs et charpentières des érables et des pins sont des modèles Blender (scripts/blender/onsen/outtrees.py) ; leurs coussins de feuillage restent ici.
preloadGlb('onsen', ['outmaple', 'pine', 'pinel'])

/** Un érable du Japon : un tronc qui se divise en quatre charpentières, cinq coussins de feuillage étagés, rouges, orange et vermillon. */
export function Maple({ x, z, s = 1, seed = 1 }: { x: number; z: number; s?: number; seed?: number }) {
  const g = groundY(x, z)
  const r = useMemo(() => seeded(seed), [seed])
  const { geo, m } = useBaked('outmaple', WOOD, fadeOut)
  // des coussins étagés (niwaki) qui laissent voir les charpentières, plus larges que hauts : un érable, pas une sucette
  const crowns: [V3, V3, number][] = [[[0.95, 1.8, 0.3], [0.62, 0.3, 0.55], 0], [[-0.85, 1.95, -0.25], [0.58, 0.28, 0.5], 2], [[0.12, 2.35, -0.05], [0.7, 0.32, 0.62], 1], [[0.15, 2.28, -0.5], [0.5, 0.26, 0.42], 0], [[0.5, 2.0, 0.5], [0.45, 0.25, 0.4], 2]]
  return (
    <group position={[x, g, z]} scale={s}>
      <Part geo={geo} m={m} />
      {crowns.map(([p, sc, k], i) => <Foliage key={i} v={(seed + i) % 6} p={p} s={sc} ry={r() * 6} m={N.maple[k]} shadow={false} />)}
    </group>
  )
}

/** Un pin taillé à la japonaise : tronc penché et tordu, branches horizontales, coussins de feuillage plats. */
export function Pine({ x, z, s = 1, lean = 1 }: { x: number; z: number; s?: number; lean?: number }) {
  const g = groundY(x, z)
  const { geo, m } = useBaked(lean > 0 ? 'pine' : 'pinel', WOOD, fadeOut)
  const pads: [V3, V3][] = [[[1.05 * lean, 1.45, 0.4], [0.55, 0.2, 0.45]], [[-0.7 * lean, 2.05, -0.2], [0.5, 0.18, 0.4]], [[0.35 * lean, 2.42, 0], [0.55, 0.24, 0.48]], [[0.55 * lean, 1.8, 0.2], [0.35, 0.14, 0.3]]]
  return (
    <group position={[x, g, z]} scale={s}>
      <Part geo={geo} m={m} />
      {pads.map(([p, sc], i) => <Foliage key={i} v={i + 2} p={p} s={sc} m={N.pine} style="clipped" shadow={false} />)}
    </group>
  )
}

/** La bambouseraie : des chaumes verts à nœuds, serrés, un peu penchés, et leurs bouquets de feuilles en haut. */
export function BambooGrove({ c, n = 34, r = 1.7, seed = 3 }: { c: [number, number]; n?: number; r?: number; seed?: number }) {
  const it = useMemo(() => {
    const rnd = seeded(seed), culms: Item[] = [], nodes: Item[] = [], leaves: Item[] = []
    for (let i = 0; i < n; i++) {
      const a = rnd() * 6.3, d = Math.sqrt(rnd()) * r, x = c[0] + Math.cos(a) * d, z = c[1] + Math.sin(a) * d, h = 2.8 + rnd() * 1.8
      const tx = (rnd() - 0.5) * 0.12, tz = (rnd() - 0.5) * 0.12, g = groundY(x, z), rad = 0.045 + rnd() * 0.025
      culms.push({ p: [x + tx * h / 2, g + h / 2, z + tz * h / 2], s: [rad, h, rad], r: [tz, 0, -tx] })
      for (let k = 1; k < h / 0.42; k++) nodes.push({ p: [x + tx * k * 0.42, g + k * 0.42, z + tz * k * 0.42], s: [rad * 1.18, 0.025, rad * 1.18] })
      // les feuilles en lance, par verticilles le long du haut du chaume, qui retombent un peu
      for (const f of [0.6, 0.72, 0.84, 0.96]) {
        const n0 = rnd() * 6.3
        for (let k = 0; k < 5; k++) {
          const a = n0 + k * 1.26, dir: V3 = [Math.cos(a), -0.3 - rnd() * 0.3, Math.sin(a)], y = g + h * f
          leaves.push({ p: [x + tx * h * f + dir[0] * 0.1, y + dir[1] * 0.1, z + tz * h * f + dir[2] * 0.1], s: [0.03, 0.2, 0.01], r: orient(dir, [0, 1, 0]) })
        }
      }
    }
    return { culms, nodes, leaves }
  }, [c, n, r, seed])
  // la feuille : un modèle Blender (scripts/blender/onsen/bambooleaf.py), une lance pliée de 36 triangles au lieu d'une sphère de 168 ;
  // des UV posées à plat pour la texture de feuille du matériau (clone : la géométrie de useGlb est partagée)
  const src = useGlb('onsen', 'bambooleaf')
  const leaf = useMemo(() => {
    const g = src.clone(), p = g.attributes.position, uv = new Float32Array(p.count * 2)
    for (let i = 0; i < p.count; i++) (uv[i * 2] = (p.getX(i) + 1) / 2), (uv[i * 2 + 1] = (p.getY(i) + 1) / 2)
    g.setAttribute('uv', new BufferAttribute(uv, 2))
    g.deleteAttribute('color')
    return g
  }, [src])
  useEffect(() => () => leaf.dispose(), [leaf])
  const culm = useMemo(() => cyl(1, 1, 1, 8), [])
  const node = useMemo(() => cyl(1, 1, 1, 8), [])
  return (
    <>
      <Batch geo={culm} m={N.bamboo} items={it.culms} />
      <Batch geo={node} m={N.bambooNode} items={it.nodes} />
      <Batch geo={leaf} m={N.bambooLeaf as Material} items={it.leaves} />
    </>
  )
}
