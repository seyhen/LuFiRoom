import { Part, SPH, WIN, cyl, rbox } from '../parts'
import { turn } from '../igloo/turned'
import { K } from './materials'

// Troisième passe sur l'intérieur du marché de nuit : le grand appui de la baie était nu (une planche brune sous le tram), l'auvent
// de la porte n'avait que des poupées. Ici des plantes en pot sur l'appui, des kakis qui sèchent sous l'auvent (hoshigaki), des
// pavés de brique (pas de lettrage : rien d'écrit). Tout reprend les matières de `K` déjà dans le `<Static>` de la scène : le marché
// dépasse déjà son budget de tracés, rien ne doit en ajouter.

// pots : un pot tourné évasé, un liseré en haut ; trois formes
const POT = turn([[0, 0], [0.07, 0], [0.09, 0.02], [0.115, 0.14], [0.125, 0.16], [0.12, 0.175], [0.105, 0.17]], 20)
const POT_LO = turn([[0, 0], [0.09, 0], [0.12, 0.03], [0.14, 0.1], [0.145, 0.115], [0.14, 0.125], [0.125, 0.12]], 20)
const SILL_Y = WIN.y0 - 0.11 + 0.04 + 0.005

/** Un cactus en pot : le corps cannelé, deux bras, une fleur rose au sommet, des épines pâles. */
function Cactus() {
  return (
    <>
      <Part geo={POT} m={K.glazeBlue} />
      <Part geo={cyl(0.1, 0.1, 0.012, 16)} m={K.wood} p={[0, 0.172, 0]} castShadow={false} />
      <Part geo={cyl(0.052, 0.058, 0.26, 12)} m={K.scallion} p={[0, 0.3, 0]} />
      <Part geo={SPH} m={K.scallion} scale={[0.052, 0.04, 0.052]} p={[0, 0.43, 0]} castShadow={false} />
      {[-1, 1].map((s) => (
        <group key={s} position={[s * 0.055, 0.28 + (s > 0 ? 0.03 : 0), 0]}>
          <Part geo={cyl(0.026, 0.026, 0.09, 8)} m={K.scallion} p={[s * 0.04, 0.0, 0]} rotation-z={Math.PI / 2} castShadow={false} />
          <Part geo={cyl(0.026, 0.028, 0.12, 8)} m={K.scallion} p={[s * 0.085, 0.06, 0]} castShadow={false} />
          <Part geo={SPH} m={K.scallion} scale={0.026} p={[s * 0.085, 0.12, 0]} castShadow={false} />
        </group>
      ))}
      <Part geo={SPH} m={K.red} scale={[0.026, 0.016, 0.026]} p={[0.0, 0.46, 0]} castShadow={false} />
      {[0, 1, 2, 3, 4, 5].map((i) => (
        <Part key={i} geo={cyl(0.0035, 0.0035, 0.2, 4)} m={K.cream} p={[Math.cos(i * 1.05) * 0.054, 0.3, Math.sin(i * 1.05) * 0.054]} castShadow={false} />
      ))}
    </>
  )
}

/** Un aloès en pot de terre brune : huit feuilles charnues qui s'ouvrent en rosette. */
function Aloe() {
  return (
    <>
      <Part geo={POT_LO} m={K.rust} />
      <Part geo={cyl(0.12, 0.12, 0.01, 16)} m={K.woodDark} p={[0, 0.126, 0]} castShadow={false} />
      {Array.from({ length: 9 }, (_, i) => {
        const a = i * 2.4, lean = 0.45 + (i % 3) * 0.2, len = 0.26 - (i % 3) * 0.03
        return (
          <group key={i} position={[0, 0.13, 0]} rotation={[0, a, 0]}>
            <group rotation-x={lean}>
              <Part geo={cyl(0.0, 0.034, len, 6)} m={K.scallion} p={[0, len / 2, 0]} scale={[1, 1, 0.5]} castShadow={false} />
            </group>
          </group>
        )
      })}
    </>
  )
}

/** Un petit jade : un tronc tordu et des coussins de feuilles rondes. */
function Jade() {
  return (
    <>
      <Part geo={POT} m={K.teal} />
      <Part geo={cyl(0.1, 0.1, 0.012, 16)} m={K.woodDark} p={[0, 0.172, 0]} castShadow={false} />
      <Part geo={cyl(0.014, 0.022, 0.2, 8)} m={K.woodDark} p={[0, 0.27, 0]} rotation-z={0.12} castShadow={false} />
      {([[0, 0.4, 0, 0.1], [-0.08, 0.34, 0.03, 0.07], [0.08, 0.35, -0.02, 0.07], [0.02, 0.3, 0.07, 0.06]] as const).map(([x, y, z, r], i) => (
        <Part key={i} geo={SPH} m={K.scallion} scale={[r, r * 0.7, r]} p={[x, y, z]} castShadow={i === 0} />
      ))}
    </>
  )
}

