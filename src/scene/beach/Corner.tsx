import { ExtrudeGeometry, Shape } from 'three'
import { TAU } from '../../math'
import { Part, SPH, cyl, rbox } from '../parts'
import { Candle } from '../objects/Candle'
import { B } from './materials'
import { Vessel, innerR } from '../igloo/Vessel'
import { turned } from './soft'
import { WICKER, preloadBeach, useBeachModel } from './models'

preloadBeach(['deckchair'])

/** Une coquille Saint-Jacques : un éventail côtelé (des côtes qui rayonnent), ses deux oreilles à la charnière. Posée à plat, charnière vers -z. */
export function Scallop({ p, s = 1, m = B.shell, rot = 0 }: { p: [number, number, number]; s?: number; m?: typeof B.shell; rot?: number }) {
  return (
    <group position={p} rotation-y={rot} scale={s}>
      <Part m={m} p={[0, 0.012, -0.03]} scale={[1, 0.35, 1]} castShadow={false}>
        <sphereGeometry args={[0.06, 16, 8, Math.PI / 2 - 0.9, 1.8, 0, Math.PI / 2]} />
      </Part>
      {[-0.7, -0.35, 0, 0.35, 0.7].map((a) => (
        <group key={a} position={[0, 0.006, -0.03]} rotation-y={a}>
          <Part geo={cyl(0.005, 0.004, 0.062, 5)} m={m} p={[0, 0.011, 0.029]} rotation-x={Math.PI / 2 - 0.35} castShadow={false} />
        </group>
      ))}
      <Part geo={rbox(0.04, 0.012, 0.016, 0.005)} m={m} p={[0, 0.008, -0.032]} castShadow={false} />
    </group>
  )
}

/** Un coquillage en spirale (un petit buccin) : un cône qui s'enroule, sa bouche nacrée. Couché sur le flanc. */
export function Whelk({ p, s = 1, rot = 0 }: { p: [number, number, number]; s?: number; rot?: number }) {
  return (
    <group position={p} rotation={[0, rot, Math.PI / 2 - 0.15]} scale={s}>
      <Part m={B.shell} p={[0, 0.03, 0]} castShadow={false}>
        <coneGeometry args={[0.028, 0.08, 14]} />
      </Part>
      {[0.012, 0.032, 0.05].map((y, i) => (
        <Part key={y} m={B.shellPink} p={[0, y, 0]} rotation-x={Math.PI / 2} castShadow={false}>
          <torusGeometry args={[0.026 - i * 0.008, 0.006, 6, 14]} />
        </Part>
      ))}
      <Part geo={SPH} m={B.shellPink} scale={[0.02, 0.012, 0.012]} p={[0.012, -0.004, 0]} castShadow={false} />
    </group>
  )
}

// Pochettes de disques dans la caisse : [décalage, couleur].
const RECORDS = [[-0.3, B.coral], [-0.22, B.turquoise], [-0.15, B.butter], [-0.08, B.navy], [0, B.pink], [0.08, B.seaglass], [0.16, B.coral], [0.24, B.linen]] as const

/** Le cabas : un trapèze (plus large en haut) épaissi, aux bords bien arrondis. Base au sol, ouverture à y = 0,4. */
const totebag = (() => {
  const sh = new Shape()
  sh.moveTo(-0.19, 0)
  sh.lineTo(0.19, 0)
  sh.lineTo(0.25, 0.4)
  sh.lineTo(-0.25, 0.4)
  sh.closePath()
  const g = new ExtrudeGeometry(sh, { depth: 0.12, bevelEnabled: true, bevelThickness: 0.04, bevelSize: 0.035, bevelSegments: 4 })
  g.translate(0, 0.035, -0.06)
  return g
})()

