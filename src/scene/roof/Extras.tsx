import { BoxGeometry, CatmullRomCurve3, TorusGeometry, TubeGeometry, Vector3 } from 'three'
import { gummy } from '../materials'
import { Part, SPH, cyl, rbox } from '../parts'
import { SHED } from './RoofShell'
import { R } from './materials'

// Ce qui habille le haut de l'immeuble : le jonc de pierre et le pied de membrane des parapets, leurs piliers de brique, la face
// de la cage d'escalier (descente d'eau, tonneau, dévidoir de tuyau), le paillasson, les bottes et le balai de la porte.
// Parapets : faces intérieures à x = -3,035 (gauche) et z = -3,035 (fond) ; la cage d'escalier finit à x = -1,5 et z = -1,65.

const BOX = new BoxGeometry(1, 1, 1)
const hoop = new TorusGeometry(0.215, 0.01, 6, 28)
const reelRing = new TorusGeometry(0.15, 0.024, 8, 24)
const coir = gummy(0xb08a5a, { roughness: 0.95, clearcoat: 0 })
const coirEdge = gummy(0x6e4a32, { roughness: 0.9, clearcoat: 0 })
const hose = gummy(0x4f8a5a, { roughness: 0.5, clearcoat: 0.5 })
const rubber = gummy(0x3f6f48, { roughness: 0.4, clearcoat: 0.7 })
const sole = gummy(0x2a2730, { roughness: 0.7, clearcoat: 0.1 })
const straw = gummy(0xd9b25a, { roughness: 0.85, clearcoat: 0 })
const pipe = gummy(0xaab4bf, { roughness: 0.35, clearcoat: 0.7 })
const dark = gummy(0x1c1618, { roughness: 0.9, clearcoat: 0 })

// le tuyau d'arrosage : sorti du bas du dévidoir, il descend le long du mur, puis s'enroule en boucle sur la terrasse
const HOSE = new TubeGeometry(
  new CatmullRomCurve3([
    new Vector3(-1.4, 0.98, -2.56), new Vector3(-1.37, 0.78, -2.5), new Vector3(-1.34, 0.45, -2.4), new Vector3(-1.28, 0.12, -2.34),
    new Vector3(-1.1, 0.025, -2.3), new Vector3(-1.0, 0.025, -2.4), new Vector3(-0.92, 0.025, -2.32), new Vector3(-0.95, 0.025, -2.18),
    new Vector3(-1.06, 0.025, -2.12), new Vector3(-1.12, 0.025, -2.2),
  ]),
  60, 0.02, 7, false,
)

/**
 * Le jonc de pierre à mi-hauteur des parapets (le cordon de brique), le solin sombre à leur pied, et trois piliers : celui qui
 * ferme chaque bout et un entre le canapé et la radio. La pierre déborde de 3 cm de la face.
 */
export function ParapetTrim() {
  const pier = (x: number, z: number, key: string) => (
    <group key={key} position={[x, 0, z]}>
      <Part geo={rbox(0.3, 0.14, 0.3, 0.03)} m={R.coping} p={[0, 0.07, 0]} />
      <Part geo={rbox(0.22, 0.88, 0.22, 0.04)} m={R.brick} p={[0, 0.58, 0]} />
      <Part geo={rbox(0.3, 0.08, 0.3, 0.03)} m={R.coping} p={[0, 1.07, 0]} />
      <Part geo={rbox(0.24, 0.04, 0.24, 0.02)} m={R.coping} p={[0, 1.13, 0]} castShadow={false} />
    </group>
  )
  return (
    <>
      {/* cordon de pierre au fond (de la cage d'escalier au bout) et à gauche (de la cage au bord) */}
      <Part geo={BOX} m={R.coping} scale={[4.62, 0.05, 0.03]} p={[0.84, 0.64, -3.025]} castShadow={false} />
      <Part geo={BOX} m={R.coping} scale={[0.03, 0.05, 4.8]} p={[-3.025, 0.64, 0.78]} castShadow={false} />
      {/* solin de membrane qui remonte au pied du mur */}
      <Part geo={BOX} m={R.tar} scale={[4.62, 0.09, 0.05]} p={[0.84, 0.05, -3.01]} castShadow={false} />
      <Part geo={BOX} m={R.tar} scale={[0.05, 0.09, 4.8]} p={[-3.01, 0.05, 0.78]} castShadow={false} />
      {pier(3.0, -2.9, 'back')}
      {pier(-2.9, 1.72, 'mid')}
      {pier(-2.9, 3.0, 'front')}
    </>
  )
}

