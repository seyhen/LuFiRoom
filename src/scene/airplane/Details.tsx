import { gummy } from '../materials'
import { QuadraticBezierCurve3, TubeGeometry, Vector3 } from 'three'
import { Leaf } from '../nature/Leaf'
import { leafy } from '../nature/materials'
import { Part, SPH_MID, cyl, rbox, type V3 } from '../parts'
import { A } from './materials'
import { BIN, EXIT_DOOR, IN, PORTS, SEAT_Z } from './layout'

// Le relief et les petits objets de la cabine : les couples du fuselage (des nervures verticales entre les hublots), la baguette
// d'aluminium au-dessus du soubassement, les rails de sièges dans la moquette, les rebords des hublots (une tasse, un livre, une
// plante, un carnet, une banane), le combiné de l'office et l'extincteur sur la cloison, un sac de duty free et un magazine au sol.
// Tout est dans le `<Static>` de la coque : les matières déjà fusionnées de la cabine ne coûtent aucun tracé de plus.

const SUCC = leafy(0x7fb892)
const MINT = gummy(0x8fd9c6, { roughness: 0.3, clearcoat: 0.85 })
const MINT_D = gummy(0x6cbba6, { roughness: 0.3, clearcoat: 0.6 })
// une banane : un arc de tube, une queue sombre
const BANANA = new TubeGeometry(new QuadraticBezierCurve3(new Vector3(-0.1, 0, 0), new Vector3(0, 0.045, 0.01), new Vector3(0.1, 0.0, 0)), 12, 0.02, 8)

/** Les couples du fuselage : des nervures d'ivoire qui montent du soubassement au coffre, entre les hublots. */
const RIBS = [-2.45, -0.98, -0.52, 1.42]
function Ribs() {
  const y0 = 0.7, y1 = BIN.y0 - 0.02
  return (
    <>
      {RIBS.map((x) => <Part key={x} geo={rbox(0.07, y1 - y0, 0.034, 0.014)} m={A.reveal} p={[x, (y0 + y1) / 2, IN + 0.012]} castShadow={false} />)}
      {/* la baguette d'aluminium qui coiffe le soubassement bleu, jusqu'à la porte */}
      <Part geo={rbox(EXIT_DOOR.x0 - 0.05 + 2.95, 0.04, 0.05, 0.016)} m={A.aluminium} p={[(EXIT_DOOR.x0 - 0.05 - 2.95) / 2, 0.665, IN + 0.02]} castShadow={false} />
    </>
  )
}

/** Les rails de sièges : une bande d'aluminium au sol sous chaque paire de pieds, et des trous de verrouillage tous les 0,25. */
const RAIL_Z = (Object.values(SEAT_Z) as number[]).flatMap((z) => [z - 0.26, z + 0.26])
function SeatTracks() {
  const x0 = -2.5, x1 = 1.45, holes = Array.from({ length: 15 }, (_, i) => x0 + 0.1 + i * 0.25)
  return (
    <>
      {RAIL_Z.map((z) => (
        <group key={z}>
          <Part geo={rbox(x1 - x0, 0.012, 0.052, 0.005)} m={A.aluminium} p={[(x0 + x1) / 2, 0.009, z]} castShadow={false} />
          {holes.map((x) => <Part key={x} geo={rbox(0.05, 0.004, 0.026, 0.002)} m={A.rubber} p={[x, 0.0155, z]} castShadow={false} />)}
        </group>
      ))}
    </>
  )
}

/** Un petit rebord sous un hublot : une tablette qui avance de 17 cm, sous le bas du cadre (qui avance de 9). */
function Sill({ x, children }: { x: number; children: React.ReactNode }) {
  return (
    <group position={[x, 1.19, IN]}>
      <Part geo={rbox(0.7, 0.03, 0.17, 0.012)} m={A.reveal} p={[0, 0, 0.085]} castShadow={false} />
      <Part geo={rbox(0.7, 0.012, 0.012, 0.005)} m={A.aluminium} p={[0, -0.008, 0.172]} castShadow={false} />
      <group position={[0, 0.015, 0.13]}>{children}</group>
    </group>
  )
}

