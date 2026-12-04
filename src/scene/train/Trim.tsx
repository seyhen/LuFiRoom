import { BoxGeometry, DoubleSide, LatheGeometry, TorusGeometry, Vector2 } from 'three'
import { gummy } from '../materials'
import { Part, SPH, cyl, rbox } from '../parts'
import { Vessel, innerR } from '../igloo/Vessel'
import { T } from './materials'

// Les boiseries en relief du compartiment (corniche à deux marches), le miroir ovale de la paroi de gauche, sa console, et le porte-parapluies.
// Le mur du fond est à z = -3,0 et celui de gauche à x = -2,995 (voir TrainShell).

/** Boîte simple (12 triangles) : les moulures n'ont pas besoin de congés. */
const BOX = new BoxGeometry(1, 1, 1)
const RING = new TorusGeometry(1, 0.06, 8, 44)
const gilt = gummy(0xd9a84a, { roughness: 0.28, clearcoat: 0.9 })
/** Verre de l'applique : crème, il luit un peu de la lampe, jour comme nuit. */
const glow = gummy(0xf3e6cf, { roughness: 0.7, emissive: 0xffc98a, emissiveIntensity: 0.32, side: DoubleSide })
const tweed = gummy(0x2f6b6b, { roughness: 0.85, clearcoat: 0.05 })
const silk = gummy(0x6a1f2a, { roughness: 0.6, clearcoat: 0.3 })

const lathe = (pts: [number, number][], seg = 22) => new LatheGeometry(pts.map(([x, y]) => new Vector2(x, y)), seg)
// carafe de cristal : pied, ventre, col étroit, bague, goulot évasé (le tout plein, sous un verre léger)
const CARAFE = lathe([[0.001, 0], [0.05, 0], [0.058, 0.012], [0.06, 0.07], [0.05, 0.13], [0.028, 0.17], [0.022, 0.2], [0.026, 0.215], [0.036, 0.235], [0.03, 0.238], [0.001, 0.238]])
// pied tourné de la console : galette, balustre, bague
const LEG = lathe([[0.001, 0], [0.026, 0], [0.03, 0.02], [0.02, 0.05], [0.026, 0.12], [0.016, 0.2], [0.022, 0.28], [0.03, 0.3], [0.001, 0.3]], 12)
// tige d'un parapluie, poignée en crosse
const HOOK = new TorusGeometry(0.035, 0.009, 6, 10, Math.PI)
// abat-jour plissé de l'applique : large en bas
const SHADE = lathe([[0.04, 0], [0.07, 0], [0.08, 0.005], [0.058, 0.13], [0.04, 0.13]], 12)

/**
 * La corniche d'acajou à deux marches avec son jonc doré, qui couronne le mur de gauche (en entier) et les deux bouts du mur du fond,
 * de part et d'autre du filet à bagages. `x` : à gauche de la fenêtre (-2,99 à -0,85) et à droite (2,62 à 3,25).
 */
export function Cornice() {
  const left = (zc: number, len: number) => (
    <group position={[0, 0, zc]}>
      <Part geo={BOX} m={T.mahogany} scale={[0.06, 0.12, len]} p={[-2.965, 4.1, 0]} castShadow={false} />
      <Part geo={BOX} m={T.mahoganyDark} scale={[0.11, 0.07, len]} p={[-2.94, 4.2, 0]} castShadow={false} />
      <Part geo={cyl(0.011, 0.011, len, 6)} m={gilt} p={[-2.955, 4.025, 0]} rotation-x={Math.PI / 2} castShadow={false} />
    </group>
  )
  const back = (xc: number, len: number) => (
    <group position={[xc, 0, 0]}>
      <Part geo={BOX} m={T.mahogany} scale={[len, 0.12, 0.06]} p={[0, 4.1, -2.97]} castShadow={false} />
      <Part geo={BOX} m={T.mahoganyDark} scale={[len, 0.07, 0.11]} p={[0, 4.2, -2.945]} castShadow={false} />
      <Part geo={cyl(0.011, 0.011, len, 6)} m={gilt} p={[0, 4.025, -2.955]} rotation-z={Math.PI / 2} castShadow={false} />
    </group>
  )
  return (
    <>
      {left(0.05, 6.1)}
      {back(-1.92, 2.14)}
      {back(2.95, 0.6)}
    </>
  )
}

