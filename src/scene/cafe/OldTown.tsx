import { useEffect, useMemo } from 'react'
import { Color, type BufferGeometry } from 'three'
import { blob, box, ell, type Parts } from '../blob'
import { far } from '../materials'
import { Part, cyl, noRay, rbox, type V3 } from '../parts'
import { B, Box } from './streetKit'
import { S, T, outside } from './streetMaterials'

// La vieille ville d'Édimbourg derrière les toits : le rocher du Château et ses remparts, la selle d'Arthur's Seat à droite, la couronne de
// St Giles entre les cheminées. Des masses d'une seule peau (`blob`) dans la même brume que la rue (`outside`), si bien qu'elles se
// lisent bleues et douces, comme loin. Le Château et la flèche sont en pierre grise et ardoise : les matières des façades voisines.

const SKIN = outside(far(0xffffff, { vertexColors: true, roughness: 0.9 }))
const COPPER = outside(far(0x79b3a2, { roughness: 0.45, clearcoat: 0.3 }))

const CLIFF = new Color(0x7d7f86), CLIFF_DK = new Color(0x5f626c), GRASS = new Color(0x7d9a62), GRASS_DK = new Color(0x5a7a52), OCHRE = new Color(0x9a8a62), HEATHER = new Color(0x8c6f88)

// On compose en coordonnées d'écran (`sx` vers la droite, `sy` vers le haut, `dz` vers la caméra), `S` les rend en coordonnées du monde.
const RX: V3 = [0.7071, 0, -0.7071], UP: V3 = [-0.344, 0.861, -0.344], TO: V3 = [0.615, 0.492, 0.615], LOOK: V3 = [0, 1.85, 0]
const S3 = (sx: number, sy: number, dz: number): V3 => [0, 1, 2].map((i) => LOOK[i] + RX[i] * sx + UP[i] * sy + TO[i] * dz) as V3

/** Le rocher du Château : un socle large, un sommet à replat, des ressauts de falaise. `R` rayon, `H` hauteur. */
function rockParts(R: number, H: number): Parts {
  return [
    ell([0, 0, 0], [R * 1.05, H * 0.5, R * 0.9], { k: 0.4 }),
    ell([0, H * 0.5, 0], [R * 0.8, H * 0.5, R * 0.72], { k: 0.4 }),
    box([0, H * 0.88, 0], [R * 0.64, H * 0.15, R * 0.58], 0.3, { k: 0.3 }),
    ell([R * 0.34, H * 0.55, R * 0.1], [R * 0.4, H * 0.3, R * 0.42], { k: 0.3 }),
    ell([-R * 0.4, H * 0.5, -R * 0.1], [R * 0.45, H * 0.3, R * 0.4], { k: 0.3 }),
    ell([0, H * 0.3, R * 0.55], [R * 0.6, H * 0.28, R * 0.35], { k: 0.3 }),
  ]
}
function paintRock(H: number) {
  const tmp = new Color()
  return (p: { x: number; y: number; z: number }, base: Color) => {
    const y = p.y / H, wob = Math.sin(p.x * 3.7 + p.z * 2.9) * 0.05 + Math.sin(p.y * 9) * 0.03
    if (y > 0.99 + wob * 0.1) return base.copy(tmp.copy(GRASS).lerp(GRASS_DK, Math.max(0, wob * 4)))
    if (y < 0.14) return base.copy(tmp.copy(GRASS_DK).lerp(CLIFF_DK, y * 5))
    return base.copy(tmp.copy(CLIFF).lerp(CLIFF_DK, 0.5 + Math.sin(p.y * 14 + p.x) * 0.35 + wob * 2))
  }
}