function Cup({ p }: { p: V3 }) {
  return (
    <group position={p}>
      <Part geo={cyl(0.042, 0.03, 0.09, 16)} m={A.napkin} p={[0, 0.045, 0]} castShadow={false} />
      <Part geo={cyl(0.0435, 0.0435, 0.034, 16)} m={A.tomato} p={[0, 0.045, 0]} castShadow={false} />
      <Part geo={cyl(0.046, 0.046, 0.012, 16)} m={A.cream} p={[0, 0.096, 0]} castShadow={false} />
      <Part geo={cyl(0.012, 0.012, 0.008, 10)} m={A.cream} p={[0, 0.105, 0]} castShadow={false} />
    </group>
  )
}

function Succulent({ p }: { p: V3 }) {
  return (
    <group position={p}>
      <Part geo={cyl(0.045, 0.034, 0.06, 18)} m={A.suitcaseRib} p={[0, 0.03, 0]} castShadow={false} />
      <Part geo={cyl(0.05, 0.05, 0.012, 18)} m={A.suitcase} p={[0, 0.06, 0]} castShadow={false} />
      <Part geo={cyl(0.04, 0.04, 0.006, 16)} m={A.rubber} p={[0, 0.064, 0]} castShadow={false} />
      {Array.from({ length: 9 }, (_, i) => {
        const age = 1 - i / 9, l = 0.06 * (0.5 + 0.5 * age)
        return (
          <group key={i} position={[0, 0.064, 0]} rotation-y={i * 2.39996}>
            <Leaf kind="round" r={[-(1.15 - age * 0.8), 0, 0]} w={l * 0.45} l={l} m={SUCC} />
          </group>
        )
      })}
    </group>
  )
}

function Sills() {
  const [p1, p2] = PORTS
  return (
    <>
      <Sill x={p1.x}>
        {/* un carnet à élastique, son stylo, une banane */}
        <group position={[-0.17, 0, 0.0]} rotation-y={0.25}>
          <Part geo={rbox(0.2, 0.026, 0.14, 0.008)} m={A.folio} p={[0, 0.013, 0]} castShadow={false} />
          <Part geo={rbox(0.012, 0.03, 0.142, 0.004)} m={A.cream} p={[0.06, 0.013, 0]} castShadow={false} />
          <Part geo={cyl(0.007, 0.007, 0.15, 8)} m={A.steel} p={[-0.02, 0.033, 0.0]} rotation={[Math.PI / 2, 0, 0.5]} castShadow={false} />
        </group>
        <group position={[0.17, 0.02, 0.0]} rotation-y={-0.5}>
          <Part geo={BANANA} m={A.pouch} castShadow={false} />
          <Part geo={SPH_MID} m={A.ebony} scale={0.014} p={[0.1, 0, 0]} castShadow={false} />
        </group>
      </Sill>
      <Sill x={p2.x}>
        <Cup p={[-0.22, 0, 0.0]} />
        {/* un livre de poche appuyé au mur, le dos étiqueté */}
        <group position={[-0.04, 0, -0.04]} rotation-x={-0.2}>
          <Part geo={rbox(0.11, 0.17, 0.024, 0.008)} m={A.book} p={[0, 0.085, 0]} castShadow={false} />
          <Part geo={rbox(0.088, 0.14, 0.012, 0.004)} m={A.pages} p={[0.003, 0.085, -0.002]} castShadow={false} />
          <Part geo={rbox(0.07, 0.03, 0.004, 0.002)} m={A.cream} p={[0, 0.12, 0.013]} castShadow={false} />
        </group>
        <Succulent p={[0.2, 0, 0.0]} />
      </Sill>
    </>
  )
}

/** Au mur de la cloison, au-dessus de l'office : le poste de l'équipage (écran de route, clavier, combiné à cordon) et l'extincteur sous son bracelet. */
function CrewPanel() {
  return (
    <group position={[IN + 0.012, 1.9, -2.4]} rotation-y={Math.PI / 2}>
      <Part geo={rbox(0.4, 0.5, 0.04, 0.016)} m={A.cartTop} p={[0, 0, 0.02]} castShadow={false} />
      <mesh material={A.screen} position={[-0.03, 0.12, 0.0415]}>
        <planeGeometry args={[0.26, 0.16]} />
      </mesh>
      {[-1, 0, 1].flatMap((i) => [0, 1, 2].map((j) => (
        <Part key={`${i}${j}`} geo={cyl(0.017, 0.017, 0.01, 12)} m={j === 2 && i === 1 ? A.tomato : A.button} p={[-0.03 + i * 0.062, -0.03 - j * 0.058, 0.044]} rotation-x={Math.PI / 2} castShadow={false} />
      )))}
      {/* le combiné : un berceau, le combiné lui-même, son cordon en spirale */}
      <Part geo={rbox(0.07, 0.3, 0.05, 0.02)} m={A.rubber} p={[0.145, 0.0, 0.065]} castShadow={false} />
      <Part geo={rbox(0.045, 0.26, 0.04, 0.018)} m={A.steel} p={[0.145, 0.0, 0.1]} castShadow={false} />
      {Array.from({ length: 6 }, (_, i) => <Part key={i} m={A.rubber} p={[0.145, -0.18 - i * 0.022, 0.07]} castShadow={false}><torusGeometry args={[0.02, 0.004, 5, 10]} /></Part>)}
    </group>
  )
}

