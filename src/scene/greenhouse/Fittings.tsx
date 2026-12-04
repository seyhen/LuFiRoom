import { Part, SPH, SPH_LO, cyl, orient, rbox, type V3 } from '../parts'
import { BufferGeometry, ExtrudeGeometry, Float32BufferAttribute, Shape } from 'three'
import { G } from './materials'

const HALF_PI = Math.PI / 2
const IN = -3.0

/** Un manchon de fonte : une bride (deux disques de laiton) autour d'un tuyau, `axis` : le sens du tuyau. */
function Flange({ at, axis, r = 0.04 }: { at: V3; axis: 'x' | 'z'; r?: number }) {
  const rot: V3 = axis === 'x' ? [0, 0, HALF_PI] : [HALF_PI, 0, 0]
  return (
    <group position={at}>
      <Part geo={cyl(r + 0.022, r + 0.022, 0.03, 14)} m={G.brass} rotation={rot} castShadow={false} />
      <Part geo={cyl(r + 0.012, r + 0.012, 0.07, 14)} m={G.ironDark} rotation={rot} castShadow={false} />
    </group>
  )
}

/**
 * Les tuyaux du chauffage à eau chaude, en fonte, le long du soubassement : deux tubes superposés au pied du mur du fond, deux au pied
 * du mur de gauche, serrés dans des colliers de laiton scellés à la brique, leurs brides, une vanne à volant et son manomètre.
 * Ils donnent à la serre son côté « orangerie chauffée » et un relief à la brique nue.
 */
export function HeatPipes() {
  const ys = [0.15, 0.27]
  return (
    <group>
      {/* le mur du fond : x de -2,85 à 3,0 */}
      {ys.map((y) => <Part key={y} geo={cyl(0.04, 0.04, 5.85, 12)} m={G.ironDark} p={[0.075, y, IN + 0.06]} rotation-z={HALF_PI} castShadow={false} />)}
      {[-1.9, -0.2, 1.3, 2.75].map((x) => (
        <group key={x}>
          <Part geo={rbox(0.05, 0.22, 0.04, 0.012)} m={G.iron} p={[x, 0.21, IN + 0.02]} castShadow={false} />
          {ys.map((y) => <Part key={y} geo={cyl(0.052, 0.052, 0.04, 14)} m={G.brass} p={[x, y, IN + 0.06]} rotation-z={HALF_PI} castShadow={false} />)}
        </group>
      ))}
      {ys.flatMap((y) => [-1.1, 2.0].map((x) => <Flange key={`${x}${y}`} at={[x, y, IN + 0.06]} axis="x" />))}
      {/* la vanne : une tige verticale sur le tube du haut, un volant de laiton à quatre branches */}
      <group position={[0.5, 0.27, IN + 0.06]}>
        <Part geo={rbox(0.1, 0.07, 0.1, 0.02)} m={G.ironDark} p={[0, 0.055, 0]} castShadow={false} />
        <Part geo={cyl(0.012, 0.012, 0.16, 8)} m={G.brass} p={[0, 0.16, 0]} castShadow={false} />
        <Part m={G.brass} p={[0, 0.25, 0]} rotation-x={HALF_PI} castShadow={false}>
          <torusGeometry args={[0.055, 0.009, 6, 18]} />
        </Part>
        <Part geo={cyl(0.005, 0.005, 0.11, 6)} m={G.brass} p={[0, 0.25, 0]} rotation-z={HALF_PI} castShadow={false} />
        <Part geo={cyl(0.005, 0.005, 0.11, 6)} m={G.brass} p={[0, 0.25, 0]} rotation-x={HALF_PI} castShadow={false} />
      </group>
      {/* le manomètre, sur un tuyau montant au bout du mur du fond */}
      <group position={[2.9, 0, IN + 0.06]}>
        <Part geo={cyl(0.028, 0.028, 0.62, 10)} m={G.ironDark} p={[0, 0.42, 0]} castShadow={false} />
        <Part geo={cyl(0.07, 0.07, 0.04, 22)} m={G.brass} p={[0, 0.72, 0.05]} rotation-x={HALF_PI} castShadow={false} />
        <Part geo={cyl(0.056, 0.056, 0.01, 22)} m={G.paper} p={[0, 0.72, 0.075]} rotation-x={HALF_PI} castShadow={false} />
        <Part geo={rbox(0.008, 0.045, 0.006, 0.002)} m={G.ironDark} p={[0.012, 0.74, 0.083]} rotation-z={-0.7} castShadow={false} />
        <Part geo={SPH_LO} m={G.ironDark} scale={0.007} p={[0, 0.72, 0.084]} castShadow={false} />
      </group>
      {/* le mur de gauche : z de -2,85 à 2,9 */}
      {ys.map((y) => <Part key={y} geo={cyl(0.04, 0.04, 5.8, 12)} m={G.ironDark} p={[IN + 0.06, y, 0.025]} rotation-x={HALF_PI} castShadow={false} />)}
      {[-2.2, -0.5, 1.2, 2.55].map((z) => (
        <group key={z}>
          <Part geo={rbox(0.04, 0.22, 0.05, 0.012)} m={G.iron} p={[IN + 0.02, 0.21, z]} castShadow={false} />
          {ys.map((y) => <Part key={y} geo={cyl(0.052, 0.052, 0.04, 14)} m={G.brass} p={[IN + 0.06, y, z]} rotation-x={HALF_PI} castShadow={false} />)}
        </group>
      ))}
      {ys.flatMap((y) => [-1.4, 0.5].map((z) => <Flange key={`${z}${y}`} at={[IN + 0.06, y, z]} axis="z" />))}
    </group>
  )
}