/** Un pot de grès blanc au liseré indigo, plein de baguettes de bois pâle et de rouge laqué. */
function Jar() {
  return (
    <>
      <Part geo={cyl(0.07, 0.062, 0.16, 16)} m={K.bowl} p={[0, 0.08, 0]} />
      <Part geo={cyl(0.072, 0.072, 0.02, 16)} m={K.indigo} p={[0, 0.14, 0]} castShadow={false} />
      <Part geo={cyl(0.066, 0.066, 0.01, 16)} m={K.woodDark} p={[0, 0.165, 0]} castShadow={false} />
      {Array.from({ length: 11 }, (_, i) => {
        const a = i * 1.9, d = 0.012 + (i % 4) * 0.012
        return <Part key={i} geo={cyl(0.005, 0.0035, 0.3, 4)} m={i % 3 ? K.woodPale : K.red} p={[Math.cos(a) * d, 0.15, Math.sin(a) * d]} rotation={[Math.sin(a) * 0.12, 0, -Math.cos(a) * 0.12]} castShadow={false} />
      })}
    </>
  )
}

function Towel() {
  return (
    <>
      <Part geo={rbox(0.26, 0.04, 0.17, 0.016)} m={K.cream} p={[0, 0.02, 0]} />
      <Part geo={rbox(0.26, 0.035, 0.17, 0.016)} m={K.indigo} p={[0.0, 0.056, 0]} rotation-y={0.12} castShadow={false} />
      <Part geo={rbox(0.24, 0.03, 0.16, 0.014)} m={K.cream} p={[0.01, 0.088, 0]} rotation-y={-0.08} castShadow={false} />
      <Part geo={rbox(0.02, 0.08, 0.17, 0.008)} m={K.red} p={[0.12, 0.052, 0.0]} rotation-y={0.12} castShadow={false} />
    </>
  )
}

/** Une boîte de thé cylindrique, rouge, à couvercle et liseré crème, et deux tasses empilées. */
function Tin() {
  return (
    <>
      <Part geo={cyl(0.07, 0.07, 0.17, 18)} m={K.red} p={[0, 0.085, 0]} />
      <Part geo={cyl(0.074, 0.074, 0.03, 18)} m={K.redDark} p={[0, 0.175, 0]} castShadow={false} />
      <Part geo={cyl(0.072, 0.072, 0.02, 18)} m={K.cream} p={[0, 0.09, 0]} castShadow={false} />
      <Part geo={SPH} m={K.brass} scale={0.014} p={[0, 0.198, 0]} castShadow={false} />
      <Part geo={cyl(0.04, 0.026, 0.05, 14)} m={K.bowl} p={[0.17, 0.025, 0.03]} />
      <Part geo={cyl(0.04, 0.026, 0.05, 14)} m={K.bowl} p={[0.17, 0.07, 0.03]} castShadow={false} />
    </>
  )
}

/**
 * L'appui de la baie, sous le tram : cinq choses vivantes et utiles sur la planche (un cactus fleuri, un bocal de baguettes, un aloès,
 * une serviette pliée, un jade, une boîte de thé et ses tasses), espacées de 0,15 au moins, la plus haute à 0,5 (elles n'ont rien
 * de la vue du boulevard).
 */
export function SillPlants() {
  const z = -2.88
  const cx = (WIN.x0 + WIN.x1) / 2
  const items: [number, JSX.Element, number][] = [
    [cx - 1.3, <Cactus key="c" />, 0.4],
    [cx - 0.8, <Jar key="j" />, 0.5],
    [cx - 0.25, <Aloe key="a" />, -0.4],
    [cx + 0.3, <Towel key="t" />, 0.15],
    [cx + 0.75, <Jade key="g" />, 0.0],
    [cx + 1.25, <Tin key="n" />, 0.2],
  ]
  return (
    <>
      {items.map(([x, el, ry]) => (
        <group key={x} position={[x, SILL_Y, z]} rotation-y={ry}>{el}</group>
      ))}
    </>
  )
}

/**
 * Des kakis qui sèchent (hoshigaki) sous l'auvent de l'izakaya, sur le mur de gauche : trois cordes de chanvre, chacune avec des
 * paires de fruits orange attachées par la queue, aux calices verts, plus ridés en bas.
 */
export function Persimmons() {
  const strings: [number, number][] = [[1.15, 0.0], [2.05, 0.4], [2.62, 0.8]]
  return (
    <>
      {strings.map(([z, ph]) => (
        <group key={z} position={[-2.5, 3.45, z]}>
          <Part geo={cyl(0.004, 0.004, 0.52, 4)} m={K.woodPale} p={[0, -0.26, 0]} castShadow={false} />
          {Array.from({ length: 4 }, (_, i) => {
            const y = -0.1 - i * 0.12, tw = ph + i * 0.9
            return (
              <group key={i} position={[0, y, 0]} rotation-y={tw}>
                {[-1, 1].map((s) => (
                  <group key={s} position={[0, -0.02, s * 0.052]}>
                    <Part geo={SPH} m={K.goldfish} scale={[0.046, 0.05 - i * 0.003, 0.046]} p={[0, -0.04, 0]} castShadow={false} />
                    <Part geo={SPH} m={K.scallion} scale={[0.03, 0.01, 0.03]} p={[0, 0.002, 0]} castShadow={false} />
                    <Part geo={cyl(0.003, 0.003, 0.03, 4)} m={K.woodDark} p={[0, 0.012, s * -0.026]} rotation-x={s * 0.9} castShadow={false} />
                  </group>
                ))}
              </group>
            )
          })}
        </group>
      ))}
    </>
  )
}
