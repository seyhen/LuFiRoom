import { Static } from '../Static'
import { Shamisen } from './Shamisen'
import { OnsenShell } from './OnsenShell'
import { Mountains } from './Mountains'
import { Pool } from './Pool'
import { Spout } from './Water'
import { Waterfall } from './Waterfall'
import { Furin, Maple, StoneLantern } from './Garden'
import { BathThings, TeaTray, TowelRack } from './Props'
import { Macaque } from './Macaque'
import { POOL } from './Pool'
import { MatchaTable } from './MatchaTable'
import { Shrubs } from './Shrubs'
import { Chochin, Fireflies, Noren } from './Signs'
import { OnsenDress } from './OnsenDress'
import { Surroundings } from './out/Surroundings'

/**
 * Un bain en plein air (rotenburo) au bord d'un ryokan, en automne : le bassin qui fume entre ses rochers, l'eau de la source
 * qui coule du bambou, la cascade, l'érable rouge, la lanterne de pierre, le furin sous l'avant-toit, et les montagnes
 * dans la brume au-dessus de la palissade.
 */
export function OnsenScene() {
  return (
    <>
    <Surroundings />
    <Static>
      <OnsenShell />
      <Mountains />
      <Maple />
      <Pool />
      <Spout />
      <Waterfall position={[-1.2, 0, -2.6]} />
      <StoneLantern />
      <Furin />
      <TeaTray />
      <Shamisen position={[-2.45, 0.42, 2.0]} />
      <MatchaTable />
      <BathThings />
      <TowelRack />
      {/* le baigneur : un macaque, et son petit près du bord */}
      <Macaque p={[POOL.cx - 0.55, POOL.y - 0.1, POOL.cz - 0.4]} />
      {/* le petit, un peu à l'écart de sa mère (ils se fondaient l'un dans l'autre) */}
      <Macaque p={[POOL.cx + 0.13, POOL.y - 0.07, POOL.cz - 0.65]} s={0.6} ry={0.5} />
      <Shrubs />
      <Noren />
      <Chochin />
      <Fireflies />
      <OnsenDress />
    </Static>
    </>
  )
}
