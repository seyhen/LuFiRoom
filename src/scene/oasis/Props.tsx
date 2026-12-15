import { useMemo } from 'react'
import { Color, LatheGeometry, Vector2 } from 'three'
import { blob, box, cone, ell } from '../blob'
import { seeded } from '../paint'
import { Batch, Part, SPH, SPH_MID, cyl, rbox, type Item, type V3 } from '../parts'
import { Static } from '../Static'
import { BEAM } from './Awning'
import { D } from './materials'
import { K } from './skins'
import { CLAY, WOODY, useBaked } from './baked'

const lathe = (pts: [number, number][], seg = 28) => new LatheGeometry(pts.map(([r, y]) => new Vector2(r, y)), seg)
// Le sac de grain, les sacoches et la gourde, d'une seule peau molle (refonte 2026-12-02).
const BURLAP = new Color(0xcdb98e), STRIPES = [new Color(0xb5532c), new Color(0xefe0bc), new Color(0x2a417d), new Color(0xefe0bc), new Color(0xd79a2c), new Color(0xefe0bc)]
const SACK = blob(
  [
    ell([0, 0.17, 0], [0.26, 0.17, 0.19], { color: 0xcdb98e, rot: [0, 0, 0.05] }),
    box([0, 0.065, 0], [0.25, 0.065, 0.18], 0.06, { color: 0xc4ae82, k: 0.05 }),
    cone([0.01, 0.3, 0], [0.03, 0.43, 0], 0.1, 0.056, { color: 0xd4c196, k: 0.07 }),
    ell([0.05, 0.47, 0], [0.11, 0.04, 0.09], { color: 0xd8c59a, k: 0.04, rot: [0, 0, 0.22] }),
    ell([0.11, 0.49, 0.02], [0.07, 0.03, 0.1], { color: 0xd8c59a, k: 0.04, rot: [0, 0, 0.5] }),
    ell([0.12, 0.24, 0.17], [0.15, 0.03, 0.04], { color: 0xc4ae82, k: 0.05, rot: [0.1, 0.2, 0.3] }),
    ell([-0.1, 0.12, 0.18], [0.12, 0.03, 0.035], { color: 0xc4ae82, k: 0.05, rot: [-0.1, -0.2, -0.2] }),
  ],
  { h: 0.017, k: 0.05, paint: (p, c) => c.multiplyScalar(0.93 + 0.07 * Math.sin(p.x * 70 + p.z * 9) * Math.cos(p.y * 31)) },
)
const KHURJIN = blob(
  [
    box([0, 0.075, 0], [0.2, 0.062, 0.16], 0.058, { color: 0xefe0bc }),
    ell([0, 0.09, 0], [0.17, 0.055, 0.13], { color: 0xefe0bc, k: 0.07 }),
  ],
  { h: 0.014, k: 0.05, paint: (p, c) => c.copy(STRIPES[((Math.floor((p.x + 0.3) / 0.045) % 6) + 6) % 6]).lerp(BURLAP, Math.abs(p.x) > 0.19 ? 0.4 : 0) },
)
const SKIN = blob(
  [
    ell([0, 0, 0], [0.1, 0.17, 0.075], { color: 0xe6cf9c }),
    ...[[-0.07, 0.14, -0.04, 0.9], [0.07, 0.14, 0.04, -0.9], [-0.06, -0.13, 0.04, -0.9], [0.06, -0.13, -0.04, 0.9]].map(([x, y, z]) =>
      cone([x * 0.7, y * 0.8, z], [x * 1.9, y * 1.55, z * 1.2], 0.03, 0.017, { color: 0xd8bd88, k: 0.04 }),
    ),
    cone([0, 0.14, 0], [0, 0.2, 0], 0.036, 0.026, { color: 0xc4a46c, k: 0.04 }),
  ],
  { h: 0.011, k: 0.04 },
)

// la jarre à grain
const JAR = lathe([[0.001, 0], [0.16, 0], [0.3, 0.12], [0.34, 0.45], [0.26, 0.82], [0.2, 0.92], [0.23, 0.98], [0.22, 1.0]])
const BASKET = lathe([[0.001, 0], [0.1, 0], [0.16, 0.12], [0.2, 0.22], [0.2, 0.24], [0.18, 0.23], [0.15, 0.12], [0.09, 0.02], [0.001, 0.02]])