function Extinguisher() {
  return (
    <group position={[IN + 0.075, 1.64, -0.98]}>
      <Part geo={rbox(0.03, 0.26, 0.15, 0.01)} m={A.aluminium} p={[-0.068, 0.08, 0]} castShadow={false} />
      <Part geo={cyl(0.065, 0.065, 0.34, 18)} m={A.tomato} p={[0, 0.0, 0]} />
      <Part geo={SPH_MID} m={A.tomato} scale={[0.065, 0.045, 0.065]} p={[0, 0.17, 0]} castShadow={false} />
      <Part geo={cyl(0.026, 0.026, 0.05, 10)} m={A.steel} p={[0, 0.235, 0]} castShadow={false} />
      <Part geo={rbox(0.13, 0.04, 0.05, 0.015)} m={A.steel} p={[0, 0.275, 0]} castShadow={false} />
      <Part geo={rbox(0.11, 0.012, 0.028, 0.005)} m={A.aluminium} p={[0.0, 0.3, 0]} rotation-z={0.15} castShadow={false} />
      {/* le flexible qui retombe en boucle sur le flanc, et sa buse */}
      <Part m={A.rubber} p={[0.0, 0.16, 0.075]} rotation={[0, 0, Math.PI]} castShadow={false}><torusGeometry args={[0.07, 0.009, 6, 12, Math.PI * 0.9]} /></Part>
      <Part geo={cyl(0.012, 0.016, 0.05, 8)} m={A.rubber} p={[0.0, 0.02, 0.07]} castShadow={false} />
      {/* l'étiquette blanche, le bandeau rouge d'un côté, deux sangles */}
      <mesh material={A.cream} position={[0.0665, 0.0, 0]} rotation-y={Math.PI / 2}>
        <planeGeometry args={[0.1, 0.14]} />
      </mesh>
      {[-0.1, 0.1].map((y) => <Part key={y} m={A.aluminium} p={[0, y, 0]} rotation-x={Math.PI / 2} castShadow={false}><torusGeometry args={[0.069, 0.008, 6, 20]} /></Part>)}
    </group>
  )
}

/** Un sac de duty free au sol, entre les rangées : une bouteille, un Toblerone, des anses de cordon, l'étiquette bleue. */
function DutyFree({ position, ry = 0 }: { position: V3; ry?: number }) {
  return (
    <group position={position} rotation-y={ry}>
      <Part geo={rbox(0.17, 0.36, 0.28, 0.025)} m={A.tomato} p={[0, 0.18, 0]} />
      <mesh material={A.cream} position={[0.0865, 0.17, 0]} rotation-y={Math.PI / 2}>
        <planeGeometry args={[0.2, 0.14]} />
      </mesh>
      <Part geo={rbox(0.004, 0.034, 0.17, 0.002)} m={A.button} p={[0.089, 0.17, 0]} castShadow={false} />
      {[-1, 1].map((s) => <Part key={s} m={A.cord} p={[s * 0.086, 0.35, 0]} rotation-y={Math.PI / 2} castShadow={false}><torusGeometry args={[0.07, 0.006, 6, 14, Math.PI]} /></Part>)}
      <Part geo={cyl(0.026, 0.034, 0.2, 14)} m={A.book} p={[0.01, 0.4, 0.07]} />
      <Part geo={cyl(0.012, 0.012, 0.07, 10)} m={A.book} p={[0.01, 0.53, 0.07]} castShadow={false} />
      <Part geo={cyl(0.015, 0.015, 0.02, 10)} m={A.brass} p={[0.01, 0.575, 0.07]} castShadow={false} />
      <Part geo={cyl(0.04, 0.04, 0.3, 3)} m={A.pouch} p={[-0.0, 0.43, -0.06]} rotation={[0.1, 0, 0.3]} />
    </group>
  )
}

