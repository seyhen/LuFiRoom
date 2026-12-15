import { useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { AdditiveBlending, BoxGeometry, BufferGeometry, Color, Float32BufferAttribute, type PointsMaterial } from 'three'
import { smooth } from '../../math'
import { seeded } from '../paint'
import { Batch, Part, cyl, noRay, type Item, type V3 } from '../parts'
import { Foliage } from '../nature/Foliage'
import { preloadGlb, useGlb } from '../glb'
import { prop, useProp } from './streetModels'
import { mood, useWorldPointSize } from '../anim'
import { K } from './materials'
import { B, LAMP_A, LAMP_B, LOW, Link, SW } from './streetKit'
import { S } from './streetMaterials'
import { coldGlowTex } from './textures'

// Le mobilier du trottoir : deux réverbères de fonte, le vélo attaché au premier, la poubelle verte, la boîte aux lettres, le banc, la
// charrette du relieur, l'ardoise du café, les jardinières de bruyère et de chardons, les fûts du pub. Tout reste bas (moins de
// 1,2) devant la salle : le café se voit par-dessus, et rien ne couvre ses boutons.

preloadGlb('cafe', ['lamppost', 'bicycle', 'bikewheel', 'bin', 'pillarbox', 'planter', 'planter_s', 'bench', 'keg'])

const LIGHT_DAY = new Color(0xc9d4de), LIGHT_NIGHT = new Color(0xf2f6ff)
const H = 3.2

/** Le verre des deux lanternes : éteint le jour, blanc froid la nuit (et sous la pluie, il fait sombre). */
function tickGlass() {
  const n = smooth(mood.night), wet = mood.rain
  S.glass.color.copy(LIGHT_DAY).lerp(LIGHT_NIGHT, Math.max(n, wet * 0.5))
  return 0.12 + wet * 0.12 + n * 0.55
}

/**
 * Les halos froids des deux réverbères de la rue, en un seul tracé (un nuage de points, comme `GlowPoints`, mais avec la texture
 * froide du café : `GlowPoints` n'a que le halo chaud).
 */
function Halos() {
  const mat = useRef<PointsMaterial>(null!)
  const geo = useMemo(() => {
    const g = new BufferGeometry()
    g.setAttribute('position', new Float32BufferAttribute([LAMP_A, LAMP_B].flatMap(([x, z]) => [x, SW + H + 0.27, z + 0.05]), 3))
    return g
  }, [])
  useWorldPointSize(mat, 2.8)
  useFrame(() => {
    mat.current.opacity = tickGlass()
  })
  return (
    <points geometry={geo} frustumCulled={false} raycast={noRay}>
      <pointsMaterial ref={mat} map={coldGlowTex} size={10} sizeAttenuation={false} transparent depthWrite={false} blending={AdditiveBlending} opacity={0} />
    </points>
  )
}

/** Un réverbère de fonte noire à lanterne, comme celui de la vitre : fût cannelé, échelle de l'allumeur, lanterne à quatre vitres. */
function Post({ at }: { at: [number, number] }) {
  const [POST, POSTM] = useProp('lamppost')
  return (
    <group position={[at[0], SW, at[1]]} raycast={noRay}>
      {/* le fût cannelé, les bagues, les plaques de rue, la barre de l'allumeur et ses consoles, la lanterne (sans son verre) : Blender, scripts/blender/cafe/streetlamp.py */}
      <Part geo={POST} m={POSTM} castShadow={false} raycast={noRay} />
      <mesh geometry={cyl(0.17, 0.1, 0.38, 4)} material={S.glass} position={[0, H + 0.27, 0]} rotation-y={Math.PI / 4} raycast={noRay} />
    </group>
  )
}

/** Un petit chardon : tige, collerette verte, fleur violette. */
function ThistleStem({ p, h = 0.3, tilt = 0 }: { p: V3; h?: number; tilt?: number }) {
  return (
    <group position={p} rotation-z={tilt}>
      <Part geo={cyl(0.01, 0.012, h, 6)} m={S.fol} p={[0, h / 2, 0]} castShadow={false} raycast={noRay} />
      <Part geo={LOW} m={S.fol} scale={[0.045, 0.035, 0.045]} p={[0, h, 0]} castShadow={false} raycast={noRay} />
      <Part geo={LOW} m={K.burgundy} scale={[0.04, 0.045, 0.04]} p={[0, h + 0.04, 0]} castShadow={false} raycast={noRay} />
    </group>
  )
}

/** Le vélo du libraire, vert d'eau, cadenassé au premier réverbère : roues, cadre, selle de cuir, guidon, panier de osier et chardons. */
function Bicycle() {
  // roues à rayons, cadre, selle, guidon, pédalier, chaîne, garde-boue, porte-bagages et son rouleau, béquille : Blender (scripts/blender/cafe/bicycle.py)
  const [BIKE, BIKEM] = useProp('bicycle'), WHEEL = useGlb('cafe', 'bikewheel')
  return (
    <group position={[-3.8, SW, 4.36]} rotation-y={0.1} scale={1.2}>
      <Part geo={BIKE} m={BIKEM} castShadow={false} raycast={noRay} />
      <Part geo={WHEEL} m={prop} p={[-0.55, 0.34, 0]} castShadow={false} raycast={noRay} />
      <Part geo={WHEEL} m={prop} p={[0.55, 0.34, 0]} castShadow={false} raycast={noRay} />
      {/* le panier d'osier, ses tulipes et sa baguette sont dans le modèle */}
    </group>
  )
}

/** La chaîne antivol qui attache le vélo au réverbère : un anneau autour du fût, des maillons jusqu'à la roue avant. */
function LockChain() {
  const links = 6, [lx, lz] = LAMP_A
  return (
    <group position={[0, SW, 0]}>
      <Part m={K.soot} p={[lx, 0.78, lz]} rotation-x={Math.PI / 2} castShadow={false} raycast={noRay}>
        <torusGeometry args={[0.12, 0.02, 6, 14]} />
      </Part>
      {Array.from({ length: links }, (_, i) => {
        const t = (i + 0.5) / links, x = lx + (-3.15 - lx) * t, z = lz + (4.3 - lz) * t, y = 0.78 - Math.sin(t * Math.PI) * 0.1 - t * 0.3
        return (
          <Part key={i} m={K.soot} p={[x, y, z]} rotation={[i % 2 ? 0 : Math.PI / 2, (i % 2) * 0.4, 0.8]} castShadow={false} raycast={noRay}>
            <torusGeometry args={[0.034, 0.009, 5, 10]} />
          </Part>
        )
      })}
    </group>
  )
}

/** La poubelle de rue : fût vert bouteille, couvercle bombé, collier de laiton, un journal du matin qui dépasse. */
function Bin({ at = [-5.6, SW, 4.6] }: { at?: V3 }) {
  const [BIN, BINM] = useProp('bin')
  return (
    <group position={at} rotation-y={0.25} scale={1.15}>
      <Part geo={BIN} m={BINM} castShadow={false} raycast={noRay} />
    </group>
  )
}

/** La boîte aux lettres : fût rouge, coiffe bombée, fente, écusson d'or. Un peu plus petite qu'une vraie pour ne pas cacher le café. */
function PillarBox() {
  const [BOX, BOXM] = useProp('pillarbox')
  return (
    <group position={[4.25, SW, 2.75]} rotation-y={Math.PI / 4} scale={1.1}>
      <Part geo={BOX} m={BOXM} castShadow={false} raycast={noRay} />
    </group>
  )
}

/** Une jardinière en chêne sur ses pieds : bruyère rose, buis, chardons. Le dessus de la terre reste sous le bord. */
function Planter({ at, ry = 0, len = 1.1 }: { at: V3; ry?: number; len?: number }) {
  const h = 0.34
  const [PLB, PLM] = useProp(len < 1 ? 'planter_s' : 'planter')
  return (
    <group position={at} rotation-y={ry} scale={1.15}>
      <Part geo={PLB} m={PLM} castShadow={false} raycast={noRay} />
      <Foliage v={3} p={[-len * 0.12, h - 0.06, 0.01]} s={[len * 0.3, 0.24, 0.16]} m={S.fol} style="clipped" shadow={false} ry={1} />
      <ThistleStem p={[-0.08, h - 0.05, 0.03]} h={0.3} tilt={0.1} />
      <ThistleStem p={[0.18, h - 0.05, -0.02]} h={0.22} tilt={-0.12} />
    </group>
  )
}

/** Un banc de fonte et de chêne, dos au mur de la boutique : lattes, accoudoirs, plaque de laiton. */
function Bench({ at = [-9.0, SW, 3.8] }: { at?: V3 }) {
  const [BENCH, BENCHM] = useProp('bench')
  return (
    <group position={at} scale={1.2}>
      <Part geo={BENCH} m={BENCHM} castShadow={false} raycast={noRay} />
    </group>
  )
}

const SPINES = [0x7c2634, 0x2a3a5c, 0xd2a03c, 0x234a3c, 0xe9dfc6, 0x37a3b5, 0x8a5a3a, 0xa8689a]
/** La charrette de livres d'occasion du relieur : deux étagères de dos colorés, une bâche transparente jetée sur la moitié, roues et poignée. */
function BookTrolley() {
  const books = useMemo(() => {
    const r = seeded(14), out: Item[] = []
    for (const [y0, x0, x1] of [[0.47, -0.4, 0.4], [0.82, -0.4, 0.4]] as const) {
      for (let x = x0 + 0.03; x < x1 - 0.03; ) {
        const w = 0.035 + r() * 0.035, h = 0.16 + r() * 0.07
        out.push({ p: [x + w / 2, y0 + h / 2, 0.0 + (r() - 0.5) * 0.02], s: [w, h, 0.14], c: SPINES[(r() * SPINES.length) | 0], r: [0, 0, (r() - 0.5) * 0.06] })
        x += w + 0.004
      }
    }
    return out
  }, [])
  return (
    <group position={[-6.8, SW, 4.05]} rotation-y={0.06}>
      {/* les montants, deux étagères et le fond */}
      {[-1, 1].map((sx) => [-1, 1].map((sz) => <B key={`${sx}${sz}`} s={[0.04, 1.05, 0.04]} p={[sx * 0.46, 0.55, sz * 0.12]} m={K.iron} r={0.015} />))}
      {[0.4, 0.75].map((y) => (
        <B key={y} s={[0.96, 0.04, 0.3]} p={[0, y, 0]} m={K.oak} r={0.015} />
      ))}
      <B s={[0.96, 0.4, 0.025]} p={[0, 0.62, -0.14]} m={K.oak} r={0.012} />
      <B s={[0.96, 0.04, 0.3]} p={[0, 1.08, 0]} m={K.oak} r={0.015} rx={-0.08} />
      <Batch geo={BOOK} m={S.tint} items={books} />
      {/* les roues et la poignée */}
      {[-1, 1].map((s) => (
        <Part key={s} m={K.iron} p={[s * 0.46, 0.1, 0.18]} rotation-y={Math.PI / 2} castShadow={false} raycast={noRay}>
          <torusGeometry args={[0.08, 0.025, 6, 14]} />
        </Part>
      ))}
      <Link a={[0.46, 0.3, -0.12]} b={[0.46, 0.46, -0.45]} m={K.iron} r={0.014} />
      <Link a={[-0.46, 0.3, -0.12]} b={[-0.46, 0.46, -0.45]} m={K.iron} r={0.014} />
      <Part geo={cyl(0.014, 0.014, 0.92, 6)} m={K.iron} p={[0, 0.46, -0.45]} rotation-z={Math.PI / 2} castShadow={false} raycast={noRay} />
    </group>
  )
}
const BOOK = new BoxGeometry(1, 1, 1)

/** L'ardoise du café, sur son chevalet à deux pieds : la soupe du jour à la craie. */
function ABoard() {
  return (
    <group position={[1.4, SW, 4.3]} rotation-y={0.08}>
      <B s={[0.56, 0.84, 0.03]} p={[0, 0.43, 0.09]} m={K.oak} r={0.012} rx={-0.2} />
      <B s={[0.56, 0.84, 0.03]} p={[0, 0.43, -0.09]} m={K.oak} r={0.012} rx={0.2} />
      <B s={[0.46, 0.3, 0.02]} p={[0, 0.54, 0.128]} m={K.green} r={0.008} rx={-0.2} />
      <B s={[0.3, 0.025, 0.012]} p={[0, 0.6, 0.14]} m={K.cream} r={0.006} rx={-0.2} />
      <B s={[0.22, 0.02, 0.012]} p={[0, 0.54, 0.142]} m={K.cream} r={0.006} rx={-0.2} />
      <B s={[0.26, 0.02, 0.012]} p={[0, 0.48, 0.144]} m={K.cream} r={0.006} rx={-0.2} />
      <B s={[0.6, 0.04, 0.05]} p={[0, 0.87, 0]} m={K.oak} r={0.015} />
    </group>
  )
}

/** Trois fûts de bière devant la porte du pub : acier brossé, cerclés. */
function Kegs() {
  const [KEG, KEGM] = useProp('keg')
  const keg = (p: V3, ry: number) => <Part geo={KEG} m={KEGM} p={p} rotation-y={ry} castShadow={false} raycast={noRay} />
  return (
    <group position={[6.0, SW, -3.2]} scale={1.25}>
      {keg([0, 0, 0], 0.6)}
      {keg([0.56, 0, 0.04], 0.2)}
      {keg([0.28, 0.5, 0.0], 0.9)}
    </group>
  )
}

export function StreetProps() {
  return (
    <>
      <Post at={LAMP_A} />
      <Post at={LAMP_B} />
      <Halos />
      <LockChain />
      <Bicycle />
      <Bin />
      <PillarBox />
      <Planter at={[-5.0, SW, 3.66]} />
      <Planter at={[-7.6, SW, 3.66]} len={0.9} />
      <Bench at={[-9.4, SW, 3.9]} />
      {/* le trottoir du pub et de sa voisine : une jardinière, un banc dos au mur, une poubelle */}
      <Planter at={[11.4, SW, -3.3]} />
      <Bench at={[13.2, SW, -3.1]} />
      <Bin at={[14.8, SW, -3.0]} />
      <BookTrolley />
      <ABoard />
      <Kegs />
    </>
  )
}