/**
 * Deux lanterneaux au sommet du mur du fond, dans les travées entre les suspensions : un châssis de fonte (cadre, croisillon,
 * charnière haute), sa crémaillère de laiton qui descend jusqu'au tube de commande et sa chaîne de tirage, enroulée sur un taquet
 * de laiton à hauteur de main.
 */
function Vent({ x }: { x: number }) {
  return (
    <group position={[x, 0, IN + 0.01]}>
      {/* le châssis : quatre côtés, un croisillon vertical */}
      <Part geo={rbox(0.9, 0.05, 0.05, 0.015)} m={G.iron} p={[0, 3.52, 0]} castShadow={false} />
      <Part geo={rbox(0.9, 0.05, 0.05, 0.015)} m={G.iron} p={[0, 4.06, 0]} castShadow={false} />
      {[-0.45, 0.45].map((dx) => <Part key={dx} geo={rbox(0.05, 0.59, 0.05, 0.015)} m={G.iron} p={[dx, 3.79, 0]} castShadow={false} />)}
      <Part geo={rbox(0.03, 0.54, 0.04, 0.01)} m={G.iron} p={[0, 3.79, 0]} castShadow={false} />
      {/* les deux charnières hautes et la poignée de manœuvre */}
      {[-0.3, 0.3].map((dx) => <Part key={dx} geo={cyl(0.02, 0.02, 0.1, 8)} m={G.brass} p={[dx, 4.08, 0.0]} rotation-z={HALF_PI} castShadow={false} />)}
      <Part geo={rbox(0.12, 0.03, 0.03, 0.01)} m={G.brass} p={[0, 3.56, 0.05]} castShadow={false} />
      {/* la crémaillère : une barre dentée qui descend de la traverse basse le long d'un montant, son pignon */}
      <Part geo={rbox(0.025, 0.7, 0.02, 0.006)} m={G.brass} p={[0.55, 3.2, 0.045]} castShadow={false} />
      {Array.from({ length: 10 }, (_, i) => <Part key={i} geo={rbox(0.04, 0.012, 0.016, 0.004)} m={G.brass} p={[0.55, 2.92 + i * 0.065, 0.058]} castShadow={false} />)}
      <Part geo={cyl(0.045, 0.045, 0.03, 14)} m={G.brass} p={[0.55, 2.8, 0.06]} rotation-x={HALF_PI} castShadow={false} />
      <Part geo={cyl(0.015, 0.015, 0.03, 8)} m={G.ironDark} p={[0.55, 2.8, 0.085]} rotation-x={HALF_PI} castShadow={false} />
      {/* le tube de commande vers le bas, et la chaîne qui pend du pignon à un taquet à hauteur de main */}
      <Part geo={cyl(0.01, 0.01, 1.0, 8)} m={G.ironDark} p={[0.55, 2.3, 0.04]} castShadow={false} />
      {Array.from({ length: 14 }, (_, i) => <Part key={i} geo={SPH_LO} m={G.steel} scale={[0.008, 0.014, 0.008]} p={[0.53 + Math.sin(i * 0.5) * 0.004, 2.7 - i * 0.045, 0.085]} castShadow={false} />)}
      <Part geo={rbox(0.1, 0.025, 0.04, 0.01)} m={G.brass} p={[0.53, 2.04, 0.06]} castShadow={false} />
    </group>
  )
}
export function Vents() {
  return (
    <group>
      <Vent x={-0.6} />
      <Vent x={1.2} />
    </group>
  )
}

