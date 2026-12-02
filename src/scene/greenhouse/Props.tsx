import { CatmullRomCurve3, Color, TubeGeometry, Vector3 } from 'three'
import { Part, SPH, cyl, noRay, rbox, worldUV, type V3 } from '../parts'
import { blob, box, cone, ell } from '../blob'
import { potGeo, turn } from './soft'
import { Fern } from '../nature/Fern'
import { Rosette } from '../nature/Rosette'
import { Leaf } from '../nature/Leaf'
import { G } from './materials'
import { Pot, Orchid, Succulents } from './Plants'

const curve = (pts: V3[], r0: number, r1: number, seg = 16) => {
  const g = new TubeGeometry(new CatmullRomCurve3(pts.map((q) => new Vector3(...q))), seg, r0, 8, false)
  void r1
  return g
}
// l'arrosoir de laiton : le corps tourné (pied, flanc, bourrelet), le bec en S terminé par sa pomme, l'anse en arc
const CAN = turn([[0.001, 0], [0.068, 0], [0.078, 0.012], [0.082, 0.06], [0.078, 0.125], [0.084, 0.136], [0.082, 0.146], [0.07, 0.146], [0.066, 0.13], [0.066, 0.11]], 22)
const CAN_SPOUT = curve([[0.06, 0.03, 0], [0.12, 0.05, 0], [0.17, 0.11, 0], [0.215, 0.2, 0]], 0.014, 0.01, 18)
const CAN_ROSE = turn([[0.001, 0], [0.013, 0], [0.036, 0.05], [0.0, 0.052]], 14).rotateZ(-Math.PI / 2 + 0.2).translate(0.215, 0.2, 0)
const CAN_HANDLE = curve([[-0.062, 0.14, 0], [-0.12, 0.17, 0], [-0.14, 0.09, 0], [-0.082, 0.03, 0]], 0.009, 0.009, 14)
// le sac de terreau éventré : une toile kraft affaissée, le haut roulé, la terre qui déborde par terre
const KRAFT = 0xb88e5c
const SACK = blob(
  [
    box([0, 0.13, 0], [0.18, 0.13, 0.1], 0.07, { color: KRAFT }),
    ell([0, 0.25, 0], [0.16, 0.04, 0.085], { color: 0xc59a66, k: 0.04 }),
    ell([0, 0.285, 0], [0.12, 0.05, 0.05], { op: 'sub', k: 0.03 }),
    ell([0, 0.26, 0.01], [0.115, 0.04, 0.05], { color: 0x4e3a2c, k: 0.03 }),
    // la terre qui s'est répandue devant, en tas
    ell([0.13, 0.025, 0.14], [0.13, 0.03, 0.09], { color: 0x4e3a2c, k: 0.05 }),
    ell([0.2, 0.02, 0.2], [0.06, 0.02, 0.05], { color: 0x5e4636, k: 0.03 }),
  ],
  {
    h: 0.014,
    k: 0.04,
    paint: (p, c) => {
      // l'étiquette verte imprimée sur le flanc +x, et un liseré
      if (p.x > 0.1 && p.y > 0.08 && p.y < 0.19 && Math.abs(p.z) < 0.075 && c.r > 0.5) c.lerp(new Color(0x3f7a5e), 0.75)
      if (p.x > 0.1 && p.y > 0.115 && p.y < 0.145 && Math.abs(p.z) < 0.05 && c.g > 0.4 && c.r < 0.6) c.lerp(new Color(0xf4ecd8), 0.7)
      return c
    },
  },
)

/**
 * La paillasse de rempotage le long du mur du fond : un plateau de planches, deux tréteaux, une étagère basse de pots en pile, un
 * sac de terreau éventré, une pelle, un plantoir, un arrosoir de laiton, un plateau de semis étiquetés et un pot qu'on rempote.
 * `position` est le milieu du pied de la paillasse, face à +z.
 */
