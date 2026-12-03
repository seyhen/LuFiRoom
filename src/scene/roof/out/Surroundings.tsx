import { useFrame } from '@react-three/fiber'
import { smooth } from '../../../math'
import { mood } from '../../anim'
import { Static } from '../../Static'
import { SkyFadeClock } from '../../outdoor'
import { OutdoorPrecip } from '../../objects/OutdoorPrecip'
import { roof } from '../../../rooms/roof'
import { Part, rbox, type V3 } from '../../parts'
import { O } from './materials'
import { Block, FireEscape, type BlockProps } from './Buildings'
import { DistantTowers, T } from './Distant'
import { SteamStack, WoodTank } from './NycGear'
import { Saxophonist } from './Saxophonist'
import { Clouds, type CloudSpec } from './Clouds'
import { Flock, Plume } from './Life'
import { GlowPoints } from '../../objects/GlowPoints'
import { AirCon, Billboard, Bulkhead, Chimney, Dish, PigeonCoop, RoofGarden, Skylight, Turbine } from './RoofGear'

/** Les voisins : à droite (plus bas d'un étage), devant à droite (plus bas encore), à gauche devant. */
const RIGHT: BlockProps = { x0: 3.62, x1: 9.8, z0: -4.4, z1: 0.95, top: -1.75, b: 1, shift: 0.2 }
const FRONT: BlockProps = { x0: 3.62, x1: 9.2, z0: 1.25, z1: 7.8, top: -3.3, b: 2, shift: 0.55 }
const LEFT: BlockProps = { x0: -9.0, x1: -3.78, z0: 0.3, z1: 7.2, top: -2.55, b: 1, shift: 0.8 }
/** Derrière la terrasse : des toits plus bas que nous, comme à gauche et à droite (la ville lointaine monte derrière, voir `Distant.tsx`). */
const BACK = [
  { x0: -9.0, x1: -3.78, z0: -7.5, z1: 0.05, top: -2.3, b: 2, shift: 0.3 },
  { x0: 3.62, x1: 9.8, z0: -8.2, z1: -4.65, top: -2.0, b: 0, shift: 0.7 },
  { x0: -3.4, x1: 3.4, z0: -6.4, z1: -4.0, top: -1.5, b: 1, shift: 0.1 },
]
const BLOCKS = [RIGHT, FRONT, LEFT, ...BACK]

/** Où se pose un point vu de l'écran : `u` à droite, `back` vers le fond, `y` la hauteur (la caméra regarde le long de (1, 0,8, 1)). */
const at = (u: number, back: number, y: number): V3 => [(u - back) * Math.SQRT1_2, y, (-u - back) * Math.SQRT1_2]
/** Les cumulus du soir, loin derrière les tours : ils comblent le haut des écrans étroits et passent lentement vers la droite. */
const CLOUDS: CloudSpec[] = [
  { p: at(-7, 14, 3), s: 2.4, seed: 3, speed: 0.1 },
  { p: at(4, 16, 5), s: 2.0, seed: 5, speed: 0.08 },
  { p: at(10, 13, 2), s: 1.8, seed: 8, speed: 0.12 },
  { p: at(-2, 19, 6.5), s: 2.6, seed: 12, speed: 0.07 },
  { p: at(-12, 10, 1), s: 1.7, seed: 15, speed: 0.11 },
]
/** Les feux d'avertissement rouges au sommet des deux repères (la flèche et la couronne), qui clignotent la nuit. */
const BEACONS: V3[] = [[-2.6, 9.85, -10.4], [3.9, 7.8, -10.9]]
const beacon = () => smooth(mood.night) * (0.5 + 0.5 * Math.sin(performance.now() / 750))

/** Où s'arrête la pluie : sur le toit d'un voisin, sinon tout en bas (elle se perd dans le ciel avant). */
const rainGround = (x: number, z: number) => {
  for (const b of BLOCKS) if (x > b.x0 && x < b.x1 && z > b.z0 && z < b.z1) return b.top
  return -6
}

/** Le soir, les fenêtres des façades s'allument, le panneau et la verrière s'éclairent. */
function Evening() {
  useFrame(() => {
    const n = smooth(mood.night), k = Math.min(1, n + mood.rain * 0.25 + mood.storm * 0.3)
    for (const m of O.facade) m.emissiveIntensity = 0.04 + n * 1.05
    for (const m of T.tone) m.emissiveIntensity = 0.06 + n * 1.0
    O.billboard.emissiveIntensity = k * 0.38
    O.bulb.emissiveIntensity = 0.2 + k * 1.6
    O.glow.opacity = k * 0.8
    O.glass.emissiveIntensity = n * 0.55
  })
  return null
}

