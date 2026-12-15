import { TAU } from '../../math'
import { Part, SPH, cyl, rbox } from '../parts'
import { Cat } from '../objects/Cat'
import { T } from './materials'
import { Garment } from '../objects/Garment'
import { Leaf } from '../nature/Leaf'
import { Vessel } from '../igloo/Vessel'
import { useTrain } from './models'

/** Le tapis persan au milieu du compartiment, et sa frange. */
export function PersianRug() {
  return (
    <>
      <mesh material={T.persian} position={[0.15, 0.006, 0.25]} rotation-x={-Math.PI / 2} rotation-z={0.06} receiveShadow>
        <planeGeometry args={[2.3, 3.4]} />
      </mesh>
      {[-1, 1].map((s) =>
        Array.from({ length: 12 }, (_, i) => (
          <mesh key={`${s}${i}`} geometry={cyl(0.008, 0.008, 0.09, 4)} material={T.wool} position={[0.15 - 1.05 + i * 0.19 + s * 0.1, 0.008, 0.25 + s * 1.74]} rotation-x={Math.PI / 2} />
        )),
      )}
    </>
  )
}

// La partie d'échecs en cours : [colonne, rangée, blanc ?, grande pièce ?].
const PIECES: [number, number, boolean, boolean][] = [[1, 1, true, false], [3, 2, true, false], [4, 3, true, true], [6, 1, true, false], [0, 0, true, true], [5, 0, true, true], [2, 6, false, false], [4, 5, false, false], [5, 6, false, false], [3, 7, false, true], [7, 7, false, true], [1, 5, false, true]]

/** Le guéridon de la partie d'échecs, entre le fauteuil et le pouf : la partie en cours, un verre, des lunettes. */
export function ChessTable() {
  return (
    <group position={[1.75, 0, -0.35]} rotation-y={0.4}>
      <Part geo={cyl(0.4, 0.4, 0.04, 26)} m={T.mahogany} p={[0, 0.62, 0]} />
      <Part geo={cyl(0.405, 0.405, 0.015, 26)} m={T.brass} p={[0, 0.6, 0]} castShadow={false} />
      <Part geo={cyl(0.03, 0.05, 0.58, 10)} m={T.mahoganyDark} p={[0, 0.31, 0]} />
      {[0, 1, 2].map((i) => {
        const a = (i / 3) * TAU
        return <Part key={i} geo={rbox(0.25, 0.04, 0.05, 0.02)} m={T.mahoganyDark} p={[Math.cos(a) * 0.12, 0.03, Math.sin(a) * 0.12]} rotation-y={-a} />
      })}
      {/* l'échiquier et ses pièces, assez grands pour qu'on les reconnaisse */}
      {/* un cadre de bois et un plan à la texture d'échiquier (huit cases par huit : une rbox n'en montrait que quatre au centre) */}
      <Part geo={rbox(0.44, 0.025, 0.44, 0.01)} m={T.mahoganyDark} p={[0, 0.655, 0]} />
      <mesh material={T.board} position={[0, 0.6685, 0]} rotation-x={-Math.PI / 2} receiveShadow>
        <planeGeometry args={[0.4, 0.4]} />
      </mesh>
      {PIECES.map(([c, r, w, big], i) => {
        const m = w ? T.chessW : T.chessB
        return (
          <group key={i} position={[-0.175 + c * 0.05, 0.669, -0.175 + r * 0.05]}>
            <Part geo={cyl(0.019, 0.021, 0.008, 12)} m={m} p={[0, 0.004, 0]} castShadow={false} />
            {big ? (
              // une tour (créneaux) ou un roi (couronne et croix), alternés
              i % 2 ? (
                <>
                  <Part geo={cyl(0.014, 0.019, 0.06, 12)} m={m} p={[0, 0.038, 0]} castShadow={false} />
                  <Part geo={cyl(0.019, 0.019, 0.012, 12)} m={m} p={[0, 0.07, 0]} castShadow={false} />
                  {[0, 1, 2, 3].map((k) => <Part key={k} geo={rbox(0.008, 0.012, 0.008, 0.002)} m={m} p={[Math.cos((k * TAU) / 4) * 0.014, 0.082, Math.sin((k * TAU) / 4) * 0.014]} castShadow={false} />)}
                </>
              ) : (
                <>
                  <Part geo={cyl(0.012, 0.019, 0.06, 12)} m={m} p={[0, 0.038, 0]} castShadow={false} />
                  <Part geo={cyl(0.017, 0.017, 0.008, 12)} m={m} p={[0, 0.07, 0]} castShadow={false} />
                  <Part geo={SPH} m={m} scale={[0.014, 0.012, 0.014]} p={[0, 0.082, 0]} castShadow={false} />
                  <Part geo={rbox(0.006, 0.026, 0.006, 0.002)} m={m} p={[0, 0.105, 0]} castShadow={false} />
                  <Part geo={rbox(0.018, 0.006, 0.006, 0.002)} m={m} p={[0, 0.108, 0]} castShadow={false} />
                </>
              )
            ) : (
              // un pion : socle, tige qui s'évase vers le bas, collerette, tête ronde
              <>
                <Part geo={cyl(0.007, 0.015, 0.03, 12)} m={m} p={[0, 0.023, 0]} castShadow={false} />
                <Part geo={cyl(0.013, 0.013, 0.005, 12)} m={m} p={[0, 0.04, 0]} castShadow={false} />
                <Part geo={SPH} m={m} scale={0.012} p={[0, 0.05, 0]} castShadow={false} />
              </>
            )}
          </group>
        )
      })}
      {/* le verre de cognac et les lunettes, sur le bord du guéridon, hors de l'échiquier */}
      <Part geo={SPH} m={T.tea} scale={[0.035, 0.025, 0.035]} p={[0.3, 0.66, 0.2]} castShadow={false} />
      <Part geo={SPH} m={T.glass} scale={[0.045, 0.045, 0.045]} p={[0.3, 0.68, 0.2]} castShadow={false} />
      {[-1, 1].map((s) => (
        <Part key={s} m={T.gold} p={[-0.3 + s * 0.035, 0.646, 0.2]} rotation-x={Math.PI / 2} castShadow={false}>
          <torusGeometry args={[0.026, 0.005, 6, 14]} />
        </Part>
      ))}
    </group>
  )
}

