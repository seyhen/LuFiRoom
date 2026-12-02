import { Color, ExtrudeGeometry, LatheGeometry, Shape, Vector2 } from 'three'
import { blob, box, cone, ell } from '../blob'
import { Part, SPH, cyl, type V3 } from '../parts'
import { Static } from '../Static'
import { D } from './materials'
import { K } from './skins'

// Les coussins et le traversin, d'une seule peau molle (refonte 2026-12-02) : un corps bombé, quatre oreilles aux coins, un creux au bouton
// central ; les motifs sont peints sur les sommets (bandes d'ikat dégradées, semis de petites fleurs).
const CREAM = new Color(0xefe0bc), TERRA = new Color(0xb5532c), INDIGO = new Color(0x2a417d), MUSTARD = new Color(0xd79a2c), TEAL = new Color(0x2f8a86)
const wob = (z: number, x: number) => Math.sin(x * 21 + z * 5) * 0.012 + Math.sin(x * 47) * 0.006
const IKAT = (p: { x: number; z: number }, c: Color) => {
  const z = (p.z + 0.31 + wob(p.z, p.x)) / 0.62, t = ((z % 1) + 1) % 1
  if (t < 0.2) return c.copy(TERRA)
  if (t < 0.3) return c.copy(CREAM)
  if (t < 0.52) return c.copy(INDIGO)
  if (t < 0.62) return c.copy(CREAM)
  if (t < 0.84) return c.copy(MUSTARD)
  return c.copy(CREAM)
}
const pillow = (paint: (p: { x: number; z: number; y: number }, c: Color) => Color, color: number) =>
  blob(
    [
      box([0, 0.058, 0], [0.31, 0.052, 0.31], 0.05, { color }),
      ell([0, 0.078, 0], [0.26, 0.052, 0.26], { color, k: 0.08 }),
      ...[-1, 1].flatMap((x) => [-1, 1].map((z) => ell([x * 0.285, 0.055, z * 0.285], [0.05, 0.045, 0.05], { color, k: 0.04 }))),
      ell([0, 0.135, 0], [0.04, 0.02, 0.04], { op: 'sub', k: 0.03 }),
    ],
    { h: 0.018, k: 0.05, paint },
  )
const CUSHION_A = pillow((p, c) => IKAT(p, c), 0xefe0bc)
const FLOWERS = (p: { x: number; z: number }, c: Color) => {
  const gx = Math.round(p.x / 0.1), gz = Math.round(p.z / 0.1), dx = p.x - gx * 0.1, dz = p.z - gz * 0.1
  return (gx + gz) % 2 === 0 && Math.hypot(dx, dz) < 0.026 ? c.copy(Math.hypot(dx, dz) < 0.012 ? MUSTARD : CREAM) : c.copy(TEAL)
}
const CUSHION_B = pillow((p, c) => FLOWERS(p, c), 0x2f8a86)
const BOLSTER = blob(
  [
    cone([-0.27, 0, 0], [0.27, 0, 0], 0.1, 0.1, { color: 0x2f8a86 }),
    ...[-1, 1].map((s) => cone([s * 0.27, 0, 0], [s * 0.35, 0, 0], 0.1, 0.045, { color: 0xb5532c, k: 0.03 })),
  ],
  {
    h: 0.014, k: 0.04,
    paint: (p, c) => (Math.abs(p.x) > 0.3 ? c.copy(TERRA) : Math.abs(p.x) > 0.235 && Math.abs(p.x) < 0.27 ? c.copy(MUSTARD) : FLOWERS({ x: p.x * 0.9, z: p.y * 1.3 + p.z * 0.9 }, c)),
  },
)

/** Le grand tapis (3,2 × 2,4) et le petit tapis de prière (0,95 × 1,4), à plat sur le sable : la frange est découpée par la transparence. */
export function Rugs() {
  return (
    <>
      <mesh material={D.rugBig} position={[-1.0, 0.012, 0.5]} rotation-x={-Math.PI / 2} receiveShadow raycast={() => {}}>
        <planeGeometry args={[3.2, 2.4]} />
      </mesh>
      <mesh material={D.rugSmall} position={[1.25, 0.012, 2.2]} rotation={[-Math.PI / 2, 0, -0.3]} receiveShadow raycast={() => {}}>
        <planeGeometry args={[0.95, 1.42]} />
      </mesh>
    </>
  )
}

/** Un coussin de sol carré : le corps rembourré aux quatre oreilles et au bouton creusé, un bouton, quatre glands aux coins. */
export function Cushion({ position, ry = 0, s = 0.62, m = D.cushionA, tilt = 0 }: { position: V3; ry?: number; s?: number; m?: typeof D.cushionA; tilt?: number }) {
  const k = s / 0.62
  const geo = m === D.cushionB ? CUSHION_B : CUSHION_A
  return (
    <group position={position} rotation={[tilt, ry, 0]}>
      <Part geo={geo} m={K.fabric} scale={[k, 1, k]} />
      <Part geo={SPH} m={D.tassel} scale={0.016} p={[0, 0.118, 0]} castShadow={false} />
      {[-1, 1].flatMap((x) => [-1, 1].map((z) => (
        <group key={`${x}${z}`} position={[x * s * 0.46, 0.04, z * s * 0.46]}>
          <Part geo={SPH} m={D.tassel} scale={0.022} castShadow={false} />
          <Part m={D.tassel} p={[x * 0.014, -0.036, z * 0.014]} rotation-x={Math.PI} castShadow={false}><coneGeometry args={[0.024, 0.06, 8]} /></Part>
        </group>
      )))}
    </group>
  )
}

