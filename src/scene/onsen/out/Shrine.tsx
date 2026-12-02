import { useMemo } from 'react'
import { CatmullRomCurve3, ExtrudeGeometry, Shape, TubeGeometry, Vector3 } from 'three'
import { Part, SPH, cyl, rbox, type V3 } from '../../parts'
import { N } from './materials'
import { groundY } from './ground'
import { lathe } from './turned'

// Le torii : des piliers qui s'effilent (ils penchent un peu l'un vers l'autre), un pied de laque noire, un grand linteau (kasagi) dont le
// dessus et le dessous se relèvent en courbe aux deux bouts (une extrusion de profil), un second linteau rouge (shimaki) dessous.
const PILLAR = lathe([[0.15, 0], [0.142, 0.3], [0.128, 1.4], [0.118, 2.6]], 18)
const FOOT = lathe([[0.2, 0], [0.205, 0.28], [0.18, 0.31], [0.165, 0.33]], 18)
const KASAGI = (() => {
  const sh = new Shape(), n = 24, W = 1.82
  const top = (x: number) => 0.2 + 0.2 * Math.pow(Math.abs(x) / W, 3), bot = (x: number) => 0.2 * Math.pow(Math.abs(x) / W, 3.4)
  for (let i = 0; i <= n; i++) { const x = -W + (2 * W * i) / n; i ? sh.lineTo(x, bot(x)) : sh.moveTo(x, bot(x)) }
  for (let i = n; i >= 0; i--) { const x = -W + (2 * W * i) / n; sh.lineTo(x, top(x)) }
  const g = new ExtrudeGeometry(sh, { depth: 0.26, bevelEnabled: true, bevelThickness: 0.035, bevelSize: 0.03, bevelSegments: 2, curveSegments: 4 })
  g.translate(0, 0, -0.13)
  return g
})()

/**
 * Le torii vermillon à l'entrée du sentier : deux piliers sur leurs socles noirs, la traverse basse (nuki) et sa cale, le linteau
 * vermillon (shimaki) sous le grand linteau noir (kasagi) aux bouts relevés. `ry` le tourne en travers du sentier.
 */
export function Torii({ x, z, ry }: { x: number; z: number; ry: number }) {
  const g = groundY(x, z)
  return (
    <group position={[x, g, z]} rotation-y={ry}>
      {[-0.95, 0.95].map((px) => (
        <group key={px} position={[px, 0, 0]} rotation-z={-Math.sign(px) * 0.03}>
          <Part geo={PILLAR} m={N.vermilion} />
          <Part geo={FOOT} m={N.black} castShadow={false} />
        </group>
      ))}
      {/* la traverse basse (nuki) dépasse des piliers, sa cale (gakuzuka) au milieu et son écusson */}
      <Part geo={rbox(3.0, 0.15, 0.15, 0.04)} m={N.vermilion} p={[0, 1.95, 0]} />
      <Part geo={rbox(0.16, 0.36, 0.14, 0.03)} m={N.vermilion} p={[0, 2.2, 0]} />
      <Part geo={rbox(0.15, 0.2, 0.02, 0.01)} m={N.black} p={[0, 2.2, 0.08]} castShadow={false} />
      {/* le second linteau, rouge, et le kasagi noir aux bouts relevés */}
      <Part geo={rbox(2.76, 0.16, 0.22, 0.05)} m={N.vermilion} p={[0, 2.45, 0]} />
      <Part geo={KASAGI} m={N.black} p={[0, 2.53, 0]} />
    </group>
  )
}

// la lanterne de pierre : un socle en coussin, un fût galbé à anneau, un plateau en pétales, un toit à quatre pans aux coins relevés, le joyau
const TORO_BASE = lathe([[0.0, 0], [0.28, 0], [0.31, 0.03], [0.28, 0.09], [0.2, 0.14], [0.11, 0.16]], 20)
const TORO_POST = lathe([[0.11, 0.14], [0.115, 0.22], [0.095, 0.4], [0.088, 0.5], [0.108, 0.54], [0.108, 0.58], [0.09, 0.62], [0.085, 0.76], [0.1, 0.8]], 14)
const TORO_DECK = lathe([[0.1, 0.78], [0.22, 0.79], [0.3, 0.82], [0.31, 0.86], [0.28, 0.9], [0.2, 0.92], [0.0, 0.92]], 16)
const TORO_ROOF = lathe([[0.2, 1.17], [0.42, 1.18], [0.5, 1.22], [0.46, 1.24], [0.34, 1.26], [0.2, 1.36], [0.1, 1.44], [0.05, 1.47]], 4)
const TORO_JEWEL = lathe([[0.0001, 1.46], [0.045, 1.47], [0.065, 1.5], [0.06, 1.54], [0.035, 1.58], [0.0, 1.62]], 12)