/** Une grande amphore de terre cuite (modèle Blender `amphora` : ceintures en relief, frise de points, deux anses, bouche sombre), un bouchon de chiffon sur l'autre. */
function Amphora({ p, h = 1, ry = 0, plug = false }: { p: V3; h?: number; ry?: number; plug?: boolean }) {
  const [geo, mat] = useBaked('amphora', CLAY)
  return (
    <group position={p} rotation-y={ry} scale={h}>
      <mesh geometry={geo} material={mat} castShadow receiveShadow />
      {plug && <Part geo={SPH} m={D.blanket} scale={[0.13, 0.06, 0.13]} p={[0, 0.975, 0]} castShadow={false} />}
    </group>
  )
}

/** Le coffre d'acacia (modèle Blender `chest` : caisson aux lattes, couvercle en voûte, cerclages de laiton, serrure, poignées, plaid plié et lampe à huile dessus). `position` est le sol. */
export function Chest({ position, ry = 0 }: { position: V3; ry?: number }) {
  const [geo, mat] = useBaked('chest', WOODY)
  return (
    <group position={position} rotation-y={ry}>
      <mesh geometry={geo} material={mat} castShadow receiveShadow />
    </group>
  )
}

/** Le kilim accroché à un mur : une tige de bois, deux glands, le tissage rayé, une frange en bas. `position` est le centre du tissage, `ry` tourne le tissu vers l'intérieur (π/2 : le mur de gauche, il regarde +x). */
export function WallKilim({ position, ry = 0 }: { position: V3; ry?: number }) {
  return (
    <group position={position} rotation-y={ry}>
      <mesh material={D.kilim} receiveShadow raycast={() => {}}>
        <planeGeometry args={[1.0, 0.9]} />
      </mesh>
      <Part geo={cyl(0.024, 0.024, 1.18, 8)} m={D.woodDark} p={[0, 0.47, 0.02]} rotation-z={Math.PI / 2} castShadow={false} />
      {[-0.5, 0.5].map((dx) => <Part key={dx} geo={SPH} m={D.woodDark} scale={0.032} p={[dx * 1.18, 0.47, 0.02]} castShadow={false} />)}
      {Array.from({ length: 16 }, (_, i) => <Part key={i} geo={cyl(0.007, 0.007, 0.08, 4)} m={D.blanket} p={[-0.47 + i * 0.0625, -0.49, 0.012]} castShadow={false} />)}
    </group>
  )
}

/** Le sol sous l'auvent, au fond à gauche : deux amphores, une jarre à grain, un sac. */
export function JarCorner() {
  return (
    <Static>
      <Amphora p={[-2.5, 0, -2.45]} h={1.05} ry={0.5} />
      <Amphora p={[-1.5, 0, -2.6]} h={0.8} ry={2} plug />
      <group position={[-2.75, 0, -1.55]}>
        <mesh geometry={JAR} material={D.clayPlain} scale={0.62} castShadow receiveShadow />
        <Part geo={cyl(0.12, 0.12, 0.01, 16)} m={D.grain} p={[0, 0.58, 0]} castShadow={false} />
        <Part geo={SPH} m={D.grain} scale={[0.1, 0.03, 0.1]} p={[0, 0.6, 0]} castShadow={false} />
      </group>
    </Static>
  )
}