export function PottingBench({ position }: { position: V3 }) {
  const top = 0.86
  return (
    <group position={position}>
      <Part geo={worldUV(rbox(1.7, 0.06, 0.62, 0.02), 1)} m={G.wood} p={[0, top, 0]} />
      <Part geo={rbox(1.74, 0.03, 0.1, 0.012)} m={G.woodDark} p={[0, top - 0.06, 0.26]} castShadow={false} />
      {[-0.78, 0.78].map((x) => (
        <group key={x}>
          <Part geo={rbox(0.07, top, 0.07, 0.02)} m={G.woodDark} p={[x, top / 2, 0.25]} />
          <Part geo={rbox(0.07, top, 0.07, 0.02)} m={G.woodDark} p={[x, top / 2, -0.25]} />
          <Part geo={rbox(0.05, 0.05, 0.56, 0.015)} m={G.woodDark} p={[x, 0.2, 0]} castShadow={false} />
        </group>
      ))}
      <Part geo={worldUV(rbox(1.6, 0.04, 0.52, 0.015), 1)} m={G.wood} p={[0, 0.22, 0]} />
      {/* sous la paillasse : des piles de pots, un sac de terreau */}
      {[-0.55, -0.3, 0.2].map((x, i) => (
        <group key={x}>
          {[0, 1, 2].map((k) => <Part key={k} geo={potGeo(0.11, 0.13, 16)} m={G.terracotta} p={[x, 0.24 + k * 0.055, -0.05]} rotation-y={k * 0.9 + i} castShadow={false} />)}
        </group>
      ))}
      <Part geo={SACK} m={G.soft} p={[0.5, 0.24, -0.04]} rotation-y={0.2} />
      {/* sur le plateau : un pot en cours de rempotage, la pelle, le plantoir */}
      <Pot p={[-0.55, top + 0.03, -0.05]} r={0.12} h={0.18} />
      <Fern p={[-0.55, top + 0.2, -0.05]} size={0.3} n={7} m={G.fernM} m2={G.leafLight} />
      <Part geo={rbox(0.18, 0.012, 0.1, 0.005)} m={G.soil} p={[-0.2, top + 0.036, 0.05]} rotation-y={0.4} castShadow={false} />
      <Part geo={cyl(0.007, 0.007, 0.16, 6)} m={G.woodDark} p={[-0.1, top + 0.05, 0.18]} rotation-z={Math.PI / 2} rotation-y={0.2} castShadow={false} />
      <Part geo={rbox(0.07, 0.012, 0.05, 0.005)} m={G.steel} p={[-0.2, top + 0.04, 0.19]} rotation-y={0.2} castShadow={false} />
      {/* le plateau de semis : douze alvéoles, pousses minuscules, étiquettes */}
      <Part geo={rbox(0.42, 0.03, 0.28, 0.01)} m={G.woodDark} p={[0.15, top + 0.045, -0.08]} />
      {Array.from({ length: 12 }, (_, i) => {
        const x = 0.15 - 0.15 + (i % 4) * 0.095 - 0.14 + 0.14, z = -0.08 + (Math.floor(i / 4) - 1) * 0.08
        return (
          <group key={i} position={[x + 0.01, top + 0.065, z]}>
            <Part geo={cyl(0.035, 0.03, 0.03, 8)} m={G.soil} castShadow={false} />
            <Part geo={SPH} m={G.leafLight} scale={[0.02, 0.012, 0.02]} p={[0, 0.02, 0]} castShadow={false} />
          </group>
        )
      })}
      <Part geo={rbox(0.045, 0.045, 0.004, 0.002)} m={G.label} p={[0.32, top + 0.1, 0.1]} rotation-y={0.2} castShadow={false} />
      {/* l'arrosoir de laiton : corps tourné, bec en S et pomme, anse en arc */}
      <group position={[0.6, top + 0.03, 0.1]} rotation-y={-0.5}>
        <Part geo={CAN} m={G.horn} />
        <Part geo={CAN_SPOUT} m={G.horn} castShadow={false} />
        <Part geo={CAN_ROSE} m={G.horn} castShadow={false} />
        <Part geo={CAN_HANDLE} m={G.horn} castShadow={false} />
      </group>
      {/* l'étagère haute au mur : des pots d'aromatiques et des orchidées */}
      <Part geo={rbox(1.5, 0.04, 0.22, 0.012)} m={G.woodDark} p={[0, 1.7, -0.2]} />
      {[-0.55, 0.55].map((x) => <Part key={x} geo={rbox(0.04, 0.2, 0.2, 0.01)} m={G.woodDark} p={[x, 1.6, -0.2]} castShadow={false} />)}
      <Orchid position={[-0.5, 1.72, -0.2]} />
      <Orchid position={[0.05, 1.72, -0.2]} pink={false} />
      <Succulents position={[0.45, 1.72, -0.2]} />
    </group>
  )
}