/**
 * Ce qu'on accroche aux montants du mur de gauche : un grand chapeau de paille (calotte, bord vu de profil, ruban rouille) et, au
 * montant suivant, le tablier de toile du jardinier (poche cousue, cordons). Et, au mur du fond, un hygromètre rond de laiton.
 */
export function Hooks() {
  return (
    <group>
      {/* le chapeau : un clou de laiton dans le montant, le bord en disque debout, la calotte, le ruban */}
      <group position={[IN + 0.05, 1.6, -1.967]}>
        <Part geo={cyl(0.01, 0.01, 0.09, 8)} m={G.brass} p={[0.03, 0, 0]} rotation-z={HALF_PI} castShadow={false} />
        <group position={[0.06, -0.12, 0]}>
          <Part geo={cyl(0.22, 0.22, 0.014, 28)} m={G.wicker} rotation-z={HALF_PI} scale={[1, 1, 1]} />
          <Part geo={SPH} m={G.wicker} scale={[0.1, 0.11, 0.11]} p={[0.07, 0, 0]} />
          <Part m={G.terracotta} p={[0.04, 0, 0]} rotation-y={HALF_PI} castShadow={false}>
            <torusGeometry args={[0.108, 0.013, 6, 24]} />
          </Part>
        </group>
      </group>
      {/* le tablier : la bavette, la poche, le cordon de cou, les deux liens qui pendent */}
      <group position={[IN + 0.05, 1.45, -0.933]}>
        <Part geo={cyl(0.01, 0.01, 0.09, 8)} m={G.brass} p={[0.03, 0, 0]} rotation-z={HALF_PI} castShadow={false} />
        <Part geo={rbox(0.022, 0.5, 0.4, 0.012)} m={G.cushion2} p={[0.08, -0.4, 0]} />
        <Part geo={rbox(0.022, 0.22, 0.24, 0.01)} m={G.cushion2} p={[0.08, -0.04, 0]} castShadow={false} />
        <Part geo={rbox(0.014, 0.17, 0.26, 0.008)} m={G.cream} p={[0.1, -0.5, 0]} castShadow={false} />
        <Part geo={rbox(0.012, 0.012, 0.4, 0.004)} m={G.cream} p={[0.095, -0.17, 0]} castShadow={false} />
        {[-0.07, 0.07].map((z) => <Part key={z} geo={rbox(0.008, 0.015, 0.06, 0.003)} m={G.ironDark} p={[0.112, -0.43, z]} castShadow={false} />)}
        <Part m={G.cushion2} p={[0.07, 0.1, 0]} rotation-y={HALF_PI} castShadow={false}>
          <torusGeometry args={[0.07, 0.007, 6, 14, Math.PI]} />
        </Part>
        {[-1, 1].map((s) => <Part key={s} geo={rbox(0.01, 0.2, 0.026, 0.004)} m={G.cushion2} p={[0.09, -0.74, s * 0.16]} rotation-x={-s * 0.1} castShadow={false} />)}
      </group>
      {/* l'hygromètre, sur le montant du fond : boîtier de laiton, cadran blanc, aiguille, graduation */}
      <group position={[1.133, 1.55, IN + 0.06]}>
        <Part geo={cyl(0.085, 0.085, 0.04, 26)} m={G.brass} rotation-x={HALF_PI} />
        <Part geo={cyl(0.07, 0.07, 0.01, 26)} m={G.paper} p={[0, 0, 0.022]} rotation-x={HALF_PI} castShadow={false} />
        {Array.from({ length: 7 }, (_, i) => {
          const a = -2.4 + i * 0.8
          return <Part key={i} geo={rbox(0.006, 0.014, 0.004, 0.002)} m={G.ironDark} p={[Math.sin(a) * 0.056, Math.cos(a) * 0.056, 0.029]} rotation-z={-a} castShadow={false} />
        })}
        <Part geo={rbox(0.007, 0.052, 0.005, 0.002)} m={G.ironDark} p={[-0.012, 0.018, 0.031]} rotation-z={0.5} castShadow={false} />
        <Part geo={SPH_LO} m={G.brass} scale={0.01} p={[0, 0, 0.034]} castShadow={false} />
      </group>
    </group>
  )
}