/** Le coin avant droit : un sac de grain ficelé, un panier de dattes, deux sacoches rayées et un rouleau de corde. */
export function FrontCorner() {
  const dates = useMemo(() => {
    const r = seeded(7), out: Item[] = []
    for (let i = 0; i < 22; i++) {
      const a = r() * Math.PI * 2, d = Math.sqrt(r()) * 0.15
      out.push({ p: [Math.cos(a) * d, 0.2 + (0.15 - d) * 0.5 + r() * 0.02, Math.sin(a) * d], s: [0.026, 0.04, 0.026], r: [r() * 3, r() * 3, r() * 3], c: [0xc0621e, 0x8a3a14, 0xa84a1a][i % 3] })
    }
    return out
  }, [])
  return (
    <Static>
      {/* le sac de grain : un volume qui s'affaisse, le col ficelé, une trace de grain renversé */}
      <group position={[2.55, 0, 2.15]} rotation-y={0.5}>
        <Part geo={SACK} m={K.fabric} />
        <Part m={D.rope} p={[0.015, 0.42, 0]} rotation-x={Math.PI / 2} castShadow={false}><torusGeometry args={[0.063, 0.012, 6, 14]} /></Part>
        {/* un pli de toile sur le flanc, et le bout de ficelle qui pend */}
        <Part geo={cyl(0.005, 0.005, 0.07, 4)} m={D.rope} p={[0.08, 0.4, 0.06]} rotation-z={0.3} castShadow={false} />
        <Part geo={SPH_MID} m={D.grain} scale={[0.14, 0.015, 0.1]} p={[0.26, 0.005, 0.1]} castShadow={false} />
      </group>
      {/* le panier : un tressage évasé, une anse arquée, un tas de dattes dessus */}
      <group position={[2.15, 0, 2.7]}>
        <mesh geometry={BASKET} material={D.basket} scale={1.25} castShadow receiveShadow />
        <Part m={D.basketDark} p={[0, 0.3, 0]} rotation-x={Math.PI / 2} castShadow={false}><torusGeometry args={[0.245, 0.014, 6, 24]} /></Part>
        <Part m={D.basketDark} p={[0, 0.3, 0]} rotation-y={Math.PI / 2} castShadow={false}><torusGeometry args={[0.24, 0.012, 6, 20, Math.PI]} /></Part>
        {[0.08, 0.17].map((y) => <Part key={y} geo={cyl(0.12 + y * 0.45, 0.12 + y * 0.45, 0.01, 22)} m={D.basketDark} p={[0, y + 0.02, 0]} castShadow={false} />)}
        <Batch geo={SPH} m={D.dateTint} items={dates} />
      </group>
      {/* les sacoches rayées (khurjin) jetées côte à côte, leur sangle, deux glands */}
      <group position={[2.9, 0, 1.45]} rotation-y={0.9}>
        {/* couchées à plat (debout, elles se lisaient comme deux cubes empilés) : deux poches molles reliées par la bande, un rabat de cuir et un gland chacune */}
        {[-1, 1].map((s) => (
          <group key={s} position={[0, 0, s * 0.21]} rotation-y={s * 0.06}>
            <Part geo={KHURJIN} m={K.fabric} />
            <Part geo={rbox(0.2, 0.018, 0.3, 0.008)} m={D.leather} p={[0.1, 0.158, 0]} rotation-z={-0.08} castShadow={false} />
            <Part geo={SPH} m={D.tassel} scale={[0.03, 0.04, 0.03]} p={[0.22, 0.12, 0]} castShadow={false} />
          </group>
        ))}
        <Part geo={rbox(0.16, 0.03, 0.14, 0.012)} m={D.leather} p={[-0.02, 0.1, 0]} castShadow={false} />
      </group>
      {/* le rouleau de corde au pied du sac */}
      <group position={[1.85, 0.02, 2.0]}>
        {[0, 0.04, 0.08].map((y, i) => <Part key={y} m={D.rope} p={[0, y + 0.015, 0]} rotation-x={Math.PI / 2} castShadow={false}><torusGeometry args={[0.1 - i * 0.012, 0.018, 6, 20]} /></Part>)}
      </group>
    </Static>
  )
}

/** La gourde de peau de chèvre pendue à la poutre de l'auvent, à 0,3 de la perche arrière : le sac, les quatre moignons, le col noué, la corde. */
export function Waterskin() {
  const x = BEAM[0] + 0.1, top = BEAM[1] - 0.18, z = -2.6
  return (
    <group position={[x, top, z]}>
      <Static>
        <Part geo={cyl(0.007, 0.007, 0.18, 5)} m={D.rope} p={[0, -0.09, 0]} castShadow={false} />
        <Part geo={SKIN} m={K.leather} p={[0, -0.33, 0]} rotation-z={0.05} />
        <Part geo={cyl(0.026, 0.034, 0.05, 8)} m={D.leatherDark} p={[0, -0.17, 0]} castShadow={false} />
        <Part m={D.rope} p={[0, -0.185, 0]} rotation-x={Math.PI / 2} castShadow={false}><torusGeometry args={[0.028, 0.006, 6, 12]} /></Part>
      </Static>
    </group>
  )
}
