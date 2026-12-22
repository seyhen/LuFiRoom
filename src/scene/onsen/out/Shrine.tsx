import { TAU } from '../../../math'
import { Part, rbox, type V3 } from '../../parts'
import { N, fadeOut } from './materials'
import { groundY } from './ground'
import { preloadGlb } from '../../glb'
import { LACQUER, STONE, useBaked } from '../baked'

// Le torii : des piliers qui s'effilent (ils penchent un peu l'un vers l'autre), un pied de laque noire, un grand linteau (kasagi) dont le
// dessus et le dessous se relèvent en courbe aux deux bouts (une extrusion de profil), un second linteau rouge (shimaki) dessous.
// Le torii est un modèle Blender (scripts/blender/onsen/torii.py) : piliers effilés sur pieds de laque noire, nuki, cale, shimaki, kasagi aux bouts relevés.
preloadGlb('onsen', ['torii', 'toro', 'bridge'])

/**
 * Le torii vermillon à l'entrée du sentier : deux piliers sur leurs socles noirs, la traverse basse (nuki) et sa cale, le linteau
 * vermillon (shimaki) sous le grand linteau noir (kasagi) aux bouts relevés. `ry` le tourne en travers du sentier.
 */
export function Torii({ x, z, ry }: { x: number; z: number; ry: number }) {
  const { geo, m } = useBaked('torii', LACQUER, fadeOut)
  const g = groundY(x, z)
  return (
    <group position={[x, g, z]} rotation-y={ry}>
      <Part geo={geo} m={m} />
    </group>
  )
}

/**
 * Les lanternes de pierre (tōrō) du sentier et du jardin : le modèle de la lanterne de la cour (scripts/blender/onsen/toro.py), en matériau
 * léger du dehors (neige, fondu dans le ciel), et ses fenêtres de papier qui s'allument le soir (`N.paper`). Un seul matériau pour toutes.
 */
export function Toros({ list }: { list: [number, number, number?][] }) {
  const { geo, m } = useBaked('toro', STONE, fadeOut)
  return (
    <>
      {list.map(([x, z, s = 1]) => (
        <group key={`${x},${z}`} position={[x, groundY(x, z), z]} scale={s}>
          <Part geo={geo} m={m} />
          {[0, 1, 2, 3].map((i) => {
            const a = (i / 6) * TAU
            return <Part key={i} geo={rbox(0.13, 0.17, 0.02, 0.008)} m={N.paper} p={[Math.cos(a) * 0.166, 1.08, Math.sin(a) * 0.166]} rotation-y={-a + Math.PI / 2} castShadow={false} />
          })}
        </group>
      ))}
    </>
  )
}

/** Où se pose le halo d'une lanterne (devant son foyer). */
export const toroGlowAt = (x: number, z: number, s = 1): V3 => [x + 0.1 * s, groundY(x, z) + 1.08 * s, z + 0.1 * s]

/**
 * Le pont arqué vermillon (taikobashi) sur le ruisseau, un modèle Blender (scripts/blender/onsen/bridge.py) : tablier de planches en arc,
 * poutres, garde-corps vermillon à giboshi de laiton, piles de pierre. `ry` aligne la portée.
 */
export function Bridge({ x, z, ry }: { x: number; z: number; ry: number }) {
  const { geo, m } = useBaked('bridge', LACQUER, fadeOut)
  const g = groundY(x - 1.3, z) * 0.5 + groundY(x + 1.3, z) * 0.5
  return (
    <group position={[x, g + 0.05, z]} rotation-y={ry}>
      <Part geo={geo} m={m} />
    </group>
  )
}
