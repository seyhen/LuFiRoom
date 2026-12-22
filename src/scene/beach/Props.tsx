import { useMemo } from 'react'
import { RingGeometry } from 'three'
import { Batch, type Item } from '../parts'
import { Part } from './deco'
import { seeded } from '../paint'
import { C, LAND, WATER, groundY, inland, onGround } from './isle'
import { tuftGeo } from './shapes'
import { S } from './surroundMaterials'
import { V, WICKER, useBeachGeo, useBeachModel, type PlainName } from './models'

const hullClear = (x: number, z: number, m = 1.2) => Math.max(-3.5 - x, x - 3.36, -3.5 - z, z - 3.36) > m

/** Les objets posés sur le sable (x, z, rayon) : l'oyat n'y pousse pas (il traversait la serviette du parasol). */
const KEEP_OUT: [number, number, number][] = [
  [-2.5, 6.9, 1.5], // le parasol, sa serviette, ses tongs et sa noix de coco
  [1.4, 7.0, 0.95], // le château de sable
  [-5.2, 1.0, 1.3], [2.4, 6.1, 1.1], // le bois flotté
  [4.4, 5.3, 1.3], // la barque échouée
  [-7.2, 2.4, 0.45], [-5.6, 5.9, 0.45], [-7.6, -2.0, 0.45], [7.7, -3.5, 0.45], // les pieds des palmiers
  [-8.4, 3.8, 1.0], // le rocher moussu
]
const clearOfProps = (x: number, z: number) => KEEP_OUT.every(([cx, cz, r]) => Math.hypot(x - cx, z - cz) > r)

/** Les rochers du rivage (modèles Blender, scripts/blender/beach/_rocks.py) : le tas moussu de la plage ; en mer, le grand chicot au crabe et l'arche. */
const ROCKS: { name: PlainName; p: [number, number]; s: number; ry: number; sea: boolean }[] = [
  { name: 'rocks_moss', p: [-8.4, 3.8], s: 0.95, ry: 0.2, sea: false },
  { name: 'rocks', p: [9.15, -4.4], s: 0.95, ry: 0, sea: true },
  { name: 'rocks_sea', p: [-9.8, 1.2], s: 0.95, ry: 0.5, sea: true },
]
/** Les ronds d'écume autour de ce qui sort de l'eau : les deux jambes de l'arche, les rochers de droite. */
const RING_AT: [number, number, number][] = [[9.15, -4.4, 1.25], [10.15, -3.25, 0.75], [-10.3, 1.5, 0.62], [-9.35, 1.05, 0.62]]

function Rock({ name, p, s, ry, sea }: (typeof ROCKS)[number]) {
  const geo = useBeachGeo(name)
  return <Part geo={geo} m={V.rock} p={sea ? [p[0], WATER, p[1]] : onGround(p[0], p[1], -0.05)} rotation-y={ry} scale={s} />
}

export function Rocks() {
  return <>{ROCKS.map((r) => <Rock key={r.name} {...r} />)}</>
}

const RING = new RingGeometry(0.62, 0.95, 20)
export function FoamRings({ extra = [] as [number, number, number][] }) {
  const items = useMemo<Item[]>(() => [...RING_AT, ...extra].map(([x, z, r]) => ({ p: [x, WATER + 0.02, z], s: r, r: [-Math.PI / 2, 0, 0] })), [extra])
  return <Batch geo={RING} m={S.foamRing} items={items} />
}