/** Un présentoir à trois gradins de pots fleuris contre le mur de gauche. `position` est le milieu du pied, face à +x. */
export function PlantStand({ position }: { position: V3 }) {
  return (
    <group position={position}>
      {[0, 1, 2].map((i) => (
        <group key={i}>
          <Part geo={worldUV(rbox(0.5 - i * 0.12, 0.04, 1.4, 0.015), 1)} m={G.wood} p={[i * 0.12, 0.3 + i * 0.4, 0]} />
          {[-1, 1].map((s) => <Part key={s} geo={rbox(0.05, 0.3 + i * 0.4, 0.05, 0.015)} m={G.woodDark} p={[i * 0.12 + 0.18, (0.3 + i * 0.4) / 2, s * 0.64]} castShadow={false} />)}
        </group>
      ))}
      {[-0.5, -0.1, 0.3, 0.6].map((z, k) => <Pot key={`a${k}`} p={[0, 0.32, z]} r={0.1} h={0.14} />)}
      {[-0.35, 0.15, 0.5].map((z, k) => <Pot key={`b${k}`} p={[0.12, 0.72, z]} r={0.09} h={0.12} />)}
      {[-0.4, 0.2].map((z, k) => <Pot key={`c${k}`} p={[0.24, 1.12, z]} r={0.08} h={0.11} />)}
      {[-0.5, -0.1, 0.3, 0.6].map((z, k) => <Rosette key={`ra${k}`} p={[0, 0.5, z]} size={0.11} n={10} kind="round" m={G.leafLight} m2={G.leaf} />)}
      {[-0.35, 0.15, 0.5].map((z, k) => <Orchid key={`o${k}`} position={[0.12, 0.84, z]} pink={k % 2 === 0} />)}
      {[-0.4, 0.2].map((z, k) => <Fern key={`f${k}`} p={[0.24, 1.23, z]} size={0.28} n={7} m={G.fernM} m2={G.leafLight} />)}
    </group>
  )
}

