import { Color, CatmullRomCurve3, TubeGeometry, Vector3 } from 'three'
import { M, gummy } from '../materials'
import { Batch, Part, SPH, cyl, type Item } from '../parts'
import { blob, cone, ell } from '../blob'

// Un attrape-rêves au mur de gauche, sous les polaroïds : un cerceau enroulé de ruban rose, une toile en étoile, un croissant de
// lune au centre, trois plumes pendantes (crème, lilas, menthe) avec leurs perles de bois. Rien ne bouge : c'est un décor.
// Repère : le centre du cerceau, plaqué contre le mur (qui est en x = -2,995) ; le cerceau regarde vers +x.
const R = 0.27
const ribbon = gummy(0xf6aec6, { roughness: 0.8, clearcoat: 0.05 })
const thread = gummy(0xfff3e6, { roughness: 0.7, clearcoat: 0.05 })
const wood = gummy(0xd8ad85, { roughness: 0.6, clearcoat: 0.2 })
// la toile : trois cercles concentriques reliés par huit rayons, un seul tube par fil (les segments en tubes fins)
const web = (() => {
  const geos: TubeGeometry[] = []
  for (const r of [0.08, 0.15, 0.22]) {
    const pts = Array.from({ length: 9 }, (_, i) => new Vector3(Math.cos((i / 8) * Math.PI * 2) * r, Math.sin((i / 8) * Math.PI * 2) * r, 0))
    geos.push(new TubeGeometry(new CatmullRomCurve3(pts, true), 24, 0.0035, 4, true))
  }
  return geos
})()
const SPOKES: Item[] = Array.from({ length: 8 }, (_, i) => {
  const a = (i / 8) * Math.PI * 2 + 0.2
  return { p: [Math.cos(a) * 0.13, Math.sin(a) * 0.13, 0], s: [0.007, 0.26, 0.007], r: [0, 0, a - Math.PI / 2], c: 0xfff3e6 }
})
const MOON = blob([ell([0, 0, 0], [0.06, 0.06, 0.016], { color: 0xf6d071 }), ell([0.03, 0.015, 0], [0.055, 0.055, 0.04], { op: 'sub', k: 0.01 })], { h: 0.0075, k: 0.01 })
const plush = gummy(0xffffff, { vertexColors: true, roughness: 0.8, clearcoat: 0.05 })
// une plume : une tige et un étendard en goutte effilée, barbules peintes
const feather = (color: number) => {
  const c = new Color(color), deep = c.clone().multiplyScalar(0.8)
  return blob([ell([0, -0.07, 0], [0.028, 0.095, 0.008], { color }), cone([0, 0.02, 0], [0, -0.18, 0], 0.004, 0.004, { color: 0xfff3e6 })], {
    h: 0.0065,
    k: 0.008,
    paint: (p, col) => col.lerp(deep, 0.25 * (0.5 + 0.5 * Math.sin(p.y * 160 + Math.abs(p.x) * 90))),
  })
}
const FEATHERS = [{ g: feather(0xfff3e6), z: -0.12, len: 0.22, y: 0 }, { g: feather(0xc3b1ee), z: 0, len: 0.33, y: 0 }, { g: feather(0x9fdcb8), z: 0.12, len: 0.26, y: 0 }]
const BEADS = [0xf6d071, 0xf6aec6, 0x9fdcb8].map((c) => gummy(c, { roughness: 0.5, clearcoat: 0.3 }))

/** L'attrape-rêves (cerceau, toile, lune, plumes). */
export function Dreamcatcher() {
  return (
    <group position={[-2.955, 2.0, 1.75]} rotation-y={Math.PI / 2}>
      <Part m={ribbon} castShadow={false}>
        <torusGeometry args={[R, 0.016, 8, 40]} />
      </Part>
      <Part m={wood} castShadow={false}>
        <torusGeometry args={[R + 0.014, 0.006, 6, 40]} />
      </Part>
      {web.map((g, i) => (
        <Part key={i} geo={g} m={thread} castShadow={false} />
      ))}
      <Batch geo={cyl(1, 1, 1, 4)} m={M.cream} items={SPOKES} />
      <Part geo={MOON} m={plush} p={[0, 0, 0.004]} castShadow={false} />
      {/* le fil d'accroche en haut, les trois pendentifs en bas */}
      <Part geo={cyl(0.004, 0.004, 0.2, 4)} m={thread} p={[0, R + 0.1, 0]} castShadow={false} />
      {FEATHERS.map(({ g, z, len }, i) => (
        <group key={i} position={[z, -R - 0.005, 0.004]}>
          <Part geo={cyl(0.003, 0.003, len - 0.12, 4)} m={thread} p={[0, -(len - 0.12) / 2, 0]} castShadow={false} />
          <Part geo={SPH} m={wood} scale={0.022} p={[0, -(len - 0.12) * 0.55, 0]} castShadow={false} />
          <Part geo={SPH} m={wood} scale={0.016} p={[0, -(len - 0.12) * 0.9, 0]} castShadow={false} />
          <mesh geometry={g} material={plush} position={[0, -(len - 0.12) - 0.01, 0]} />
          <Part geo={SPH} m={BEADS[i]} scale={0.02} p={[0, -(len - 0.12) + 0.04, 0.01]} castShadow={false} />
        </group>
      ))}
    </group>
  )
}