/** Une applique à abat-jour plissé, bras de laiton en col de cygne ; face à +x, `position` est la platine sur le mur. */
function Sconce({ position }: { position: [number, number, number] }) {
  return (
    <group position={position} rotation-y={Math.PI / 2}>
      <Part geo={rbox(0.1, 0.16, 0.025, 0.01)} m={T.brass} castShadow={false} />
      <Part geo={cyl(0.012, 0.012, 0.14, 8)} m={T.brass} p={[0, -0.01, 0.07]} rotation-x={Math.PI / 2} castShadow={false} />
      <Part m={T.brass} p={[0, 0.045, 0.14]} rotation-y={Math.PI / 2} castShadow={false}>
        <torusGeometry args={[0.055, 0.009, 6, 14, Math.PI]} />
      </Part>
      <Part geo={cyl(0.02, 0.02, 0.03, 10)} m={T.brass} p={[0, 0.03, 0.2]} castShadow={false} />
      <Part geo={SPH} m={T.bulb} scale={[0.02, 0.032, 0.02]} p={[0, 0.07, 0.2]} castShadow={false} />
      <Part geo={SHADE} m={glow} p={[0, 0.045, 0.2]} castShadow={false} />
    </group>
  )
}

/**
 * Un miroir ovale au cadre doré sur le mur de gauche, avec deux appliques, et dessous une console d'acajou : un plateau de laiton, une
 * carafe d'eau et deux verres, une pile de livres, une coupelle. Entre le lit du haut et la commode.
 */