/**
 * La face de la cage d'escalier tournée vers la terrasse : une descente d'eau en zinc avec ses colliers, qui se vide dans un tonneau
 * de récupération (cerclé de fer, couvercle, robinet de laiton), et le dévidoir de tuyau d'arrosage accroché plus haut, avec son tuyau
 * déroulé en boucle sur le sol.
 */
export function ShedFace() {
  const X = SHED.x1
  return (
    <>
      {/* la descente d'eau : tube, trois colliers, coude et goulotte au-dessus du tonneau */}
      <Part geo={cyl(0.028, 0.028, 1.75, 10)} m={pipe} p={[X + 0.035, 1.58, -2.0]} castShadow={false} />
      {[0.9, 1.55, 2.2].map((y) => <Part key={y} geo={rbox(0.03, 0.05, 0.09, 0.01)} m={R.steel} p={[X + 0.018, y, -2.0]} castShadow={false} />)}
      <Part geo={cyl(0.028, 0.028, 0.2, 10)} m={pipe} p={[X + 0.13, 0.7, -2.0]} rotation-z={Math.PI / 2 + 0.12} castShadow={false} />
      <Part geo={cyl(0.034, 0.028, 0.1, 10)} m={pipe} p={[X + 0.2, 0.7, -2.0]} castShadow={false} />
      {/* le tonneau */}
      <group position={[X + 0.26, 0, -1.98]}>
        <Part geo={cyl(0.22, 0.2, 0.72, 24)} m={R.stave} p={[0, 0.36, 0]} />
        {[0.1, 0.36, 0.62].map((y) => <Part key={y} geo={hoop} m={R.steel} p={[0, y, 0]} rotation-x={Math.PI / 2} scale={[1 - (0.62 - y) * 0.07, 1 - (0.62 - y) * 0.07, 1.4]} castShadow={false} />)}
        <Part geo={cyl(0.205, 0.205, 0.03, 24)} m={R.log} p={[0, 0.735, 0]} />
        <Part geo={cyl(0.04, 0.04, 0.012, 14)} m={dark} p={[-0.15, 0.753, 0]} castShadow={false} />
        {/* robinet : platine, bec, manette ; une goutte en suspens */}
        <group position={[0.2, 0.13, 0.06]}>
          <Part geo={cyl(0.018, 0.018, 0.1, 8)} m={R.brass} rotation-z={Math.PI / 2} p={[0.02, 0, 0]} castShadow={false} />
          <Part geo={cyl(0.012, 0.012, 0.06, 8)} m={R.brass} p={[0.07, -0.03, 0]} castShadow={false} />
          <Part geo={rbox(0.06, 0.012, 0.012, 0.004)} m={R.brass} p={[0.0, 0.03, 0]} castShadow={false} />
        </group>
      </group>
      {/* le dévidoir : équerre murale, deux flasques, hub, cinq tours de tuyau, manivelle */}
      <group position={[X + 0.02, 1.1, -2.62]}>
        <Part geo={rbox(0.04, 0.34, 0.07, 0.01)} m={R.steel} p={[0, 0, 0]} castShadow={false} />
        <Part geo={cyl(0.015, 0.015, 0.2, 8)} m={R.steel} p={[0.1, 0, 0]} rotation-z={Math.PI / 2} castShadow={false} />
        {[0.2, 0.34].map((x) => <Part key={x} geo={cyl(0.19, 0.19, 0.016, 24)} m={R.steel} p={[x, 0, 0]} rotation-z={Math.PI / 2} />)}
        <Part geo={cyl(0.07, 0.07, 0.15, 14)} m={R.corten} p={[0.27, 0, 0]} rotation-z={Math.PI / 2} />
        {[0.225, 0.25, 0.275, 0.3, 0.325].map((x, i) => (
          <Part key={x} geo={reelRing} m={hose} p={[x, 0, 0]} rotation-y={Math.PI / 2} scale={1 + (i % 2) * 0.03} castShadow={false} />
        ))}
        <Part geo={cyl(0.01, 0.01, 0.12, 6)} m={R.brass} p={[0.37, 0.1, 0]} rotation-z={Math.PI / 2} castShadow={false} />
        <Part geo={cyl(0.01, 0.01, 0.18, 6)} m={R.brass} p={[0.43, 0.1, 0.09]} castShadow={false} />
        <Part geo={SPH} m={R.brass} scale={0.02} p={[0.43, 0.19, 0.09]} castShadow={false} />
      </group>
      <Part geo={HOSE} m={hose} castShadow={false} />
      {/* la lance de laiton au bout du tuyau */}
      <Part geo={cyl(0.016, 0.022, 0.14, 8)} m={R.brass} p={[-1.14, 0.04, -2.18]} rotation={[0, 0.5, Math.PI / 2]} castShadow={false} />
    </>
  )
}