// Le fauteuil d'osier, d'une seule peau : une coque haute et creuse qui enveloppe le dos, une assise épaisse, des accoudoirs qui
// courbent vers l'avant, quatre pieds évasés ; le tressage est peint sur les sommets (osier miel, damier de brins).
const HONEY = 0xd9a95c, WICKER_DARK = 0xb98840
const weave = (p: { x: number; y: number; z: number }, c: Color) => {
  const u = Math.sin(p.y * 90) * Math.sin((p.x + p.z * 0.8) * 90)
  return c.multiplyScalar(0.9 + 0.12 * u)
}
const CHAIR = blob(
  [
    box([0, 0.4, 0.0], [0.31, 0.045, 0.29], 0.04, { color: HONEY }),
    // la coque du dossier, creusée devant : un bol haut ouvert vers +z
    ell([0, 0.8, -0.2], [0.38, 0.47, 0.2], { color: HONEY, k: 0.05 }),
    ell([0, 0.84, -0.07], [0.31, 0.4, 0.2], { op: 'sub', k: 0.05 }),
    // les accoudoirs : un arc qui part du dossier et vient poser sa volute sur un montant avant
    ...[1, -1].flatMap((sg) => [
      cone([sg * 0.33, 0.66, -0.12], [sg * 0.31, 0.68, 0.12], 0.032, 0.03, { color: WICKER_DARK, k: 0.04 }),
      cone([sg * 0.31, 0.68, 0.12], [sg * 0.29, 0.6, 0.25], 0.03, 0.03, { color: WICKER_DARK, k: 0.03 }),
      cone([sg * 0.29, 0.6, 0.25], [sg * 0.28, 0.4, 0.26], 0.03, 0.026, { color: WICKER_DARK, k: 0.03 }),
    ]),
    // les pieds évasés vers l'extérieur
    ...[[-1, -1], [1, -1], [-1, 1], [1, 1]].map(([sx, sz]) => cone([sx * 0.26, 0.4, sz * 0.23], [sx * 0.31, 0.012, sz * 0.28], 0.036, 0.022, { color: WICKER_DARK, k: 0.03 })),
    // un cerclage sous l'assise qui rejoint les quatre pieds
    box([0, 0.34, 0], [0.3, 0.018, 0.27], 0.015, { color: WICKER_DARK, k: 0.03 }),
  ],
  { h: 0.022, k: 0.04, pad: 0.05, paint: weave },
)
const SEAT_PAD = blob(
  [box([0, 0, 0], [0.26, 0.05, 0.24], 0.045, { color: 0xe9dfc6 }), ell([0, 0.025, 0], [0.24, 0.05, 0.22], { color: 0xefe6d0, k: 0.05 })],
  { h: 0.016, k: 0.04, paint: (p, c) => { if (Math.abs(p.x) < 0.006 && p.y > 0.04) c.multiplyScalar(0.9); return c } },
)
const BACK_PAD = blob(
  [box([0, 0, 0], [0.17, 0.16, 0.04], 0.04, { color: 0xc8553d }), ell([0, 0, 0.012], [0.16, 0.15, 0.045], { color: 0xd0634a, k: 0.04 })],
  { h: 0.016, k: 0.04, paint: (p, c) => { if (Math.abs(p.x) < 0.006) c.multiplyScalar(0.88); return c } },
)
// le plaid vert plié sur l'accoudoir, ses carreaux peints
const PLAID = blob([box([0, 0, 0], [0.065, 0.02, 0.23], 0.02, { color: 0x3f7a5e }), cone([0.065, 0.0, 0.1], [0.075, -0.1, 0.12], 0.02, 0.02, { color: 0x3f7a5e, k: 0.02 })], {
  h: 0.012,
  k: 0.02,
  paint: (p, c) => { if (Math.abs(((p.z * 60) % 2) - 1) < 0.35 || Math.abs(((p.x * 60) % 2) - 1) < 0.3) c.lerp(new Color(0xe9dfc6), 0.45); return c },
})

/** Un fauteuil d'osier à haut dossier arrondi, un coussin crème, un plaid vert plié sur l'accoudoir. `position` est le sol, face à +z. */
export function WickerChair({ position, ry = 0 }: { position: V3; ry?: number }) {
  return (
    <group position={position} rotation-y={ry}>
      <Part geo={CHAIR} m={G.soft} />
      <Part geo={SEAT_PAD} m={G.soft} p={[0, 0.5, 0.02]} castShadow={false} />
      <Part geo={BACK_PAD} m={G.soft} p={[0, 0.78, -0.12]} rotation-x={-0.22} castShadow={false} />
      <Part geo={PLAID} m={G.soft} p={[0.31, 0.72, 0.0]} rotation-z={0.1} castShadow={false} />
    </group>
  )
}

/**
 * Le tapis de la lecture : un rectangle tissé crème, vert et rouille, posé sur un liseré épais de laine rouille, avec ses franges
 * crème aux deux bouts.
 */