/** Arthur's Seat : deux bosses herbeuses et brunes, un liseré de rocher sur la crête, du bruyère. */
function seatParts(R: number, H: number): Parts {
  return [
    ell([0, 0, 0], [R, H * 0.55, R * 0.7], { k: 0.4 }),
    ell([-R * 0.32, H * 0.15, 0], [R * 0.6, H * 0.8, R * 0.52], { k: 0.4 }),
    ell([R * 0.38, H * 0.1, R * 0.05], [R * 0.5, H * 0.52, R * 0.48], { k: 0.4 }),
    ell([-R * 0.38, H * 0.78, 0], [R * 0.3, H * 0.22, R * 0.28], { k: 0.25 }),
  ]
}
function paintSeat(H: number) {
  const tmp = new Color()
  return (p: { x: number; y: number; z: number }, base: Color) => {
    const y = p.y / H, wob = Math.sin(p.x * 2.3 + p.z * 3.1) * 0.5 + 0.5
    if (y > 0.74) return base.copy(tmp.copy(CLIFF).lerp(OCHRE, wob * 0.5))
    return base.copy(tmp.copy(GRASS).lerp(OCHRE, 0.3 + wob * 0.4).lerp(HEATHER, Math.max(0, y - 0.3) * wob))
  }
}

const ROCK = { R: 3.0, H: 3.4 }
const SEAT = { R: 4.2, H: 3.2 }

/** Le Château au sommet du rocher (repère local : y = 0 au replat). Gris, ardoise, créneaux, un drapeau bleu et blanc. */
function Castle() {
  const crenels = useMemo(() => {
    const out: V3[] = []
    for (let i = 0; i < 9; i++) out.push([-1.35 + i * 0.34, 0.5, 0.36])
    for (let i = 0; i < 9; i++) out.push([-1.35 + i * 0.34, 0.5, -0.36])
    return out
  }, [])
  return (
    <group>
      {/* les remparts : un mur bas, ses créneaux, la batterie ronde au bout */}
      <B s={[3.1, 0.5, 0.9]} p={[0, 0.25, 0]} m={S.granite} r={0.04} />
      {crenels.map((p, i) => <Box key={i} s={[0.16, 0.14, 0.12]} p={p} m={S.granite} />)}
      <Part geo={cyl(0.5, 0.56, 0.5, 14)} m={S.granite} p={[1.7, 0.25, 0.1]} castShadow={false} raycast={noRay} />
      {[0, 1, 2, 3, 4, 5, 6, 7].map((i) => <Box key={i} s={[0.14, 0.13, 0.14]} p={[1.7 + Math.cos(i * 0.785) * 0.48, 0.56, 0.1 + Math.sin(i * 0.785) * 0.48]} m={S.granite} />)}
      {/* la grande salle : un long toit d'ardoise sur pignon à redents */}
      <B s={[1.2, 0.8, 0.62]} p={[-0.7, 0.9, 0]} m={S.granite} r={0.04} />
      <Part geo={rbox(1.3, 0.1, 0.4, 0.03)} m={S.slate} p={[-0.7, 1.4, 0.19]} rotation-x={0.7} castShadow={false} raycast={noRay} />
      <Part geo={rbox(1.3, 0.1, 0.4, 0.03)} m={S.slate} p={[-0.7, 1.4, -0.19]} rotation-x={-0.7} castShadow={false} raycast={noRay} />
      {/* le palais : un corps plus haut, sa tour carrée à créneaux et sa tourelle ronde au toit conique */}
      <B s={[0.9, 1.5, 0.8]} p={[0.55, 1.05, -0.05]} m={S.granite} r={0.04} />
      {[-0.32, -0.1, 0.12, 0.34].flatMap((x) => [-0.32, 0.3].map((z) => <Box key={`${x}${z}`} s={[0.14, 0.13, 0.13]} p={[0.55 + x, 1.87, z - 0.05]} m={S.granite} />))}
      <B s={[0.5, 2.1, 0.5]} p={[-1.45, 1.3, 0.1]} m={S.granite} r={0.04} />
      <Part geo={cyl(0.02, 0.4, 0.6, 4)} m={S.slate} p={[-1.45, 2.65, 0.1]} rotation-y={Math.PI / 4} castShadow={false} raycast={noRay} />
      <Part geo={cyl(0.2, 0.22, 0.9, 12)} m={S.granite} p={[0.1, 1.45, -0.3]} castShadow={false} raycast={noRay} />
      <Part geo={cyl(0.01, 0.28, 0.55, 12)} m={S.slate} p={[0.1, 2.15, -0.3]} castShadow={false} raycast={noRay} />
      {/* le mât et son drapeau : bleu à croix blanche */}
      <Box s={[0.03, 0.9, 0.03]} p={[0.55, 2.25, -0.05]} m={S.iron} />
      <Box s={[0.42, 0.26, 0.015]} p={[0.78, 2.55, -0.05]} m={T.navy} />
      <Box s={[0.42, 0.04, 0.02]} p={[0.78, 2.55, -0.05]} m={S.paint} />
      <Box s={[0.04, 0.26, 0.02]} p={[0.78, 2.55, -0.05]} m={S.paint} />
      {/* de petites fenêtres sombres sur la grande salle et le palais */}
      {[-1.0, -0.7, -0.4].map((x) => <Box key={x} s={[0.09, 0.2, 0.02]} p={[x, 0.95, 0.32]} m={S.void} />)}
      {[0.35, 0.7].map((x) => <Box key={x} s={[0.1, 0.22, 0.02]} p={[x, 1.2, 0.36]} m={S.void} />)}
    </group>
  )
}