// Une botte de caoutchouc : tige, talon, pied arrondi, bande claire en haut, semelle sombre. Le pied pointe vers +z.
function Boot({ p, ry }: { p: [number, number, number]; ry: number }) {
  return (
    <group position={p} rotation-y={ry}>
      <Part geo={cyl(0.048, 0.056, 0.3, 14)} m={rubber} p={[0, 0.2, -0.04]} />
      <Part geo={rbox(0.11, 0.08, 0.24, 0.035)} m={rubber} p={[0, 0.07, 0.03]} />
      <Part geo={SPH} m={rubber} scale={[0.055, 0.045, 0.07]} p={[0, 0.075, 0.12]} />
      <Part geo={rbox(0.115, 0.022, 0.26, 0.01)} m={sole} p={[0, 0.015, 0.03]} castShadow={false} />
      <Part geo={cyl(0.052, 0.052, 0.035, 14)} m={R.label} p={[0, 0.345, -0.04]} castShadow={false} />
    </group>
  )
}

/** Devant la porte verte : un paillasson de fibre de coco à liseré, une paire de bottes de caoutchouc, un balai de paille appuyé au mur. */
export function DoorStep() {
  const Z = SHED.z1
  return (
    <>
      <Part geo={rbox(0.84, 0.026, 0.46, 0.012)} m={coirEdge} p={[-2.42, 0.013, Z + 0.28]} />
      <Part geo={rbox(0.72, 0.02, 0.36, 0.01)} m={coir} p={[-2.42, 0.026, Z + 0.28]} castShadow={false} />
      {[-0.24, -0.08, 0.08, 0.24].map((x) => <Part key={x} geo={BOX} m={coirEdge} scale={[0.02, 0.004, 0.3]} p={[-2.42 + x, 0.038, Z + 0.28]} castShadow={false} />)}
      <Boot p={[-2.56, 0.04, Z + 0.3]} ry={0.15} />
      <Boot p={[-2.4, 0.04, Z + 0.32]} ry={-0.1} />
      {/* le balai : manche, collier, tête de paille évasée, œillet de cuir */}
      <group position={[-2.93, 0, Z + 0.06]} rotation={[-0.12, 0, 0.02]}>
        <Part geo={cyl(0.013, 0.013, 1.35, 8)} m={R.teak} p={[0, 0.8, 0]} castShadow={false} />
        <Part geo={cyl(0.03, 0.065, 0.24, 14)} m={straw} p={[0, 0.12, 0]} />
        <Part geo={cyl(0.034, 0.034, 0.03, 12)} m={R.rust} p={[0, 0.235, 0]} castShadow={false} />
        <Part geo={cyl(0.03, 0.03, 0.02, 10)} m={R.log} p={[0, 0.2, 0]} castShadow={false} />
        <Part geo={SPH} m={R.log} scale={[0.02, 0.03, 0.01]} p={[0, 1.4, 0]} castShadow={false} />
      </group>
    </>
  )
}
