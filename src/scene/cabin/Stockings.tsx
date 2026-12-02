import { M } from '../materials'
import { skin } from '../materials'
import { blob, box, cone, ell } from '../blob'
import { Part, SPH } from '../parts'
import { C } from './materials'

// Dans le repère de la cheminée : sous le manteau, devant chaque pilier. Le pied pointe vers l'extérieur.
// Une chaussette d'une seule peau : la jambe, le coude de la cheville, le pied, le talon et le bout crème, un grand revers de laine.
// Elle est faite pour un pied qui va vers +x ; la seconde est la même, retournée.
const sock = (color: number) =>
  blob(
    [
      cone([0, -0.09, 0], [0, -0.42, 0], 0.085, 0.078, { color }),
      cone([0, -0.42, 0], [0.07, -0.5, 0], 0.078, 0.075, { color, k: 0.06 }),
      cone([0.07, -0.5, 0], [0.19, -0.52, 0], 0.075, 0.06, { color, k: 0.05 }),
      ell([-0.01, -0.51, 0], [0.07, 0.08, 0.075], { color: 0xfff3dc, k: 0.04 }),
      ell([0.2, -0.52, 0], [0.065, 0.062, 0.062], { color: 0xfff3dc, k: 0.04 }),
      box([0, -0.07, 0], [0.108, 0.06, 0.1], 0.05, { color: 0xfffaf3, k: 0.04 }),
    ],
    { h: 0.023, k: 0.05 },
  )
const wool = skin({ roughness: 0.9, clearcoat: 0.04, sheen: 0.6 })
const PAIR = [
  { x: -0.86, geo: sock(0xd25c72), s: -1 },
  { x: 0.88, geo: sock(0x6db492), s: 1 },
]

/** Deux chaussettes de Noël pendues à des crochets dorés : revers en laine, talon et bout crème. */
export function Stockings() {
  return (
    <>
      {PAIR.map(({ x, geo, s }) => (
        <group key={x} position={[x, 1.66, 0.45]} rotation-z={s * 0.05}>
          <Part geo={SPH} m={C.gold} scale={0.035} p={[0, -0.01, -0.02]} castShadow={false} />
          <Part geo={geo} m={wool} scale={[s, 1, 1]} castShadow={false} />
          {/* la boucle de ruban qui tient la chaussette au crochet */}
          <Part m={M.cream} p={[0, -0.05, 0]} castShadow={false}>
            <torusGeometry args={[0.03, 0.006, 5, 12]} />
          </Part>
        </group>
      ))}
    </>
  )
}