/**
 * Le dehors du toit-terrasse : notre immeuble de brique qui descend dans le soir (fenêtres à guillotine, escalier de secours), et
 * les toits voisins, plus bas : climatiseurs aux pales qui tournent, verrière, aérateur à turbine, parabole, cheminées, un potager
 * et le grand panneau « COFFEE » qui s'éclaire la nuit. Les façades se fondent vers le bas dans le ciel.
 */
export function Surroundings() {
  return (
    <>
      <SkyFadeClock room={roof} />
      <Evening />
      <Static>
        {/* notre immeuble, sous la terrasse : une corniche cache la jonction avec le socle */}
        <Block x0={-3.5} x1={3.36} z0={-3.5} z1={3.36} top={-0.7} b={0} parapet={false} />
        <Part geo={rbox(7.04, 0.14, 7.04, 0.05)} m={O.coping} p={[-0.07, -0.76, -0.07]} castShadow={false} />
        <FireEscape x0={-3.2} x1={-0.9} z={3.37} top={-0.84} />
        {BLOCKS.map((b, i) => <Block key={i} {...b} />)}
        <DistantTowers />
        {/* New York : des châteaux d'eau sur presque chaque toit, la cheminée de vapeur, des escaliers de secours sur les façades voisines */}
        <WoodTank p={[6.4, BACK[1].top, -6.5]} />
        <SteamStack p={[8.7, BACK[1].top, -5.5]} />
        <WoodTank p={[-6.8, BACK[0].top, -4.6]} s={0.9} />
        <WoodTank p={[7.1, FRONT.top, 4.8]} s={0.9} />
        <FireEscape x0={4.2} x1={6.6} z={FRONT.z1} top={FRONT.top} />
        <FireEscape x0={-8.2} x1={-5.8} z={LEFT.z1} top={LEFT.top} />
        <AirCon p={[-6.0, BACK[0].top, -3.0]} ry={0.3} />
        <Turbine p={[6.6, BACK[1].top, -6.2]} />
        <Chimney p={[-1.4, BACK[2].top, -5.0]} b={1} pots={3} />
        <AirCon p={[1.8, BACK[2].top, -4.8]} ry={-0.2} />
        {/* le toit de droite : verrière, climatiseur, cheminée, parabole */}
        <Skylight p={[6.3, RIGHT.top, -2.6]} />
        <Chimney p={[8.6, RIGHT.top, -3.4]} b={1} />
        <Dish p={[8.8, RIGHT.top, -0.2]} ry={0.55} />
        {/* le toit de devant : un potager */}
        <RoofGarden p={[5.6, FRONT.top, 3.0]} />
        <Chimney p={[8.1, FRONT.top, 6.6]} b={2} pots={2} />
        {/* le toit de gauche : le panneau, une cheminée */}
        <Chimney p={[-8.0, LEFT.top, 1.4]} b={1} pots={4} />
        <Bulkhead p={[-4.95, LEFT.top, 1.35]} />
        <AirCon p={[4.9, RIGHT.top, -0.35]} ry={0.1} />
        <AirCon p={[6.4, RIGHT.top, -0.2]} ry={-0.05} />
        <Turbine p={[8.6, RIGHT.top, -1.6]} />
        <Turbine p={[-5.0, LEFT.top, 6.3]} />
        {/* le toit de gauche, devant : le pigeonnier (ses pigeons sont sur notre parapet) */}
        <PigeonCoop p={[-7.5, LEFT.top, 5.8]} />
      </Static>
      <Billboard p={[-6.2, LEFT.top, 3.8]} />
      {/* le toit de droite : un saxophoniste, son étui ouvert (interactif : `sax`) */}
      <Saxophonist at={[4.75, RIGHT.top + 0.02, -1.65]} ry={0.8} />
      <Clouds list={CLOUDS} />
      <Plume at={[8.7, BACK[1].top + 2.45, -5.5]} />
      <Flock center={[-6.2, 2.0]} radius={2.3} y={1.3} />
      <GlowPoints points={BEACONS} color={0xff4a40} size={0.5} level={beacon} />
      <OutdoorPrecip ground={rainGround} area={[-13, 13, -10, 12]} covered />
    </>
  )
}