// une botte de caoutchouc : la silhouette de profil (la pointe vers +x), extrudée sur 9 cm, bords biseautés ; la semelle claire dessous
const BOOT = (() => {
  const s = new Shape()
  s.moveTo(-0.115, 0.02)
  s.lineTo(0.15, 0.02)
  s.quadraticCurveTo(0.215, 0.025, 0.205, 0.075)
  s.quadraticCurveTo(0.19, 0.12, 0.09, 0.13)
  s.quadraticCurveTo(0.03, 0.14, 0.025, 0.2)
  s.lineTo(0.03, 0.4)
  s.quadraticCurveTo(0.03, 0.43, 0.0, 0.43)
  s.lineTo(-0.1, 0.43)
  s.quadraticCurveTo(-0.13, 0.43, -0.13, 0.4)
  s.lineTo(-0.12, 0.2)
  s.quadraticCurveTo(-0.15, 0.1, -0.135, 0.05)
  s.quadraticCurveTo(-0.13, 0.02, -0.115, 0.02)
  const g = new ExtrudeGeometry(s, { depth: 0.07, bevelEnabled: true, bevelThickness: 0.014, bevelSize: 0.014, bevelSegments: 2, curveSegments: 8 })
  g.translate(0, 0, -0.035)
  return g
})()
const SOLE = (() => {
  const g = new ExtrudeGeometry(
    (() => {
      const s = new Shape()
      s.moveTo(-0.125, 0)
      s.lineTo(0.17, 0)
      s.quadraticCurveTo(0.225, 0.0, 0.222, 0.03)
      s.lineTo(-0.14, 0.03)
      s.quadraticCurveTo(-0.14, 0.0, -0.125, 0)
      return s
    })(),
    { depth: 0.08, bevelEnabled: true, bevelThickness: 0.008, bevelSize: 0.008, bevelSegments: 1, curveSegments: 6 },
  )
  g.translate(0, 0, -0.04)
  return g
})()

/** Une botte de caoutchouc rouille : la tige, le pied, la semelle claire, le revers jaune du haut (`position` : le dessous de la semelle). */
function Boot() {
  return (
    <group>
      <Part geo={BOOT} m={G.cushion2} />
      <Part geo={SOLE} m={G.cream} castShadow={false} />
      <Part geo={cyl(0.07, 0.07, 0.05, 16)} m={G.lemon} p={[-0.035, 0.405, 0]} scale={[1, 1, 0.62]} castShadow={false} />
      <Part geo={rbox(0.12, 0.006, 0.05, 0.003)} m={G.cream} p={[0.05, 0.095, 0.0]} rotation-z={-0.18} castShadow={false} />
    </group>
  )
}

/**
 * Le coin des bottes, à l'angle ouvert de devant : un bac à chaussures de bois à lattes qui retient la terre, deux bottes de
 * caoutchouc rouille à revers jaune, côte à côte, une brosse à ongles de jardinier.
 */
