import { CatmullRomCurve3, ExtrudeGeometry, Shape, TubeGeometry, Vector3 } from 'three'
import { TAU } from '../../math'
import { Part, SPH_LO, SPH_MID, cyl, rbox } from '../parts'
import { S } from './materials'
import { lathe } from './turned'

// ——— géométries ———
// le pied du périscope : une embase évasée à bague
const SCOPE_BASE = lathe([[0, 0], [0.22, 0], [0.235, 0.02], [0.2, 0.06], [0.12, 0.1], [0.075, 0.16], [0.07, 0.2], [0.0, 0.2]], 24)
// la bouteille de plongée : fût, épaule bombée, col
const TANK = lathe([[0, 0], [0.1, 0], [0.12, 0.02], [0.125, 0.1], [0.125, 0.52], [0.115, 0.6], [0.085, 0.665], [0.045, 0.7], [0.04, 0.74], [0.0, 0.74]], 20)
// le robinet de la bouteille : un corps de laiton, un volant
const TANK_VALVE = lathe([[0.03, 0], [0.05, 0.01], [0.055, 0.05], [0.04, 0.08], [0.02, 0.1], [0, 0.1]], 12)
// le tonneau de cartes : ventre bombé
const BARREL = lathe([[0, 0], [0.2, 0], [0.225, 0.03], [0.245, 0.22], [0.235, 0.4], [0.22, 0.46], [0.205, 0.46], [0.2, 0.44], [0.0, 0.43]], 24)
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
// le tuyau d'air enroulé : trois spires d'une hélice aplatie
const HOSE = new TubeGeometry(
  new CatmullRomCurve3(
    Array.from({ length: 31 }, (_, i) => {
      const a = (i / 30) * TAU * 3, r = 0.17 - (i / 30) * 0.03
      return new Vector3(Math.cos(a) * r, 0.015 + (i / 30) * 0.05, Math.sin(a) * r)
    }),
  ),
  90, 0.018, 8,
)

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

/** Un périscope d'observation de laiton : embase, trois bagues, deux poignées, la boîte à oculaires et la tête à prisme. */
function Periscope() {
  return (
    <group position={[0.35, 0, 2.35]} rotation-y={0.7}>
      <Part geo={SCOPE_BASE} m={S.hullDark} />
      <Part geo={cyl(0.055, 0.055, 2.7, 16)} m={S.brassDull} p={[0, 1.5, 0]} />
      {[0.55, 1.15, 2.2].map((y) => (
        <Part key={y} geo={cyl(0.07, 0.07, 0.06, 16)} m={S.brass} p={[0, y, 0]} castShadow={false} />
      ))}
      {/* la bague de rotation et les deux poignées de bois, à hauteur de main */}
      <Part geo={cyl(0.09, 0.09, 0.08, 18)} m={S.iron} p={[0, 1.2, 0]} castShadow={false} />
      {[-1, 1].map((s) => (
        <group key={s}>
          <Part geo={cyl(0.013, 0.013, 0.42, 8)} m={S.brass} p={[s * 0.25, 1.2, 0]} rotation-z={Math.PI / 2} castShadow={false} />
          <Part geo={cyl(0.024, 0.024, 0.16, 12)} m={S.wood} p={[s * 0.5, 1.2, 0]} rotation-z={Math.PI / 2} castShadow={false} />
          <Part geo={SPH_MID} m={S.brass} scale={0.028} p={[s * 0.585, 1.2, 0]} castShadow={false} />
        </group>
      ))}
      {/* la boîte à oculaires : cuir, deux œilletons de caoutchouc tournés vers nous */}
      <group position={[0, 1.62, 0]}>
        <Part geo={rbox(0.24, 0.26, 0.2, 0.04)} m={S.hullDark} />
        <Part geo={rbox(0.26, 0.04, 0.22, 0.015)} m={S.band} p={[0, 0.14, 0]} castShadow={false} />
        {[-0.055, 0.055].map((x) => (
          <group key={x} position={[x, 0.01, 0.12]}>
            <Part geo={cyl(0.034, 0.045, 0.06, 14)} m={S.leatherDark} rotation-x={Math.PI / 2} castShadow={false} />
            <Part geo={cyl(0.025, 0.025, 0.012, 12)} m={S.glass} p={[0, 0, 0.032]} rotation-x={Math.PI / 2} castShadow={false} />
          </group>
        ))}
        <Part geo={cyl(0.015, 0.015, 0.14, 8)} m={S.brass} p={[0, -0.18, 0.1]} rotation-x={Math.PI / 2} castShadow={false} />
      </group>
      {/* la tête : un cylindre de prisme, sa fenêtre d'objectif qui regarde derrière, un capuchon de laiton */}
      <group position={[0, 2.88, 0]}>
        <Part geo={cyl(0.085, 0.07, 0.3, 18)} m={S.brass} />
        <Part geo={cyl(0.095, 0.095, 0.04, 18)} m={S.band} p={[0, 0.17, 0]} castShadow={false} />
        <Part geo={SPH_MID} m={S.brassDull} scale={[0.07, 0.04, 0.07]} p={[0, 0.2, 0]} castShadow={false} />
        <Part geo={cyl(0.04, 0.04, 0.03, 14)} m={S.glass} p={[0.0, 0.03, -0.075]} rotation-x={Math.PI / 2} castShadow={false} />
        <Part geo={cyl(0.052, 0.052, 0.02, 14)} m={S.band} p={[0.0, 0.03, -0.065]} rotation-x={Math.PI / 2} castShadow={false} />
      </group>
    </group>
  )
}