export function MirrorConsole() {
  const Z = 0.27
  return (
    <>
      <group position={[-2.975, 2.0, Z]} rotation-y={Math.PI / 2}>
        <Part geo={SPH} m={T.mirror} scale={[0.25, 0.37, 0.004]} p={[0, 0, 0.006]} castShadow={false} />
        <Part geo={RING} m={gilt} scale={[0.27, 0.39, 0.35]} p={[0, 0, 0.016]} castShadow={false} />
        <Part geo={RING} m={gilt} scale={[0.245, 0.365, 0.2]} p={[0, 0, 0.012]} castShadow={false} />
        {/* la couronne du cadre : un nœud de laiton, deux perles */}
        <Part geo={SPH} m={gilt} scale={[0.05, 0.035, 0.03]} p={[0, 0.41, 0.02]} castShadow={false} />
        {[-0.07, 0.07].map((x) => <Part key={x} geo={SPH} m={gilt} scale={0.02} p={[x, 0.39, 0.02]} castShadow={false} />)}
        <Part geo={SPH} m={gilt} scale={[0.03, 0.045, 0.025]} p={[0, -0.42, 0.02]} castShadow={false} />
      </group>
      <Sconce position={[-2.988, 2.1, Z - 0.52]} />
      <Sconce position={[-2.988, 2.1, Z + 0.52]} />
      {/* la console : plateau, tablette basse, quatre pieds tournés, une frise dorée */}
      <group position={[-2.795, 0, Z]}>
        <Part geo={rbox(0.36, 0.045, 0.82, 0.015)} m={T.mahogany} p={[0, 0.85, 0]} />
        <Part geo={rbox(0.3, 0.03, 0.76, 0.012)} m={T.mahoganyDark} p={[0, 0.3, 0]} />
        <Part geo={rbox(0.33, 0.07, 0.78, 0.02)} m={T.mahoganyDark} p={[0, 0.79, 0]} />
        <Part geo={rbox(0.005, 0.03, 0.7, 0.002)} m={gilt} p={[0.168, 0.79, 0]} castShadow={false} />
        {[-0.34, 0.34].flatMap((z) => [-0.13, 0.13].map((x) => (
          <Part key={`${x}${z}`} geo={LEG} m={T.mahogany} scale={[1, 1.85, 1]} p={[x, 0, z]} />
        )))}
        {/* sur la tablette : un panier de couvertures roulées */}
        <Part geo={cyl(0.09, 0.08, 0.12, 14)} m={T.wicker} p={[0, 0.375, 0.2]} />
        <Part geo={cyl(0.075, 0.075, 0.05, 14)} m={T.velvetDark} p={[0, 0.455, 0.2]} castShadow={false} />
        {/* le plateau de laiton, sa carafe, deux verres à pied court */}
        <group position={[0, 0.874, -0.02]}>
          <Part geo={cyl(0.19, 0.19, 0.012, 24)} m={T.brass} />
          <Part m={T.brass} p={[0, 0.006, 0]} rotation-x={Math.PI / 2} castShadow={false}>
            <torusGeometry args={[0.19, 0.008, 6, 28]} />
          </Part>
          <Part geo={CARAFE} m={T.glass} p={[-0.02, 0.006, -0.06]} />
          <Part geo={cyl(0.052, 0.054, 0.1, 18)} m={T.water} p={[-0.02, 0.06, -0.06]} castShadow={false} />
          {[[0.07, 0.07], [0.0, 0.12]].map(([x, z], i) => (
            <group key={i} position={[x, 0.006, z]}>
              <Vessel p={[0, 0, 0]} rt={0.032} rb={0.026} h={0.08} m={T.glass} inner={T.glassIn} t={0.004} />
              <Part geo={cyl(innerR(0.032, 0.026, 0.08, 0.04, 0.004), innerR(0.032, 0.026, 0.08, 0, 0.004), 0.04, 14)} m={T.water} p={[0, 0.026, 0]} castShadow={false} />
            </group>
          ))}
        </group>
        {/* une pile de trois livres et le carnet de voyage, une coupelle de monnaie */}
        <group position={[0.02, 0.8725, 0.28]} rotation-y={0.35}>
          {[[0.2, 0.03, T.blanket], [0.18, 0.026, T.mustard], [0.16, 0.024, T.velvet]].map(([w, h, m], i, a) => (
            <Part key={i} geo={rbox(w as number, h as number, (w as number) * 0.72, 0.008)} m={m as typeof T.velvet} p={[0, a.slice(0, i).reduce((s, b) => s + (b[1] as number), 0) + (h as number) / 2, 0]} rotation-y={(i - 1) * 0.12} />
          ))}
        </group>
        <group position={[0.02, 0.8725, -0.34]}>
          <Part geo={cyl(0.05, 0.04, 0.02, 16)} m={T.plate} />
          {[[-0.015, 0.01], [0.012, -0.01], [0.0, 0.02]].map(([x, z], i) => (
            <Part key={i} geo={cyl(0.012, 0.012, 0.004, 10)} m={T.gold} p={[x, 0.012 + i * 0.004, z]} castShadow={false} />
          ))}
        </group>
      </group>
    </>
  )
}