export function BootTray({ position, ry = 0 }: { position: V3; ry?: number }) {
  return (
    <group position={position} rotation-y={ry}>
      <Part geo={rbox(0.74, 0.04, 0.34, 0.012)} m={G.woodDark} p={[0, 0.02, 0]} />
      {[-1, 1].map((s) => <Part key={`a${s}`} geo={rbox(0.74, 0.05, 0.03, 0.01)} m={G.wood} p={[0, 0.065, s * 0.155]} castShadow={false} />)}
      {[-1, 1].map((s) => <Part key={`b${s}`} geo={rbox(0.03, 0.05, 0.34, 0.01)} m={G.wood} p={[s * 0.355, 0.065, 0]} castShadow={false} />)}
      {[-0.22, -0.07, 0.08, 0.23].map((x) => <Part key={x} geo={rbox(0.05, 0.012, 0.28, 0.004)} m={G.wood} p={[x, 0.046, 0]} castShadow={false} />)}
      <group position={[-0.08, 0.04, -0.075]} rotation-y={0.16}><Boot /></group>
      <group position={[-0.04, 0.04, 0.085]} rotation-y={-0.12}><Boot /></group>
      {/* la terre séchée tombée des semelles */}
      <Part geo={SPH} m={G.soil} scale={[0.05, 0.004, 0.03]} p={[0.2, 0.048, 0.03]} castShadow={false} />
      <Part geo={SPH} m={G.soil} scale={[0.03, 0.004, 0.025]} p={[0.28, 0.048, -0.06]} castShadow={false} />
    </group>
  )
}

/**
 * Le robinet du mur du fond et son tuyau d'arrosage enroulé : une applique de fonte scellée dans la brique, un col de cygne de
 * laiton à volant, le tuyau vert en cinq spires sur son enrouleur de bois, la lance en laiton pendue au crochet.
 */
export function HoseTap({ position }: { position: V3 }) {
  return (
    <group position={position}>
      {/* le robinet : la platine, le fût, le bec qui se courbe vers le bas, le volant */}
      <Part geo={cyl(0.05, 0.055, 0.025, 16)} m={G.ironDark} p={[0, 0, 0.012]} rotation-x={HALF_PI} castShadow={false} />
      <Part geo={cyl(0.02, 0.02, 0.12, 10)} m={G.brass} p={[0, 0, 0.08]} rotation-x={HALF_PI} castShadow={false} />
      <Part geo={cyl(0.02, 0.016, 0.07, 10)} m={G.brass} p={[0, -0.035, 0.14]} castShadow={false} />
      <Part geo={cyl(0.012, 0.012, 0.06, 8)} m={G.brass} p={[0, 0.045, 0.07]} castShadow={false} />
      <Part geo={rbox(0.12, 0.016, 0.016, 0.006)} m={G.ironDark} p={[0, 0.082, 0.07]} castShadow={false} />
      {/* l'enrouleur : une planche, deux flasques, un tambour, le tuyau en spires, la lance accrochée au bord */}
      <group position={[0.3, 0, 0.02]}>
        <Part geo={rbox(0.4, 0.4, 0.025, 0.01)} m={G.woodDark} castShadow={false} />
        {[0, 1, 2, 3, 4].map((i) => (
          <Part key={i} m={G.frog} p={[0, 0, 0.04 + i * 0.03]} castShadow={false}>
            <torusGeometry args={[0.12 + (i % 2) * 0.004, 0.015, 8, 26]} />
          </Part>
        ))}
        <Part geo={cyl(0.05, 0.05, 0.19, 14)} m={G.wood} p={[0, 0, 0.11]} rotation-x={HALF_PI} castShadow={false} />
        <Part geo={cyl(0.16, 0.16, 0.014, 22)} m={G.iron} p={[0, 0, 0.032]} rotation-x={HALF_PI} castShadow={false} />
        <Part geo={cyl(0.16, 0.16, 0.014, 22)} m={G.iron} p={[0, 0, 0.2]} rotation-x={HALF_PI} castShadow={false} />
        <Part geo={cyl(0.012, 0.012, 0.2, 8)} m={G.horn} p={[0.17, -0.06, 0.05]} rotation-z={0.15} castShadow={false} />
        <Part geo={cyl(0.026, 0.016, 0.06, 10)} m={G.horn} p={[0.19, -0.19, 0.05]} rotation-z={0.15} castShadow={false} />
        <Part geo={rbox(0.014, 0.05, 0.016, 0.005)} m={G.brass} p={[0.17, -0.03, 0.075]} castShadow={false} />
      </group>
      {/* un bout de tuyau qui pend du bec */}
      <Part geo={cyl(0.015, 0.015, 0.14, 8)} m={G.frog} p={[0, -0.14, 0.14]} castShadow={false} />
    </group>
  )
}

/**
 * Des lianes (lierre de serre) qui pendent de la sablière et courent le long de la vitre : cinq rideaux de tiges, de feuilles en
 * cœur, aux travées que les suspensions laissent libres, sur les deux parois. Elles remplissent le haut du verre, resté nu.
 */
