import { ConeGeometry, CylinderGeometry } from 'three'
import { Part, SPH, cyl, rbox } from '../../parts'
import { M } from './mats'
import { balusterGeo } from './forms'

// Le kiosque à musique du parc : un socle octogonal à trois marches, huit colonnes fines, une balustrade ajourée (ouverte côté marches), un
// entablement blanc et un toit pointu de cuivre vert-de-grisé, bouton doré au sommet, lanterne suspendue dedans. Posé dans le coin du
// fond à droite, assez loin de la serre pour ne pas la cacher.

const N = 8, R = 1.4
const ROOF = new ConeGeometry(1, 1, N, 1)
const OCT = (r0: number, r1: number, h: number) => new CylinderGeometry(r1, r0, h, N, 1)
const TIERS = [OCT(1.62, 1.55, 0.14), OCT(1.5, 1.44, 0.14), OCT(1.38, 1.33, 0.12)]
const EAVE = OCT(1.72, 1.66, 0.1)
const BEAM = OCT(1.5, 1.5, 0.2)

/** `at` : le centre du socle, au sol. L'entrée (sans balustrade, avec les marches) est sur la diagonale de la caméra (+x, +z). */
export function Bandstand({ at }: { at: [number, number, number] }) {
  const y0 = 0.4, hCol = 1.9
  return (
    <group position={at}>
      {/* le socle : trois degrés de pierre */}
      {TIERS.map((g, i) => <Part key={i} geo={g} m={i === 1 ? M.stoneLight : M.stone} p={[0, 0.07 + i * 0.13, 0]} rotation-y={Math.PI / N} castShadow={false} />)}
      {/* les marches côté caméra : trois blocs qui rétrécissent */}
      <group rotation-y={-Math.PI / 4}>
        {[0, 1, 2].map((i) => <Part key={i} geo={rbox(0.9 - i * 0.04, 0.12, 0.34, 0.03)} m={M.stone} p={[1.5 + 0.28 - i * 0.2, 0.06 + i * 0.13, 0]} castShadow={false} />)}
      </group>
      {/* les huit colonnes : base, fût qui s'effile, chapiteau */}
      {Array.from({ length: N }, (_, i) => {
        const a = ((i + 0.5) / N) * Math.PI * 2, x = Math.cos(a) * R, z = Math.sin(a) * R
        return (
          <group key={i} position={[x, y0, z]}>
            <Part geo={cyl(0.1, 0.12, 0.1, 10)} m={M.white} p={[0, 0.05, 0]} castShadow={false} />
            <Part geo={cyl(0.055, 0.075, hCol - 0.3, 10)} m={M.white} p={[0, 0.1 + (hCol - 0.3) / 2, 0]} castShadow={false} />
            <Part geo={cyl(0.1, 0.07, 0.12, 10)} m={M.white} p={[0, hCol - 0.14, 0]} castShadow={false} />
          </group>
        )
      })}
      {/* la balustrade entre les colonnes (sept panneaux ; le huitième, côté caméra, est l'entrée) */}
      {Array.from({ length: N }, (_, i) => {
        if (i === 0) return null
        const a = ((i + 1) / N) * Math.PI * 2, x = Math.cos(a) * R * Math.cos(Math.PI / N), z = Math.sin(a) * R * Math.cos(Math.PI / N), len = 2 * R * Math.sin(Math.PI / N) - 0.16
        return (
          <group key={i} position={[x, y0, z]} rotation-y={-a}>
            <Part geo={rbox(0.07, 0.07, len, 0.025)} m={M.white} p={[0, 0.78, 0]} castShadow={false} />
            <Part geo={rbox(0.07, 0.07, len, 0.025)} m={M.white} p={[0, 0.1, 0]} castShadow={false} />
            {[-0.3, 0, 0.3].map((d) => <Part key={d} geo={balusterGeo()} m={M.white} p={[0, 0.1, d * len / 0.9]} scale={[1, 0.94, 1]} castShadow={false} />)}
          </group>
        )
      })}
      {/* l'entablement : un anneau blanc sur les colonnes, le larmier, puis le toit */}
      <Part geo={BEAM} m={M.white} p={[0, y0 + hCol + 0.02, 0]} rotation-y={Math.PI / N} castShadow={false} />
      <Part geo={EAVE} m={M.roof} p={[0, y0 + hCol + 0.17, 0]} rotation-y={Math.PI / N} castShadow={false} />
      <Part geo={ROOF} m={M.roof} p={[0, y0 + hCol + 0.22 + 0.75, 0]} scale={[1.68, 1.5, 1.68]} rotation-y={Math.PI / N} castShadow={false} />
      <Part geo={cyl(0.05, 0.09, 0.2, 8)} m={M.white} p={[0, y0 + hCol + 1.8, 0]} castShadow={false} />
      <Part geo={SPH} m={M.gold} p={[0, y0 + hCol + 1.98, 0]} scale={0.1} castShadow={false} />
      <Part geo={cyl(0.012, 0.02, 0.4, 6)} m={M.gold} p={[0, y0 + hCol + 2.25, 0]} castShadow={false} />
      {/* la lanterne suspendue au milieu : s'allume le soir comme les lampadaires */}
      <Part geo={cyl(0.01, 0.01, 0.5, 4)} m={M.iron} p={[0, y0 + hCol - 0.2, 0]} castShadow={false} />
      <Part geo={rbox(0.2, 0.26, 0.2, 0.05)} m={M.lantern} p={[0, y0 + hCol - 0.58, 0]} castShadow={false} />
    </group>
  )
}

/** La hauteur de la lanterne suspendue, au-dessus du pied du kiosque (pour son halo). */
export const BANDSTAND_LAMP_Y = 0.4 + 1.9 - 0.58
