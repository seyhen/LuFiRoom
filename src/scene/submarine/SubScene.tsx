import { Static } from '../Static'
import { SubShell } from './SubShell'
import { DeepView, Porthole } from './DeepView'
import { Sonar } from './Sonar'
import { Gauge } from './Gauge'
import { ValveTank } from './ValveTank'
import { Telegraph } from './Telegraph'
import { Organ, ORGAN } from './Organ'
import { Table } from './BankerLamp'
import { Seating } from './Seating'
import { Conch } from './Conch'
import { Decor } from './Decor'
import { SubDress } from './SubDress'
import { Plankton } from './Plankton'
import { Surroundings } from './out/Surroundings'

/**
 * Le carré d'un sous-marin de légende, posé sur l'abîme : un hublot de laiton sur l'eau turquoise, une console de sonar qui
 * balaie, un manomètre, un tube de ballast à vanne rouge, un télégraphe de machines, un orgue de capitaine, une table ronde sous
 * la lampe de banquier avec son bocal de poissons rouges, une banquette de cuir, un scaphandre de cuivre.
 */
export function SubScene() {
  return (
    <>
    <Surroundings />
    <Static>
      <SubShell />
      <DeepView />
      <Porthole />
      <Sonar />
      <Gauge />
      <ValveTank />
      <Telegraph />
      <Organ position={[ORGAN.x + 0.2, 1.0, ORGAN.z]} />
      <Table />
      <Seating />
      <Conch />
      <Decor />
      <SubDress />
      <Plankton />
    </Static>
    </>
  )
}