export function Curtains() {
  const back: [number, number, number][] = [[0.0, 0.04, 1.5], [0.13, 0.05, 1.95], [-0.12, 0.05, 1.15]]
  const left: [number, number, number][] = [[0.04, 0.0, 1.5], [0.05, 0.13, 1.95], [0.05, -0.12, 1.15]]
  return (
    <group>
      <Drape p={[-2.55, 4.0, IN + 0.1]} strands={back} m={G.leaf} m2={G.leafLight} size={0.16} seed={1} />
      <Drape p={[2.75, 4.0, IN + 0.1]} strands={back} m={G.leafDark} m2={G.leaf} size={0.16} seed={2} />
      <Drape p={[IN + 0.1, 4.0, -2.2]} strands={left} m={G.leafDark} m2={G.leafLight} size={0.16} seed={3} />
      <Drape p={[IN + 0.1, 4.0, 0.0]} strands={left} m={G.leaf} m2={G.leafLight} size={0.16} seed={4} />
      <Drape p={[IN + 0.1, 4.0, 1.7]} strands={left} m={G.leaf} m2={G.leafDark} size={0.16} seed={5} />
    </group>
  )
}

/**
 * Un store de toile écrue à demi baissé sous la sablière (l'ombrage d'été resté en place) : le tube enrouleur et ses deux
 * flasques de fonte, la toile qui pend, la barre de lestage en bois, le cordon de tirage et son gland.
 */
function Blind({ at, len, along }: { at: V3; len: number; along: 'x' | 'z' }) {
  const ax = along === 'x'
  const rot: V3 = ax ? [0, 0, HALF_PI] : [HALF_PI, 0, 0]
  const off = (d: number, y = 0): V3 => (ax ? [0, y, d] : [d, y, 0])
  const dim = (l: number, h: number, t: number): [number, number, number] => (ax ? [l, h, t] : [t, h, l])
  return (
    <group position={at}>
      <Part geo={cyl(0.04, 0.04, len, 14)} m={G.cream} rotation={rot} castShadow={false} />
      {[-1, 1].map((sg) => <Part key={sg} geo={cyl(0.052, 0.052, 0.03, 14)} m={G.ironDark} p={ax ? [sg * (len / 2 + 0.01), 0, 0] : [0, 0, sg * (len / 2 + 0.01)]} rotation={rot} castShadow={false} />)}
      <Part geo={rbox(...dim(len - 0.04, 0.3, 0.012), 0.004)} m={G.cushion} p={off(0.04, -0.17)} castShadow={false} />
      <Part geo={rbox(...dim(len - 0.04, 0.04, 0.03), 0.012)} m={G.woodDark} p={off(0.04, -0.33)} castShadow={false} />
      <Part geo={cyl(0.004, 0.004, 0.34, 5)} m={G.cream} p={ax ? [len / 2 - 0.18, -0.3, 0.075] : [0.075, -0.3, len / 2 - 0.18]} castShadow={false} />
      <Part geo={SPH_LO} m={G.terracotta} scale={[0.02, 0.03, 0.02]} p={ax ? [len / 2 - 0.18, -0.48, 0.075] : [0.075, -0.48, len / 2 - 0.18]} castShadow={false} />
    </group>
  )
}
export function Blinds() {
  return (
    <group>
      <Blind at={[-2.0, 3.98, IN + 0.1]} len={1.6} along="x" />
      <Blind at={[IN + 0.1, 3.98, -1.2]} len={1.5} along="z" />
    </group>
  )
}

/** Une brique d'aération en fonte dans le soubassement : un cadre, quatre lames inclinées dans l'ouverture sombre. */
function AirBrick({ at, along }: { at: V3; along: 'x' | 'z' }) {
  const ax = along === 'x'
  return (
    <group position={at} rotation-y={ax ? 0 : HALF_PI}>
      <Part geo={rbox(0.3, 0.2, 0.03, 0.012)} m={G.ironDark} castShadow={false} />
      <Part geo={rbox(0.24, 0.14, 0.012, 0.006)} m={G.iron} p={[0, 0, 0.018]} castShadow={false} />
      {[-0.045, -0.015, 0.015, 0.045].map((y) => <Part key={y} geo={rbox(0.23, 0.016, 0.02, 0.005)} m={G.ironDark} p={[0, y, 0.026]} rotation-x={-0.5} castShadow={false} />)}
    </group>
  )
}
export function AirBricks() {
  return (
    <group>
      {[0.75, 2.45].map((x) => <AirBrick key={x} at={[x, 0.6, IN + 0.016]} along="x" />)}
      {[-1.3, 2.0].map((z) => <AirBrick key={z} at={[IN + 0.016, 0.6, z]} along="z" />)}
    </group>
  )
}

