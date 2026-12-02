import { TAU } from '../../math'
import { Part, cyl, rbox } from '../parts'
import { Steam } from '../objects/Steam'
import { L } from './materials'
import { BackSide, TorusGeometry } from 'three'
import { gummy } from '../materials'
import { Vessel } from '../igloo/Vessel'
import { ClubChair } from './ClubChair'
import { RUG, RopeRug } from './RopeRug'
import { lathe } from './turned'

export { RUG }

const mugIn = L.mug.clone()
mugIn.side = BackSide
const coffee = gummy(0x5a3420, { roughness: 0.15, clearcoat: 0.9 })

// Le guéridon tourné : trois pieds galbés qui s'écartent sur une base ronde, un balustre à bagues, un plateau de laiton à lèvre relevée.
const FOOT = lathe([[0.03, 0], [0.06, 0.012], [0.07, 0.04], [0.045, 0.1], [0.03, 0.2], [0.02, 0.3]], 12)
const STEM = lathe([[0.06, 0], [0.075, 0.02], [0.05, 0.07], [0.034, 0.12], [0.04, 0.15], [0.056, 0.18], [0.034, 0.22], [0.03, 0.3], [0.05, 0.34], [0.07, 0.37], [0.06, 0.39]], 20)
const TRAY = lathe([[0.0, 0], [0.22, 0.004], [0.265, 0.016], [0.275, 0.03], [0.285, 0.05], [0.272, 0.052], [0.262, 0.032], [0.22, 0.02], [0.0, 0.018]], 40)
const LIP = new TorusGeometry(0.28, 0.008, 6, 40)
/**
 * Le coin lecture : un tapis rond de cordage cousu en spirale, un fauteuil club de cuir cognac capitonné tourné vers le poêle, une
 * couverture rayée jetée sur l'accoudoir, un guéridon tourné avec un livre, un mug et les lunettes du gardien.
 */
export function Reading() {
  return (
    <>
      <RopeRug />
      {/* le fauteuil, tourné vers la pièce (et le poêle, en diagonale) : on le voit de face, pas de dos */}
      <group position={[0.55, 0, 0.65]} rotation-y={0.55}>
        <ClubChair />
      </group>
      {/* le guéridon : un plateau de laiton à lèvre, un livre, un mug, des lunettes rondes */}
      <group position={[1.75, 0, 1.55]}>
        {[0, 1, 2].map((i) => {
          const a = (i / 3) * TAU + 0.5
          // le pied pose son bout large au sol à 0,13 du centre ; son haut rejoint le balustre (penché de 0,5 rad)
          return <Part key={i} geo={FOOT} m={L.oakDark} p={[Math.cos(a) * 0.13, 0.02, Math.sin(a) * 0.13]} rotation={[-Math.sin(a) * 0.5, 0, Math.cos(a) * 0.5]} scale={[1, 0.62, 1]} />
        })}
        <Part geo={STEM} m={L.oakDark} p={[0, 0.07, 0]} />
        <Part geo={TRAY} m={L.brassDull} p={[0, 0.455, 0]} />
        <Part geo={LIP} m={L.brass} p={[0, 0.505, 0]} rotation-x={Math.PI / 2} castShadow={false} />
        <Part geo={rbox(0.26, 0.05, 0.19, 0.015)} m={L.navy} p={[-0.06, 0.505, -0.02]} rotation-y={0.3} />
        <Part geo={rbox(0.23, 0.035, 0.16, 0.01)} m={L.paper} p={[-0.06, 0.517, -0.02]} rotation-y={0.3} castShadow={false} />
        {/* le mug, ouvert, son café et son anse */}
        <Vessel p={[0.12, 0.468, 0.07]} rt={0.04} rb={0.036} h={0.09} m={L.mug} inner={mugIn} t={0.005} />
        <Part geo={cyl(0.033, 0.033, 0.006, 14)} m={coffee} p={[0.12, 0.538, 0.07]} castShadow={false} />
        <Part m={L.mug} p={[0.16, 0.515, 0.07]} rotation-z={-Math.PI * 0.55} castShadow={false}>
          <torusGeometry args={[0.024, 0.007, 6, 12, Math.PI * 1.1]} />
        </Part>
        <Steam at={[0.12, 0.57, 0.07]} every={0.8} />
        {[-1, 1].map((s) => (
          <Part key={s} m={L.brassDull} p={[-0.08 + s * 0.045, 0.488, 0.15]} rotation-x={Math.PI / 2} castShadow={false}>
            <torusGeometry args={[0.025, 0.004, 6, 14]} />
          </Part>
        ))}
      </group>
    </>
  )
}
