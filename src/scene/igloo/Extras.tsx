import { Part, SPH, cyl, rbox, type V3 } from '../parts'
import { I } from './materials'
import { along, polar } from './IglooShell'

// Troisième passe sur l'intérieur de l'igloo : le grand champ de neige du devant était nu. Un bonhomme de neige (le seul objet
// « fait pour rire » du camp), la pelle plantée près de lui, le piolet appuyé à la banquette, le bidon d'eau et le tapis de sol roulé
// devant la banquette. Matières de `I` seulement, dans le `<Static>` de la scène : aucun tracé de plus ou presque.

/**
 * Un bonhomme de neige de trois boules inégales : un seau d'acier pour chapeau, un nez de carotte, des yeux et une bouche de
 * charbon, trois boutons, une écharpe de laine rouge et crème aux deux bouts qui pendent, des bras de bois. Il regarde vers `ry`.
 */
export function Snowman({ position, ry = 0 }: { position: V3; ry?: number }) {
  return (
    <group position={position} rotation-y={ry}>
      {/* le pied de neige tassée dont il sort */}
      <Part geo={SPH} m={I.snowShade} scale={[0.4, 0.035, 0.4]} p={[0, 0.01, 0]} castShadow={false} />
      <Part geo={SPH} m={I.snow} scale={[0.28, 0.26, 0.28]} p={[0, 0.25, 0]} />
      <Part geo={SPH} m={I.snow} scale={[0.21, 0.2, 0.21]} p={[0, 0.63, 0]} />
      <Part geo={SPH} m={I.snow} scale={[0.155, 0.15, 0.155]} p={[0, 0.96, 0]} />
      {/* le visage : deux yeux de charbon, le nez, la bouche en arc */}
      {[-1, 1].map((s) => <Part key={s} geo={SPH} m={I.darkSteel} scale={0.02} p={[s * 0.055, 0.995, 0.135]} castShadow={false} />)}
      <Part geo={cyl(0, 0.026, 0.19, 10)} m={I.orange} p={[0, 0.955, 0.2]} rotation-x={Math.PI / 2 + 0.12} castShadow={false} />
      {Array.from({ length: 5 }, (_, i) => {
        const t = (i - 2) * 0.32
        return <Part key={i} geo={SPH} m={I.darkSteel} scale={0.011} p={[Math.sin(t) * 0.085, 0.915 - (1 - Math.cos(t)) * 0.05 + 0.02, 0.13]} castShadow={false} />
      })}
      {/* les boutons sur le ventre */}
      {[0.7, 0.58, 0.46].map((y, i) => <Part key={y} geo={SPH} m={I.darkSteel} scale={0.024} p={[0, y, 0.205 - i * 0.012 + (i === 0 ? -0.012 : 0)]} castShadow={false} />)}
      {/* l'écharpe : deux tours (rouge, crème) et deux bouts qui pendent sur le côté */}
      <Part m={I.woolRed} p={[0, 0.8, 0]} rotation-x={Math.PI / 2} scale={[1, 1, 1]} castShadow={false}>
        <torusGeometry args={[0.145, 0.04, 8, 28]} />
      </Part>
      <Part m={I.wool} p={[0, 0.83, 0]} rotation-x={Math.PI / 2} castShadow={false}>
        <torusGeometry args={[0.138, 0.017, 6, 28]} />
      </Part>
      <Part geo={rbox(0.07, 0.28, 0.03, 0.012)} m={I.woolRed} p={[0.1, 0.65, 0.12]} rotation={[0.1, -0.2, -0.12]} castShadow={false} />
      <Part geo={rbox(0.07, 0.07, 0.032, 0.01)} m={I.wool} p={[0.092, 0.6, 0.125]} rotation={[0.1, -0.2, -0.12]} castShadow={false} />
      <Part geo={rbox(0.07, 0.2, 0.03, 0.012)} m={I.woolRed} p={[0.04, 0.69, 0.14]} rotation={[0.1, 0.1, 0.1]} castShadow={false} />
      {/* le seau de chapeau : le corps, le fond (en haut), l'anse, un galon de laiton */}
      <group position={[0, 1.075, 0]} rotation={[0.1, 0, -0.14]}>
        <Part geo={cyl(0.1, 0.12, 0.15, 20)} m={I.steel} p={[0, 0.04, 0]} />
        <Part geo={cyl(0.135, 0.135, 0.015, 20)} m={I.steel} p={[0, -0.03, 0]} castShadow={false} />
        <Part m={I.brass} p={[0, 0.03, 0]} rotation-x={Math.PI / 2} castShadow={false}>
          <torusGeometry args={[0.108, 0.007, 5, 24]} />
        </Part>
        <Part m={I.darkSteel} p={[0, 0.115, 0]} rotation-z={0.4} castShadow={false}>
          <torusGeometry args={[0.07, 0.005, 5, 18, Math.PI]} />
        </Part>
      </group>
      {/* les bras de bois, avec leur brindille */}
      {[-1, 1].map((s) => (
        <group key={s} position={[s * 0.17, 0.66, 0]} rotation={[0.2, 0, -s * 1.05]}>
          <Part geo={cyl(0.009, 0.014, 0.46, 6)} m={I.wood} p={[0, 0.23, 0]} castShadow={false} />
          <Part geo={cyl(0.006, 0.009, 0.14, 5)} m={I.wood} p={[s * -0.04, 0.34, 0]} rotation-z={s * 0.8} castShadow={false} />
        </group>
      ))}
    </group>
  )
}