/** Un traversin : un long boudin d'étoffe à fleurs, deux bouts froncés d'un côté terre cuite, ligatures et glands, couché sur le sol. */
export function Bolster({ position, ry = 0 }: { position: V3; ry?: number }) {
  return (
    <group position={position} rotation-y={ry}>
      <Part geo={BOLSTER} m={K.fabric} p={[0, 0.1, 0]} />
      {[-1, 1].map((s) => (
        <group key={s}>
          <Part geo={cyl(0.058, 0.058, 0.016, 12)} m={D.tassel} p={[s * 0.345, 0.1, 0]} rotation-z={Math.PI / 2} castShadow={false} />
          <Part geo={SPH} m={D.tassel} scale={0.03} p={[s * 0.37, 0.1, 0]} castShadow={false} />
          <Part m={D.tassel} p={[s * 0.39, 0.1, 0]} rotation-z={-s * Math.PI / 2} castShadow={false}><coneGeometry args={[0.026, 0.07, 8]} /></Part>
        </group>
      ))}
    </group>
  )
}

// Le pouf : un cuir galbé (tourné), un bandeau crème piqué, deux liserés, un dessus matelassé et son bouton.
const lathe = (pts: [number, number][]) => new LatheGeometry(pts.map(([r, y]) => new Vector2(r, y)), 36)
const POUF = lathe([[0.001, 0.0], [0.2, 0.0], [0.27, 0.025], [0.295, 0.08], [0.3, 0.14], [0.285, 0.2], [0.24, 0.245], [0.15, 0.27], [0.05, 0.268], [0.001, 0.255]])
const POUF_BAND = lathe([[0.296, 0.095], [0.309, 0.106], [0.311, 0.14], [0.309, 0.172], [0.296, 0.184]])

/** Le pouf de cuir : un corps galbé, un bandeau crème piqué, deux liserés, un dessus matelassé creusé d'un bouton, une couture en anneau. */
export function Pouf({ position }: { position: V3 }) {
  return (
    <group position={position}>
      <Static>
        <mesh geometry={POUF} material={D.leather} castShadow receiveShadow />
        <mesh geometry={POUF_BAND} material={D.leatherCream} castShadow={false} />
        {[0.07, 0.205].map((y, i) => <Part key={y} m={D.leatherDark} p={[0, y, 0]} rotation-x={Math.PI / 2} castShadow={false}><torusGeometry args={[i ? 0.276 : 0.29, 0.008, 6, 36]} /></Part>)}
        {/* le matelassage du dessus : trois anneaux de couture qui montent vers le bouton */}
        {[0.12, 0.2].map((r, i) => <Part key={r} m={D.leatherDark} p={[0, i ? 0.263 : 0.272, 0]} rotation-x={Math.PI / 2} castShadow={false}><torusGeometry args={[r, 0.004, 5, 32]} /></Part>)}
        <Part geo={SPH} m={D.leatherDark} scale={[0.026, 0.016, 0.026]} p={[0, 0.268, 0]} castShadow={false} />
      </Static>
    </group>
  )
}

// La silhouette d'une babouche vue de dessus : talon rond, flanc cambré, bout pointu qui se relève (x : de l'arrière à la pointe, y : en travers).
const SLIPPER = (() => {
  const s = new Shape()
  s.moveTo(-0.15, 0)
  s.bezierCurveTo(-0.15, 0.06, -0.08, 0.075, 0, 0.07)
  s.bezierCurveTo(0.08, 0.065, 0.14, 0.05, 0.22, 0.012)
  s.lineTo(0.235, 0)
  s.lineTo(0.22, -0.012)
  s.bezierCurveTo(0.14, -0.05, 0.08, -0.065, 0, -0.07)
  s.bezierCurveTo(-0.08, -0.075, -0.15, -0.06, -0.15, 0)
  const g = new ExtrudeGeometry(s, { depth: 0.04, bevelEnabled: true, bevelThickness: 0.012, bevelSize: 0.012, bevelSegments: 2, curveSegments: 10 })
  g.rotateX(-Math.PI / 2)
  return g
})()

/** Une paire de babouches de cuir orange à la pointe relevée, posées sur le bord du tapis : la semelle sombre, l'empeigne, la semelle intérieure, le talon écrasé. */
export function Slippers({ position, ry = 0 }: { position: V3; ry?: number }) {
  return (
    <group position={position} rotation-y={ry}>
      <Static>
        {[-0.095, 0.095].map((z, i) => (
          <group key={z} position={[0, 0, z]} rotation-y={i ? -0.12 : 0.1}>
            <mesh geometry={SLIPPER} material={D.leatherDark} position={[0, 0, 0]} castShadow receiveShadow />
            {/* la semelle intérieure crème qu'on voit par l'ouverture, l'empeigne qui couvre l'avant, le talon écrasé à plat (une boule
                d'empeigne, une boule de talon et un point crème dessus se lisaient comme des petits pains) */}
            <Part geo={SPH} m={D.leatherCream} scale={[0.12, 0.008, 0.055]} p={[-0.04, 0.066, 0]} castShadow={false} />
            <Part geo={SPH} m={D.leather} scale={[0.12, 0.045, 0.068]} p={[0.09, 0.064, 0]} castShadow={false} />
            <Part geo={SPH} m={D.leather} scale={[0.05, 0.014, 0.062]} p={[-0.125, 0.072, 0]} castShadow={false} />
            <Part m={D.leather} p={[0.22, 0.06, 0]} castShadow={false}><coneGeometry args={[0.02, 0.06, 7]} /></Part>
          </group>
        ))}
      </Static>
    </group>
  )
}