/** Une malle-cabine debout, grande ouverte comme une penderie (trunk.py) : tiroirs, laiton, étiquettes ; les cintres et vêtements restent ici. */
export function SteamerTrunk() {
  const [geo, m] = useTrain('trunk', 'glossy')
  return (
    <group position={[-1.2, 0, 2.55]} rotation-y={0.7}>
      <Part geo={geo} m={m} />
      {/* trois vêtements sur leurs cintres, vus de profil, serrés sur la tringle */}
      {([[-0.43, T.mustard, 'shirt'], [-0.31, T.teal, 'dress'], [-0.19, T.cream, 'shirt']] as const).map(([x, mm, kind], i) => (
        <Garment key={i} kind={kind} p={[x, 1.09, 0.12]} r={[0, 0.5 + i * 0.25, 0]} s={0.82} m={mm} hanger={T.mahoganyDark} />
      ))}
    </group>
  )
}

/** Le chat roux du voyage, roulé en boule dans son panier d'osier sur le tapis. */
export function CatBasket() {
  const [basket, basketM] = useTrain('basket')
  return (
    <>
      <group position={[-0.45, 0, 0.2]}>
        <Part geo={basket} m={basketM} />
      </group>
      <Cat position={[-0.5, 0.12, 0.16]} rotation={0.5} coat={{ fur: T.ginger, light: T.gingerLight, dark: T.gingerDark }} />
    </>
  )
}

/** Un bouquet de lilas et de marguerites dans un vase de cristal, sur la commode ; et une pile de livres au pied des couchettes. */
export function Flowers() {
  const [hats, hatsM] = useTrain('hatboxes')
  return (
    <>
      <group position={[-2.6, 0.76, 2.05]}>
        {/* le vase de cristal est ouvert, l'eau monte aux deux tiers, les tiges y plongent */}
        <Vessel p={[0, 0, 0]} rt={0.06} rb={0.05} h={0.22} m={T.glass} inner={T.glassIn} t={0.005} />
        <Part geo={cyl(0.052, 0.049, 0.14, 16)} m={T.water} p={[0, 0.075, 0]} castShadow={false} />
        {Array.from({ length: 9 }, (_, i) => {
          const a = i * 2.3, r = 0.04 + (i % 3) * 0.035, lilac = i % 3 !== 0
          const tx = Math.cos(a) * r, tz = Math.sin(a) * r, ty = 0.44 + (i % 2) * 0.04
          return (
            <group key={i}>
              <Part geo={cyl(0.004, 0.004, 0.34, 4)} m={T.leaf} p={[tx * 0.5, 0.29, tz * 0.5]} rotation={[tz * 1.6, 0, -tx * 1.6]} castShadow={false} />
              {lilac ? (
                // une grappe de lilas : une pointe de petits fleurons serrés, plus larges en bas
                <group position={[tx, ty - 0.08, tz]} rotation={[tz * 1.2, 0, -tx * 1.2]}>
                  {Array.from({ length: 14 }, (_, k) => {
                    const h = k / 13, ang = k * 2.4, rr = 0.022 * (1 - h) + 0.004
                    return <Part key={k} geo={SPH} m={T.lilac} scale={0.011 * (1 - h * 0.35)} p={[Math.cos(ang) * rr, 0.02 + h * 0.13, Math.sin(ang) * rr]} castShadow={false} />
                  })}
                </group>
              ) : (
                // une marguerite : huit pétales à plat autour d'un cœur jaune
                <group position={[tx, ty - 0.02, tz]} rotation={[-0.5 + tz * 1.2, 0, -tx * 1.2]}>
                  {Array.from({ length: 8 }, (_, k) => (
                    <Part key={k} geo={SPH} m={T.daisy} scale={[0.02, 0.004, 0.009]} p={[Math.cos((k * TAU) / 8) * 0.022, 0, Math.sin((k * TAU) / 8) * 0.022]} rotation-y={-(k * TAU) / 8} castShadow={false} />
                  ))}
                  <Part geo={SPH} m={T.mustard} scale={[0.011, 0.007, 0.011]} p={[0, 0.003, 0]} castShadow={false} />
                </group>
              )}
              {i % 2 === 0 && (
                <group position={[0, 0.24, 0]} rotation-y={a}>
                  <Leaf kind="lance" r={[-0.7, 0, 0]} w={0.018} l={0.13} m={T.leafV} />
                </group>
              )}
            </group>
          )
        })}
      </group>
      {[[0.3, 0.05, T.teal], [0.27, 0.045, T.velvet], [0.24, 0.05, T.cream], [0.2, 0.04, T.mustard]].map(([w, h, m], i) => (
        <Part key={i} geo={rbox(w as number, h as number, 0.2, 0.012)} m={m as typeof T.teal} p={[-1.85, 0.025 + i * 0.048, -0.15]} rotation-y={i * 0.35} />
      ))}
      {/* les boîtes à chapeaux, dans l'angle du fond à droite, loin de la valise ouverte */}
      <group position={[2.55, 0, 2.5]}>
        <Part geo={hats} m={hatsM} />
      </group>
    </>
  )
}