/** Une caisse de bois à lattes, au pied du mur : la radio est posée dessus, et une pile de pochettes de disques à côté. */
export function RecordCrate() {
  return (
    <group position={[-2.45, 0, 1.55]}>
      {/* le coffre de caisse : un noyau, quatre lattes de bois blanchi en relief sur chaque face vue, des montants d'angle et les patins */}
      <Part geo={rbox(0.92, 0.46, 0.5, 0.025)} m={B.wood} p={[0, 0.25, 0]} />
      <Part geo={rbox(0.95, 0.04, 0.53, 0.02)} m={B.driftwood} p={[0, 0.48, 0]} />
      {[0.1, 0.205, 0.31, 0.415].map((y, i) => (
        <group key={y}>
          <Part geo={rbox(0.9, 0.088, 0.02, 0.012)} m={i % 2 ? B.driftwood : B.slab} p={[0, y, 0.258]} castShadow={false} />
          <Part geo={rbox(0.02, 0.088, 0.48, 0.012)} m={i % 2 ? B.slab : B.driftwood} p={[0.468, y, 0]} castShadow={false} />
        </group>
      ))}
      {[-0.46, 0.46].map((x) => (
        <Part key={x} geo={rbox(0.05, 0.5, 0.05, 0.02)} m={B.wood} p={[x, 0.25, 0.26]} />
      ))}
      <Part geo={rbox(0.05, 0.5, 0.05, 0.02)} m={B.wood} p={[0.47, 0.25, -0.26]} />
      {/* la poignée de corde du petit côté, passée dans une encoche */}
      <Part geo={rbox(0.014, 0.05, 0.2, 0.01)} m={B.ink} p={[0.482, 0.34, 0]} castShadow={false} />
      <Part m={B.rope} p={[0.5, 0.31, 0]} rotation-y={Math.PI / 2} castShadow={false}>
        <torusGeometry args={[0.08, 0.013, 6, 14, Math.PI]} />
      </Part>
      {/* les pochettes de disques, debout en éventail contre le flanc : on voit les tranches colorées */}
      {RECORDS.map(([x, m], i) => (
        <Part key={i} geo={rbox(0.014, 0.31, 0.31, 0.006)} m={m} p={[0.62 + i * 0.026, 0.165, 0.05 + x * 0.1]} rotation={[0, x * 0.6, -0.12 - i * 0.006]} castShadow={false} />
      ))}
    </group>
  )
}

// La planche : un contour de « fish » (nez rond, queue fendue) extrudé sur 5 cm, aux chants bien roulés. Repère : longueur sur y, largeur sur z, épaisseur sur x.
const BOARD = (() => {
  const sh = new Shape()
  sh.moveTo(0, 1.12)
  sh.bezierCurveTo(0.2, 1.0, 0.3, 0.5, 0.29, 0.0)
  sh.bezierCurveTo(0.28, -0.5, 0.22, -0.85, 0.2, -1.1)
  sh.lineTo(0.05, -1.0)
  sh.lineTo(0, -1.04)
  sh.lineTo(-0.05, -1.0)
  sh.lineTo(-0.2, -1.1)
  sh.bezierCurveTo(-0.22, -0.85, -0.28, -0.5, -0.29, 0.0)
  sh.bezierCurveTo(-0.3, 0.5, -0.2, 1.0, 0, 1.12)
  const g = new ExtrudeGeometry(sh, { depth: 0.03, bevelEnabled: true, bevelThickness: 0.025, bevelSize: 0.025, bevelSegments: 3, curveSegments: 14 })
  g.translate(0, 0, -0.015)
  g.rotateY(Math.PI / 2)
  return g
})()
// Le chapeau de paille : la calotte bombée, le bord large qui retombe, tournés d'une pièce (axe sur y, le dessus vers +y).
const HAT = turned([[0.001, 0], [0.14, 0.0], [0.2, -0.012], [0.27, -0.04], [0.278, -0.03], [0.2, 0.0], [0.15, 0.012], [0.145, 0.07], [0.135, 0.12], [0.1, 0.152], [0.05, 0.165], [0.001, 0.168]], 28)

/** Une planche de surf pastel appuyée contre le mur, et sa dérive. */
export function Surfboard() {
  return (
    <group position={[-2.82, 0, 2.55]} rotation={[0, 0, -0.18]}>
      <group position={[0, 1.15, 0]} rotation-x={0.12}>
        <Part geo={BOARD} m={B.shell} />
        <Part geo={SPH} m={B.coral} scale={[0.008, 1.0, 0.05]} p={[0.045, 0.02, 0]} castShadow={false} />
        <Part geo={SPH} m={B.turquoise} scale={[0.008, 0.07, 0.26]} p={[0.046, -0.25, 0]} castShadow={false} />
        <Part geo={SPH} m={B.turquoise} scale={[0.008, 0.07, 0.22]} p={[0.046, -0.4, 0]} castShadow={false} />
        {/* la dérive sous la queue, côté pièce, et le plot du leash avec son cordon enroulé */}
        <Part m={B.navy} p={[0.075, -0.88, 0]} rotation={[0, Math.PI / 2, 0.15]} castShadow={false}>
          <cylinderGeometry args={[0.012, 0.06, 0.14, 3, 1]} />
        </Part>
        <Part geo={cyl(0.012, 0.012, 0.02, 8)} m={B.ink} p={[0.05, -1.02, 0]} rotation-z={Math.PI / 2} castShadow={false} />
        <Part m={B.navy} p={[0.08, -0.98, 0.06]} rotation-y={0.3} castShadow={false}>
          <torusGeometry args={[0.06, 0.009, 6, 18]} />
        </Part>
      </group>
    </group>
  )
}

