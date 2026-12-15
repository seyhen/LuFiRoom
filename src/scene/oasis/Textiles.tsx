import { ExtrudeGeometry, LatheGeometry, Shape, Vector2 } from 'three'
import { Part, SPH, type V3 } from '../parts'
import { Static } from '../Static'
import { D } from './materials'
import { CLOTH, useBaked } from './baked'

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

/**
 * Un coussin de sol carré (modèle Blender `cushion_a` : bandes d'ikat, ou `cushion_b` : turquoise à fleurs) : le corps rembourré aux quatre
 * oreilles, le bouton creusé, quatre glands aux coins. `s` : l'échelle (0,62 : la taille du modèle).
 */
export function Cushion({ position, ry = 0, s = 0.62, m = D.cushionA, tilt = 0 }: { position: V3; ry?: number; s?: number; m?: typeof D.cushionA; tilt?: number }) {
  const k = s / 0.62
  const [geo, mat] = useBaked(m === D.cushionB ? 'cushion_b' : 'cushion_a', CLOTH)
  return (
    <group position={position} rotation={[tilt, ry, 0]}>
      <Part geo={geo} m={mat} scale={[k, 1, k]} />
    </group>
  )
}

/** Un traversin (modèle Blender `bolster`) : un long boudin turquoise à fleurs, deux bouts froncés terre cuite, ligatures et glands, couché sur le sol. */
export function Bolster({ position, ry = 0 }: { position: V3; ry?: number }) {
  const [geo, mat] = useBaked('bolster', CLOTH)
  return (
    <group position={position} rotation-y={ry}>
      <Part geo={geo} m={mat} />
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