/** Une caisse de citrons cueillis, devant le citronnier : cadre de lattes, trois étages de fruits, une feuille et un brin de ficelle. */
export function LemonCrate({ position, ry = 0 }: { position: V3; ry?: number }) {
  return (
    <group position={position} rotation-y={ry}>
      <Part geo={rbox(0.52, 0.03, 0.34, 0.01)} m={G.woodDark} p={[0, 0.015, 0]} castShadow={false} />
      {[0.07, 0.15, 0.23].map((y, i) => (
        <group key={y}>
          {[-1, 1].map((sg) => <Part key={`a${sg}`} geo={rbox(0.52, 0.065, 0.02, 0.006)} m={i % 2 ? G.wood : G.woodDark} p={[0, y, sg * 0.16]} castShadow={i === 0} />)}
          {[-1, 1].map((sg) => <Part key={`b${sg}`} geo={rbox(0.02, 0.065, 0.34, 0.006)} m={i % 2 ? G.wood : G.woodDark} p={[sg * 0.25, y, 0]} castShadow={false} />)}
        </group>
      ))}
      <Part geo={rbox(0.5, 0.012, 0.3, 0.004)} m={G.soil} p={[0, 0.12, 0]} castShadow={false} />
      {Array.from({ length: 10 }, (_, i) => {
        const x = -0.18 + (i % 5) * 0.09, z = -0.07 + Math.floor(i / 5) * 0.12 + (i % 2) * 0.02
        return <Part key={i} geo={SPH_LO} m={G.lemon} scale={[0.052, 0.04, 0.04]} p={[x, 0.2 + (i % 3) * 0.01, z]} rotation-y={i * 0.7} castShadow={false} />
      })}
      <Part geo={SPH_LO} m={G.lemon} scale={[0.05, 0.04, 0.04]} p={[0.0, 0.26, 0.0]} rotation-y={0.5} castShadow={false} />
      <Part geo={SPH_LO} m={G.lemon} scale={[0.05, 0.04, 0.04]} p={[0.07, 0.25, 0.03]} rotation-y={1.5} castShadow={false} />
      <Part geo={rbox(0.1, 0.012, 0.05, 0.004)} m={G.leafLight} p={[-0.1, 0.275, 0.05]} rotation={[0.1, 0.4, 0.3]} castShadow={false} />
      <Part geo={rbox(0.07, 0.07, 0.006, 0.002)} m={G.label} p={[0, 0.1, 0.172]} castShadow={false} />
    </group>
  )
}

/**
 * Une échelle de bois appuyée contre le mur du fond, entre la paillasse et le robinet : deux montants inclinés, six barreaux, les
 * sabots de caoutchouc, un pot de peinture verte coincé sur un barreau.
 */
export function Ladder({ position }: { position: V3 }) {
  const lean = 0.2 // l'inclinaison vers le mur
  return (
    <group position={position}>
      <group rotation-x={-lean}>
        {[-0.2, 0.2].map((x) => (
          <group key={x}>
            <Part geo={rbox(0.045, 1.7, 0.03, 0.01)} m={G.wood} p={[x, 0.85, 0]} />
            <Part geo={rbox(0.05, 0.03, 0.04, 0.01)} m={G.ironDark} p={[x, 0.015, 0]} castShadow={false} />
          </group>
        ))}
        {[0.25, 0.55, 0.85, 1.15, 1.45].map((y) => <Part key={y} geo={cyl(0.012, 0.012, 0.4, 8)} m={G.woodDark} p={[0, y, 0]} rotation-z={HALF_PI} castShadow={false} />)}
        <group position={[0.0, 1.15, 0.06]}>
          <Part geo={cyl(0.07, 0.07, 0.11, 16)} m={G.steel} p={[0, 0.06, 0]} castShadow={false} />
          <Part geo={cyl(0.062, 0.062, 0.01, 16)} m={G.frog} p={[0, 0.116, 0]} castShadow={false} />
          <Part m={G.ironDark} p={[0, 0.12, 0]} rotation-x={0.2} castShadow={false}>
            <torusGeometry args={[0.07, 0.004, 5, 16, Math.PI]} />
          </Part>
        </group>
      </group>
    </group>
  )
}

