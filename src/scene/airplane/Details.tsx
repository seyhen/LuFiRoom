import { Part, rbox } from '../parts'
import { useBaked } from './baked'
import { A } from './materials'
import { EXIT_DOOR, IN } from './layout'
import { LEG_Z } from './Seats'

// Le relief de la cabine. Le modèle Blender `flank` (scripts/blender/airplane/flank.py, en coordonnées du monde) porte les couples du
// fuselage et leur baguette, les rebords des hublots et leurs objets (carnet, banane, gobelet, livre, plante grasse), le poste de
// l'équipage, l'extincteur et la poignée de la porte de secours. Restent ici, dans le `<Static>` de la coque, les rails des sièges et le
// cadre jaune devant la porte (des bandes plates qui reprennent les matières de la cabine) ; et les plans peints dans leurs fichiers.

/** Les rails de sièges : une bande d'aluminium au sol sous chaque cadre de pieds, et des trous de verrouillage tous les 0,25. */
function SeatTracks() {
  const x0 = -2.5, x1 = 1.45, holes = Array.from({ length: 15 }, (_, i) => x0 + 0.1 + i * 0.25)
  return (
    <>
      {LEG_Z.map((z) => (
        <group key={z}>
          <Part geo={rbox(x1 - x0, 0.012, 0.052, 0.005)} m={A.aluminium} p={[(x0 + x1) / 2, 0.009, z]} castShadow={false} />
          {holes.map((x) => <Part key={x} geo={rbox(0.05, 0.004, 0.026, 0.002)} m={A.rubber} p={[x, 0.0155, z]} castShadow={false} />)}
        </group>
      ))}
    </>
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

/** L'écran du poste de l'équipage (le boîtier est dans le modèle `flank`) : la carte de la route, peinte. */
function CrewScreen() {
  return (
    <mesh material={A.screen} position={[IN + 0.073, 2.02, -2.37]} rotation-y={Math.PI / 2}>
      <planeGeometry args={[0.26, 0.16]} />
    </mesh>
  )
}

export function CabinDetails() {
  const [geo, m] = useBaked('flank', { roughness: 0.55, clearcoat: 0.3 })
  return (
    <>
      <Part geo={geo} m={m} />
      <SeatTracks />
      <CrewScreen />
      <KeepClear />
    </>
  )
}