/** Deux chapeaux de paille accrochés au mur de gauche, au-dessus du fauteuil paon (loin du filet et de la planche). */
export function Hats() {
  return (
    <>
      {[[-1.95, B.coral], [-1.4, B.turquoise]].map(([z, band], i) => (
        <group key={i} position={[-2.92, 2.45 - i * 0.12, z as number]} rotation-z={-Math.PI / 2 + 0.25}>
          <Part geo={HAT} m={B.cane} />
          <Part m={band as typeof B.coral} p={[0, 0.03, 0]} rotation-x={Math.PI / 2} castShadow={false}>
            <torusGeometry args={[0.146, 0.016, 6, 28]} />
          </Part>
          {/* le nœud du ruban, sur le côté */}
          {[-1, 1].map((sd) => (
            <Part key={sd} geo={SPH} m={band as typeof B.coral} scale={[0.04, 0.02, 0.025]} p={[0.03, 0.03, sd * 0.15]} rotation={[0, sd * 0.6, 0]} castShadow={false} />
          ))}
          {/* le bord du chapeau, une natte de cane qui tourne */}
          <Part m={B.wood} p={[0, -0.034, 0]} rotation-x={Math.PI / 2} castShadow={false}>
            <torusGeometry args={[0.268, 0.008, 5, 36]} />
          </Part>
        </group>
      ))}
      {[-1.95, -1.4].map((z, i) => (
        <Part key={z} geo={cyl(0.015, 0.015, 0.08, 6)} m={B.wood} p={[-2.96, 2.5 - i * 0.12, z]} rotation-z={Math.PI / 2} castShadow={false} />
      ))}
    </>
  )
}