// Une feuille de lierre à bas coût : deux versants pliés sur la nervure, une pointe arquée, 16 triangles (la feuille du partage en
// compte 384, ce qui fait 170 000 triangles pour cinq rideaux de lianes). Elle part de l'origine le long de +z, longueur 1, demi-largeur 1.
const LOW_LEAF = (() => {
  const rows: [number, number, number][] = [[0, 0.05, 0], [0.3, 1, 0.1], [0.72, 0.62, 0.04], [1, 0, -0.06]] // [u, demi-largeur, creux de la pliure]
  const pos: number[] = [], uv: number[] = [], idx: number[] = []
  rows.forEach(([u, w], i) => {
    const arch = -0.12 * u * u
    pos.push(0, arch + 0.03, u, -w, arch - rows[i][2] * 0.5, u, w, arch - rows[i][2] * 0.5, u)
    uv.push(0.5, u, 0, u, 1, u)
  })
  for (let i = 0; i < rows.length - 1; i++) {
    const a = i * 3, b = (i + 1) * 3
    // dessus : versant gauche (m, l) puis droit (m, r) ; dessous : le même, retourné
    idx.push(a, a + 1, b + 1, a, b + 1, b, a, b, b + 2, a, b + 2, a + 2)
    idx.push(a, b + 1, a + 1, a, b, b + 1, a, b + 2, b, a, a + 2, b + 2)
  }
  const g = new BufferGeometry()
  g.setAttribute('position', new Float32BufferAttribute(pos, 3))
  g.setAttribute('uv', new Float32BufferAttribute(uv, 2))
  g.setIndex(idx)
  g.computeVertexNormals()
  return g
})()

/**
 * Un rideau de liane qui pend d'un point de la sablière : `strands` = [dx, dz, longueur] ; chaque tige ondule en tombant, ses feuilles
 * alternent de part et d'autre, plus petites vers le bout. Même esprit que `Vines`, mais des feuilles à 16 triangles.
 */
function Drape({ p, strands, size, m, m2, seed }: { p: V3; strands: [number, number, number][]; size: number; m: typeof G.leaf; m2: typeof G.leaf; seed: number }) {
  return (
    <group position={p}>
      {strands.map(([dx, dz, len], si) => {
        const at = (f: number): V3 => [dx * (1 + f * 0.9) + Math.sin(f * 3.4 + si * 1.7 + seed) * 0.05 * f, -f * len, dz * (1 + f * 0.5) + Math.cos(f * 2.7 + si + seed) * 0.03 * f]
        const segs = Math.max(3, Math.round(len / 0.14)), n = Math.round(len / (size * 0.42))
        return (
          <group key={si}>
            {Array.from({ length: segs }, (_, i) => {
              const a = at(i / segs), b = at((i + 1) / segs), d: V3 = [b[0] - a[0], b[1] - a[1], b[2] - a[2]]
              return <Part key={i} geo={cyl(0.004, 0.004, 1, 4)} m={m2} scale={[1, Math.hypot(...d), 1]} p={[(a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2]} rotation={orient(d)} castShadow={false} />
            })}
            {Array.from({ length: n }, (_, i) => {
              const f = (i + 0.4) / n, side = i % 2 ? 1 : -1, s = (1 - f * 0.4) * (0.85 + ((i * 7 + si * 3 + seed) % 5) * 0.08)
              return (
                <group key={`l${i}`} position={at(f)} rotation-y={Math.atan2(dx, dz) + side * (0.9 + ((i * 3 + si) % 4) * 0.25)}>
                  <Part geo={LOW_LEAF} m={i % 3 ? m : m2} scale={[size * 0.5 * s, size * 0.5 * s, size * s]} rotation-x={0.5 + f * 0.5} castShadow={false} />
                </group>
              )
            })}
          </group>
        )
      })}
    </group>
  )
}
