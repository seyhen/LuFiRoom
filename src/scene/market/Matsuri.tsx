import { useMemo } from 'react'
import { CatmullRomCurve3, TubeGeometry, Vector3 } from 'three'
import { Part, cyl, type V3 } from '../parts'
import { School, type Swimmer } from './School'
import { K } from './materials'

const POLE: V3 = [3.22, 0, -3.2]

/** Un fil qui pend entre deux points : une courbe de Catmull-Rom sur une chaînette, un peu de mou. */
const wire = (a: V3, b: V3, sag: number) =>
  new TubeGeometry(
    new CatmullRomCurve3(Array.from({ length: 12 }, (_, i) => {
      const u = i / 11
      return new Vector3(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u - 4 * sag * u * (1 - u), a[2] + (b[2] - a[2]) * u)
    })),
    24, 0.007, 4,
  )

/**
 * Le poteau électrique de béton, comme à chaque coin de rue au Japon : deux traverses et leurs isolateurs, le transformateur gris,
 * les échelons, le miroir convexe orange du carrefour, et un écheveau de fils qui part dans toutes les directions au-dessus de la ruelle.
 */
function UtilityPole() {
  const [px, , pz] = POLE
  const wires = useMemo(() => {
    const top = (z: number): V3 => [px, 4.38, pz + z], low = (z: number): V3 => [px, 4.0, pz + z]
    return [
      wire(top(-0.35), [-2.95, 4.2, pz - 0.25], 0.42), wire(top(0), [-2.95, 4.28, pz + 0.05], 0.5), wire(top(0.35), [-2.95, 4.12, pz + 0.4], 0.38),
      wire(low(-0.3), [-2.95, 3.95, pz - 0.7], 0.55), wire(low(0.3), [-2.95, 3.9, pz + 0.9], 0.6),
      wire(top(-0.35), [1.1, 4.1, -2.95], 0.25), wire(low(0), [-0.6, 4.05, -2.95], 0.4),
      // le fil de branchement qui pend jusqu'à l'enseigne du fond
      wire(low(0.3), [px - 0.9, 3.1, pz + 0.3], 0.1),
    ]
  }, [px, pz])
  return (
    <group>
      {/* le poteau, ses traverses, le transformateur, les échelons et le miroir sont dans le modèle `facade` ; ici les fils seuls */}
      {wires.map((g, i) => <Part key={i} geo={g} m={K.iron} castShadow={false} />)}
    </group>
  )
}

// les poissons du bassin : quatre poissons rouges qui tournent en rond (un seul banc instancié : deux tracés au lieu de vingt)
const orbit = (r: number) => (ph: number, o: number[]) => {
  o[0] = Math.cos(ph) * r
  o[1] = 0
  o[2] = -Math.sin(ph) * r
}
const GOLD: Swimmer[] = [
  { tint: 0xff8a2e, s: 1, rate: 0.35, ph0: 0, at: orbit(0.24) },
  { tint: 0xd6334f, s: 0.9, rate: 0.35, ph0: 2.2, at: orbit(0.17) },
  { tint: 0xf0e6d0, s: 0.85, rate: 0.35, ph0: 4.0, at: orbit(0.28) },
  { tint: 0xff8a2e, s: 0.75, rate: 0.35, ph0: 5.2, at: orbit(0.12) },
]

/** La pêche aux poissons rouges (kingyo sukui) : bassin bleu, poissons qui tournent, épuisette de papier posée sur le bord, pancarte. */
function GoldfishPond({ position, ry = 0 }: { position: V3; ry?: number }) {
  const H = 0.17
  return (
    <group position={position} rotation-y={ry}>
      {/* la cuve, le tréteau, l'épuisette, le seau et le cadre de la pancarte sont dans le modèle `props` */}
      {/* l'eau, un peu sous le bord, et les poissons qui tournent */}
      <Part geo={cyl(0.385, 0.385, 0.01, 28)} m={K.pond} p={[0, 0.2 + H - 0.04, 0]} castShadow={false} />
      <group position={[0, 0.2 + H - 0.025, 0]}>
        <School kind="gold" swimmers={GOLD} />
      </group>
      {/* la pancarte, plantée derrière sur deux piquets de bambou */}
      <group position={[-0.1, 0, -0.55]}>
        <mesh material={K.kingyoSign} position={[0, 0.78, 0.02]} castShadow>
          <planeGeometry args={[0.8, 0.3]} />
        </mesh>
      </group>
    </group>
  )
}

/** Ce qui fait du marché un matsuri japonais : le poteau et ses fils, et la pêche aux poissons rouges. */
export function Matsuri() {
  return (
    <>
      <UtilityPole />
      <GoldfishPond position={[2.05, 0, 1.4]} ry={0.2} />
    </>
  )
}