/** L'étagère de bois flotté au-dessus du lit : coquillages, un bateau en bouteille, un pot de sable, une petite plante. */
export function ShellShelf() {
  return (
    <group position={[-2.82, 1.95, -0.3]}>
      <Part geo={rbox(0.3, 0.06, 1.5, 0.02)} m={B.driftwood} />
      {[-0.55, 0.55].map((z) => (
        <Part key={z} geo={rbox(0.24, 0.14, 0.05, 0.02)} m={B.wood} p={[-0.02, -0.09, z]} castShadow={false} />
      ))}
      {/* bateau en bouteille */}
      <group position={[0, 0.1, -0.45]}>
        <Part geo={cyl(0.065, 0.065, 0.3, 16)} m={B.glass} rotation-x={Math.PI / 2} castShadow={false} />
        <Part geo={cyl(0.025, 0.035, 0.08, 10)} m={B.glass} p={[0, 0, -0.18]} rotation-x={Math.PI / 2} castShadow={false} />
        <Part geo={rbox(0.03, 0.03, 0.16, 0.01)} m={B.wood} p={[0, -0.03, 0]} castShadow={false} />
        <Part m={B.linen} p={[0, 0.02, 0.01]} rotation-y={Math.PI / 2} castShadow={false}>
          <coneGeometry args={[0.045, 0.08, 3]} />
        </Part>
      </group>
      {/* coquillages, une étoile de mer */}
      <Scallop p={[0, 0.03, -0.24]} s={1.1} m={B.shellPink} rot={Math.PI / 2} />
      <Whelk p={[0.02, 0.06, 0.02]} s={1.2} rot={0.4} />
      <Scallop p={[0.02, 0.03, 0.25]} s={0.85} rot={Math.PI / 2 + 0.4} />
      <group position={[0.03, 0.05, 0.38]} rotation-z={Math.PI / 2 - 0.2}>
        {[0, 1, 2, 3, 4].map((i) => (
          <Part key={i} geo={SPH} m={B.coral} scale={[0.018, 0.06, 0.012]} p={[Math.sin((i / 5) * TAU) * 0.04, Math.cos((i / 5) * TAU) * 0.04, 0]} rotation-z={-(i / 5) * TAU} castShadow={false} />
        ))}
      </group>
      <Candle position={[0, 0.03, -0.12]} holder="jar" height={0.09} radius={0.03} />
      {/* pot de sable */}
      {/* pot de sable ouvert : le sable à mi-hauteur, un mini coquillage posé dessus, sa ficelle au col */}
      <Vessel p={[0, 0.03, 0.12]} rt={0.055} rb={0.06} h={0.16} m={B.glass} inner={B.glassIn} t={0.005} />
      <Part geo={cyl(innerR(0.055, 0.06, 0.16, 0.08, 0.005), innerR(0.055, 0.06, 0.16, 0.0, 0.005), 0.08, 16)} m={B.sand} p={[0, 0.07, 0.12]} castShadow={false} />
      <Part geo={SPH} m={B.shellPink} scale={[0.018, 0.01, 0.014]} p={[0, 0.112, 0.12]} castShadow={false} />
      <Part m={B.rope} p={[0, 0.17, 0.12]} rotation-x={Math.PI / 2} castShadow={false}>
        <torusGeometry args={[0.057, 0.004, 5, 18]} />
      </Part>
      {/* une petite succulente */}
      {/* une succulente en rosette : deux couronnes de feuilles pointues qui s'ouvrent, dans un pot à la terre sous le bord */}
      <Vessel p={[0, 0.03, 0.6]} rt={0.06} rb={0.05} h={0.09} m={B.turquoise} inner={B.turquoise} t={0.008} />
      <Part geo={cyl(0.05, 0.05, 0.01, 14)} m={B.sand} p={[0, 0.105, 0.6]} castShadow={false} />
      {Array.from({ length: 13 }, (_, i) => {
        const inner = i >= 8, a = inner ? ((i - 8) / 5) * TAU + 0.3 : (i / 8) * TAU, tilt = inner ? 0.45 : 1.05, r = inner ? 0.012 : 0.022
        return (
          <group key={i} position={[Math.cos(a) * r, 0.11, 0.6 + Math.sin(a) * r]} rotation={[0, -a, 0]}>
            <Part m={inner ? B.leafLight : B.seaglass} p={[0, 0, 0]} rotation-z={-tilt} castShadow={false}>
              <coneGeometry args={[inner ? 0.011 : 0.014, inner ? 0.05 : 0.06, 6]} />
            </Part>
          </group>
        )
      })}
    </group>
  )
}

/** Tenture de macramé au-dessus du lit : une baguette, des cordelettes nouées qui pendent en V, des franges. */
export function Macrame() {
  return (
    <group position={[-2.95, 3.05, -0.3]}>
      <Part geo={cyl(0.022, 0.022, 0.95, 8)} m={B.driftwood} rotation-x={Math.PI / 2} />
      {Array.from({ length: 11 }, (_, i) => {
        const z = -0.4 + i * 0.08, len = 0.75 - Math.abs(z) * 0.9
        return (
          <group key={i}>
            <Part geo={cyl(0.008, 0.008, len, 4)} m={B.rope} p={[0.01, -len / 2, z]} castShadow={false} />
            <Part geo={SPH} m={B.rope} scale={0.018} p={[0.012, -len * 0.4, z]} castShadow={false} />
          </group>
        )
      })}
      <Part geo={SPH} m={B.coral} scale={[0.01, 0.06, 0.06]} p={[0.02, -0.25, 0]} castShadow={false} />
    </group>
  )
}