/** Deux bouteilles d'air sur leur râtelier de bois, sanglées de cuir, et le tuyau enroulé devant. */
function Tanks() {
  return (
    <group position={[1.3, 0, 2.5]} rotation-y={-0.3}>
      <Part geo={rbox(0.62, 0.05, 0.34, 0.015)} m={S.woodDark} p={[0, 0.025, 0]} castShadow={false} />
      {[-0.15, 0.15].map((x, i) => (
        <group key={x} position={[x, 0.05, 0]}>
          <Part geo={TANK} m={i ? S.steel : S.verdigris} />
          <Part geo={cyl(0.127, 0.127, 0.05, 18)} m={S.band} p={[0, 0.2, 0]} castShadow={false} />
          <Part geo={cyl(0.127, 0.127, 0.05, 18)} m={S.band} p={[0, 0.42, 0]} castShadow={false} />
          <Part geo={TANK_VALVE} m={S.brass} p={[0, 0.74, 0]} castShadow={false} />
          <Part m={S.red} p={[0, 0.84, 0]} rotation-x={Math.PI / 2} castShadow={false}>
            <torusGeometry args={[0.04, 0.008, 6, 14]} />
          </Part>
          <Part geo={cyl(0.012, 0.012, 0.07, 6)} m={S.brassDull} p={[0.05, 0.8, 0]} rotation-z={Math.PI / 2} castShadow={false} />
        </group>
      ))}
      {/* la sangle de cuir qui les tient */}
      <Part geo={rbox(0.5, 0.045, 0.3, 0.01)} m={S.leatherDark} p={[0, 0.5, 0]} castShadow={false} />
      <Part geo={rbox(0.045, 0.05, 0.02, 0.008)} m={S.brass} p={[0, 0.5, 0.15]} castShadow={false} />
      <Part geo={HOSE} m={S.iron} p={[0.42, 0.0, 0.2]} castShadow={false} />
      <Part geo={cyl(0.03, 0.03, 0.07, 10)} m={S.brass} p={[0.56, 0.07, 0.2]} rotation-z={Math.PI / 2} castShadow={false} />
    </group>
  )
}

/** Un tonneau de bois cerclé de laiton plein de cartes roulées, qui dépassent à des hauteurs différentes, nouées de rouge. */
function ChartBarrel() {
  return (
    <group position={[2.62, 0, 0.45]} rotation-y={0.4}>
      <Part geo={BARREL} m={S.wood} />
      {[0.05, 0.22, 0.38].map((y, i) => (
        <Part key={y} geo={cyl(0.236 + (i === 1 ? 0.012 : 0), 0.236 + (i === 1 ? 0.012 : 0), 0.035, 22)} m={S.band} p={[0, y, 0]} castShadow={false} />
      ))}
      {[[-0.06, 0.07, 0.62, 0.12], [0.08, 0.04, 0.78, -0.15], [0.0, -0.1, 0.55, 0.06], [-0.1, -0.02, 0.7, -0.08], [0.1, 0.1, 0.58, 0.1]].map(([x, z, top, lean], i) => (
        <group key={i} position={[x, 0.2, z]} rotation-z={lean}>
          <Part geo={cyl(0.026, 0.026, top - 0.2, 12)} m={i % 2 ? S.paper : S.cream} p={[0, (top - 0.2) / 2 + 0.1, 0]} castShadow={false} />
          <Part geo={cyl(0.028, 0.028, 0.02, 12)} m={S.red} p={[0, top - 0.12, 0]} castShadow={false} />
        </group>
      ))}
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