const FRINGE = Array.from({ length: 22 }, (_, i) => -0.8 + i * (1.6 / 21))
export function Rug({ position, ry = 0 }: { position: V3; ry?: number }) {
  return (
    <group position={[position[0], 0, position[2]]} rotation-y={ry}>
      <Part geo={rbox(2.34, 0.024, 1.74, 0.012)} m={G.cushion2} p={[0, 0.012, 0]} castShadow={false} />
      <mesh material={G.rug} position={[0, 0.0255, 0]} rotation={[-Math.PI / 2, 0, 0]} receiveShadow raycast={noRay}>
        <planeGeometry args={[2.3, 1.7]} />
      </mesh>
      {[-1, 1].flatMap((sx) => FRINGE.map((z, i) => (
        <Part key={`${sx}${i}`} geo={cyl(0.0055, 0.0045, 0.11, 5)} m={G.cream} p={[sx * 1.2, 0.012, z + (i % 2) * 0.004]} rotation={[0, 0, Math.PI / 2 + sx * 0.06 * ((i % 3) - 1)]} castShadow={false} />
      )))}
    </group>
  )
}

const BUCKET = turn([[0.001, 0], [0.095, 0], [0.1, 0.012], [0.115, 0.13], [0.128, 0.27], [0.136, 0.278], [0.14, 0.286], [0.134, 0.296], [0.124, 0.292], [0.12, 0.26], [0.108, 0.1]], 28)
/** Une pile de pots emboîtés, un seau de zinc (cuve tournée, bord roulé, anse) et son râteau, rangés dans un coin. */
export function Odds({ position }: { position: V3 }) {
  return (
    <group position={position}>
      {[0, 1, 2, 3].map((k) => <Part key={k} geo={potGeo(0.12, 0.14, 18)} m={G.terracotta} p={[0, 0.003 + k * 0.06, 0]} rotation-y={k * 0.6} castShadow={k === 0} />)}
      <group position={[0.32, 0, 0.06]}>
        <Part geo={BUCKET} m={G.steel} />
        {[0.07, 0.2].map((y) => (
          <Part key={y} m={G.steel} p={[0, y, 0]} rotation-x={Math.PI / 2} castShadow={false}>
            <torusGeometry args={[0.1 + y * 0.13, 0.006, 6, 28]} />
          </Part>
        ))}
        {/* l'anse : un fil de fer en demi-cercle, accroché à deux oreilles, un peu rabattue */}
        <Part m={G.ironDark} p={[0, 0.27, 0]} rotation={[0, 0.5, 0]} castShadow={false}>
          <torusGeometry args={[0.13, 0.005, 6, 24, Math.PI]} />
        </Part>
        {[-1, 1].map((sd) => <Part key={sd} geo={SPH} m={G.ironDark} scale={0.012} p={[Math.cos(0.5) * 0.13 * sd, 0.27, -Math.sin(0.5) * 0.13 * sd]} castShadow={false} />)}
      </group>
      {/* le râteau : un manche de bois, la traverse, ses dents recourbées */}
      <Part geo={cyl(0.01, 0.01, 1.2, 8)} m={G.woodDark} p={[0.4, 0.62, 0.0]} rotation-z={0.22} castShadow={false} />
      <Part geo={rbox(0.2, 0.02, 0.03, 0.008)} m={G.steel} p={[0.5, 0.02, 0.0]} castShadow={false} />
      {[0, 1, 2, 3, 4].map((i) => <Part key={i} geo={cyl(0.004, 0.003, 0.06, 4)} m={G.steel} p={[0.43 + i * 0.037, 0.033, 0.0]} castShadow={false} />)}
    </group>
  )
}

/** Des feuilles tombées sur le carrelage, près du palmier : trois grandes feuilles et deux pétales. */
export function FallenLeaves({ position }: { position: V3 }) {
  return (
    <group position={position}>
      {[0, 1, 2].map((i) => (
        <group key={i} position={[i * 0.22 - 0.2, 0.012, (i % 2) * 0.18]} rotation-y={i * 2}>
          <Leaf kind="ovate" r={[-0.05, 0, 0]} w={0.07} l={0.2} m={i % 2 ? G.leafLight : G.leaf} />
        </group>
      ))}
    </group>
  )
}

