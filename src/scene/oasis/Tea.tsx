import { useFrame } from '@react-three/fiber'
import { smooth } from '../../math'
import { mood, reduceMotion } from '../anim'
import { Leaf } from '../nature/Leaf'
import { Part, cyl, type V3 } from '../parts'
import { Static } from '../Static'
import { Steam } from '../objects/Steam'
import { Vessel, innerR } from '../igloo/Vessel'
import { D } from './materials'
import { CLAY, WOODY, useBaked } from './baked'

const STAND_H = 0.34 // le dessus du pied pliant
const TRAY_TOP = STAND_H + 0.0305 // le disque gravé du plateau, posé sur le fond du modèle (0,006 au-dessus : il ne grésille pas)

/** Un verre à thé : le verre ouvert, sa bague dorée, le thé ambré, une brindille de menthe. */
function Glass({ p, mint = false }: { p: V3; mint?: boolean }) {
  const h = 0.07, rt = 0.03, rb = 0.025, y = 0.052
  return (
    <group position={p}>
      <Vessel p={[0, 0, 0]} rt={rt} rb={rb} h={h} m={D.glass} inner={D.glass} rim={D.glassRim} t={0.004} />
      <Part geo={cyl(innerR(rt, rb, h, y, 0.004), innerR(rt, rb, h, y, 0.004), 0.004, 20)} m={D.tea} p={[0, y, 0]} castShadow={false} />
      <Part geo={cyl(rt + 0.001, rt + 0.001, 0.012, 20)} m={D.glassRim} p={[0, h - 0.016, 0]} castShadow={false} />
      {mint && [0, 1, 2].map((i) => (
        <group key={i} position={[0, 0.045, 0]} rotation-y={i * 2.1}>
          <Leaf kind="ovate" w={0.018} l={0.04} m={D.mint} r={[-1.1, 0, 0]} p={[0, 0, 0.005]} />
        </group>
      ))}
    </group>
  )
}

/**
 * Le thé à la menthe (modèle Blender `teatray` : pied pliant en X à moyeux de fer et sangles, plateau de cuivre à perles et poignées, théière
 * d'argent côtelée à bec en S, bague et fleuron de laiton, pain de sucre dans son papier bleu ficelé, coupelle de sucre, bouquet de menthe).
 * Restent ici le dessus gravé du plateau (texture peinte), les trois verres transparents et la vapeur. `position` est le sol sous le plateau.
 */
export function TeaTray({ position }: { position: V3 }) {
  const [geo, mat] = useBaked('teatray', WOODY, 1.1)
  return (
    <group position={position}>
      <Static>
        <Part geo={geo} m={mat} />
        {/* le fond gravé du plateau, au ras du rebord roulé */}
        <mesh material={D.tray} position={[0, TRAY_TOP, 0]} rotation-x={-Math.PI / 2} receiveShadow raycast={() => {}}>
          <circleGeometry args={[0.384, 48]} />
        </mesh>
        {/* les trois verres, sur le plateau, devant la théière */}
        <Glass p={[0.2, TRAY_TOP + 0.002, -0.12]} mint />
        <Glass p={[0.22, TRAY_TOP + 0.002, 0.1]} />
        <Glass p={[0.03, TRAY_TOP + 0.002, 0.24]} mint />
      </Static>
      <Steam at={[0.17, TRAY_TOP + 0.33, -0.08]} every={1.5} />
    </group>
  )
}

/**
 * Le brasero (modèle Blender `brazier`, avec le tas de bois à 1,3 à droite) : la coupe de terre cuite à frise sur trois pieds, deux anses, la
 * cendre et les braises, la grille, la bouilloire noircie, le charbon, la pince, l'éventail de palmier. Ici : le rougeoiement des braises (plus
 * fort la nuit) et la vapeur de la bouilloire. `position` est le sol.
 */
export function Brazier({ position }: { position: V3 }) {
  const [geo, mat] = useBaked('brazier', CLAY, 1.12)
  useFrame(({ clock }) => {
    const t = clock.elapsedTime, e = smooth(mood.night)
    D.coalGlow.opacity = (0.28 + e * 0.4) * (reduceMotion ? 1 : 0.85 + Math.sin(t * 2.3) * 0.08 + Math.sin(t * 5.1) * 0.05)
  })
  return (
    <group position={position}>
      <Static>
        <Part geo={geo} m={mat} />
      </Static>
      {/* le rougeoiement des braises, juste au-dessus de la cendre */}
      <mesh material={D.coalGlow} position={[0, 0.262, 0]} rotation-x={-Math.PI / 2} renderOrder={2}><circleGeometry args={[0.165, 24]} /></mesh>
      <Steam at={[0.24, 0.58, 0]} every={1.7} />
    </group>
  )
}