/** Un magazine de bord tombé dans la travée : les pages, la couverture lilas, le bandeau de titre, la pastille rouge. */
function Magazine({ position, ry = 0 }: { position: V3; ry?: number }) {
  return (
    <group position={position} rotation-y={ry}>
      <Part geo={rbox(0.195, 0.008, 0.265, 0.003)} m={A.pages} p={[0, 0.006, 0]} castShadow={false} />
      <Part geo={rbox(0.2, 0.004, 0.27, 0.0015)} m={A.folio} p={[0, 0.012, 0]} castShadow={false} />
      <Part geo={rbox(0.15, 0.003, 0.04, 0.001)} m={A.cream} p={[0, 0.0155, -0.08]} castShadow={false} />
      <Part geo={cyl(0.034, 0.034, 0.003, 18)} m={A.tomato} p={[0, 0.0155, 0.04]} castShadow={false} />
    </group>
  )
}

/** Devant la porte de secours : la zone à garder libre, un cadre jaune au sol (trois bandes, le quatrième côté est le flanc). */
function KeepClear() {
  const x0 = EXIT_DOOR.x0 + 0.02, x1 = EXIT_DOOR.x1 - 0.1, z0 = IN + 0.1, z1 = -1.9, y = 0.0075
  return (
    <>
      <Part geo={rbox(x1 - x0, 0.005, 0.045, 0.002)} m={A.pouch} p={[(x0 + x1) / 2, y, z1]} castShadow={false} />
      <Part geo={rbox(0.045, 0.005, z1 - z0, 0.002)} m={A.pouch} p={[x0, y, (z0 + z1) / 2]} castShadow={false} />
      <Part geo={rbox(0.045, 0.005, z1 - z0, 0.002)} m={A.pouch} p={[x1, y, (z0 + z1) / 2]} castShadow={false} />
      {/* des chevrons noirs sur la bande de devant */}
      {Array.from({ length: 9 }, (_, i) => <Part key={i} geo={rbox(0.05, 0.006, 0.047, 0.002)} m={A.rubber} p={[x0 + 0.1 + i * ((x1 - x0 - 0.2) / 8), y, z1]} rotation-y={0.7} castShadow={false} />)}
    </>
  )
}

/** Un bagage de cabine en coque menthe : le corps bombé à nervures, la poignée télescopique, les roulettes, une étiquette et un autocollant. */
function MintCase({ position, ry = 0 }: { position: V3; ry?: number }) {
  return (
    <group position={position} rotation-y={ry}>
      <Part geo={rbox(0.26, 0.5, 0.4, 0.07)} m={MINT} p={[0, 0.34, 0]} />
      {[-0.1, -0.03, 0.04, 0.11].map((z) => <Part key={z} geo={rbox(0.012, 0.42, 0.018, 0.005)} m={MINT_D} p={[0.131, 0.34, z]} castShadow={false} />)}
      {[-0.13, 0.13].map((z) => <Part key={z} geo={cyl(0.012, 0.012, 0.3, 8)} m={A.aluminium} p={[-0.05, 0.75, z * 0.8]} castShadow={false} />)}
      <Part geo={rbox(0.05, 0.035, 0.3, 0.012)} m={A.rubber} p={[-0.05, 0.915, 0]} castShadow={false} />
      {[-0.14, 0.14].flatMap((x) => [-0.15, 0.15].map((z) => <Part key={`${x}${z}`} geo={cyl(0.035, 0.035, 0.03, 12)} m={A.rubber} p={[x * 0.7, 0.045, z]} rotation-x={Math.PI / 2} castShadow={false} />))}
      <mesh material={A.tag} position={[0.133, 0.46, 0.1]} rotation-y={Math.PI / 2}>
        <planeGeometry args={[0.1, 0.07]} />
      </mesh>
      <Part geo={cyl(0.042, 0.042, 0.006, 18)} m={A.pouch} p={[0.135, 0.3, -0.08]} rotation-z={Math.PI / 2} castShadow={false} />
    </group>
  )
}

export function CabinDetails() {
  return (
    <>
      <Ribs />
      <SeatTracks />
      <Sills />
      <CrewPanel />
      <Extinguisher />
      <DutyFree position={[1.6, 0, 1.95]} ry={0.5} />
      <Magazine position={[1.4, 0.013, 0.75]} ry={0.4} />
      <KeepClear />
      <MintCase position={[2.15, 0, -0.65]} ry={0.35} />
    </>
  )
}