/** Un porte-parapluies de laiton sous le manteau, avec deux parapluies roulés et une canne à pommeau. */
export function UmbrellaStand() {
  return (
    <group position={[-2.62, 0, 2.82]}>
      <Part geo={cyl(0.11, 0.1, 0.46, 20)} m={T.brass} p={[0, 0.23, 0]} />
      <Part geo={cyl(0.118, 0.118, 0.03, 20)} m={T.gold} p={[0, 0.455, 0]} castShadow={false} />
      <Part geo={cyl(0.118, 0.118, 0.025, 20)} m={T.gold} p={[0, 0.05, 0]} castShadow={false} />
      <Part geo={cyl(0.09, 0.09, 0.006, 20)} m={T.mahoganyDark} p={[0, 0.455, 0]} castShadow={false} />
      {/* parapluie bordeaux, roulé : manche, toile serrée, sangle, poignée en crosse */}
      <group position={[0.03, 0.4, 0.02]} rotation={[0.1, 0, -0.14]}>
        <Part geo={cyl(0.008, 0.008, 0.62, 6)} m={T.mahoganyDark} p={[0, 0.2, 0]} castShadow={false} />
        <Part geo={cyl(0.034, 0.012, 0.46, 12)} m={silk} p={[0, 0.58, 0]} castShadow={false} />
        <Part geo={cyl(0.037, 0.037, 0.03, 12)} m={T.leatherDark} p={[0, 0.5, 0]} castShadow={false} />
        <Part geo={HOOK} m={T.leatherDark} p={[0.035, -0.1, 0]} rotation={[0, 0, Math.PI]} castShadow={false} />
      </group>
      {/* parapluie bleu nuit */}
      <group position={[-0.04, 0.4, -0.03]} rotation={[-0.08, 0, 0.1]}>
        <Part geo={cyl(0.008, 0.008, 0.58, 6)} m={T.brass} p={[0, 0.17, 0]} castShadow={false} />
        <Part geo={cyl(0.03, 0.01, 0.42, 12)} m={T.blanket} p={[0, 0.55, 0]} castShadow={false} />
        <Part geo={SPH} m={T.brass} scale={[0.02, 0.03, 0.02]} p={[0, -0.09, 0]} castShadow={false} />
      </group>
      {/* canne d'acajou à pommeau de laiton */}
      <group position={[0.0, 0.4, 0.07]} rotation={[0.18, 0, 0.02]}>
        <Part geo={cyl(0.011, 0.009, 0.8, 8)} m={T.mahogany} p={[0, 0.3, 0]} castShadow={false} />
        <Part geo={SPH} m={T.brass} scale={[0.028, 0.034, 0.028]} p={[0, 0.72, 0]} castShadow={false} />
      </group>
      {/* le plaid du voyageur plié sur le sol, à côté */}
      <Part geo={rbox(0.26, 0.05, 0.19, 0.02)} m={tweed} p={[0.28, 0.025, 0.15]} rotation-y={0.4} />
      <Part geo={rbox(0.2, 0.012, 0.16, 0.006)} m={T.cream} p={[0.28, 0.056, 0.15]} rotation-y={0.4} castShadow={false} />
    </group>
  )
}

const FACE = lathe([[0.001, 0], [0.15, 0], [0.16, 0.012], [0.16, 0.03], [0.15, 0.036], [0.001, 0.036]], 28)

/** La pendule de gare de laiton au mur du fond, à droite de la fenêtre : lunette, cadran crème, douze repères, aiguilles. Face à +z. */
export function StationClock() {
  return (
    <group position={[3.05, 2.55, -2.99]}>
      <Part geo={FACE} m={T.brass} rotation-x={Math.PI / 2} castShadow={false} />
      <group position={[0, 0, 0.04]}>
        <Part geo={cyl(0.13, 0.13, 0.008, 28)} m={T.cream} rotation-x={Math.PI / 2} castShadow={false} />
        {Array.from({ length: 12 }, (_, i) => {
          const a = (i / 12) * Math.PI * 2, big = i % 3 === 0
          return <Part key={i} geo={BOX} m={T.ink} scale={[big ? 0.014 : 0.008, big ? 0.032 : 0.02, 0.004]} p={[Math.sin(a) * 0.1, Math.cos(a) * 0.1, 0.006]} rotation-z={-a} castShadow={false} />
        })}
        <Part geo={BOX} m={T.ink} scale={[0.011, 0.07, 0.004]} p={[-0.014, 0.022, 0.012]} rotation-z={0.7} castShadow={false} />
        <Part geo={BOX} m={T.ink} scale={[0.008, 0.1, 0.004]} p={[0.03, 0.028, 0.016]} rotation-z={-0.55} castShadow={false} />
        <Part geo={SPH} m={T.brass} scale={0.012} p={[0, 0, 0.02]} castShadow={false} />
      </group>
    </group>
  )
}