/** Une lanterne de pierre (tōrō) : socle, fût, plateau, foyer aux fenêtres de papier (elles s'allument le soir), toit à six pans, bouton. */
export function Toro({ x, z, s = 1 }: { x: number; z: number; s?: number }) {
  const g = groundY(x, z)
  return (
    <group position={[x, g, z]} scale={s}>
      <Part geo={TORO_BASE} m={N.lantern} />
      <Part geo={TORO_POST} m={N.lantern} />
      <Part geo={TORO_DECK} m={N.lantern} />
      <Part geo={rbox(0.3, 0.3, 0.3, 0.03)} m={N.lantern} p={[0, 1.03, 0]} />
      {/* les fenêtres de papier, devant et sur le côté vus */}
      <Part geo={rbox(0.16, 0.16, 0.02, 0.01)} m={N.paper} p={[0, 1.04, 0.152]} castShadow={false} />
      <Part geo={rbox(0.02, 0.16, 0.16, 0.01)} m={N.paper} p={[0.152, 1.04, 0]} castShadow={false} />
      <Part geo={TORO_ROOF} m={N.lantern} rotation-y={Math.PI / 4} />
      <Part geo={TORO_JEWEL} m={N.lantern} castShadow={false} />
    </group>
  )
}

/** Où se pose le halo d'une lanterne (devant son foyer). */
export const toroGlowAt = (x: number, z: number, s = 1): V3 => [x + 0.1 * s, groundY(x, z) + 1.04 * s, z + 0.1 * s]

/**
 * Le pont arqué vermillon (taikobashi) sur le ruisseau : un tablier de planches de cèdre en arc, deux garde-corps vermillon aux
 * montants coiffés de boutons de laiton (giboshi), deux poutres dessous. `ry` aligne la portée.
 */
export function Bridge({ x, z, ry, span = 2.6, rise = 0.5 }: { x: number; z: number; ry: number; span?: number; rise?: number }) {
  const g = groundY(x - 1.3, z) * 0.5 + groundY(x + 1.3, z) * 0.5
  const arc = (t: number): V3 => [-span / 2 + span * t, rise * Math.sin(Math.PI * t), 0]
  const rails = useMemo(() => [-0.46, 0.46].map((dz) => new TubeGeometry(new CatmullRomCurve3(Array.from({ length: 9 }, (_, i) => { const p = arc(i / 8); return new Vector3(p[0], p[1] + 0.62, dz) })), 30, 0.035, 8, false)), [span, rise])
  const beams = useMemo(() => [-0.36, 0.36].map((dz) => new TubeGeometry(new CatmullRomCurve3(Array.from({ length: 9 }, (_, i) => { const p = arc(i / 8); return new Vector3(p[0], p[1] - 0.08, dz) })), 30, 0.07, 8, false)), [span, rise])
  const planks = 14
  return (
    <group position={[x, g + 0.05, z]} rotation-y={ry}>
      {Array.from({ length: planks }, (_, i) => {
        const t = (i + 0.5) / planks, p = arc(t), slope = Math.atan(rise * Math.PI * Math.cos(Math.PI * t) / span)
        return <Part key={i} geo={rbox(span / planks - 0.015, 0.05, 1.0, 0.015)} m={N.cedar} p={p} rotation-z={slope} />
      })}
      {beams.map((b, i) => <Part key={i} geo={b} m={N.cedar} castShadow={false} />)}
      {rails.map((r, i) => <Part key={i} geo={r} m={N.vermilion} />)}
      {[-0.46, 0.46].flatMap((dz) => [0, 0.25, 0.5, 0.75, 1].map((t) => {
        const p = arc(t), end = t === 0 || t === 1
        return (
          <group key={`${dz}${t}`} position={[p[0], p[1], dz]}>
            <Part geo={cyl(0.05, 0.05, 0.66, 10)} m={N.vermilion} p={[0, 0.31, 0]} castShadow={false} />
            {end && <Part geo={SPH} m={N.brass} p={[0, 0.72, 0]} scale={[0.07, 0.1, 0.07]} castShadow={false} />}
          </group>
        )
      }))}
    </group>
  )
}
