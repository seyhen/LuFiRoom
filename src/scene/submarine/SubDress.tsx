import { CatmullRomCurve3, ExtrudeGeometry, Shape, TubeGeometry, Vector3 } from 'three'
import { TAU } from '../../math'
import { Part, SPH_LO, cyl, rbox } from '../parts'
import { S } from './materials'
import { lathe } from './turned'
import { useBaked, METAL, WOODY } from './baked'

// ——— géométries ———
// le poteau de rambarde : un fût tourné, un chapiteau en boule
const STANCHION = lathe([[0, 0], [0.06, 0], [0.065, 0.015], [0.04, 0.04], [0.02, 0.08], [0.02, 0.28], [0.03, 0.32], [0.032, 0.38], [0.026, 0.41], [0.0, 0.42]], 12)
// la pale de palme : un contour (chaussant, lame élargie, bout carré) extrudé
const FIN = (() => {
  const s = new Shape()
  s.moveTo(-0.045, 0)
  s.lineTo(0.045, 0)
  s.lineTo(0.05, 0.14)
  s.quadraticCurveTo(0.12, 0.26, 0.115, 0.5)
  s.lineTo(0.09, 0.56)
  s.lineTo(-0.09, 0.56)
  s.lineTo(-0.115, 0.5)
  s.quadraticCurveTo(-0.12, 0.26, -0.05, 0.14)
  s.closePath()
  return new ExtrudeGeometry(s, { depth: 0.014, bevelEnabled: true, bevelThickness: 0.008, bevelSize: 0.008, bevelSegments: 2, curveSegments: 8 })
})()
/** Une corde de rambarde entre deux poteaux : un creux doux, un tube fin. */
function rope(a: [number, number, number], b: [number, number, number]) {
  const mid = new Vector3((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 0.06, (a[2] + b[2]) / 2)
  return new TubeGeometry(new CatmullRomCurve3([new Vector3(...a), mid, new Vector3(...b)]), 8, 0.011, 5)
}
const FRONT_X = [-1.5, -0.55, 0.4, 1.35, 2.3, 3.08]
const SIDE_Z = [3.08, 2.1, 1.1, 0.1, -0.9, -1.9, -2.7]
const POSTS: [number, number][] = [...FRONT_X.map((x) => [x, 3.08] as [number, number]), ...SIDE_Z.slice(1).map((z) => [3.08, z] as [number, number])]
const ROPES = (() => {
  const out = []
  for (let i = 0; i + 1 < FRONT_X.length; i++) out.push(rope([FRONT_X[i], 0.36, 3.08], [FRONT_X[i + 1], 0.36, 3.08]))
  for (let i = 0; i + 1 < SIDE_Z.length; i++) out.push(rope([3.08, 0.36, SIDE_Z[i]], [3.08, 0.36, SIDE_Z[i + 1]]))
  return out
})()

/** Un périscope d'observation de laiton (scripts/blender/submarine/periscope.py) ; ici restent les deux lentilles de verre. */
function Periscope() {
  const { geo, m } = useBaked('periscope', METAL)
  return (
    <group position={[0.35, 0, 2.35]} rotation-y={0.7}>
      <Part geo={geo} m={m} />
      {[-0.055, 0.055].map((x) => (
        <Part key={x} geo={cyl(0.025, 0.025, 0.012, 12)} m={S.glass} p={[x, 1.63, 0.152]} rotation-x={Math.PI / 2} castShadow={false} />
      ))}
      <Part geo={cyl(0.04, 0.04, 0.03, 14)} m={S.glass} p={[0.0, 2.91, -0.075]} rotation-x={Math.PI / 2} castShadow={false} />
    </group>
  )
}

/** Deux bouteilles d'air sur leur râtelier de bois, sanglées de cuir, avec le tuyau enroulé devant (scripts/blender/submarine/tanks.py) ; un tonneau de cartes roulées (barrel.py). */
function Tanks() {
  const { geo, m } = useBaked('tanks', METAL)
  return (
    <group position={[1.3, 0, 2.5]} rotation-y={-0.3}>
      <Part geo={geo} m={m} />
    </group>
  )
}

function ChartBarrel() {
  const { geo, m } = useBaked('barrel', WOODY)
  return (
    <group position={[2.62, 0, 0.45]} rotation-y={0.4}>
      <Part geo={geo} m={m} />
    </group>
  )
}

/** L'écoutille étanche de l'angle du fond (mur de gauche) : un cadre boulonné, une porte sombre, une roue à rayons, une charnière. */
function Hatch() {
  return (
    <group position={[-2.96, 2.35, -2.38]} rotation-y={Math.PI / 2}>
      <Part m={S.copper}>
        <torusGeometry args={[0.5, 0.06, 12, 40]} />
      </Part>
      <Part geo={cyl(0.46, 0.46, 0.06, 40)} m={S.hullDark} p={[0, 0, 0.01]} rotation-x={Math.PI / 2} />
      <Part geo={cyl(0.4, 0.4, 0.02, 40)} m={S.iron} p={[0, 0, 0.045]} rotation-x={Math.PI / 2} castShadow={false} />
      {Array.from({ length: 16 }, (_, i) => {
        const a = (i / 16) * TAU
        return <Part key={i} geo={SPH_LO} m={S.brass} scale={[0.026, 0.026, 0.022]} p={[Math.cos(a) * 0.5, Math.sin(a) * 0.5, 0.05]} castShadow={false} />
      })}
      {/* la roue : jante, six rayons, moyeu, un voyant rouge */}
      <group position={[0, 0, 0.09]}>
        <Part m={S.brass}>
          <torusGeometry args={[0.2, 0.022, 8, 28]} />
        </Part>
        {Array.from({ length: 6 }, (_, i) => (
          <group key={i} rotation-z={(i / 6) * TAU + 0.3}>
            <Part geo={cyl(0.012, 0.012, 0.4, 6)} m={S.brassDull} rotation-z={Math.PI / 2} castShadow={false} />
            <Part geo={SPH_LO} m={S.brass} scale={0.026} p={[0.2, 0, 0]} castShadow={false} />
          </group>
        ))}
        <Part geo={cyl(0.05, 0.06, 0.07, 14)} m={S.brass} rotation-x={Math.PI / 2} p={[0, 0, -0.02]} />
      </group>
      {/* les charnières, côté fond */}
      {[-0.28, 0.28].map((y) => (
        <Part key={y} geo={rbox(0.14, 0.14, 0.08, 0.02)} m={S.brass} p={[-0.5, y, 0.02]} castShadow={false} />
      ))}
      <Part geo={rbox(0.1, 0.05, 0.05, 0.015)} m={S.band} p={[0.42, 0.0, 0.07]} castShadow={false} />
    </group>
  )
}

/** Une paire de palmes rouges croisées sur un masque, accrochés à deux pitons de laiton, sur le mur de gauche près du scaphandre. */
function GearRack() {
  return (
    <group position={[-2.95, 2.0, 2.8]} rotation-y={Math.PI / 2}>
      <Part geo={rbox(0.55, 0.05, 0.04, 0.012)} m={S.woodDark} p={[0, 0.45, 0]} castShadow={false} />
      {[-1, 1].map((s) => (
        <group key={s} rotation-z={s * 0.28} position={[s * 0.02, 0.06, 0.01]}>
          <Part geo={FIN} m={S.red} p={[0, -0.28, 0.0]} castShadow={false} />
          <Part geo={rbox(0.12, 0.03, 0.03, 0.008)} m={S.iron} p={[0, -0.12, 0.03]} castShadow={false} />
        </group>
      ))}
      {/* le masque : une jupe de caoutchouc, un verre, une sangle */}
      <group position={[0, 0.05, 0.05]}>
        <Part m={S.iron}>
          <torusGeometry args={[0.075, 0.022, 8, 22]} />
        </Part>
        <Part geo={cyl(0.07, 0.07, 0.01, 18)} m={S.glass} rotation-x={Math.PI / 2} castShadow={false} />
        <Part geo={rbox(0.2, 0.025, 0.012, 0.005)} m={S.cream} p={[0, 0.0, -0.02]} castShadow={false} />
      </group>
      {[-0.22, 0.22].map((x) => (
        <Part key={x} geo={SPH_LO} m={S.brass} scale={[0.025, 0.025, 0.03]} p={[x, 0.45, 0.03]} castShadow={false} />
      ))}
    </group>
  )
}

/** La rambarde basse du bord de la coque, devant : poteaux de laiton tournés, cordes de chanvre. */
function Stanchions() {
  return (
    <>
      {POSTS.map(([x, z], i) => (
        <Part key={i} geo={STANCHION} m={S.brass} p={[x, 0, z]} castShadow={false} />
      ))}
      {ROPES.map((g, i) => (
        <Part key={i} geo={g} m={S.cream} castShadow={false} />
      ))}
    </>
  )
}

/** Tout ce qu'on a ajouté à la coque du sous-marin. */
export function SubDress() {
  return (
    <>
      <Periscope />
      <Tanks />
      <ChartBarrel />
      <Hatch />
      <GearRack />
      <Stanchions />
    </>
  )
}