/** Des coquilles Saint-Jacques et des étoiles de mer dodues, semées le long de la laisse de mer (là où la vague s'arrête). */
export function Shells() {
  const shell = useBeachGeo('shell'), starfish = useBeachGeo('starfish')
  const { shells, stars } = useMemo(() => {
    const r = seeded(8), sh: Item[] = [], st: Item[] = []
    const cols = [0xfde7da, 0xf7c3b4, 0xfff4e6, 0xe9b6a0, 0xf9d6c4]
    let tries = 0
    while (sh.length < 24 && tries++ < 900) {
      const a = r() * Math.PI * 2, d = 0.25 + r() * 1.5, rad = 8.5 + (r() - 0.5) * 3
      // on parcourt des points au hasard, on garde ceux qui sont sur la plage mouillée et visibles (pas derrière la pièce)
      const x = C.x + Math.cos(a) * rad, z = C.z + Math.sin(a) * rad
      if (Math.abs(inland(x, z) - d) > 0.35 || inland(x, z) < 0.25) continue
      const s = 0.05 + r() * 0.05, y = groundY(x, z)
      if (a > 0.1 && a < 3.0 && r() < 0.8 || r() < 0.4) {
        sh.push({ p: [x, y - 0.004, z], s: s * 0.95, r: [0, r() * 6, 0.08], c: cols[(r() * cols.length) | 0] })
      }
    }
    for (const [a, d] of [[0.9, 0.8], [2.2, 1.2], [-0.4, 0.9], [1.7, 0.6]]) {
      for (let k = 0; k < 40; k++) {
        const rad = 7.5 + k * 0.05, x = C.x + Math.cos(a) * rad, z = C.z + Math.sin(a) * rad
        if (inland(x, z) > d - 0.1 && inland(x, z) < d + 0.1) { st.push({ p: [x, groundY(x, z) + 0.004, z], s: 0.17, r: [0, r() * 6, 0], c: k % 2 ? 0xf08a76 : 0xf5a98e }); break }
      }
    }
    return { shells: sh, stars: st }
  }, [])
  return (
    <>
      <Batch geo={shell} m={V.sand} items={shells} />
      <Batch geo={starfish} m={V.sand} items={stars} />
    </>
  )
}

/** L'oyat des dunes : des touffes qui plient dans le vent, plus hautes sur les crêtes. */
export function DuneGrass() {
  const items = useMemo<Item[]>(() => {
    const r = seeded(14), out: Item[] = []
    let tries = 0
    while (out.length < 32 && tries++ < 3000) {
      const x = C.x + (r() - 0.5) * 18, z = C.z + (r() - 0.5) * 18, d = inland(x, z), y = groundY(x, z)
      // sur la dune ou en lisière du sable sec, jamais sur la plage mouillée ni contre la coque
      if (d < 2.4 || !hullClear(x, z, 1.4) || (y < LAND + 0.1 && r() < 0.85)) continue
      if (Math.abs(x - 5.1) < 1.6 && z < 0.4 || (x > 3.2 && x < 5 && Math.abs(z + 0.6) < 1.2)) continue
      if (!clearOfProps(x, z)) continue
      const k = 0.5 + r() * 0.7
      out.push({ p: [x, y - 0.02, z], s: [k * 0.9, k * (0.8 + y * 0.8), k * 0.9], r: [0, r() * 6, 0], c: r() < 0.3 ? 0xf0e6b8 : 0xffffff })
    }
    return out
  }, [])
  return <Batch geo={tuftGeo()} m={S.grass} items={items} />
}

/** Un tronc de bois flotté échoué, ses racines, une étoile, un flotteur de verre (modèle Blender : scripts/blender/beach/driftwood.py). */
export function Driftwood({ at, ry = 0, s = 1 }: { at: [number, number]; ry?: number; s?: number }) {
  const geo = useBeachGeo('driftwood')
  return <Part geo={geo} m={V.sand} p={onGround(at[0], at[1], -0.02)} rotation-y={ry} scale={s} />
}

/** Le coin du baigneur : parasol rayé, serviette, tongs, noix de coco et son bouquin (modèle Blender : scripts/blender/beach/parasol.py). */
export function Parasol({ at }: { at: [number, number] }) {
  const [geo, mat] = useBeachModel('parasol', WICKER)
  return (
    <group position={onGround(at[0], at[1], 0)}>
      <Part geo={geo} m={mat} />
    </group>
  )
}

/** Un château de sable : enceinte et donjon crénelés, trois tourelles, une porte, un fanion (modèle Blender : scripts/blender/beach/sandcastle.py). */
export function SandCastle({ at }: { at: [number, number] }) {
  const [geo, mat] = useBeachModel('sandcastle', WICKER)
  return (
    <group position={onGround(at[0], at[1], -0.03)}>
      <Part geo={geo} m={mat} />
    </group>
  )
}