/** St Giles : la tour carrée, et sa couronne, quatre arcs de pierre qui se rejoignent sous une flèche de cuivre. */
function Crown() {
  const arcs = useMemo(() => [0, 1, 2, 3].map((i) => (i * Math.PI) / 2 + Math.PI / 4), [])
  return (
    <group>
      <B s={[1.3, 3.6, 1.3]} p={[0, 1.8, 0]} m={S.sand} uv={2} r={0.05} />
      <B s={[1.5, 0.14, 1.5]} p={[0, 3.65, 0]} m={S.trim} r={0.04} />
      {[0.3, 0.9, 1.5, 2.1].map((y) => <B key={y} s={[0.22, 0.6, 0.04]} p={[0, 0.9 + y, 0.66]} m={S.void} r={0.02} />)}
      {/* les quatre arcs, qui montent des coins et se courbent vers l'axe */}
      {arcs.map((a, i) => (
        <group key={i} rotation-y={a}>
          <Part geo={cyl(0.06, 0.08, 0.9, 7)} m={S.trim} p={[0.52, 4.2, 0]} rotation-z={0.18} castShadow={false} raycast={noRay} />
          <Part geo={cyl(0.05, 0.06, 0.8, 7)} m={S.trim} p={[0.3, 4.95, 0]} rotation-z={0.75} castShadow={false} raycast={noRay} />
          <Part geo={cyl(0.04, 0.05, 0.5, 7)} m={S.trim} p={[0.1, 5.4, 0]} rotation-z={0.5} castShadow={false} raycast={noRay} />
        </group>
      ))}
      <Part geo={cyl(0.12, 0.14, 0.7, 10)} m={S.trim} p={[0, 4.3, 0]} castShadow={false} raycast={noRay} />
      <Part geo={cyl(0.02, 0.12, 0.8, 10)} m={COPPER} p={[0, 5.85, 0]} castShadow={false} raycast={noRay} />
      <Part geo={cyl(0.01, 0.015, 0.4, 5)} m={S.brass} p={[0, 6.4, 0]} castShadow={false} raycast={noRay} />
    </group>
  )
}

export function OldTown() {
  const geos = useMemo(() => [
    blob(rockParts(ROCK.R, ROCK.H), { h: 0.2, k: 0.4, pad: 0.4, paint: paintRock(ROCK.H) }),
    blob(seatParts(SEAT.R, SEAT.H), { h: 0.22, k: 0.4, pad: 0.4, paint: paintSeat(SEAT.H) }),
  ], [])
  useEffect(() => () => geos.forEach((g: BufferGeometry) => g.dispose()), [geos])
  // le rocher et son Château dans la trouée au-dessus du café, la couronne de St Giles à sa gauche, la selle d'Arthur's Seat au loin à gauche
  const rock = S3(3.9, 3.2, -10), crown = S3(1.5, 2.2, -9), seat = S3(-10.4, 2.4, -9)
  return (
    <>
      <mesh geometry={geos[0]} material={SKIN} position={rock} rotation-y={0.6} raycast={noRay} />
      <group position={[rock[0], rock[1] + ROCK.H * 1.03 - 0.1, rock[2]]} rotation-y={Math.PI / 4 + 0.15} scale={0.88}><Castle /></group>
      <mesh geometry={geos[1]} material={SKIN} position={seat} rotation-y={0.2} raycast={noRay} />
      <group position={crown} rotation-y={Math.PI / 4} scale={0.72}><Crown /></group>
    </>
  )
}