/** Près de la porte : des tongs, un cabas de paille et sa serviette rayée roulée. */
export function BeachBag() {
  return (
    <>
      {[[1.62, -2.5, 0.2, B.coral], [1.85, -2.4, -0.25, B.coral]].map(([x, z, a, m], i) => (
        <group key={i} position={[x as number, 0.012, z as number]} rotation-y={a as number}>
          <Part geo={SPH} m={m as typeof B.coral} scale={[0.07, 0.012, 0.15]} castShadow={false} />
          <Part m={B.butter} p={[0, 0.015, 0.03]} rotation-x={Math.PI / 2} castShadow={false}>
            <torusGeometry args={[0.045, 0.008, 6, 12, Math.PI]} />
          </Part>
        </group>
      ))}
      {/* le cabas de paille, évasé, posé de face : deux anses de corde, la serviette rayée roulée et un livre qui dépassent */}
      <group position={[2.45, 0, -2.3]} rotation-y={0.75}>
        <Part geo={totebag} m={B.rattan} />
        <Part geo={rbox(0.5, 0.03, 0.2, 0.012)} m={B.cane} p={[0, 0.41, 0]} castShadow={false} />
        {[-1, 1].map((sd) => (
          <Part key={sd} m={B.rope} p={[0, 0.42, sd * 0.085]} castShadow={false}>
            <torusGeometry args={[0.11, 0.012, 6, 18, Math.PI]} />
          </Part>
        ))}
        <Part geo={cyl(0.065, 0.065, 0.36, 16)} m={B.stripeTowel} p={[0.1, 0.46, 0]} rotation-z={0.45} />
        <Part geo={rbox(0.03, 0.2, 0.14, 0.008)} m={B.coral} p={[-0.1, 0.46, 0.01]} rotation-z={-0.2} castShadow={false} />
      </group>
    </>
  )
}

/** Un filet de pêcheur tendu au mur de gauche, ses flotteurs de verre et quelques étoiles de mer. */
export function FishingNet() {
  const knots = Array.from({ length: 7 * 5 }, (_, i) => [(i % 7) * 0.16 - 0.48, -((i / 7) | 0) * 0.15 - Math.sin(((i % 7) / 6) * Math.PI) * 0.12] as const)
  return (
    <group position={[-2.97, 3.3, 1.55]} rotation-y={Math.PI / 2}>
      <Part geo={cyl(0.02, 0.02, 1.15, 8)} m={B.driftwood} rotation-z={Math.PI / 2} castShadow={false} />
      {knots.map(([x, y], i) => (
        <group key={i}>
          {i % 7 < 6 && <Part geo={cyl(0.009, 0.009, 0.17, 5)} m={B.rope} p={[x + 0.08, y - 0.02, 0.01]} rotation-z={Math.PI / 2 + 0.25 * (i % 2 ? 1 : -1)} castShadow={false} />}
          {i < 28 && <Part geo={cyl(0.009, 0.009, 0.16, 5)} m={B.rope} p={[x, y - 0.08, 0.01]} castShadow={false} />}
        </group>
      ))}
      {[[-0.35, -0.35, B.seaglass], [0.1, -0.5, B.turquoise], [0.4, -0.3, B.seaglass]].map(([x, y, m], i) => (
        <Part key={i} geo={SPH} m={m as typeof B.seaglass} scale={0.07} p={[x as number, y as number, 0.05]} castShadow={false} />
      ))}
      <group position={[-0.1, -0.25, 0.04]}>
        {[0, 1, 2, 3, 4].map((i) => (
          <Part key={i} geo={SPH} m={B.coral} scale={[0.02, 0.06, 0.012]} p={[Math.sin((i / 5) * TAU) * 0.04, Math.cos((i / 5) * TAU) * 0.04, 0]} rotation-z={-(i / 5) * TAU} castShadow={false} />
        ))}
      </group>
    </group>
  )
}

/**
 * Dehors, sur la terrasse : un vrai transat de plage en bois (les deux cadres qui se croisent, les traverses, la toile rayée qui
 * pend du haut du dossier à la barre de devant) tourné vers la mer, une serviette jetée sur le dossier ; à côté, un tabouret de
 * bois flotté avec un verre, un seau de sable et sa pelle. Tout le fixe vient d'un modèle Blender (scripts/blender/beach/deckchair.py,
 * repère monde) ; seul le verre de citronnade, transparent, reste ici.
 */
export function DeckChair() {
  const [geo, mat] = useBeachModel('deckchair', WICKER)
  return (
    <>
      <Part geo={geo} m={mat} />
      <group position={[2.35, 0, -3.45]}>
        <Vessel p={[0.03, 0.405, 0]} rt={0.045} rb={0.04} h={0.13} m={B.glass} inner={B.glassIn} t={0.004} />
        <Part geo={cyl(0.04, 0.036, 0.09, 14)} m={B.lemonade} p={[0.03, 0.455, 0]} castShadow={false} />
        <Part geo={cyl(0.005, 0.005, 0.17, 6)} m={B.coral} p={[0.045, 0.5, 0]} rotation-z={-0.25} castShadow={false} />
      </group>
    </>
  )
}
