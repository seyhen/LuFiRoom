import { Window } from '../objects/Window'
import { Jukebox } from './Jukebox'
import { K, shopGlass } from './materials'
import { CafeShell } from './CafeShell'
import { Skyline } from './Skyline'
import { StreetLamp } from './StreetLamp'
import { Festoon } from './Festoon'
import { Counter } from './Counter'
import { Chalkboard } from './Chalkboard'
import { Clock } from './Clock'
import { BackShelf, Bookshelf } from './Bookshelf'
import { Hearth } from './Hearth'
import { LogBasket } from './LogBasket'
import { TartanRug } from './TartanRug'
import { Armchair } from './Armchair'
import { LibraryLamp } from './LibraryLamp'
import { Terrier } from './Terrier'
import { ReadingTable } from './ReadingTable'
import { Guests } from './Guests'
import { FigTree } from './Plants'
import { Umbrellas } from './Umbrellas'
import { DripCoat } from './DripCoat'
import { Sill } from './Sill'
import { Static } from '../Static'
import { SurroundStatic, Surroundings } from './Surroundings'
import { Motes } from '../Floaters'
import { CafeTrim } from './CafeTrim'
import { BrassFern, RoundKilim, TeaTrolley } from './CafeExtras'

/**
 * Un café-librairie de la vieille ville d'Édimbourg, un jour de pluie. Dehors, tout est froid : la ville grise, le réverbère,
 * la vitre embuée. Dedans, tout est chaud : le feu, la guirlande, la lampe de banquier, le tartan, les livres.
 */
export function CafeScene() {
  // Tout ce qui ne bouge pas est fusionné par matériau (<Static>) : le café compte des centaines de petites pièces.
  return (
    <>
    <Surroundings />
    <Static>
      <CafeShell />
      <CafeTrim />
      {/* dehors */}
      <Skyline />
      <StreetLamp />
      <Window frame={K.green} glass={shopGlass} transom />
      <Sill />
      {/* le mur du fond : comptoir, ardoise, guirlande, clients à la fenêtre */}
      <Festoon />
      <Chalkboard />
      <Clock />
      <Counter />
      <Jukebox position={[-0.45, 1.08, -2.55]} />
      <Guests />
      <FigTree />
      {/* le mur de gauche : bibliothèques et coin du feu */}
      <BackShelf />
      <Hearth />
      <LogBasket />
      <Bookshelf />
      <TartanRug />
      <Armchair />
      <LibraryLamp />
      <Terrier />
      {/* la salle et l'entrée */}
      <RoundKilim />
      <ReadingTable />
      <TeaTrolley />
      <BrassFern />
      <Umbrellas />
      <DripCoat />
      <Motes colors={[0xfff2d8, 0xffcf8a]} opacity={[0.3, 0.5]} n={22} />
      {/* la rue immobile : dans le même <Static> que la salle, ses fontes, pierres et peintures fusionnent avec celles du dedans */}
      <SurroundStatic />
    </Static>
    </>
  )
}
