import { Static } from '../Static'
import { Motes } from '../Floaters'
import { AtelierShell } from './AtelierShell'
import { ParisView } from './ParisView'
import { DraftingTable, Stool } from './DraftingTable'
import { Desk, Turntable } from './Desk'
import { Kitchenette } from './Kitchenette'
import { Gallery, Rafters } from './Rafters'
import { PaintEasel } from './PaintEasel'
import { FloorNook } from './FloorNook'
import { SingingBowl } from './SingingBowl'
import { Bookcase, CanvasCorner, ReadingCorner, Rug } from './Corner'
import { BackWall } from './BackWall'
import { Baseboards, Pendant, PlanChest } from './Extras'
import { PropGlow } from './models'
import { Surroundings } from './out/Surroundings'

/**
 * Un atelier d'illustratrice sous les toits de Paris : la verrière d'acier sur les toits de zinc,
 * la table à dessin et sa lampe d'architecte, le bureau, le tourne-disque, la bouilloire, un fauteuil pour lire.
 */
export function AtelierScene() {
  return (
    <>
    <Surroundings />
    <PropGlow />
    <Static>
      <AtelierShell />
      <Baseboards />
      <PlanChest />
      <Pendant />
      <ParisView />
      <Bookcase />
      <DraftingTable />
      <Stool />
      <Turntable />
      <PaintEasel />
      <Desk />
      <Kitchenette />
      <Rug />
      <ReadingCorner />
      <CanvasCorner />
      <FloorNook />
      <SingingBowl position={[0.05, 0.02, 0.6]} />
      <Rafters />
      <Gallery />
      <BackWall />
      <Motes colors={[0xfff0d0, 0xffd28a]} opacity={[0.4, 0.55]} />
    </Static>
    </>
  )
}