/** Une pelle à neige plantée dans une congère : manche de bois et poignée en D, lame d'acier relevée sur les bords. */
export function SnowShovel({ position, ry = 0 }: { position: V3; ry?: number }) {
  return (
    <group position={position} rotation-y={ry}>
      <Part geo={SPH} m={I.snow} scale={[0.26, 0.09, 0.2]} p={[0, 0.0, 0]} castShadow={false} />
      <group position={[0, 0.02, 0]} rotation={[-0.28, 0, 0.1]}>
        <Part geo={cyl(0.017, 0.019, 0.78, 8)} m={I.wood} p={[0, 0.5, 0]} />
        <Part m={I.wood} p={[0, 0.9, 0]} rotation-x={0} castShadow={false}>
          <torusGeometry args={[0.07, 0.014, 6, 16, Math.PI]} />
        </Part>
        <Part geo={cyl(0.014, 0.014, 0.1, 6)} m={I.wood} p={[0, 0.9, 0]} rotation-z={Math.PI / 2} castShadow={false} />
        <Part geo={cyl(0.026, 0.026, 0.07, 10)} m={I.darkSteel} p={[0, 0.17, 0]} castShadow={false} />
        <Part geo={rbox(0.3, 0.015, 0.36, 0.035)} m={I.steel} p={[0, 0.0, 0.08]} rotation-x={0.0} />
        <Part geo={rbox(0.015, 0.035, 0.34, 0.006)} m={I.steel} p={[0.15, 0.015, 0.08]} castShadow={false} />
        <Part geo={rbox(0.015, 0.035, 0.34, 0.006)} m={I.steel} p={[-0.15, 0.015, 0.08]} castShadow={false} />
      </group>
    </group>
  )
}

/** Un piolet : le manche de bois, la tête d'acier (le pic recourbé d'un côté, l'herminette plate de l'autre), la pointe, la dragonne orange. */
export function IceAxe({ a, r = 1.62 }: { a: number; r?: number }) {
  return (
    <group position={polar(a, r, 0)} rotation-y={along(a)}>
      <group rotation-x={-0.56}>
        <Part geo={cyl(0.016, 0.018, 0.64, 8)} m={I.wood} p={[0, 0.32, 0]} />
        <Part geo={cyl(0.0, 0.016, 0.07, 8)} m={I.darkSteel} p={[0, -0.02, 0]} castShadow={false} />
        <Part geo={rbox(0.06, 0.05, 0.05, 0.015)} m={I.steel} p={[0, 0.65, 0]} />
        {/* le pic, long, un peu recourbé vers le bas ; l'herminette en pelle, de l'autre côté */}
        <Part geo={cyl(0.0, 0.017, 0.2, 8)} m={I.steel} p={[0.13, 0.64, 0]} rotation-z={-Math.PI / 2 - 0.2} castShadow={false} />
        <Part geo={rbox(0.08, 0.016, 0.07, 0.008)} m={I.steel} p={[-0.07, 0.65, 0]} rotation-z={0.2} castShadow={false} />
        <Part m={I.orange} p={[0.0, 0.5, 0]} rotation-y={Math.PI / 2} castShadow={false}>
          <torusGeometry args={[0.04, 0.007, 5, 14]} />
        </Part>
      </group>
    </group>
  )
}

/** Le bidon d'eau bleu (poignée, bouchon, nervures) et le tapis de sol roulé, ficelé de deux sangles, posés devant la banquette. */
export function WaterJug({ a, r = 1.5 }: { a: number; r?: number }) {
  return (
    <group position={polar(a, r, 0)} rotation-y={along(a) + 0.2}>
      <Part geo={rbox(0.3, 0.36, 0.17, 0.05)} m={I.enamelRim} p={[0, 0.19, 0]} />
      <Part geo={rbox(0.12, 0.05, 0.1, 0.02)} m={I.enamelRim} p={[-0.07, 0.395, 0]} />
      <Part geo={cyl(0.028, 0.03, 0.04, 12)} m={I.steel} p={[0.07, 0.4, 0]} castShadow={false} />
      <Part m={I.enamelRim} p={[-0.07, 0.43, 0]} castShadow={false}>
        <torusGeometry args={[0.035, 0.012, 6, 12, Math.PI]} />
      </Part>
      {[0.1, 0.19, 0.28].map((y) => <Part key={y} geo={rbox(0.31, 0.012, 0.18, 0.005)} m={I.steel} p={[0, y, 0]} castShadow={false} />)}
      {/* le tapis roulé, couché derrière */}
      <group position={[0.02, 0.09, -0.27]} rotation-y={0.1}>
        <Part geo={cyl(0.09, 0.09, 0.5, 18)} m={I.pad} rotation-z={Math.PI / 2} />
        <Part geo={cyl(0.07, 0.07, 0.502, 18)} m={I.snowShade} rotation-z={Math.PI / 2} castShadow={false} />
        {[-0.14, 0.14].map((x) => (
          <Part key={x} m={I.leather} p={[x, 0, 0]} rotation-y={Math.PI / 2} castShadow={false}>
            <torusGeometry args={[0.093, 0.008, 5, 22]} />
          </Part>
        ))}
      </group>
    </group>
  )
}
