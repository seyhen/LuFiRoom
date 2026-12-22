import { BoxGeometry, LatheGeometry, Vector2 } from 'three'
import { gummy } from '../materials'
import { Part, SPH, cyl } from '../parts'
import { Vessel, innerR } from '../igloo/Vessel'
import { T } from './materials'
import { useTrain } from './models'

// Les boiseries en relief du compartiment (corniche à deux marches), le miroir ovale de la paroi de gauche, sa console, et le porte-parapluies.
// Le mur du fond est à z = -3,0 et celui de gauche à x = -2,995 (voir TrainShell).

/** Boîte simple (12 triangles) : les moulures n'ont pas besoin de congés. */
const BOX = new BoxGeometry(1, 1, 1)
const gilt = gummy(0xd9a84a, { roughness: 0.28, clearcoat: 0.9 })

const lathe = (pts: [number, number][], seg = 22) => new LatheGeometry(pts.map(([x, y]) => new Vector2(x, y)), seg)
// carafe de cristal : pied, ventre, col étroit, bague, goulot évasé (le tout plein, sous un verre léger)
const CARAFE = lathe([[0.001, 0], [0.05, 0], [0.058, 0.012], [0.06, 0.07], [0.05, 0.13], [0.028, 0.17], [0.022, 0.2], [0.026, 0.215], [0.036, 0.235], [0.03, 0.238], [0.001, 0.238]])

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

/**
 * Le coin du miroir sur le mur de gauche (console.py) : le cadre ovale doré et sa couronne, deux appliques en col de cygne, la console
 * d'acajou, son panier de couvertures, le plateau de laiton, les livres, la coupelle. La glace, la carafe et les verres (cristal, eau)
 * restent ici. Entre le lit du haut et la commode.
 */
export function MirrorConsole() {
  const [geo, m] = useTrain('console', 'glossy')
  const Z = 0.27
  return (
    <>
      <Part geo={geo} m={m} p={[-2.795, 0, Z]} />
      <group position={[-2.975, 2.0, Z]} rotation-y={Math.PI / 2}>
        <Part geo={SPH} m={T.mirror} scale={[0.25, 0.37, 0.004]} p={[0, 0, 0.006]} castShadow={false} />
      </group>
      <group position={[-2.795, 0.874, Z - 0.02]}>
        <Part geo={CARAFE} m={T.glass} p={[-0.02, 0.012, -0.06]} />
        <Part geo={cyl(0.052, 0.054, 0.1, 18)} m={T.water} p={[-0.02, 0.066, -0.06]} castShadow={false} />
        {[[0.07, 0.07], [0.0, 0.12]].map(([x, z], i) => (
          <group key={i} position={[x, 0.012, z]}>
            <Vessel p={[0, 0, 0]} rt={0.032} rb={0.026} h={0.08} m={T.glass} inner={T.glassIn} t={0.004} />
            <Part geo={cyl(innerR(0.032, 0.026, 0.08, 0.04, 0.004), innerR(0.032, 0.026, 0.08, 0, 0.004), 0.04, 14)} m={T.water} p={[0, 0.026, 0]} castShadow={false} />
          </group>
        ))}
      </group>
    </>
  )
}

/** La pendule de gare de laiton au mur du fond, à droite de la fenêtre (clock.py) : lunette, cadran crème, douze repères, aiguilles. */
export function StationClock() {
  const [geo, m] = useTrain('clock', 'glossy')
  return <Part geo={geo} m={m} p={[3.05, 2.55, -2.99]} />
}
